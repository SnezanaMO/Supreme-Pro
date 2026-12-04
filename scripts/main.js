/* Supreme & Pro — zajedničke funkcije za sve stranice */
(function () {
  "use strict";

  var ICON_ARROW =
    '<svg class="i-arrow" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>';
  /* kolica: dugme za dodavanje u porudžbinu */
  var ICON_CART =
    '<svg class="i-cart" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/><path d="M2.5 3h2.6l2.4 11.6a1.6 1.6 0 0 0 1.6 1.3h8.6a1.6 1.6 0 0 0 1.6-1.2L21 7H6"/></svg>';
  var ICON_CHECK =
    '<svg class="i-check" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg>';
  var ICON_CAN =
    '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6h12v14a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1z"/><path d="M6 6c0-1.7 2.7-3 6-3s6 1.3 6 3"/><path d="M9 11h6"/></svg>';

  /* adrese strana bez „.html“ (supremeandpro.me/proizvodi); server ih prepoznaje preko .htaccess.
     Pregled na claude.ai ovde upisuje ".html". */
  var EXT = "";
  function page(name) {
    return name + EXT;
  }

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

  function hasPrice(v) {
    return typeof v.price === "number" && v.price > 0;
  }

  function formatPrice(n) {
    if (n === "provjeri") return "PROVJERI CIJENU";
    return typeof n === "number" && n > 0 ? n.toFixed(2).replace(".", ",") + " €" : "Na upit";
  }

  function priceLabel(v) {
    return hasPrice(v) ? "Maloprodajna cijena" : "Cijena";
  }

  function brandLabel(key) {
    return brands[key] || key;
  }

  function catLabel(key, singular) {
    var c = categories[key];
    return c ? c[singular ? 1 : 0] : key;
  }

  /* svaki proizvod ima svoju stranu (proizvod-<id>.html, adresa bez .html), pravi je _alati/build.py */
  function productUrl(p) {
    return page("proizvod-" + encodeURIComponent(p.id));
  }

  /* šta se bira na kartici: pakovanje (podrazumevano), granulacija, veličina...
     [naziv, „Izaberite …“, množina] — products.js polje "opt" */
  var OPTS = {
    pakovanje: ["Pakovanje", "pakovanje", "Pakovanja"],
    granulacija: ["Granulacija", "granulaciju", "Granulacije"],
    velicina: ["Veličina", "veličinu", "Veličine"],
    sirina: ["Širina", "širinu", "Širine"],
    dimenzija: ["Dimenzija", "dimenziju", "Dimenzije"],
    model: ["Model", "model", "Modeli"]
  };
  function optOf(p) {
    return OPTS[p && p.opt] || OPTS.pakovanje;
  }

  function inquiryUrl(p, variant, qty, color) {
    var text = p.name + " (" + brandLabel(p.brand) + ")";
    if (variant && variant.size) text += ", " + optOf(p)[1] + " " + variant.size;
    if (color) text += ", boja " + color;
    if (qty && qty > 1) text += ", količina " + qty;
    return page("kontakt") + "?proizvod=" + encodeURIComponent(text);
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

  /* kartica proizvoda (katalog, naslovna, slični proizvodi) */
  /* ---------- boje (proizvod sa više boja ima jednu karticu i izbor boje) ---------- */
  function hasColors(p) {
    return !!(p.colors && p.colors.length);
  }

  function colorName(p, ci) {
    return hasColors(p) && p.colors[ci] ? p.colors[ci].n : "";
  }

  /* cijena: ako boja ima svoju cijenu, ona ima prednost
     (c.price = jedna cijena za tu boju; c.prices = cijene po pakovanjima, istim redom kao v) */
  function priceOf(p, si, ci) {
    var v = p.v[si || 0];
    var c = hasColors(p) ? p.colors[ci || 0] : null;
    if (c && Array.isArray(c.prices) && c.prices[si || 0] !== undefined) return c.prices[si || 0];
    if (c && Object.prototype.hasOwnProperty.call(c, "price")) return c.price;
    return v.price;
  }

  /* pakovanje sa cijenom za izabranu boju */
  function variantOf(p, si, ci) {
    var v = p.v[si || 0];
    return { size: v.size, price: priceOf(p, si, ci), img: v.img };
  }

  function colorHasOwnPrice(p) {
    return hasColors(p) && p.colors.some(function (c) {
      return Array.isArray(c.prices) || Object.prototype.hasOwnProperty.call(c, "price");
    });
  }

  /* slika: ako boja ima svoju sliku, ona ima prednost */
  function productImage(p, si, ci) {
    var c = hasColors(p) ? p.colors[ci || 0] : null;
    return (c && c.img) || variantImage(p, si || 0);
  }

  /* slike proizvoda postoje u tri veličine (images/proizvodi/400, 800, 1200):
     pregledač sam bira manju za telefon, a veću za tablet i računar */
  var IMG_SIZES = [400, 800, 1200];
  var CARD_SIZES = "(max-width: 759px) 34vw, 200px";

  function srcsetOf(src) {
    if (!src || src.indexOf("images/proizvodi/800/") === -1) return "";
    return IMG_SIZES.map(function (w) {
      return src.replace("images/proizvodi/800/", "images/proizvodi/" + w + "/") + " " + w + "w";
    }).join(", ");
  }

  function imgAttrs(src, sizes) {
    var set = srcsetOf(src);
    return 'src="' + esc(src) + '"' + (set ? ' srcset="' + esc(set) + '" sizes="' + esc(sizes) + '"' : "");
  }

  function setImg(el, src) {
    var set = srcsetOf(src);
    if (set) el.srcset = set;
    else el.removeAttribute("srcset");
    el.src = src;
  }

  function swatchStyle(c) {
    if (c.c === "multi") {
      return "background: conic-gradient(#d33 0 25%, #2b6cd6 0 50%, #f2c230 0 75%, #2fa35a 0)";
    }
    return "background: " + (/^#[0-9a-fA-F]{3,8}$/.test(c.c || "") ? c.c : "#ccc");
  }

  function colorsHTML(p, small) {
    if (!hasColors(p)) return "";
    return (
      p.colors
        .map(function (c, i) {
          return (
            '<button type="button" class="' + (small ? "swatch" : "color-btn") + (i === 0 ? " is-active" : "") +
            '" data-cidx="' + i + '" aria-pressed="' + (i === 0) + '" title="' + esc(c.n) + '" aria-label="Boja: ' + esc(c.n) + '">' +
            '<span class="swatch__dot" style="' + swatchStyle(c) + '"></span>' +
            (small ? "" : "<span>" + esc(c.n) + "</span>") +
            "</button>"
          );
        })
        .join("")
    );
  }

  function cardHTML(p) {
    var v0 = variantOf(p, 0, 0);
    var img = productImage(p, 0, 0);
    var url = productUrl(p);
    var media = img
      ? '<img ' + imgAttrs(img, CARD_SIZES) + ' alt="' + esc(p.name) + '" loading="lazy" decoding="async">'
      : noImageHTML();

    var sizes = "";
    var opt = optOf(p);
    if (p.v.length > 4) {
      /* mnogo izbora (npr. granulacije): padajuća lista umesto dugmadi */
      sizes =
        '<div class="card__sizes card__sizes--select"><label class="size-select">' +
        '<span class="size-select__label">' + esc(opt[0]) + "</span>" +
        '<select aria-label="' + esc(opt[0]) + '">' +
        p.v
          .map(function (v, i) {
            return '<option value="' + i + '">' + esc(v.size || "—") + "</option>";
          })
          .join("") +
        "</select></label></div>";
    } else if (p.v.length > 1) {
      sizes =
        '<div class="card__sizes" role="group" aria-label="' + esc(opt[0]) + '">' +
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
      sizes =
        '<div class="card__sizes" aria-label="' + esc(opt[0]) + '"><span class="size-static">' +
        esc(v0.size) + "</span></div>";
    }

    var colors = hasColors(p)
      ? '<div class="card__colors" role="group" aria-label="Boja"><span class="card__sizes-label">Boja</span>' +
        colorsHTML(p, true) + '<span class="card__color-name">' + esc(p.colors[0].n) + "</span></div>"
      : "";

    return (
      '<article class="card" data-id="' + esc(p.id) + '" data-s="0" data-c="0">' +
      '<a class="card__media" href="' + url + '" tabindex="-1" aria-hidden="true">' + media +
      '<span class="tag">' + esc(catLabel(p.cat, true)) + "</span></a>" +
      '<div class="card__body">' +
      '<span class="card__brand">' + esc(brandLabel(p.brand)) + "</span>" +
      '<h3 class="card__name"><a href="' + url + '">' + esc(p.name) + "</a></h3>" +
      (p.desc ? '<p class="card__desc">' + esc(p.desc) + "</p>" : "") +
      sizes +
      colors +
      '<div class="card__foot"><div class="price-block">' +
      '<span class="price-label">Cijena</span>' +
      '<span class="price' + (hasPrice(v0) ? "" : " is-ask") + '">' + formatPrice(v0.price) + "</span></div>" +
      '<button type="button" class="btn-cart" title="Dodaj u porudžbinu" aria-label="Dodaj u porudžbinu: ' + esc(p.name) + '">' + ICON_CART + "</button>" +
      "</div></div></article>"
    );
  }

  /* promjena pakovanja i boje na karticama */
  function bindCards(container) {
    if (!container || container.dataset.bound) return;
    container.dataset.bound = "1";
    container.addEventListener("click", function (e) {
      var cart = e.target.closest(".btn-cart");
      if (cart && container.contains(cart)) {
        var cc = cart.closest(".card");
        var cp = byId[cc.dataset.id];
        if (!cp) return;
        orderAdd(cp, Number(cc.dataset.s) || 0, Number(cc.dataset.c) || 0, 1);
        cart.classList.add("is-added");
        cart.innerHTML = ICON_CHECK;
        clearTimeout(cart._t);
        cart._t = setTimeout(function () {
          cart.classList.remove("is-added");
          cart.innerHTML = ICON_CART;
        }, 1600);
        return;
      }
      var btn = e.target.closest(".size-btn, .swatch");
      if (!btn || !container.contains(btn)) return;
      var card = btn.closest(".card");
      var p = byId[card.dataset.id];
      if (!p) return;
      var isColor = btn.classList.contains("swatch");
      if (isColor) card.dataset.c = btn.dataset.cidx;
      else card.dataset.s = btn.dataset.idx;

      card.querySelectorAll(isColor ? ".swatch" : ".size-btn").forEach(function (b) {
        var on = b === btn;
        b.classList.toggle("is-active", on);
        b.setAttribute("aria-pressed", on);
      });
      refreshCard(card, p);
    });
    container.addEventListener("change", function (e) {
      var sel = e.target.closest(".size-select select");
      if (!sel || !container.contains(sel)) return;
      var card = sel.closest(".card");
      var p = byId[card.dataset.id];
      if (!p) return;
      card.dataset.s = sel.value;
      refreshCard(card, p);
    });
  }

  /* slika, boja i cena na kartici posle izbora */
  function refreshCard(card, p) {
    var si = Number(card.dataset.s) || 0;
    var ci = Number(card.dataset.c) || 0;
    var v = variantOf(p, si, ci);

    var imgEl = card.querySelector(".card__media img");
    var src = productImage(p, si, ci);
    if (imgEl && src) setImg(imgEl, src);

    var nameEl = card.querySelector(".card__color-name");
    if (nameEl) nameEl.textContent = colorName(p, ci);

    var priceEl = card.querySelector(".price");
    priceEl.textContent = formatPrice(v.price);
    priceEl.classList.toggle("is-ask", !hasPrice(v));
  }

  /* ---------- porudžbina: lista proizvoda koju kupac šalje radnji ---------- */
  /* Čuva se u pregledaču (localStorage), po proizvodu, pakovanju i boji: {id, sz, cn, q}.
     Pakovanje i boja se pamte po nazivu, da lista ostane tačna i kad se promeni redosled u products.js. */
  var ORDER_KEY = "sp-porudzbina";
  var store = null;
  try {
    store = window.localStorage;
    store.setItem("sp-proba", "1");
    store.removeItem("sp-proba");
  } catch (e) {
    store = null; /* bez pamćenja: lista važi dok je strana otvorena */
  }
  var memOrder = "[]";

  function orderFix(it) {
    var p = it && byId[it.id];
    if (!p) return null;
    var s = -1;
    for (var i = 0; i < p.v.length; i++) {
      if ((p.v[i].size || "") === (it.sz || "")) {
        s = i;
        break;
      }
    }
    if (s < 0) return null;
    var c = 0;
    if (hasColors(p)) {
      c = -1;
      for (var j = 0; j < p.colors.length; j++) {
        if (p.colors[j].n === it.cn) {
          c = j;
          break;
        }
      }
      if (c < 0) return null;
    } else if (it.cn) {
      return null;
    }
    var q = Math.min(999, Math.max(1, parseInt(it.q, 10) || 1));
    return { id: p.id, s: s, c: c, q: q, sz: p.v[s].size || "", cn: colorName(p, c) };
  }

  function orderGet() {
    var list;
    try {
      list = JSON.parse((store ? store.getItem(ORDER_KEY) : memOrder) || "[]");
    } catch (e) {
      list = [];
    }
    if (!Array.isArray(list)) return [];
    return list.map(orderFix).filter(Boolean);
  }

  function orderSet(list) {
    var raw = JSON.stringify(
      list.map(function (it) {
        return { id: it.id, sz: it.sz, cn: it.cn, q: it.q };
      })
    );
    if (store) {
      try {
        store.setItem(ORDER_KEY, raw);
      } catch (e) {
        memOrder = raw;
      }
    } else {
      memOrder = raw;
    }
    orderBadge();
  }

  function orderAdd(p, si, ci, qty) {
    var list = orderGet();
    var sz = p.v[si].size || "";
    var cn = colorName(p, ci);
    var same = null;
    list.forEach(function (it) {
      if (it.id === p.id && it.sz === sz && it.cn === cn) same = it;
    });
    if (same) same.q = Math.min(999, same.q + qty);
    else list.push({ id: p.id, s: si, c: ci, q: qty, sz: sz, cn: cn });
    orderSet(list);
    var d = [sz, cn].filter(Boolean).join(", ");
    toast("Dodato u porudžbinu", p.name + (d ? " (" + d + ")" : "") + (qty > 1 ? " × " + qty : ""));
  }

  /* broj artikala u porudžbini na ikonici kolica u zaglavlju */
  function orderBadge() {
    var n = orderGet().length;
    document.querySelectorAll("[data-order-count]").forEach(function (el) {
      el.textContent = n > 99 ? "99+" : String(n);
      el.hidden = n === 0;
    });
    document.querySelectorAll("[data-order-link]").forEach(function (a) {
      a.setAttribute("aria-label", "Porudžbina" + (n ? ", " + n + " " + plural(n, "artikal", "artikla", "artikala") : ", prazna"));
    });
  }

  /* kratko obaveštenje na dnu ekrana posle dodavanja */
  var toastEl = null;
  var toastTimer = null;
  function toast(title, text) {
    if (!toastEl) {
      toastEl = document.createElement("div");
      toastEl.className = "toast";
      toastEl.setAttribute("role", "status");
      toastEl.setAttribute("aria-live", "polite");
      document.body.appendChild(toastEl);
    }
    toastEl.innerHTML =
      '<span class="toast__icon">' + ICON_CHECK + "</span>" +
      '<span class="toast__txt"><strong>' + esc(title) + "</strong>" + (text ? "<span>" + esc(text) + "</span>" : "") + "</span>" +
      '<a class="toast__link" href="' + page("porudzbina") + '">Pogledaj' + ICON_ARROW + "</a>";
    toastEl.classList.add("is-on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () {
      toastEl.classList.remove("is-on");
    }, 4500);
  }

  /* stari linkovi proizvoda koji su spojeni u jednu karticu sa izborom boje */
  var aliases = window.SP_ALIASES || {};
  function resolve(id) {
    if (byId[id]) return { p: byId[id], c: 0 };
    var a = aliases[id];
    if (a && byId[a[0]]) return { p: byId[a[0]], c: a[1] || 0 };
    return null;
  }

  function plural(n, one, few, many) {
    var m10 = n % 10;
    var m100 = n % 100;
    if (m10 === 1 && m100 !== 11) return one;
    if (m10 >= 2 && m10 <= 4 && (m100 < 12 || m100 > 14)) return few;
    return many;
  }

  /* ---------- zaštita polja: dozvoljeni znakovi ---------- */
  /* Za svako polje navedeno je šta NIJE dozvoljeno; ti znakovi se uklanjaju čim se ukucaju ili nalepe. */
  var LETTERS;
  try {
    new RegExp("\\p{L}", "u");
    LETTERS = "\\p{L}\\p{M}";
  } catch (e) {
    LETTERS = "A-Za-z\\u00C0-\\u017E"; /* stariji pregledači */
  }
  var RX_FLAGS = LETTERS.charAt(1) === "p" ? "gu" : "g";
  function rx(src) {
    return new RegExp(src, RX_FLAGS);
  }
  var GUARDS = {
    name: rx("[^" + LETTERS + "\\s.\\-]"),                       /* ime i prezime: slova, razmak, tačka, crtica */
    email: rx("[^A-Za-z0-9@._+\\-]"),                            /* e-mail adresa */
    phone: /[^0-9+]/g,                                           /* telefon: samo cifre i + (+ samo na početku) */
    company: rx("[^" + LETTERS + "0-9\\s.,&()\\/+\\-]"),         /* firma / servis */
    vehicle: rx("[^" + LETTERS + "0-9\\s.,()\\/+\\-]"),          /* marka i model vozila */
    year: rx("[^0-9]"),                                          /* godište: samo cifre */
    code: rx("[^A-Za-z0-9\\s.\\/\\-]"),                          /* kod boje */
    qty: rx("[^" + LETTERS + "0-9\\s.,\\/]"),                    /* količina, npr. 1L ili 0,5 kg */
    contact: rx("[^" + LETTERS + "0-9\\s@._+()\\/\\-]"),         /* telefon ili e-mail */
    text: /[<>{}\[\]\\`^|~$=;]/g,                                /* poruka i napomena: bez znakova za kod */
    search: /[<>{}\[\]\\`^|~$=;"']/g                             /* pretraga */
  };
  var CONTROL = /[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g;

  function clean(type, value, max) {
    var out = String(value == null ? "" : value).replace(CONTROL, "");
    if (GUARDS[type]) out = out.replace(GUARDS[type], "");
    if (type !== "text") out = out.replace(/[\r\n]+/g, " ");
    if (type === "phone") out = out.replace(/(?!^)\+/g, "");
    return max > 0 ? out.slice(0, max) : out;
  }

  /* ---------- slanje formi na server ----------
     Forma šalje JSON na /posalji; nginx ga prosleđuje servisu forma-mail na serveru,
     a on šalje mejl radnji (info@supremeandpro.me). Odgovor {"ok": true} znači da je poslato.
     "vreme" = koliko je stranica otvorena (server odbija formu poslatu brže od 3 sekunde),
     "website" = skriveno polje (popunjavaju ga samo botovi). */
  var POSALJI_URL = "/posalji";
  var openedAt = Date.now();

  function choiceLabel(input) {
    var l = input.closest("label");
    var t = l ? l.textContent.replace(/\s+/g, " ").trim() : "";
    return t || input.value;
  }

  function formData(form) {
    var data = {};
    Array.prototype.forEach.call(form.elements, function (el) {
      if (!el.name || el.disabled || el.type === "submit" || el.type === "button") return;
      if (el.type === "radio" || el.type === "checkbox") {
        /* u mejl ide tekst izbora (npr. „Maloprodaja“), više štikliranih odvojeno zarezom */
        var cur = data[el.name] || "";
        if (el.checked) cur = cur ? cur + ", " + choiceLabel(el) : choiceLabel(el);
        data[el.name] = cur;
        return;
      }
      data[el.name] = String(el.value == null ? "" : el.value).trim();
    });
    data.vreme = String(Date.now() - openedAt);
    return data;
  }

  function sendForm(form) {
    if (typeof window.fetch !== "function" || typeof window.Promise !== "function") {
      return { then: function (ok, fail) { fail(new Error("stari pregledač")); } };
    }
    var ctrl = typeof AbortController === "function" ? new AbortController() : null;
    var timer = ctrl ? setTimeout(function () { ctrl.abort(); }, 45000) : null;
    var opts = {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(formData(form)),
      credentials: "same-origin"
    };
    if (ctrl) opts.signal = ctrl.signal;
    return fetch(POSALJI_URL, opts)
      .then(function (res) {
        return res.json().then(function (answer) {
          if (!res.ok || !answer || answer.ok !== true) throw new Error("odbijeno " + res.status);
          return true;
        });
      })
      .then(
        function (v) {
          clearTimeout(timer);
          return v;
        },
        function (err) {
          clearTimeout(timer);
          throw err;
        }
      );
  }

  /* dugme za slanje: zaključano dok traje slanje (zaštita od duplog slanja) */
  function formBusy(form, on) {
    var btn = form.querySelector('[type="submit"]');
    if (on) {
      form.setAttribute("aria-busy", "true");
      if (btn) {
        btn._html = btn.innerHTML;
        btn.disabled = true;
        btn.textContent = "Slanje…";
      }
    } else {
      form.removeAttribute("aria-busy");
      if (btn) {
        if (btn._html) btn.innerHTML = btn._html;
        btn.disabled = false;
      }
    }
  }

  /* povratak dugmetom nazad (strana iz keša): forme ponovo otključane */
  window.addEventListener("pageshow", function (e) {
    if (!e.persisted) return;
    document.querySelectorAll("form[aria-busy]").forEach(function (f) {
      formBusy(f, false);
    });
  });

  window.SP = {
    products: products,
    byId: byId,
    esc: esc,
    hasPrice: hasPrice,
    formatPrice: formatPrice,
    priceLabel: priceLabel,
    brandLabel: brandLabel,
    catLabel: catLabel,
    page: page,
    productUrl: productUrl,
    inquiryUrl: inquiryUrl,
    variantImage: variantImage,
    noImageHTML: noImageHTML,
    cardHTML: cardHTML,
    hasColors: hasColors,
    colorName: colorName,
    colorsHTML: colorsHTML,
    productImage: productImage,
    imgAttrs: imgAttrs,
    setImg: setImg,
    priceOf: priceOf,
    variantOf: variantOf,
    optOf: optOf,
    colorHasOwnPrice: colorHasOwnPrice,
    resolve: resolve,
    bindCards: bindCards,
    plural: plural,
    clean: clean,
    ICON_CART: ICON_CART,
    ICON_CHECK: ICON_CHECK,
    order: { get: orderGet, set: orderSet, add: orderAdd },
    toast: toast,
    sendForm: sendForm,
    formBusy: formBusy
  };

  /* broj u zaglavlju odmah, i kad se lista promeni u drugoj kartici pregledača */
  orderBadge();
  window.addEventListener("storage", function (e) {
    if (e.key === ORDER_KEY) orderBadge();
  });
  /* povratak na stranu dugmetom nazad (strana iz keša pregledača) */
  window.addEventListener("pageshow", function (e) {
    if (e.persisted) orderBadge();
  });

  /* zaglavlje: senka pri skrolovanju */
  var header = document.querySelector(".header");
  if (header) {
    var onScroll = function () {
      header.classList.toggle("is-scrolled", window.scrollY > 40);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* mobilni meni */
  var toggle = document.querySelector(".burger");
  function setMenu(open) {
    header.classList.toggle("is-open", open);
    document.body.classList.toggle("is-locked", open);
    toggle.setAttribute("aria-expanded", open);
    toggle.setAttribute("aria-label", open ? "Zatvori meni" : "Otvori meni");
  }
  if (header && toggle) {
    toggle.addEventListener("click", function () {
      setMenu(!header.classList.contains("is-open"));
    });
    header.querySelectorAll(".menu a").forEach(function (a) {
      a.addEventListener("click", function () {
        setMenu(false);
      });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && header.classList.contains("is-open")) {
        setMenu(false);
        toggle.focus();
      }
    });
    window.addEventListener("resize", function () {
      if (window.innerWidth >= 1024 && header.classList.contains("is-open")) setMenu(false);
    });
  }

  /* godina u podnožju */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  /* ukupan broj artikala (zaokruženo na stotine: 211 -> "200+") */
  var total = window.SP_TOTAL_ITEMS;
  if (total) {
    document.querySelectorAll("[data-total-items]").forEach(function (el) {
      el.textContent = total >= 100 ? Math.floor(total / 100) * 100 : total;
    });
  }

  /* broj proizvoda po kategoriji (data-count="lak" ili "prajmer,filer") */
  document.querySelectorAll("[data-count]").forEach(function (el) {
    var keys = el.getAttribute("data-count").split(",");
    var n = products.filter(function (p) {
      return keys.indexOf(p.cat) !== -1;
    }).length;
    el.textContent = n + " " + plural(n, "proizvod", "proizvoda", "proizvoda");
  });

  /* proizvođač bez proizvoda u katalogu ostaje bez linka */
  document.querySelectorAll("[data-brand-link]").forEach(function (el) {
    var key = el.getAttribute("data-brand-link");
    var has = products.some(function (p) {
      return p.brand === key;
    });
    if (!has && products.length) {
      var span = document.createElement("span");
      span.className = el.className;
      span.textContent = el.textContent;
      el.replaceWith(span);
    }
  });

  /* radno vrijeme: označen današnji dan */
  var today = new Date().getDay();
  document.querySelectorAll('.hours tr[data-day="' + today + '"]').forEach(function (row) {
    row.classList.add("is-today");
    row.querySelector("th").insertAdjacentHTML("beforeend", '<span class="today-tag">danas</span>');
  });

  /* kontakt forma: popunjavanje iz linka (?proizvod=..., ?tema=...) */
  var params = new URLSearchParams(window.location.search);
  var message = document.getElementById("poruka");
  if (message && params.get("proizvod")) {
    message.value = "Poštovani, zanima me proizvod: " + clean("text", params.get("proizvod"), 200) + ".\n\n";
  }
  var topic = params.get("tema") || (params.get("proizvod") ? "maloprodaja" : "");
  if (topic) {
    var radio = document.querySelector('input[name="tema"][value="' + topic.replace(/[^a-z]/g, "") + '"]');
    if (radio) radio.checked = true;
  }

  /* polja: uklanjanje nedozvoljenih znakova dok se kuca ili lepi */
  function showHint(el) {
    var field = el.closest(".field");
    if (!field) return;
    var hint = field.querySelector(".field-hint");
    if (!hint) {
      hint = document.createElement("span");
      hint.className = "field-hint";
      hint.setAttribute("role", "status");
      hint.textContent = "Taj znak nije dozvoljen u ovom polju.";
      field.appendChild(hint);
    }
    hint.hidden = false;
    clearTimeout(hint._t);
    hint._t = setTimeout(function () {
      hint.hidden = true;
    }, 2500);
  }

  document.querySelectorAll("[data-guard]").forEach(function (el) {
    var type = el.getAttribute("data-guard");
    var max = el.maxLength > 0 ? el.maxLength : 0;
    if (el.value) el.value = clean(type, el.value, max);
    el.addEventListener("input", function () {
      var before = el.value;
      var after = clean(type, before, max);
      if (after === before) return;
      var pos = null;
      try {
        pos = el.selectionStart - (before.length - after.length);
      } catch (e) {
        pos = null;
      }
      el.value = after;
      if (pos !== null && pos >= 0) {
        try {
          el.setSelectionRange(pos, pos);
        } catch (e) {
          /* polje ne podržava pomeranje kursora (npr. e-mail) */
        }
      }
      showHint(el);
    });
  });

  /* forme za upit (Kontakt, Boja po uzorku): slanje na server, pa poruka posetiocu */
  function formNote(form, ok, html) {
    var note = form.querySelector(".form-note");
    if (!note) {
      note = document.createElement("p");
      note.setAttribute("role", "status");
      form.querySelector(".form-foot").insertAdjacentElement("beforebegin", note);
    }
    note.className = "form-note" + (ok ? " form-note--ok" : "");
    note.innerHTML = html;
    note.hidden = false;
    return note;
  }

  document.querySelectorAll('form[data-form="upit"]').forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (form.getAttribute("aria-busy") === "true") return; /* dupli klik dok traje slanje */
      form.querySelectorAll("[data-guard]").forEach(function (el) {
        el.value = clean(el.getAttribute("data-guard"), el.value.trim(), el.maxLength > 0 ? el.maxLength : 0);
      });
      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }
      var old = form.querySelector(".form-note");
      if (old) old.hidden = true;
      formBusy(form, true);
      sendForm(form).then(
        function () {
          formBusy(form, false);
          form.reset();
          formNote(form, true, "<strong>Hvala!</strong> Vaša poruka je poslata.");
        },
        function () {
          formBusy(form, false);
          formNote(
            form,
            false,
            "Slanje poruke trenutno nije uspjelo. Pozovite nas na " +
              '<a href="tel:+38267725776">+382 67 725 776</a> ili pišite na ' +
              '<a href="mailto:info@supremeandpro.me">info@supremeandpro.me</a>.'
          );
        }
      );
    });
  });

  /* blago pojavljivanje sekcija pri skrolovanju */
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var revealEls = document.querySelectorAll("[data-reveal]");
  if (!reduce && "IntersectionObserver" in window && revealEls.length) {
    document.documentElement.classList.add("js-reveal");
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-in");
            io.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
    );
    revealEls.forEach(function (el) {
      io.observe(el);
    });
  }
})();
