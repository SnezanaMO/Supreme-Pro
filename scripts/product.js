/* Supreme & Pro — stranica proizvoda (proizvod-<id>, a za stare linkove proizvod?id=...) */
(function () {
  "use strict";
  var SP = window.SP;
  if (!SP) return;
  var esc = SP.esc;
  /* glavna slika: telefon ~60% širine ekrana, tablet ~45%, računar do 480 px (pregledač bira 400, 800 ili 1200) */
  var PD_SIZES = "(max-width: 759px) 60vw, (max-width: 1023px) 45vw, 480px";

  /* „Nazad na katalog“ vraća na listu sa istim filterima, sortiranjem i mestom u listi */
  var backLink = document.querySelector(".back-link");
  if (backLink) {
    try {
      var lastList = window.sessionStorage.getItem("sp-katalog");
      if (lastList && /^proizvodi(\.html)?(\?[^#]*)?$/.test(lastList)) backLink.href = lastList;
    } catch (e) {
      /* bez pamćenja: obični link na katalog */
    }
    backLink.addEventListener("click", function () {
      try {
        window.sessionStorage.setItem("sp-nazad", "1");
      } catch (e) {
        /* bez pamćenja */
      }
    });
  }

  function svg(paths, size, sw) {
    return (
      '<svg width="' + size + '" height="' + size + '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="' +
      (sw || 1.8) + '" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + paths + "</svg>"
    );
  }

  var ICON = {
    arrow: '<svg class="i-arrow" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>',
    minus: svg('<path d="M5 12h14"/>', 18, 2),
    plus: svg('<path d="M5 12h14"/><path d="M12 5v14"/>', 18, 2),
    phone: svg('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>', 20),
    pin: svg('<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>', 20),
    clock: svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', 20),
    box: svg('<path d="M3 7h18v13H3z"/><path d="M8 7V4h8v3"/>', 20),
    doc: svg('<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><path d="M9 13h6M9 17h6"/>', 26),
    chat: svg('<path d="M4 5h16v11H9l-5 4z"/>', 22)
  };

  var root = document.getElementById("product-root");
  var id = new URLSearchParams(window.location.search).get("id") || root.getAttribute("data-id");
  var found = id && SP.resolve(id);
  var p = found && found.p;

  if (!p) {
    root.innerHTML =
      '<section class="not-found"><div class="container stack">' +
      '<p class="eyebrow">Greška</p><h1 class="title-lg">Proizvod nije <em>pronađen</em></h1>' +
      '<p class="text">Proizvod koji tražite ne postoji ili je uklonjen iz kataloga.</p>' +
      '<a class="btn btn--red" href="' + SP.page("proizvodi") + '">Nazad na katalog' + ICON.arrow + "</a></div></section>";
    return;
  }

  var brand = SP.brandLabel(p.brand);
  var catSingular = SP.catLabel(p.cat, true);
  var catUrl = SP.page("proizvodi") + "?kategorija=" + encodeURIComponent(p.cat);
  var multi = p.v.length > 1;
  var state = { sel: 0, qty: 1, color: found.c || 0 };
  var colored = SP.hasColors(p);
  var colorParam = new URLSearchParams(window.location.search).get("boja");
  if (colored && colorParam !== null && p.colors[Number(colorParam)]) state.color = Number(colorParam);

  /* naslov stranice i opis za pretraživače */
  document.title = p.name + ", " + brand + " | Supreme & Pro";
  var metaDesc = document.querySelector('meta[name="description"]');
  if (metaDesc && p.desc) metaDesc.setAttribute("content", p.desc);

  var firstImg = SP.productImage(p, 0, state.color);
  var sizesList = p.v.map(function (v) { return v.size; }).filter(Boolean);

  var opt = SP.optOf(p);
  /* sličice samo kad pakovanja imaju različite slike i nema ih previše (granulacije: samo dugmad) */
  var distinctImgs = p.v.map(function (v, i) { return SP.variantImage(p, i); })
    .filter(function (x, i, a) { return x && a.indexOf(x) === i; }).length;
  var thumbs = multi && distinctImgs > 1 && p.v.length <= 4
    ? '<div class="pd__thumbs" role="group" aria-label="' + esc(opt[2]) + '">' +
      p.v
        .map(function (v, i) {
          var img = SP.variantImage(p, i);
          return (
            '<button type="button" class="pd-thumb" data-idx="' + i + '" aria-label="Prikaži ' + esc(opt[1]) + " " + esc(v.size) + '">' +
            (img ? '<img ' + SP.imgAttrs(img, "40px") + ' alt="">' : "") +
            "<span>" + esc(v.size || "—") + "</span></button>"
          );
        })
        .join("") +
      "</div>"
    : "";

  var variants = multi
    ? '<div><span class="field-title">Izaberite ' + esc(opt[1]) + '</span><div class="variants">' +
      p.v
        .map(function (v, i) {
          return (
            '<button type="button" class="variant-btn" data-idx="' + i + '"><strong>' + esc(v.size || "—") + "</strong><span>" +
            SP.formatPrice(SP.priceOf(p, i, state.color)) + "</span></button>"
          );
        })
        .join("") +
      "</div></div>"
    : "";

  var specRows = [
    ["Proizvođač", brand],
    ["Kategorija", catSingular],
    ["Šifra / naziv", p.name]
  ];
  if (sizesList.length) specRows.push([opt[2], sizesList.join(" · ")]);
  if (colored) specRows.push(["Boje", p.colors.map(function (c) { return c.n; }).join(" · ")]);
  p.v.forEach(function (v, si) {
    if (SP.colorHasOwnPrice(p)) {
      p.colors.forEach(function (c, ci) {
        specRows.push(["Cijena (" + (v.size ? v.size + ", " : "") + c.n + ")", SP.formatPrice(SP.priceOf(p, si, ci))]);
      });
      return;
    }
    specRows.push(["Cijena" + (v.size ? " (" + v.size + ")" : ""), SP.formatPrice(v.price)]);
  });

  root.innerHTML =
    '<section class="container pd">' +
    /* slika */
    '<div class="pd__gallery">' +
    '<div class="pd__stage">' +
    (firstImg ? '<img id="pd-img" ' + SP.imgAttrs(firstImg, PD_SIZES) + ' alt="' + esc(p.name) + '">' : SP.noImageHTML()) +
    '<span class="tag">' + esc(catSingular) + "</span>" +
    (sizesList.length ? '<span class="pd__size-tag" id="pd-size-tag"></span>' : "") +
    "</div>" + thumbs + "</div>" +
    /* podaci i upit */
    '<div class="pd__info">' +
    '<div class="stack" style="gap: 12px">' +
    '<div class="pd__meta"><span class="pd__brand">' + esc(brand) + '</span><a class="tag" href="' + catUrl + '">' + esc(catSingular) + "</a></div>" +
    '<h1 class="pd__title">' + esc(p.name) + "</h1>" +
    (p.desc ? '<p class="pd__desc">' + esc(p.desc) + "</p>" : "") +
    "</div>" +
    '<div class="buy">' +
    '<div class="buy__price"><div class="price-block">' +
    '<span class="price-label" id="pd-price-label"></span>' +
    '<span class="price" id="pd-price"></span></div>' +
    '<span class="buy__total" id="pd-total"></span></div>' +
    (colored
      ? '<div><span class="field-title">Izaberite boju: <strong id="pd-color-name"></strong></span><div class="colors">' +
        SP.colorsHTML(p, false) + "</div></div>"
      : "") +
    variants +
    '<div class="buy__row"><div><span class="field-title">Količina</span>' +
    '<div class="qty"><button type="button" id="qty-dec" aria-label="Smanji količinu">' + ICON.minus + "</button>" +
    '<output id="qty" aria-live="polite">1</output>' +
    '<button type="button" id="qty-inc" aria-label="Povećaj količinu">' + ICON.plus + "</button></div></div>" +
    '<button type="button" class="btn btn--red btn--block btn--cart" id="pd-add">' + SP.ICON_CART + "U porudžbinu</button>" +
    '<a class="buy__call" href="tel:+38267725776" aria-label="Pozovite nas: +382 67 725 776">' + ICON.phone + "</a></div>" +
    '<p class="buy__note">Ili nas pozovite: <a href="tel:+38267725776">+382 67 725 776</a></p>' +
    "</div>" +
    '<div class="perks">' +
    '<div class="perk">' + ICON.pin + "<div><strong>Preuzimanje u radnji</strong>Dalmatinska 186, Tološi, Podgorica</div></div>" +
    '<div class="perk">' + ICON.clock + "<div><strong>Radno vrijeme</strong>Pon – Sub, 08:00 – 16:00</div></div>" +
    '<div class="perk">' + ICON.box + "<div><strong>Veleprodaja</strong>Posebni uslovi za servise</div></div>" +
    "</div></div></section>" +
    /* opis, specifikacija, tehnički list */
    '<section class="container pd-details">' +
    '<div class="panel panel--opis"><h2 class="title-md">O <em>proizvodu</em></h2>' +
    "<p>" + esc(p.desc || "Za više informacija o ovom proizvodu pošaljite nam upit ili nas pozovite.") + "</p>" +
    '<div class="callout">' + ICON.chat + "<div><strong>Imate pitanje?</strong> Pomoći ćemo vam oko izbora hertera, razrjeđivača i ostalog materijala. " +
    '<a href="tel:+38267725776">Pozovite nas</a> ili <a href="' + SP.inquiryUrl(p) + '">pošaljite upit</a>.</div></div>' +
    "</div>" +
    '<div class="panel panel--spec"><h2 class="title-md">Specifikacija</h2>' +
    '<table class="spec-table"><tbody>' +
    specRows
      .map(function (r) {
        return '<tr><th scope="row">' + esc(r[0]) + "</th><td>" + esc(r[1]) + "</td></tr>";
      })
      .join("") +
    "</tbody></table></div>" +
    '<div class="panel panel--dok">' +
    '<div class="doc">' + ICON.doc + "<div><strong>Tehnički list (TDS) i bezbjednosni list (SDS)</strong>" +
    "<span>Za ovaj proizvod možete ih dobiti na upit.</span></div></div>" +
    '<a class="btn btn--line" href="' + SP.inquiryUrl(p) + '">Zatraži tehnički list</a>' +
    "</div></section>";

  /* traka sa cijenom i dugmetom za porudžbinu na dnu ekrana (telefon) */
  document.body.insertAdjacentHTML(
    "beforeend",
    '<div class="buybar"><div class="price-block"><span class="price-label" id="bb-label"></span>' +
    '<span class="price" id="bb-price"></span></div>' +
    '<button type="button" class="btn btn--red btn--cart" id="bb-add">' + SP.ICON_CART + "U porudžbinu</button></div>"
  );
  document.body.classList.add("has-buybar");

  /* ažuriranje cijene i slike */
  var priceEl = document.getElementById("pd-price");
  var labelEl = document.getElementById("pd-price-label");
  var totalEl = document.getElementById("pd-total");
  var qtyEl = document.getElementById("qty");
  var imgEl = document.getElementById("pd-img");
  var sizeTag = document.getElementById("pd-size-tag");
  var bbPrice = document.getElementById("bb-price");
  var bbLabel = document.getElementById("bb-label");

  function update() {
    var v = SP.variantOf(p, state.sel, state.color);
    root.querySelectorAll(".variant-btn").forEach(function (b) {
      b.querySelector("span").textContent = SP.formatPrice(SP.priceOf(p, Number(b.dataset.idx), state.color));
    });
    var has = SP.hasPrice(v);
    var label = SP.priceLabel(v) + (v.size ? " · " + v.size : "");
    priceEl.textContent = SP.formatPrice(v.price);
    priceEl.classList.toggle("is-ask", !has);
    labelEl.textContent = label;
    totalEl.textContent = has && state.qty > 1
      ? "Ukupno " + state.qty + " × " + (v.size || "kom") + " = " + SP.formatPrice(v.price * state.qty)
      : "";
    qtyEl.textContent = state.qty;
    var cName = SP.colorName(p, state.color);
    if (imgEl) {
      var src = SP.productImage(p, state.sel, state.color);
      if (src) SP.setImg(imgEl, src);
      imgEl.alt = p.name + (v.size ? ", " + opt[1] + " " + v.size : "") + (cName ? ", boja " + cName : "");
    }
    if (sizeTag) sizeTag.textContent = v.size ? opt[0] + " " + v.size : "";
    var cEl = document.getElementById("pd-color-name");
    if (cEl) cEl.textContent = cName;
    root.querySelectorAll(".color-btn").forEach(function (b) {
      var on = Number(b.dataset.cidx) === state.color;
      b.classList.toggle("is-active", on);
      b.setAttribute("aria-pressed", on);
    });
    bbPrice.textContent = SP.formatPrice(v.price);
    bbPrice.classList.toggle("is-ask", !has);
    bbLabel.textContent = label;

    root.querySelectorAll(".variant-btn, .pd-thumb").forEach(function (b) {
      var on = Number(b.dataset.idx) === state.sel;
      b.classList.toggle("is-active", on);
      b.setAttribute("aria-pressed", on);
    });
  }

  root.addEventListener("click", function (e) {
    var cPick = e.target.closest(".color-btn");
    if (cPick) {
      state.color = Number(cPick.dataset.cidx);
      update();
      return;
    }
    var pick = e.target.closest(".variant-btn, .pd-thumb");
    if (pick) {
      state.sel = Number(pick.dataset.idx);
      update();
      return;
    }
    if (e.target.closest("#qty-inc")) {
      state.qty = Math.min(999, state.qty + 1);
      update();
    } else if (e.target.closest("#qty-dec")) {
      state.qty = Math.max(1, state.qty - 1);
      update();
    }
  });

  update();

  /* dodavanje u porudžbinu (izabrano pakovanje, boja i količina) */
  function addToOrder(btn) {
    SP.order.add(p, state.sel, state.color, state.qty);
    btn.classList.add("is-added");
    btn.innerHTML = SP.ICON_CHECK + "Dodato";
    clearTimeout(btn._t);
    btn._t = setTimeout(function () {
      btn.classList.remove("is-added");
      btn.innerHTML = SP.ICON_CART + "U porudžbinu";
    }, 1600);
  }
  ["pd-add", "bb-add"].forEach(function (bid) {
    var b = document.getElementById(bid);
    if (b) {
      b.addEventListener("click", function () {
        addToOrder(b);
      });
    }
  });

  /* slični proizvodi */
  var others = SP.products.filter(function (x) { return x.id !== p.id; });
  var withImg = function (x) { return SP.variantImage(x, 0) ? 0 : 1; };
  var related = others
    .filter(function (x) { return x.cat === p.cat; })
    .sort(function (a, b) { return withImg(a) - withImg(b); });
  if (related.length < 4) {
    related = related.concat(
      others.filter(function (x) { return x.cat !== p.cat && x.brand === p.brand; }).sort(function (a, b) { return withImg(a) - withImg(b); })
    );
  }
  related = related.slice(0, 4);
  if (related.length) {
    var relGrid = document.getElementById("related-grid");
    relGrid.innerHTML = related.map(SP.cardHTML).join("");
    SP.bindCards(relGrid);
    document.getElementById("related-link").href = catUrl;
    document.getElementById("related-section").hidden = false;
  }
})();
