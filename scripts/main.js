/* Supreme & Pro — zajedničke funkcije za sve stranice */
(function () {
  "use strict";

  var ICON_ARROW_UR =
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7"/><path d="M8 7h9v9"/></svg>';
  var ICON_CAN =
    '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6h12v14a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1z"/><path d="M6 6c0-1.7 2.7-3 6-3s6 1.3 6 3"/><path d="M9 11h6"/></svg>';

  var products = window.SP_PRODUCTS || [];
  var brands = window.SP_BRANDS || {};
  var categories = window.SP_CATEGORIES || {};
  var byId = {};
  products.forEach(function (p) {
    byId[p.id] = p;
  });

  function esc(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function formatPrice(n) {
    return typeof n === "number" && n > 0 ? n.toFixed(2).replace(".", ",") + " €" : "Na upit";
  }

  function brandLabel(key) {
    return brands[key] || key;
  }

  function catLabel(key, singular) {
    var c = categories[key];
    return c ? c[singular ? 1 : 0] : key;
  }

  function productUrl(p) {
    return "proizvod.html?id=" + encodeURIComponent(p.id);
  }

  function inquiryUrl(p, variant, qty) {
    var text = p.name + " (" + brandLabel(p.brand) + ")";
    if (variant && variant.size) text += ", pakovanje " + variant.size;
    if (qty && qty > 1) text += ", količina " + qty;
    return "kontakt.html?proizvod=" + encodeURIComponent(text);
  }

  function fallbackImage(p) {
    for (var i = 0; i < p.v.length; i++) {
      if (p.v[i].img) return p.v[i].img;
    }
    return "";
  }

  function variantImage(p, i) {
    return p.v[i].img || fallbackImage(p);
  }

  function noImageHTML() {
    return '<span class="no-image">' + ICON_CAN + "<span>Slika uskoro</span></span>";
  }

  function cardHTML(p) {
    var v0 = p.v[0];
    var img = variantImage(p, 0);
    var url = productUrl(p);
    var media = img
      ? '<img src="' + esc(img) + '" alt="' + esc(p.name) + '" loading="lazy">'
      : noImageHTML();

    var sizes = "";
    if (p.v.length > 1) {
      sizes =
        '<div class="sizes"><span class="sizes__label">Pakovanje</span>' +
        p.v
          .map(function (v, i) {
            return (
              '<button type="button" class="size-btn' + (i === 0 ? " is-active" : "") +
              '" data-idx="' + i + '" aria-pressed="' + (i === 0) + '">' + esc(v.size || "—") + "</button>"
            );
          })
          .join("") +
        "</div>";
    } else if (v0.size) {
      sizes = '<div class="sizes"><span class="sizes__label">Pakovanje</span><span class="size-static">' + esc(v0.size) + "</span></div>";
    }

    var hasPrice = typeof v0.price === "number" && v0.price > 0;
    return (
      '<article class="product-card" data-id="' + esc(p.id) + '">' +
      '<a class="product-card__media" href="' + url + '" tabindex="-1" aria-hidden="true">' + media +
      '<span class="badge">' + esc(catLabel(p.cat, true)) + "</span></a>" +
      '<div class="product-card__body">' +
      '<span class="product-card__brand">' + esc(brandLabel(p.brand)) + "</span>" +
      '<h3 class="product-card__name"><a href="' + url + '">' + esc(p.name) + "</a></h3>" +
      (p.desc ? '<p class="product-card__desc">' + esc(p.desc) + "</p>" : "") +
      sizes +
      '<div class="product-card__foot"><div class="price-block">' +
      '<span class="price-label">' + (hasPrice ? "Maloprodajna cijena" : "Cijena") + "</span>" +
      '<span class="price' + (hasPrice ? "" : " is-ask") + '">' + formatPrice(v0.price) + "</span></div>" +
      '<a class="btn-upit" href="' + inquiryUrl(p, v0) + '">Upit' + ICON_ARROW_UR + "</a>" +
      "</div></div></article>"
    );
  }

  /* promjena pakovanja na karticama (event delegation) */
  function bindCards(container) {
    if (!container || container.dataset.bound) return;
    container.dataset.bound = "1";
    container.addEventListener("click", function (e) {
      var btn = e.target.closest(".size-btn");
      if (!btn || !container.contains(btn)) return;
      var card = btn.closest(".product-card");
      var p = byId[card.dataset.id];
      if (!p) return;
      var i = Number(btn.dataset.idx);
      var v = p.v[i];

      card.querySelectorAll(".size-btn").forEach(function (b) {
        var on = b === btn;
        b.classList.toggle("is-active", on);
        b.setAttribute("aria-pressed", on);
      });

      var imgEl = card.querySelector(".product-card__media img");
      var src = variantImage(p, i);
      if (imgEl && src) imgEl.src = src;

      var hasPrice = typeof v.price === "number" && v.price > 0;
      var priceEl = card.querySelector(".price");
      priceEl.textContent = formatPrice(v.price);
      priceEl.classList.toggle("is-ask", !hasPrice);
      card.querySelector(".price-label").textContent = hasPrice ? "Maloprodajna cijena" : "Cijena";
      card.querySelector(".btn-upit").href = inquiryUrl(p, v);
    });
  }

  function plural(n, one, few, many) {
    var m10 = n % 10;
    var m100 = n % 100;
    if (m10 === 1 && m100 !== 11) return one;
    if (m10 >= 2 && m10 <= 4 && (m100 < 12 || m100 > 14)) return few;
    return many;
  }

  window.SP = {
    products: products,
    byId: byId,
    esc: esc,
    formatPrice: formatPrice,
    brandLabel: brandLabel,
    catLabel: catLabel,
    productUrl: productUrl,
    inquiryUrl: inquiryUrl,
    variantImage: variantImage,
    noImageHTML: noImageHTML,
    cardHTML: cardHTML,
    bindCards: bindCards,
    plural: plural
  };

  /* mobilni meni */
  var header = document.querySelector(".site-header");
  var toggle = document.querySelector(".nav-toggle");
  if (header && toggle) {
    toggle.addEventListener("click", function () {
      var open = header.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open);
      toggle.setAttribute("aria-label", open ? "Zatvori meni" : "Otvori meni");
    });
  }

  /* godina u podnožju */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  /* kontakt forma: popunjavanje iz linka (?proizvod=..., ?tema=...) */
  var params = new URLSearchParams(window.location.search);
  var message = document.getElementById("poruka");
  if (message && params.get("proizvod")) {
    message.value = "Poštovani, zanima me proizvod: " + params.get("proizvod") + ".\n\n";
  }
  var topic = params.get("tema") || (params.get("proizvod") ? "maloprodaja" : "");
  if (topic) {
    var radio = document.querySelector('input[name="tema"][value="' + topic.replace(/[^a-z]/g, "") + '"]');
    if (radio) radio.checked = true;
  }
})();
