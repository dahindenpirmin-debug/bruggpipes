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

// phones: one Menu button instead of two rows of tabs (the button is added by this script, so the tabs stay visible without it)
(function () {
  var hd = document.querySelector('.top .hd'), nav = hd && hd.querySelector('.tabs3'), row = hd && hd.querySelector('.hrow'); if (!nav || !row) return;
  var b = document.createElement('button');
  b.type = 'button'; b.className = 'mbtn'; if (!nav.id) nav.id = 'mainnav';
  b.setAttribute('aria-expanded', 'false'); b.setAttribute('aria-controls', nav.id);
  b.innerHTML = '<span class="mbars" aria-hidden="true"></span><span class="mtxt">Menu</span>';
  function set(open) { hd.classList.toggle('open', open); b.setAttribute('aria-expanded', open ? 'true' : 'false'); b.querySelector('.mtxt').textContent = open ? 'Close' : 'Menu'; }
  b.addEventListener('click', function () { set(!hd.classList.contains('open')); });
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && hd.classList.contains('open')) { set(false); b.focus(); } });
  window.addEventListener('scroll', function () { if (hd.classList.contains('open') && (window.pageYOffset || document.documentElement.scrollTop) > 160) set(false); }, { passive: true });
  row.insertBefore(b, row.querySelector('.hnav'));
  hd.classList.add('hasmenu');
})();
