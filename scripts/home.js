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

  /* broj proizvoda po kategoriji */
  document.querySelectorAll("[data-count]").forEach(function (el) {
    var keys = el.getAttribute("data-count").split(",");
    var n = SP.products.filter(function (p) {
      return keys.indexOf(p.cat) !== -1;
    }).length;
    el.textContent = n + " " + SP.plural(n, "proizvod", "proizvoda", "proizvoda");
  });

  /* ukupan broj artikala */
  var total = window.SP_TOTAL_ITEMS;
  if (total) {
    document.querySelectorAll("[data-total-items]").forEach(function (el) {
      el.textContent = Math.floor(total / 10) * 10;
    });
  }
})();
