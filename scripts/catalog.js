/* Supreme & Pro — katalog proizvoda */
(function () {
  "use strict";
  var SP = window.SP;
  if (!SP) return;

  var PAGE = 24;
  var DESKTOP = 1024;
  var products = SP.products;
  var categories = window.SP_CATEGORIES || {};
  var esc = SP.esc;
  var ICON_X =
    '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';

  var $ = function (id) {
    return document.getElementById(id);
  };
  var grid = $("product-grid");
  var sortSel = $("sortiranje");
  var searchEl = $("pretraga");
  var resultsEl = $("rezultati");
  var loadMore = $("load-more");
  var loadBtn = $("ucitaj-jos");
  var shownEl = $("prikazano");
  var bar = $("progress-bar");
  var empty = $("prazno");
  var activeEl = $("aktivni-filteri");
  var badge = $("broj-filtera");
  var panel = $("filteri");
  var scrim = $("scrim");
  var openBtn = $("otvori-filtere");
  var closeBtn = $("zatvori-filtere");
  var catBox = $("filter-kategorije");
  var brandBox = $("filter-proizvodjaci");
  var applyBtn = $("primeni-filtere");
  var viewBtns = document.querySelectorAll(".view-toggle button");

  /* broj proizvoda po kategoriji i proizvođaču */
  var catCount = {};
  var brandCount = {};
  products.forEach(function (p) {
    catCount[p.cat] = (catCount[p.cat] || 0) + 1;
    brandCount[p.brand] = (brandCount[p.brand] || 0) + 1;
  });

  var params = new URLSearchParams(window.location.search);
  function listParam(name, valid) {
    return (params.get(name) || "")
      .split(",")
      .map(function (s) { return s.trim(); })
      .filter(function (k) { return valid[k]; });
  }

  function savedView() {
    try {
      return window.localStorage.getItem("sp-prikaz") === "list" ? "list" : "grid";
    } catch (e) {
      return "grid";
    }
  }

  /* sesijska memorija (povratak sa stranice proizvoda); bez nje sajt radi normalno */
  function store(key, value) {
    try {
      if (value === null) window.sessionStorage.removeItem(key);
      else window.sessionStorage.setItem(key, value);
    } catch (e) {
      /* bez pamćenja */
    }
  }
  function recall(key) {
    try {
      return window.sessionStorage.getItem(key);
    } catch (e) {
      return null;
    }
  }

  var SORTS = ["preporuceno", "cijena-rastuce", "cijena-opadajuce", "naziv"];
  var shownParam = parseInt(params.get("prikazano"), 10);

  /* početno stanje iz linka (?kategorija=lak,herter&proizvodjac=sprint&q=...&sort=naziv&prikazano=48) */
  var state = {
    cats: listParam("kategorija", catCount),
    brands: listParam("proizvodjac", brandCount),
    q: SP.clean("search", params.get("q") || "", 60),
    sort: SORTS.indexOf(params.get("sort")) !== -1 ? params.get("sort") : "preporuceno",
    shown: shownParam > PAGE ? Math.min(Math.ceil(shownParam / PAGE) * PAGE, 2000) : PAGE,
    view: savedView()
  };
  searchEl.value = state.q;
  sortSel.value = state.sort;

  /* liste filtera */
  var catKeys = Object.keys(categories).filter(function (k) { return catCount[k]; });
  var brandKeys = Object.keys(brandCount).sort(function (a, b) {
    if (a === "ostalo") return 1;
    if (b === "ostalo") return -1;
    return SP.brandLabel(a).localeCompare(SP.brandLabel(b), "sr");
  });

  function checkRow(name, key, label, n) {
    return (
      '<label class="check"><input type="checkbox" name="' + name + '" value="' + esc(key) + '">' +
      "<span>" + esc(label) + '</span><span class="check__count">' + n + "</span></label>"
    );
  }
  catBox.innerHTML = catKeys.map(function (k) { return checkRow("kategorija", k, SP.catLabel(k), catCount[k]); }).join("");
  brandBox.innerHTML = brandKeys.map(function (k) { return checkRow("proizvodjac", k, SP.brandLabel(k), brandCount[k]); }).join("");

  function syncChecks() {
    catBox.querySelectorAll("input").forEach(function (i) { i.checked = state.cats.indexOf(i.value) !== -1; });
    brandBox.querySelectorAll("input").forEach(function (i) { i.checked = state.brands.indexOf(i.value) !== -1; });
  }

  function readChecks() {
    state.cats = Array.prototype.map.call(catBox.querySelectorAll("input:checked"), function (i) { return i.value; });
    state.brands = Array.prototype.map.call(brandBox.querySelectorAll("input:checked"), function (i) { return i.value; });
  }

  function minPrice(p) {
    var prices = [];
    p.v.forEach(function (v, si) {
      if (SP.hasColors(p)) {
        p.colors.forEach(function (c, ci) { prices.push(SP.priceOf(p, si, ci)); });
      } else {
        prices.push(v.price);
      }
    });
    prices = prices.filter(function (x) { return typeof x === "number" && x > 0; });
    return prices.length ? Math.min.apply(null, prices) : null;
  }

  function normalize(s) {
    return String(s || "")
      .toLowerCase()
      .replace(/č|ć/g, "c")
      .replace(/š/g, "s")
      .replace(/ž/g, "z")
      .replace(/đ/g, "dj")
      .replace(/ije/g, "e")
      .replace(/je/g, "e"); /* da pretraga radi i na ekavici i na ijekavici */
  }

  function filtered() {
    var q = normalize(state.q.trim());
    var list = products.filter(function (p) {
      if (state.cats.length && state.cats.indexOf(p.cat) === -1) return false;
      if (state.brands.length && state.brands.indexOf(p.brand) === -1) return false;
      if (q) {
        var hay = normalize([p.name, SP.brandLabel(p.brand), SP.catLabel(p.cat), p.desc].concat((p.colors || []).map(function (c) { return c.n; })).join(" "));
        return q.split(/\s+/).every(function (word) { return hay.indexOf(word) !== -1; });
      }
      return true;
    });

    if (state.sort === "naziv") {
      list.sort(function (a, b) { return a.name.localeCompare(b.name, "sr"); });
    } else if (state.sort === "cijena-rastuce" || state.sort === "cijena-opadajuce") {
      var dir = state.sort === "cijena-rastuce" ? 1 : -1;
      list.sort(function (a, b) {
        var pa = minPrice(a);
        var pb = minPrice(b);
        if (pa === null && pb === null) return 0;
        if (pa === null) return 1;
        if (pb === null) return -1;
        return (pa - pb) * dir;
      });
    }
    return list;
  }

  function updateUrl() {
    var p = new URLSearchParams();
    if (state.cats.length) p.set("kategorija", state.cats.join(","));
    if (state.brands.length) p.set("proizvodjac", state.brands.join(","));
    if (state.q.trim()) p.set("q", state.q.trim());
    if (state.sort !== "preporuceno") p.set("sort", state.sort);
    if (state.shown > PAGE) p.set("prikazano", state.shown);
    var qs = p.toString();
    history.replaceState(null, "", window.location.pathname + (qs ? "?" + qs : ""));
    /* „Nazad na katalog“ na stranici proizvoda vraća na ovu listu */
    store("sp-katalog", SP.page("proizvodi") + (qs ? "?" + qs : ""));
  }

  function renderActive() {
    var tags = state.cats
      .map(function (k) {
        return '<button type="button" class="tag-btn" data-type="cat" data-key="' + esc(k) + '" aria-label="Ukloni filter ' + esc(SP.catLabel(k)) + '">' + esc(SP.catLabel(k)) + ICON_X + "</button>";
      })
      .concat(
        state.brands.map(function (k) {
          return '<button type="button" class="tag-btn" data-type="brand" data-key="' + esc(k) + '" aria-label="Ukloni filter ' + esc(SP.brandLabel(k)) + '">' + esc(SP.brandLabel(k)) + ICON_X + "</button>";
        })
      );
    var n = tags.length;
    activeEl.hidden = n === 0;
    activeEl.innerHTML = n ? tags.join("") + '<button type="button" class="clear-btn" data-type="all">Poništi sve</button>' : "";
    badge.hidden = n === 0;
    badge.textContent = n;
  }

  function renderView() {
    grid.classList.toggle("is-list", state.view === "list");
    viewBtns.forEach(function (b) {
      b.setAttribute("aria-pressed", b.dataset.view === state.view);
    });
  }

  function render() {
    var list = filtered();
    var n = list.length;
    var visible = list.slice(0, state.shown);
    var label = n + " " + SP.plural(n, "proizvod", "proizvoda", "proizvoda");

    grid.innerHTML = visible.map(SP.cardHTML).join("");
    empty.hidden = n > 0;
    grid.hidden = n === 0;
    resultsEl.innerHTML = "<strong>" + label + "</strong>";
    applyBtn.textContent = n ? "Prikaži " + label : "Nema rezultata";

    loadMore.hidden = n === 0;
    loadBtn.hidden = visible.length >= n;
    shownEl.textContent = "Prikazano " + visible.length + " od " + n;
    bar.style.width = (n ? Math.max(2, Math.round((visible.length / n) * 100)) : 0) + "%";

    syncChecks();
    renderActive();
    updateUrl();
  }

  function resetFilters() {
    state.cats = [];
    state.brands = [];
    state.shown = PAGE;
    render();
  }

  /* panel sa filterima na telefonu */
  function isOpen() {
    return panel.classList.contains("is-open");
  }

  function openPanel() {
    panel.classList.add("is-open");
    scrim.classList.add("is-on");
    document.body.classList.add("is-locked");
    openBtn.setAttribute("aria-expanded", "true");
    closeBtn.focus();
  }

  function closePanel(returnFocus) {
    if (!isOpen()) return;
    panel.classList.remove("is-open");
    scrim.classList.remove("is-on");
    document.body.classList.remove("is-locked");
    openBtn.setAttribute("aria-expanded", "false");
    if (returnFocus) openBtn.focus();
  }

  openBtn.addEventListener("click", openPanel);
  closeBtn.addEventListener("click", function () { closePanel(true); });
  scrim.addEventListener("click", function () { closePanel(true); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && isOpen()) closePanel(true);
  });
  window.addEventListener("resize", function () {
    if (window.innerWidth >= DESKTOP) closePanel(false);
  });
  applyBtn.addEventListener("click", function () {
    closePanel(false);
    resultsEl.scrollIntoView({ block: "start", behavior: "smooth" });
  });
  $("ponisti-filtere").addEventListener("click", resetFilters);

  panel.addEventListener("change", function () {
    readChecks();
    state.shown = PAGE;
    render();
  });

  /* uklanjanje pojedinačnog filtera */
  activeEl.addEventListener("click", function (e) {
    var btn = e.target.closest("button");
    if (!btn) return;
    var type = btn.dataset.type;
    var key = btn.dataset.key;
    if (type === "all") return resetFilters();
    if (type === "cat") state.cats = state.cats.filter(function (k) { return k !== key; });
    if (type === "brand") state.brands = state.brands.filter(function (k) { return k !== key; });
    state.shown = PAGE;
    render();
  });

  sortSel.addEventListener("change", function () {
    state.sort = sortSel.value;
    render();
  });

  viewBtns.forEach(function (b) {
    b.addEventListener("click", function () {
      state.view = b.dataset.view;
      try {
        window.localStorage.setItem("sp-prikaz", state.view);
      } catch (e) {
        /* bez pamćenja izbora */
      }
      renderView();
    });
  });

  var timer;
  searchEl.addEventListener("input", function () {
    clearTimeout(timer);
    timer = setTimeout(function () {
      state.q = searchEl.value;
      state.shown = PAGE;
      render();
    }, 150);
  });

  loadBtn.addEventListener("click", function () {
    state.shown += PAGE;
    render();
  });

  $("ponisti").addEventListener("click", function () {
    state.q = "";
    searchEl.value = "";
    resetFilters();
  });

  /* link iz zaglavlja (lupa) vodi pravo na pretragu */
  if (window.location.hash === "#pretraga") {
    searchEl.focus();
  }

  /* pamti koji proizvod je otvoren, da bi se lista posle vratila na njega */
  grid.addEventListener("click", function (e) {
    var link = e.target.closest("a");
    var card = link && link.closest(".card");
    if (card) store("sp-otvoren", card.dataset.id);
  });

  SP.bindCards(grid);
  renderView();
  render();

  /* povratak sa stranice proizvoda (dugme „nazad“ ili „Nazad na katalog“): skrol do istog proizvoda */
  var nav = window.performance && performance.getEntriesByType ? performance.getEntriesByType("navigation")[0] : null;
  var cameBack = (nav && nav.type === "back_forward") || recall("sp-nazad") === "1";
  var openedId = recall("sp-otvoren");
  store("sp-nazad", null);
  if (cameBack && openedId) {
    var target = null;
    grid.querySelectorAll(".card").forEach(function (c) {
      if (!target && c.dataset.id === openedId) target = c;
    });
    if (target) {
      if ("scrollRestoration" in history) history.scrollRestoration = "manual";
      /* odmah na mesto, bez klizanja */
      var rootStyle = document.documentElement.style;
      var prevBehavior = rootStyle.scrollBehavior;
      rootStyle.scrollBehavior = "auto";
      target.scrollIntoView({ block: "center" });
      rootStyle.scrollBehavior = prevBehavior;
    }
  }
})();
