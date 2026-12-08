(function () {
  var el = document.getElementById('cdata'); if (!el) return;
  var C = JSON.parse(el.textContent), res = document.getElementById('cres'), sel = document.getElementById('csel'),
      s2 = document.getElementById('s2'), map = document.querySelector('.namap'), leg = document.getElementById('clegend');
  var prod = null, state = null;
  function esc(s) { return String(s || '').replace(/[&<>"']/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); }
  function tel(p) { var d = String(p || '').replace(/x.*$/i, '').replace(/[^0-9]/g, ''); if (d.length === 10) d = '1' + d; return d ? '+' + d : ''; }
  function ini(n) { return String(n || '').split(/\s+/).slice(0, 2).map(function (w) { return w.charAt(0); }).join('').toUpperCase(); }
  function person(x, big) {
    return '<div class="pc' + (big ? ' big' : '') + '"><span class="av" aria-hidden="true">' + esc(ini(x.person)) + '</span><div><b>' + esc(x.person) + '</b><small>' + esc(x.title) + '</small>' +
      '<span class="pl"><a href="tel:' + tel(x.phone) + '">' + esc(x.phone) + '</a><a href="mailto:' + esc(x.email) + '">' + esc(x.email) + '</a></span></div></div>';
  }
  function company(x, tag) {
    var h = '<div class="cc"><span class="ctag">' + esc(tag) + '</span><b>' + esc(x.company) + '</b>';
    if (x.person) h += '<span class="who">' + esc(x.person) + '</span>';
    h += '<span class="where">' + esc(x.city) + ', ' + esc(x.state) + '</span><span class="pl">';
    if (x.phone) h += '<a href="tel:' + tel(x.phone) + '">' + esc(x.phone) + '</a>';
    if (x.email) h += '<a href="mailto:' + esc(x.email) + '">' + esc(x.email) + '</a>';
    if (x.web) h += '<a href="' + esc(x.web) + '" target="_blank" rel="noopener noreferrer">Website</a>';
    return h + '</span></div>';
  }
  function reps(id) {
    var by = {};
    C.reps.forEach(function (r) { if (r.covers.indexOf(id) < 0) return; var k = (r.person + '|' + r.email).toLowerCase(), o = by[k]; if (!o || r.covers.length < o.covers.length) by[k] = r; });
    return Object.keys(by).map(function (k) { return by[k]; });
  }
  function quote(P, R) {
    var s = encodeURIComponent(P.name + ' inquiry, ' + R.name), b = encodeURIComponent('Product: ' + P.name + '\nProject location: ' + R.name + '\nProject name:\nService and temperature:\nPipe sizes and lengths:\nRequired on site by:\n\nCompany:\nName:\nPhone:\n');
    return '<a class="btn solid cq" href="mailto:sales.bpna@brugg.com?subject=' + s + '&body=' + b + '">Request a quote for ' + esc(P.name) + '</a>';
  }
  function render() {
    if (!prod) return;
    if (!state) { res.innerHTML = '<div class="cwait"><p>Now click your state or province on the map, or choose it from the list.</p></div>'; return; }
    var P = C.products[prod], R = C.regions[state], h = '<p class="rfor">Your contact for <b>' + esc(P.name) + '</b> in <b>' + esc(R.name) + '</b></p>';
    if (P.bu === 'dhs') {
      h += '<p class="rnote">' + esc(P.name) + ' is sold directly by BRUGG Pipes. Our national sales managers handle your project from sizing to delivery.</p>';
      h += C.team.dhs.map(function (x) { return person(x, true); }).join('');
    } else {
      var ds = C.distributors.filter(function (d) { return d.state === state; }), rs = reps(state);
      if (ds.length) h += '<p class="rsub">Local distributor' + (ds.length > 1 ? 's (' + ds.length + ')' : '') + '</p>' + ds.map(function (d) { return company(d, 'Distributor'); }).join('');
      else h += '<p class="rnote">No local distributor in ' + esc(R.name) + ' yet. ' + (rs.length ? 'Your representative' : 'BRUGG Pipes') + ' connects you with the nearest one.</p>';
      if (rs.length) h += '<p class="rsub">Manufacturer\'s representative</p>' + rs.map(function (r) { return company(r, 'Representative'); }).join('');
      h += '<p class="rsub">BRUGG Pipes</p>' + C.team.ins.map(function (x) { return person(x, false); }).join('');
    }
    res.innerHTML = h + quote(P, R); res.scrollTop = 0;
  }
  function pickProduct(p) {
    prod = p; var bu = C.products[p].bu;
    [].forEach.call(document.querySelectorAll('.pt'), function (b) { var on = b.getAttribute('data-p') === p; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    s2.classList.remove('off'); sel.disabled = false; map.setAttribute('data-bu', bu); leg.hidden = bu !== 'ins';
    render();
    if (!state) s2.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  function pickState(id, scroll) {
    if (!C.regions[id]) return;
    if (!prod) { res.innerHTML = '<div class="cwait warn"><p>Please pick your product first (step 1).</p></div>'; document.getElementById('s1').scrollIntoView({ behavior: 'smooth' }); return; }
    state = id; sel.value = id;
    [].forEach.call(document.querySelectorAll('.namap .on'), function (n) { n.classList.remove('on'); });
    [].forEach.call(document.querySelectorAll('.namap [data-id="' + id + '"]'), function (n) { n.classList.add('on'); });
    render();
    if (scroll && window.matchMedia('(max-width:1000px)').matches) res.scrollIntoView({ behavior: 'smooth', block: 'start' });
    try { history.replaceState(null, '', '#' + prod + '-' + id.toLowerCase()); } catch (e) {}
  }
  [].forEach.call(document.querySelectorAll('.pt'), function (b) { b.addEventListener('click', function () { pickProduct(b.getAttribute('data-p')); }); });
  [].forEach.call(document.querySelectorAll('.namap [data-id]'), function (n) {
    n.addEventListener('click', function () { pickState(n.getAttribute('data-id'), true); });
    n.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); pickState(n.getAttribute('data-id'), true); } });
  });
  sel.addEventListener('change', function () { if (sel.value) pickState(sel.value, true); });
  function fromHash() {
    var m = /^#([a-z-]+)-([a-z]{2})$/.exec(location.hash || '');
    if (m && C.products[m[1]]) { pickProduct(m[1]); pickState(m[2].toUpperCase(), false); }
    else if (C.products[(location.hash || '').slice(1)]) pickProduct(location.hash.slice(1));
  }
  window.addEventListener('hashchange', fromHash); fromHash();
})();
