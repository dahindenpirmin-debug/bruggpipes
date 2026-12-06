"use strict";
/* Overview: pick a fuel, see which pipe system is suitable. Without script both systems are shown. */
(function () {
  var box = document.getElementById('fuelpick'); if (!box) return;
  var btns = box.querySelectorAll('.fz'), res = document.querySelectorAll('.fr'), msg = document.getElementById('fuelmsg');
  function pick(m) {
    var n = 0;
    btns.forEach(function (b) { var on = b.dataset.m === m; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    res.forEach(function (r) { var ok = m && r.dataset.media.split('|').indexOf(m) > -1; r.classList.toggle('yes', !!ok); r.classList.toggle('no', !!m && !ok); if (ok) n++; });
    msg.textContent = m ? m + ': ' + n + (n === 1 ? ' system' : ' systems') + ' suitable.' : 'Pick a fuel to see which system fits.';
  }
  btns.forEach(function (b) { b.addEventListener('click', function () { pick(b.classList.contains('on') ? '' : b.dataset.m); }); });
})();
