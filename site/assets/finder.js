"use strict";
/* Overview: pick a service or a fuel, see which pipe system is suitable. Without script all systems are shown. */
(function () {
  function setup(boxId, btnSel, rowSel, attr, key, msgId, idle, none) {
    var box = document.getElementById(boxId); if (!box) return;
    var btns = box.querySelectorAll(btnSel), rows = document.querySelectorAll(rowSel), msg = document.getElementById(msgId);
    function pick(v, name, no, btn) {
      var n = 0, band = document.getElementById('fband');
      if (boxId === 'heatpick') { var c = btn && v ? getComputedStyle(btn).getPropertyValue('--c') : ''; box.parentNode.style.setProperty('--bc', c || 'var(--blue)'); if (band) { var d = btn && v && btn.dataset.band ? btn.dataset.band.split(',') : null; band.classList.toggle('on', !!d); if (d) { band.style.left = d[0]; band.style.width = d[1]; } } }
      if (no) rows.forEach(function (r) { var f = r.querySelector('.fs'); if (f) f.dataset.no = no; });
      btns.forEach(function (b) { var on = b.dataset[key] === v; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
      rows.forEach(function (r) { var ok = v && r.dataset[attr].split('|').indexOf(v) > -1; r.classList.toggle('yes', !!ok); r.classList.toggle('no', !!v && !ok); if (ok) n++; });
      msg.textContent = !v ? idle : (n ? name + ': ' + n + (n === 1 ? ' system' : ' systems') + ' suitable.' : name + ': ' + none);
    }
    btns.forEach(function (b) { b.addEventListener('click', function () { pick(b.classList.contains('on') ? '' : b.dataset[key], b.dataset.n || b.dataset[key], b.dataset.no, b); }); });
  }
  setup('heatpick', '.hz', '.frow', 'svc', 's', 'heatmsg', 'Pick a service to see which system fits.', 'no standard system. Talk to us about your project: sales.bpna@brugg.com, +1 815 927 7355.');
  setup('fuelpick', '.fz', '.fr', 'media', 'm', 'fuelmsg', 'Pick a fuel to see which system fits.', 'on request.');
  // switch between the two views of the overview: selection or product cards
  var sw = document.getElementById('viewsw'), fi = document.getElementById('finder'), pr = document.getElementById('products');
  if (sw && fi && pr) {
    var wrap = sw.parentNode, tabs = sw.querySelectorAll('button');
    var view = function (v, scroll) {
      fi.hidden = v !== 'finder'; pr.hidden = v !== 'products'; wrap.classList.toggle('p', v === 'products');
      tabs.forEach(function (b) { var on = b.dataset.v === v; b.classList.toggle('on', on); b.setAttribute('aria-selected', on ? 'true' : 'false'); });
      if (scroll) wrap.scrollIntoView({ behavior: 'smooth', block: 'start' });
    };
    var fromHash = function (scroll) { var h = location.hash; if (h === '#products') view('products', scroll); else if (h === '#finder') view('finder', scroll); };
    wrap.classList.add('js'); view(location.hash === '#products' ? 'products' : 'finder', false);
    tabs.forEach(function (b) { b.addEventListener('click', function () { view(b.dataset.v, false); try { history.replaceState(null, '', '#' + b.dataset.v); } catch (e) {} }); });
    window.addEventListener('hashchange', function () { fromHash(true); });
    document.querySelectorAll('a[href="#products"],a[href="#finder"]').forEach(function (a) { a.addEventListener('click', function () { view(a.getAttribute('href').slice(1), true); }); });
  }
})();
