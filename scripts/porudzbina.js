/* Supreme & Pro — strana „Porudžbina“: spisak izabranih proizvoda i forma za slanje radnji */
(function () {
  "use strict";
  var SP = window.SP;
  if (!SP) return;
  var esc = SP.esc;
  var MAIL = "info@supremeandpro.me";

  var listEl = document.getElementById("order-list");
  var emptyEl = document.getElementById("order-empty");
  var sumEl = document.getElementById("order-sum");
  var boxEl = document.getElementById("order-box");
  var form = document.getElementById("forma-porudzbina");
  var doneEl = document.getElementById("order-done");
  if (!listEl || !form || !doneEl) return;
  var done = false; /* porudžbina upravo poslata: umesto prazne liste poruka „Porudžbina je poslata“ */

  var ICON_X =
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';
  var ICON_MINUS =
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14"/></svg>';
  var ICON_PLUS =
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14"/><path d="M12 5v14"/></svg>';
  var ICON_MAIL =
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>';

  function round2(n) {
    return Math.round(n * 100) / 100;
  }

  function itemUrl(p, it) {
    return SP.productUrl(p) + (SP.hasColors(p) && it.c ? (SP.productUrl(p).indexOf("?") === -1 ? "?" : "&") + "boja=" + it.c : "");
  }

  function lineHTML(it, i) {
    var p = SP.byId[it.id];
    var v = SP.variantOf(p, it.s, it.c);
    var img = SP.productImage(p, it.s, it.c);
    var has = SP.hasPrice(v);
    var url = itemUrl(p, it);
    var meta = [];
    if (it.sz) meta.push(SP.optOf(p)[0] + ": " + it.sz);
    if (it.cn) meta.push("Boja: " + it.cn);
    return (
      '<li class="oline" data-i="' + i + '">' +
      '<a class="oline__img" href="' + url + '" tabindex="-1" aria-hidden="true">' +
      (img ? "<img " + SP.imgAttrs(img, "84px") + ' alt="" loading="lazy" decoding="async">' : SP.noImageHTML()) +
      "</a>" +
      '<div class="oline__body">' +
      '<span class="card__brand">' + esc(SP.brandLabel(p.brand)) + "</span>" +
      '<a class="oline__name" href="' + url + '">' + esc(p.name) + "</a>" +
      (meta.length ? '<span class="oline__meta">' + esc(meta.join(" · ")) + "</span>" : "") +
      '<span class="oline__unit">Cijena: ' + esc(SP.formatPrice(v.price)) + "</span>" +
      "</div>" +
      '<div class="oline__side">' +
      '<div class="qty qty--sm" role="group" aria-label="Količina">' +
      '<button type="button" data-act="dec" aria-label="Smanji količinu"' + (it.q <= 1 ? " disabled" : "") + ">" + ICON_MINUS + "</button>" +
      "<output>" + it.q + "</output>" +
      '<button type="button" data-act="inc" aria-label="Povećaj količinu">' + ICON_PLUS + "</button></div>" +
      '<span class="oline__total' + (has ? "" : " is-ask") + '">' +
      (has ? SP.formatPrice(round2(v.price * it.q)) : esc(SP.formatPrice(v.price))) + "</span>" +
      '<button type="button" class="oline__del" data-act="del" aria-label="Ukloni iz porudžbine: ' + esc(p.name) + '">' + ICON_X + "</button>" +
      "</div></li>"
    );
  }

  function totals(list) {
    var sum = 0;
    var ask = 0;
    var pcs = 0;
    list.forEach(function (it) {
      var v = SP.variantOf(SP.byId[it.id], it.s, it.c);
      pcs += it.q;
      if (SP.hasPrice(v)) sum += v.price * it.q;
      else ask++;
    });
    return { sum: round2(sum), ask: ask, pcs: pcs };
  }

  function render() {
    var list = SP.order.get();
    var empty = list.length === 0;
    if (!empty) done = false;
    doneEl.hidden = !(done && empty);
    emptyEl.hidden = !empty || done;
    boxEl.hidden = empty;
    form.hidden = empty;
    if (empty) {
      listEl.innerHTML = "";
      sumEl.innerHTML = "";
      return;
    }
    listEl.innerHTML = list.map(lineHTML).join("");
    var t = totals(list);
    sumEl.innerHTML =
      '<div class="order-sum__row"><span>Artikala</span><strong>' + list.length + " (" + t.pcs + " kom)</strong></div>" +
      (t.sum > 0
        ? '<div class="order-sum__row order-sum__row--big"><span>Ukupno' + (t.ask ? " (artikli sa cijenom)" : "") + "</span><strong>" +
          SP.formatPrice(t.sum) + "</strong></div>"
        : "") +
      (t.ask
        ? '<p class="order-sum__note">' + t.ask + " " + SP.plural(t.ask, "artikal nema", "artikla nemaju", "artikala nema") +
          " cijenu na sajtu: cijenu ćemo vam javiti.</p>"
        : "");
  }

  /* količina, brisanje stavke, pražnjenje liste */
  listEl.addEventListener("click", function (e) {
    var btn = e.target.closest("[data-act]");
    if (!btn) return;
    var li = btn.closest(".oline");
    var i = Number(li.dataset.i);
    var list = SP.order.get();
    var it = list[i];
    if (!it) return;
    var act = btn.dataset.act;
    if (act === "inc") it.q = Math.min(999, it.q + 1);
    else if (act === "dec") it.q = Math.max(1, it.q - 1);
    else if (act === "del") list.splice(i, 1);
    SP.order.set(list);
    render();
    /* fokus ostaje na istom dugmetu (tastatura i čitač ekrana) */
    var again = listEl.querySelector('.oline[data-i="' + i + '"] [data-act="' + act + '"]');
    if (again && !again.disabled) again.focus();
    else if (act === "del") {
      var next = listEl.querySelector(".oline__del") || document.getElementById("order-empty-link");
      if (next) next.focus();
    }
  });

  var clearBtn = document.getElementById("order-clear");
  if (clearBtn) {
    /* dva klika: prvi pita, drugi (u roku od 4 sekunde) briše sve */
    var clearLabel = clearBtn.textContent;
    clearBtn.addEventListener("click", function () {
      if (clearBtn.dataset.ask === "1") {
        clearTimeout(clearBtn._t);
        clearBtn.dataset.ask = "";
        clearBtn.textContent = clearLabel;
        SP.order.set([]);
        render();
        var link = document.getElementById("order-empty-link");
        if (link) link.focus();
        return;
      }
      clearBtn.dataset.ask = "1";
      clearBtn.textContent = "Pritisnite ponovo da uklonite sve";
      clearBtn._t = setTimeout(function () {
        clearBtn.dataset.ask = "";
        clearBtn.textContent = clearLabel;
      }, 4000);
    });
  }

  window.addEventListener("storage", function (e) {
    if (e.key === "sp-porudzbina") render();
  });
  window.addEventListener("pageshow", function (e) {
    if (e.persisted) render();
  });

  /* broj porudžbine: SP-danmesec-satminut-slučajan broj, npr. SP-0412-1530-27 */
  function orderNo() {
    var d = new Date();
    var two = function (n) {
      return (n < 10 ? "0" : "") + n;
    };
    return "SP-" + two(d.getDate()) + two(d.getMonth() + 1) + "-" + two(d.getHours()) + two(d.getMinutes()) +
      "-" + two(Math.floor(Math.random() * 100));
  }

  /* mala JPG sličica za mejl (images/proizvodi/mejl/<ime>.jpg, pravi je _alati/slike_proizvoda.py);
     artikal bez slike dobija sivu ikonicu, da kolone u mejlu budu poravnate */
  function mailImg(p, it) {
    var img = SP.productImage(p, it.s, it.c);
    var m = /^images\/proizvodi\/800\/([A-Za-z0-9_.-]+)\.webp$/.exec(img || "");
    return "/images/proizvodi/mejl/" + (m ? m[1] : "bez-slike") + ".jpg";
  }

  /* tekst porudžbine za radnju (polje „porudzbina“ mejla): broj, pa za svaki artikal
     količina ispred naziva („2 × …“), red „Slika: …“ (program na serveru od njega pravi sličicu),
     ispod izabrano pakovanje/granulacija i boja; bez cena (želja korisnice) */
  function orderText(list, no) {
    var lines = ["Kreirana je porudžbina", "br. " + no];
    list.forEach(function (it) {
      var p = SP.byId[it.id];
      var img = mailImg(p, it);
      lines.push("", it.q + " × " + p.name + " (" + SP.brandLabel(p.brand) + ")");
      lines.push("Slika: " + img);
      if (it.sz) lines.push(SP.optOf(p)[0] + ": " + it.sz);
      if (it.cn) lines.push("Boja: " + it.cn);
    });
    return lines.join("\n");
  }

  /* rezerva kad slanje preko sajta ne uspe: kupcu se otvara njegov e-mail sa spiskom i podacima */
  function mailtoHref(text, f) {
    text = text.split("\n").filter(function (l) {
      return l.indexOf("Slika: ") !== 0;
    }).join("\n");
    var lines = ["PORUDŽBINA SA SAJTA", "", text, "", "KUPAC", "Ime i prezime: " + f.ime, "Telefon: " + f.telefon];
    if (f.email) lines.push("E-mail: " + f.email);
    if (f.firma) lines.push("Firma / servis: " + f.firma);
    if (f.napomena) lines.push("", "Napomena:", f.napomena);
    return (
      "mailto:" + MAIL +
      "?subject=" + encodeURIComponent("Porudžbina sa sajta: " + f.ime) +
      "&body=" + encodeURIComponent(lines.join("\n").replace(/\n/g, "\r\n"))
    );
  }

  function showFail(mailto) {
    var note = form.querySelector(".form-note");
    if (!note) {
      note = document.createElement("div");
      note.className = "form-note form-note--order";
      note.setAttribute("role", "status");
      form.querySelector(".form-foot").insertAdjacentElement("beforebegin", note);
    }
    note.innerHTML =
      "<p>Slanje porudžbine preko sajta trenutno nije uspjelo. " +
      "Pošaljite nam je e-mailom: otvoriće se vaš e-mail sa već upisanim spiskom, samo pritisnite „Pošalji“.</p>" +
      '<a class="btn btn--red" id="order-mail" href="' + esc(mailto) + '">' + ICON_MAIL + "Pošalji e-mailom</a>" +
      '<p class="form-note__small">Ili nas pozovite: <a href="tel:+38267725776">+382 67 725 776</a></p>';
    note.hidden = false;
    note.scrollIntoView({ block: "nearest", behavior: "smooth" });
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (form.getAttribute("aria-busy") === "true") return; /* dupli klik dok traje slanje */
    form.querySelectorAll("[data-guard]").forEach(function (el) {
      el.value = SP.clean(el.getAttribute("data-guard"), el.value.trim(), el.maxLength > 0 ? el.maxLength : 0);
    });
    if (!form.checkValidity()) {
      form.reportValidity();
      return;
    }
    var list = SP.order.get();
    if (!list.length) {
      render();
      return;
    }
    var val = function (id) {
      var el = document.getElementById(id);
      return el ? el.value.trim() : "";
    };
    var f = { ime: val("o-ime"), telefon: val("o-telefon"), email: val("o-email"), firma: val("o-firma"), napomena: val("o-napomena") };
    var no = orderNo();
    var text = orderText(list, no);
    document.getElementById("o-spisak").value = text; /* skriveno polje „porudzbina“ */
    var old = form.querySelector(".form-note");
    if (old) old.hidden = true;

    SP.formBusy(form, true);
    SP.sendForm(form).then(
      function () {
        SP.formBusy(form, false);
        form.reset();
        done = true;
        var noEl = document.getElementById("order-no");
        if (noEl) noEl.textContent = no;
        SP.order.set([]);
        render();
        doneEl.focus();
        window.scrollTo({ top: 0, behavior: "smooth" });
      },
      function () {
        SP.formBusy(form, false);
        showFail(mailtoHref(text, f));
      }
    );
  });

  render();
})();
