/* Supreme & Pro — stranica proizvoda (proizvod.html?id=...) */
(function () {
  "use strict";
  var SP = window.SP;
  if (!SP) return;
  var esc = SP.esc;

  var ICON = {
    arrow: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>',
    minus: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14"/></svg>',
    plus: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14"/><path d="M12 5v14"/></svg>',
    phone: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#FF5B4F" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
    pin: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
    clock: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    box: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7h18v13H3z"/><path d="M8 7V4h8v3"/></svg>',
    doc: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><path d="M9 13h6M9 17h6"/></svg>'
  };

  var root = document.getElementById("product-root");
  var id = new URLSearchParams(window.location.search).get("id");
  var p = id && SP.byId[id];

  if (!p) {
    root.innerHTML =
      '<section class="not-found"><div class="container stack" style="align-items: center">' +
      '<p class="eyebrow">Greška</p><h1 class="h2">Proizvod nije pronađen</h1>' +
      '<p class="text">Proizvod koji tražite ne postoji ili je uklonjen iz kataloga.</p>' +
      '<a class="btn btn--primary" href="proizvodi.html">Nazad na katalog' + ICON.arrow + "</a></div></section>";
    return;
  }

  var brand = SP.brandLabel(p.brand);
  var catPlural = SP.catLabel(p.cat);
  var catSingular = SP.catLabel(p.cat, true);
  var catUrl = "proizvodi.html?kategorija=" + encodeURIComponent(p.cat);
  var multi = p.v.length > 1;
  var state = { sel: 0, qty: 1 };

  /* naslov stranice i opis za pretraživače */
  document.title = p.name + ", " + brand + " | Supreme & Pro";
  var metaDesc = document.querySelector('meta[name="description"]');
  if (metaDesc && p.desc) metaDesc.setAttribute("content", p.desc);

  /* putanja */
  document.getElementById("breadcrumb").insertAdjacentHTML(
    "beforeend",
    '<li><a href="' + catUrl + '">' + esc(catPlural) + '</a></li><li><span aria-current="page">' + esc(p.name) + "</span></li>"
  );

  var firstImg = SP.variantImage(p, 0);
  var sizesList = p.v.map(function (v) { return v.size; }).filter(Boolean);

  var thumbs = multi
    ? '<div class="pd-thumbs" aria-label="Pakovanja">' +
      p.v
        .map(function (v, i) {
          var img = SP.variantImage(p, i);
          return (
            '<button type="button" class="pd-thumb" data-idx="' + i + '" aria-label="Prikaži pakovanje ' + esc(v.size) + '">' +
            (img ? '<img src="' + esc(img) + '" alt="">' : "") +
            "<span>" + esc(v.size || "—") + "</span></button>"
          );
        })
        .join("") +
      "</div>"
    : "";

  var variants = multi
    ? '<div><span class="field-title">Pakovanje</span><div class="sizes">' +
      p.v
        .map(function (v, i) {
          return (
            '<button type="button" class="variant-btn" data-idx="' + i + '"><strong>' + esc(v.size || "—") + "</strong><span>" +
            SP.formatPrice(v.price) + "</span></button>"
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
  if (sizesList.length) specRows.push(["Pakovanja", sizesList.join(" · ")]);
  p.v.forEach(function (v) {
    specRows.push(["Cijena" + (v.size ? " (" + v.size + ")" : ""), SP.formatPrice(v.price)]);
  });

  root.innerHTML =
    '<section class="container pd">' +
    /* galerija */
    '<div class="pd-gallery">' +
    '<div class="pd-image">' +
    (firstImg ? '<img id="pd-img" src="' + esc(firstImg) + '" alt="' + esc(p.name) + '">' : SP.noImageHTML()) +
    '<span class="badge">' + esc(catSingular) + "</span>" +
    (sizesList.length ? '<span class="pd-size-tag" id="pd-size-tag"></span>' : "") +
    "</div>" + thumbs + "</div>" +
    /* informacije */
    '<div class="pd-info">' +
    '<div class="stack" style="gap: 14px">' +
    '<div class="pd-meta"><span class="brand">' + esc(brand) + "</span><span aria-hidden=\"true\">|</span><span>" + esc(catSingular) + "</span></div>" +
    '<h1 class="pd-title">' + esc(p.name) + "</h1>" +
    (p.desc ? '<p class="text">' + esc(p.desc) + "</p>" : "") +
    "</div>" +
    '<div class="buy-box">' +
    '<div class="buy-box__price"><div class="price-block">' +
    '<span class="price-label" id="pd-price-label"></span>' +
    '<span class="price" id="pd-price"></span></div>' +
    '<span class="buy-box__total" id="pd-total"></span></div>' +
    variants +
    '<div class="buy-row"><div><span class="field-title">Količina</span>' +
    '<div class="qty"><button type="button" id="qty-dec" aria-label="Smanji količinu">' + ICON.minus + "</button>" +
    '<output id="qty" aria-live="polite">1</output>' +
    '<button type="button" id="qty-inc" aria-label="Povećaj količinu">' + ICON.plus + "</button></div></div>" +
    '<a class="btn btn--primary" id="pd-inquiry" href="#">Pošalji upit' + ICON.arrow + "</a></div>" +
    '<a class="btn btn--ghost" href="tel:+38267725776" style="height: 52px">' + ICON.phone + "Pozovite nas</a>" +
    "</div>" +
    '<div class="perks">' +
    '<div class="perk">' + ICON.pin + "<div><strong>Preuzimanje u radnji</strong><span>Nova Dalmatinska, Tološi</span></div></div>" +
    '<div class="perk">' + ICON.clock + "<div><strong>Radno vrijeme</strong><span>Pon - Sub 08h - 16h</span></div></div>" +
    '<div class="perk">' + ICON.box + "<div><strong>Veleprodaja</strong><span>Posebni uslovi za servise</span></div></div>" +
    "</div></div></section>" +
    /* tabovi */
    '<section class="container" style="padding-bottom: 104px">' +
    '<div class="tabs" role="tablist" aria-label="Detalji proizvoda">' +
    '<button class="tab" role="tab" id="tab-opis" aria-controls="panel-opis" aria-selected="true">Opis</button>' +
    '<button class="tab" role="tab" id="tab-spec" aria-controls="panel-spec" aria-selected="false" tabindex="-1">Specifikacija</button>' +
    '<button class="tab" role="tab" id="tab-dok" aria-controls="panel-dok" aria-selected="false" tabindex="-1">Tehnički list</button>' +
    "</div>" +
    '<div class="tab-panel" role="tabpanel" id="panel-opis" aria-labelledby="tab-opis">' +
    '<div class="split" style="align-items: flex-start">' +
    '<div class="prose"><h2 class="h3" style="font-size: 28px; font-weight: 700">O proizvodu</h2>' +
    "<p>" + esc(p.desc || "Za više informacija o ovom proizvodu pošaljite nam upit ili nas pozovite.") + "</p></div>" +
    '<div class="callout">' + ICON.doc + "<div><strong>Imate pitanje?</strong> Pomoći ćemo vam oko izbora hertera, razređivača i ostalog materijala.  " +
    '<a href="tel:+38267725776">Pozovite nas</a> ili <a href="' + SP.inquiryUrl(p) + '">pošaljite upit</a>.</div></div>' +
    "</div></div>" +
    '<div class="tab-panel" role="tabpanel" id="panel-spec" aria-labelledby="tab-spec" hidden>' +
    '<table class="spec-table"><tbody>' +
    specRows
      .map(function (r) {
        return '<tr><th scope="row">' + esc(r[0]) + "</th><td>" + esc(r[1]) + "</td></tr>";
      })
      .join("") +
    "</tbody></table></div>" +
    '<div class="tab-panel" role="tabpanel" id="panel-dok" aria-labelledby="tab-dok" hidden>' +
    '<div class="callout" style="max-width: 860px">' + ICON.doc +
    "<div><strong>Tehnički list (TDS) i bezbednosni list (SDS)</strong> za ovaj proizvod možete dobiti na upit.</div></div>" +
    '<a class="btn btn--ghost" style="margin-top: 20px" href="' + SP.inquiryUrl(p) + '">Zatraži tehnički list</a>' +
    "</div></section>";

  /* ažuriranje cijene, slike i upita */
  var priceEl = document.getElementById("pd-price");
  var labelEl = document.getElementById("pd-price-label");
  var totalEl = document.getElementById("pd-total");
  var qtyEl = document.getElementById("qty");
  var imgEl = document.getElementById("pd-img");
  var sizeTag = document.getElementById("pd-size-tag");
  var inquiry = document.getElementById("pd-inquiry");

  function update() {
    var v = p.v[state.sel];
    var hasPrice = typeof v.price === "number" && v.price > 0;
    priceEl.textContent = SP.formatPrice(v.price);
    priceEl.classList.toggle("is-ask", !hasPrice);
    labelEl.textContent = (hasPrice ? "Maloprodajna cijena" : "Cijena") + (v.size ? " · " + v.size : "");
    totalEl.textContent = hasPrice && state.qty > 1
      ? "Ukupno " + state.qty + " × " + (v.size || "kom") + " = " + SP.formatPrice(v.price * state.qty)
      : "";
    qtyEl.textContent = state.qty;
    if (imgEl) {
      var src = SP.variantImage(p, state.sel);
      if (src) imgEl.src = src;
      imgEl.alt = p.name + (v.size ? ", pakovanje " + v.size : "");
    }
    if (sizeTag) sizeTag.textContent = v.size ? "Pakovanje " + v.size : "";
    inquiry.href = SP.inquiryUrl(p, v, state.qty);

    root.querySelectorAll(".variant-btn, .pd-thumb").forEach(function (b) {
      var on = Number(b.dataset.idx) === state.sel;
      b.classList.toggle("is-active", on);
      b.setAttribute("aria-pressed", on);
    });
  }

  root.addEventListener("click", function (e) {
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

  /* tabovi */
  var tabs = Array.prototype.slice.call(root.querySelectorAll(".tab"));
  function selectTab(tab) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.setAttribute("aria-selected", on);
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    });
  }
  tabs.forEach(function (tab, i) {
    tab.addEventListener("click", function () { selectTab(tab); });
    tab.addEventListener("keydown", function (e) {
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
      var next = tabs[(i + (e.key === "ArrowRight" ? 1 : tabs.length - 1)) % tabs.length];
      selectTab(next);
      next.focus();
    });
  });

  update();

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
