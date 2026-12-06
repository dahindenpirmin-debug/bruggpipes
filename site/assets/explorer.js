"use strict";
/* Product explorer: numbered parts on the picture and the list beside it open the same entry. Without script the list stays readable. */
(function () {
  document.querySelectorAll('.two.xp').forEach(function (box) {
    var items = box.querySelectorAll('.xp-parts li'), spots = box.querySelectorAll('.xp-hs');
    function show(i) {
      items.forEach(function (li) { li.classList.toggle('on', li.dataset.i === i); });
      spots.forEach(function (s) { s.classList.toggle('on', s.dataset.i === i); });
    }
    function bind(el, i) { ['mouseenter', 'focus', 'click'].forEach(function (ev) { el.addEventListener(ev, function (x) { if (ev === 'click') x.stopPropagation(); show(i); }); }); }
    spots.forEach(function (s) { bind(s, s.dataset.i); });
    items.forEach(function (li) { bind(li.querySelector('button'), li.dataset.i); });
    box.classList.add('js'); show('1');
  });
})();
