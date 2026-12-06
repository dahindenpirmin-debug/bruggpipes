// compact header that stays at the top while scrolling
(function () {
  var hd = document.querySelector('.top .hd'); if (!hd) return;
  var top = hd.parentNode, on = false, h0 = 0, tick = false;
  function set() {
    tick = false;
    var y = window.pageYOffset || document.documentElement.scrollTop;
    if (!on && y > 160) { h0 = hd.offsetHeight; top.style.paddingTop = h0 + 'px'; hd.classList.add('stuck'); document.documentElement.classList.add('hdstuck'); on = true; }
    else if (on && y < 90) { hd.classList.remove('stuck'); document.documentElement.classList.remove('hdstuck'); top.style.paddingTop = ''; on = false; }
  }
  window.addEventListener('scroll', function () { if (!tick) { tick = true; window.requestAnimationFrame(set); } }, { passive: true });
  set();
})();
