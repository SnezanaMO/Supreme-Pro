/* Supreme & Pro — katalog proizvoda */
(function () {
  "use strict";
  var SP = window.SP;
  if (!SP) return;

  var PAGE = 24;
  var products = SP.products;
  var categories = window.SP_CATEGORIES || {};
  var esc = SP.esc;
  var ICON_X =
    '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';

  var grid = document.getElementById("product-grid");
  var sortSel = document.getElementById("sortiranje");
  var searchEl = document.getElementById("pretraga");
  var resultsEl = document.getElementById("rezultati");
  var loadMore = document.getElementById("load-more");
  var loadBtn = document.getElementById("ucitaj-jos");
  var shownEl = document.getElementById("prikazano");
  var bar = document.getElementById("progress-bar");
  var empty = document.getElementById("prazno");
  var activeEl = document.getElementById("aktivni-filteri");
  var badge = document.getElementById("broj-filtera");
  var drawer = document.getElementById("filteri");
  var catBox = document.getElementById("filter-kategorije");
  var brandBox = document.getElementById("filter-proizvodjaci");
  var applyBtn = document.getElementById("primijeni-filtere");

  /* broj proizvoda po kategoriji i proizvođaču */
  var catCount = {};
  var brandCount = {};
  products.forEach(function (p) {
    catCount[p.cat] = (catCount[p.cat] || 0) + 1;
    brandCount[p.brand] = (brandCount[p.brand] || 0) + 1;
  });

  function listParam(name, valid) {
    return (new URLSearchParams(window.location.search).get(name) || "")
      .split(",")
      .map(function (s) { return s.trim(); })
      .filter(function (k) { return valid[k]; });
  }

  /* početno stanje iz linka (?kategorija=lak,herter&proizvodjac=sprint&q=...) */
  var state = {
    cats: listParam("kategorija", catCount),
    brands: listParam("proizvodjac", brandCount),
    q: new URLSearchParams(window.location.search).get("q") || "",
    sort: "preporuceno",
    shown: PAGE
  };
  searchEl.value = state.q;

  /* liste u panelu sa filterima */
  var catKeys = Object.keys(categories).filter(function (k) { return catCount[k]; });
  var brandKeys = Object.keys(brandCount).sort(function (a, b) {
    if (a === "ostalo") return 1;
    if (b === "ostalo") return -1;
    return SP.brandLabel(a).localeCompare(SP.brandLabel(b), "sr");
  });

  function checkRow(name, key, label, n) {
    return (
      '<label class="check-row"><input type="checkbox" name="' + name + '" value="' + esc(key) + '">' +
      "<span>" + esc(label) + '</span><span class="count">' + n + "</span></label>"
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
    var prices = p.v
      .map(function (v) { return v.price; })
      .filter(function (x) { return typeof x === "number" && x > 0; });
    return prices.length ? Math.min.apply(null, prices) : null;
  }

  function normalize(s) {
    return String(s || "")
      .toLowerCase()
      .replace(/č|ć/g, "c")
      .replace(/š/g, "s")
      .replace(/ž/g, "z")
      .replace(/đ/g, "dj");
  }

  function filtered() {
    var q = normalize(state.q.trim());
    var list = products.filter(function (p) {
      if (state.cats.length && state.cats.indexOf(p.cat) === -1) return false;
      if (state.brands.length && state.brands.indexOf(p.brand) === -1) return false;
      if (q) {
        var hay = normalize([p.name, SP.brandLabel(p.brand), SP.catLabel(p.cat), p.desc].join(" "));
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
    var qs = p.toString();
    history.replaceState(null, "", window.location.pathname + (qs ? "?" + qs : ""));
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

    renderActive();
    updateUrl();
  }

  function resetFilters() {
    state.cats = [];
    state.brands = [];
    state.shown = PAGE;
    syncChecks();
    render();
  }

  /* otvaranje i zatvaranje panela */
  function openDrawer() {
    syncChecks();
    if (typeof drawer.showModal === "function") drawer.showModal();
    else drawer.setAttribute("open", "");
    document.body.classList.add("has-drawer");
  }

  function closeDrawer() {
    if (typeof drawer.close === "function" && drawer.open) drawer.close();
    else drawer.removeAttribute("open");
    document.body.classList.remove("has-drawer");
  }

  document.getElementById("otvori-filtere").addEventListener("click", openDrawer);
  document.getElementById("zatvori-filtere").addEventListener("click", closeDrawer);
  applyBtn.addEventListener("click", function () {
    closeDrawer();
    grid.scrollIntoView({ block: "start", behavior: "smooth" });
  });
  document.getElementById("ponisti-filtere").addEventListener("click", resetFilters);
  drawer.addEventListener("close", function () {
    document.body.classList.remove("has-drawer");
  });
  drawer.addEventListener("click", function (e) {
    if (e.target === drawer) closeDrawer();
  });
  drawer.addEventListener("change", function () {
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
    syncChecks();
    render();
  });

  sortSel.addEventListener("change", function () {
    state.sort = sortSel.value;
    render();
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

  document.getElementById("ponisti").addEventListener("click", function () {
    state.q = "";
    searchEl.value = "";
    resetFilters();
  });

  var total = window.SP_TOTAL_ITEMS;
  if (total) {
    document.querySelectorAll("[data-total-items]").forEach(function (el) {
      el.textContent = Math.floor(total / 10) * 10 + "+";
    });
  }

  SP.bindCards(grid);
  syncChecks();
  render();
})();
