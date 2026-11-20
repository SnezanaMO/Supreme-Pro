/* Supreme & Pro — početna stranica */
(function () {
  "use strict";
  var SP = window.SP;
  if (!SP) return;

  /* Izdvojeni proizvodi na početnoj — upišite id proizvoda iz scripts/products.js */
  var FEATURED = [
    "h59-bezbojni-lak-sprint",
    "n-4100-hs-bezbojni-lak-nason",
    "g3-extra-plus-farecla",
    "4600-pistolj-za-lak-sagola"
  ];

  var grid = document.getElementById("featured-grid");
  if (grid) {
    grid.innerHTML = FEATURED.map(function (id) {
      return SP.byId[id] ? SP.cardHTML(SP.byId[id]) : "";
    }).join("");
    SP.bindCards(grid);
  }

  function countLabel(n) {
    return n + " " + SP.plural(n, "proizvod", "proizvoda", "proizvoda");
  }

  /* broj proizvoda po kategoriji */
  document.querySelectorAll("[data-count]").forEach(function (el) {
    var keys = el.getAttribute("data-count").split(",");
    var n = SP.products.filter(function (p) {
      return keys.indexOf(p.cat) !== -1;
    }).length;
    el.textContent = countLabel(n);
  });

  /* broj proizvoda po proizvođaču; proizvođač bez proizvoda u katalogu nema link */
  document.querySelectorAll("[data-brand-count]").forEach(function (el) {
    var key = el.getAttribute("data-brand-count");
    var n = SP.products.filter(function (p) {
      return p.brand === key;
    }).length;
    if (n) {
      el.textContent = countLabel(n);
      return;
    }
    var link = el.closest("a.brand-cell");
    if (link) {
      var cell = document.createElement("div");
      cell.className = "brand-cell";
      cell.innerHTML = link.innerHTML;
      link.replaceWith(cell);
    }
  });
})();
