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

})();
