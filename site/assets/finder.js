"use strict";
/* Overview: pick a service or a fuel, see which pipe system is suitable. Without script all systems are shown. */
(function () {
  function setup(boxId, btnSel, rowSel, attr, key, msgId, idle, none) {
    var box = document.getElementById(boxId); if (!box) return;
    var btns = box.querySelectorAll(btnSel), rows = document.querySelectorAll(rowSel), msg = document.getElementById(msgId);
    function pick(v, name, no, btn) {
      var n = 0, band = document.getElementById('fband');
      if (boxId === 'heatpick') { document.querySelectorAll('.sc').forEach(function (x) { x.classList.toggle('on', !!v && x.dataset.s === v); }); var sv = document.getElementById('svc'); if (sv) sv.style.setProperty('--bc', btn && v ? getComputedStyle(btn).getPropertyValue('--c') : 'transparent'); var c = btn && v ? getComputedStyle(btn).getPropertyValue('--c') : ''; box.parentNode.style.setProperty('--bc', c || 'var(--blue)'); if (band) { var d = btn && v && btn.dataset.band ? btn.dataset.band.split(',') : null; band.classList.toggle('on', !!d); if (d) { band.style.left = d[0]; band.style.width = d[1]; } } }
      if (no) rows.forEach(function (r) { var f = r.querySelector('.fs'); if (f) f.dataset.no = no; });
      btns.forEach(function (b) { var on = b.dataset[key] === v; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
      rows.forEach(function (r) { var ok = v && r.dataset[attr].split('|').indexOf(v) > -1; r.classList.toggle('yes', !!ok); r.classList.toggle('no', !!v && !ok); if (ok) n++; });
      msg.textContent = !v ? idle : (n ? name + ': ' + n + (n === 1 ? ' system' : ' systems') + ' suitable.' : name + ': ' + none);
    }
    btns.forEach(function (b) { b.addEventListener('click', function () { pick(b.classList.contains('on') ? '' : b.dataset[key], b.dataset.n || b.dataset[key], b.dataset.no, b); }); });
  }
  setup('heatpick', '.hz', '.srow', 'svc', 's', 'heatmsg', 'Pick a service to see which system fits.', 'no standard system. Talk to us about your project: sales.bpna@brugg.com, +1 815 927 7355.');
  setup('fuelpick', '.fz', '.fr', 'media', 'm', 'fuelmsg', 'Pick a fuel to see which system fits.', 'on request.');
  // heating and cooling: supply temperature slider, or chilled water / steam condensate
  var tsl = document.getElementById('tsl');
  if (tsl) {
    var range = document.getElementById('trange'), out = document.getElementById('tout'), tmsg = document.getElementById('tmsg'), sl = document.getElementById('tslider');
    var modes = tsl.querySelectorAll('.tm'), cards = tsl.querySelectorAll('.tc'), mode = 'hot';
    var draw = function () {
      var v = +range.value, n = 0, pk = 0;
      if (mode === 'hot') {
        var pct = (v - +range.min) / (+range.max - +range.min), w = range.offsetWidth - 28;
        out.style.left = (14 + pct * w) + 'px';
        var cls = v <= 250 ? 'low-temperature water (LTW)' : v <= 350 ? 'medium-temperature water (MTW)' : 'high-temperature water (HTW)';
        out.textContent = v + ' \u00B0F (' + Math.round((v - 32) / 1.8) + ' \u00B0C)';
        cards.forEach(function (c) {
          if (c.classList.contains('tciso')) { c.hidden = v <= 302; if (c.hidden) return; }
          var t = +c.dataset.t, p = +c.dataset.peak || 0, st = v <= t ? 'yes' : (p && v <= p ? 'peak' : 'no');
          c.classList.remove('yes', 'peak', 'no'); c.classList.add(st); if (st === 'yes') n++; if (st === 'peak') pk++;
          c.querySelector('.tst').textContent = st === 'yes' ? 'Suitable' : st === 'peak' ? 'Short-term peak only' : 'Below your temperature';
        });
        tmsg.textContent = v + ' \u00B0F is ' + cls + ': ' + (n ? n + (n === 1 ? ' system runs' : ' systems run') + ' at this temperature' + (pk ? ', ' + pk + ' more for short peaks.' : '.') : (pk ? 'short-term peaks only. For continuous service we offer ISOBRUGG steel casing pipe: send us your specs, sales.bpna@brugg.com, +1 815 927 7355.' : 'above the range of these systems. We offer ISOBRUGG steel casing pipe: send us your specs, sales.bpna@brugg.com, +1 815 927 7355.'));
        var iso = document.getElementById('fiso'); if (iso) iso.classList.toggle('hot', v > 302);
      } else {
        cards.forEach(function (c) {
          if (c.classList.contains('tciso')) { c.hidden = true; return; }
          var ok = c.dataset.svc.split('|').indexOf(mode) > -1; c.classList.remove('yes', 'peak', 'no'); c.classList.add(ok ? 'yes' : 'no'); if (ok) n++;
          c.querySelector('.tst').textContent = ok ? 'Suitable' : (mode === 'chw' ? 'On request' : 'Not for this service');
        });
        tmsg.textContent = (mode === 'chw' ? 'Chilled water (40 to 55 \u00B0F): ' : 'Steam condensate return: ') + n + (n === 1 ? ' system suitable.' : ' systems suitable.');
      }
    };
    modes.forEach(function (b) { b.addEventListener('click', function () { mode = b.dataset.mode; modes.forEach(function (x) { var on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on ? 'true' : 'false'); }); sl.hidden = mode !== 'hot'; draw(); }); });
    range.addEventListener('input', draw); window.addEventListener('resize', draw); draw();
  }
  // fuel: pick the application
  var apk = document.getElementById('apppick');
  if (apk) {
    var abs = apk.querySelectorAll('.ap'), acs = apk.parentNode.querySelectorAll('.tc'), amsg = document.getElementById('appmsg');
    var apick = function (a) {
      var n = 0;
      abs.forEach(function (b) { var on = b.dataset.a === a; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
      acs.forEach(function (c) { var ok = a && c.dataset.apps.split('|').indexOf(a) > -1; c.classList.remove('yes', 'no'); if (a) c.classList.add(ok ? 'yes' : 'no'); if (ok) n++; c.querySelector('.tst').textContent = !a ? '' : ok ? 'Suitable' : 'On request'; });
      amsg.textContent = a ? a + ': ' + n + (n === 1 ? ' system suitable.' : ' systems suitable.') : 'Pick your application to see which system fits.';
    };
    abs.forEach(function (b) { b.addEventListener('click', function () { apick(b.classList.contains('on') ? '' : b.dataset.a); }); });
  }
  // both views stay on the page; the switch jumps between them and follows the scroll position
  var sw = document.getElementById('viewsw'), fi = document.getElementById('finder'), pr = document.getElementById('products');
  if (sw && fi && pr) {
    var wrap = sw.parentNode, tabs = sw.querySelectorAll('button');
    var mark = function (v) { tabs.forEach(function (b) { var on = b.dataset.v === v; b.classList.toggle('on', on); b.setAttribute('aria-selected', on ? 'true' : 'false'); }); };
    wrap.classList.add('js');
    tabs.forEach(function (b) { b.addEventListener('click', function () { (b.dataset.v === 'products' ? pr : fi).scrollIntoView({ behavior: 'smooth', block: 'start' }); }); });
    var onScroll = function () { mark(pr.getBoundingClientRect().top < window.innerHeight * 0.45 ? 'products' : 'finder'); };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }
})();

(function(){var h=document.getElementById('hero3'),b=document.getElementById('h3p');if(!h||!b)return;b.addEventListener('click',function(){var p=h.classList.toggle('paused');b.setAttribute('aria-pressed',p?'true':'false');b.setAttribute('aria-label',p?'Play background pictures':'Pause background pictures');b.textContent=p?'\u25B6':'II';});})();
