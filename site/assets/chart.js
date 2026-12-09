// pressure and temperature chart: switch between °F · psi and °C · bar (both charts are built from the same rated points)
(function () {
  var sw = document.querySelector('.ptsw'); if (!sw) return;
  var box = sw.closest('.ptc'), svgs = box.querySelectorAll('.ptsvg'), btns = sw.querySelectorAll('button');
  sw.hidden = false;
  [].forEach.call(btns, function (b) {
    b.addEventListener('click', function () {
      var u = b.getAttribute('data-u');
      [].forEach.call(btns, function (x) { var on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on ? 'true' : 'false'); });
      [].forEach.call(svgs, function (s) { if (s.getAttribute('data-u') === u) s.removeAttribute('hidden'); else s.setAttribute('hidden', ''); });
    });
  });
})();
