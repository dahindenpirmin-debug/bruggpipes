(function () {
  var el = document.getElementById('cdata'); if (!el) return;
  var C = JSON.parse(el.textContent), res = document.getElementById('cres'), sel = document.getElementById('csel'),
      s2 = document.getElementById('s2'), map = document.querySelector('.namap'), leg = document.getElementById('clegend');
  var prod = null, state = null;
  function esc(s) { return String(s || '').replace(/[&<>"']/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); }
  function tel(p) { var d = String(p || '').replace(/x.*$/i, '').replace(/[^0-9]/g, ''); if (d.length === 10) d = '1' + d; return d ? '+' + d : ''; }
  var BLD = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 21h18M5 21V8l7-4 7 4v13M9 21v-5h6v5M8 10h2M14 10h2M8 13h2M14 13h2" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>';
  function acts(phone, email, web, li) {
    var h = '<span class="cacts">';
    if (phone) h += '<a class="cb" href="tel:' + tel(phone) + '">' + esc(phone) + '</a>';
    if (email) h += '<a class="cb" href="mailto:' + esc(email) + '">Email</a>';
    if (web) h += '<a class="cb" href="' + esc(web) + '" target="_blank" rel="noopener noreferrer">Website</a>';
    if (li) h += '<a class="cb li" href="' + esc(li) + '" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn">in</a>';
    return h + '</span>';
  }
  function person(x) {
    return '<article class="ccard"><img class="cav" src="' + esc(x.img) + '" alt="" width="72" height="84"><div class="cbody"><span class="ctag">BRUGG Pipes</span><b class="cname">' + esc(x.person) + '</b><span class="crole">' + esc(x.title) + '</span>' +
      (x.loc ? '<span class="cloc">' + esc(x.loc) + '</span>' : '') + acts(x.phone, x.email, '', x.li) + '</div></article>';
  }
  function company(x, tag) {
    return '<article class="ccard"><span class="cav ico">' + BLD + '</span><div class="cbody"><span class="ctag">' + esc(tag) + '</span><b class="cname">' + esc(x.company) + '</b>' +
      (x.person ? '<span class="crole">' + esc(x.person) + '</span>' : '') + '<span class="cloc">' + esc(x.city) + ', ' + esc(x.state) + '</span>' + acts(x.phone, x.email, x.web, '') + '</div></article>';
  }
  function reps(id) {
    var by = {};
    C.reps.forEach(function (r) { if (r.covers.indexOf(id) < 0) return; var k = (r.person + '|' + r.email).toLowerCase(), o = by[k]; if (!o || r.covers.length < o.covers.length) by[k] = r; });
    return Object.keys(by).map(function (k) { return by[k]; });
  }
  function quote(P, R) {
    var s = encodeURIComponent(P.name + ' inquiry, ' + R.name), b = encodeURIComponent('Product: ' + P.name + '\nProject location: ' + R.name + '\nProject name:\nService and temperature:\nPipe sizes and lengths:\nRequired on site by:\n\nCompany:\nName:\nPhone:\n');
    return '<a class="btn solid cq" href="mailto:sales.bpna@brugg.com?subject=' + s + '&body=' + b + '">Request a quote for ' + esc(P.name) + '</a><span class="qline">or <a href="mailto:sales.bpna@brugg.com">sales.bpna@brugg.com</a> · <a href="tel:+18159277355">+1 815 927 7355</a></span>';
  }
  function render() {
    if (!prod) return;
    var P = C.products[prod];
    if (!state) { res.innerHTML = '<div class="cwait"><p class="wt">' + esc(P.name) + ' selected.</p><p>Now click your state or province on the map, or choose it from the list.</p></div>'; return; }
    var R = C.regions[state], h = '<div class="rhead"><p class="rfor"><b>' + esc(P.name) + '</b> in <b>' + esc(R.name) + '</b></p><button type="button" class="rchg">Change</button></div>' + quote(P, R);
    if (P.bu === 'bio') {
      h += '<p class="rnote">BRUGG Pipes sells ' + esc(P.name) + ' directly. Our industry sales team supports you from digester heating layout to delivery.</p>';
      h += C.team.ins.map(person).join('');
    } else if (P.bu === 'dhs') {
      h += '<p class="rnote">BRUGG Pipes sells ' + esc(P.name) + ' directly. Our sales managers support you from sizing to delivery.</p>';
      h += C.team.dhs.map(person).join('');
    } else {
      var ds = C.distributors.filter(function (d) { return d.state === state; }), rs = reps(state);
      h += '<p class="rnote">' + (ds.length ? 'Buy ' + esc(P.name) + ' from a local distributor. Your representative and BRUGG Pipes help with sizing and approvals.' : 'There is no local distributor in ' + esc(R.name) + ' yet. ' + (rs.length ? 'Your representative' : 'BRUGG Pipes') + ' connects you with the nearest one.') + '</p>';
      h += ds.map(function (d) { return company(d, 'Local distributor'); }).join('');
      h += rs.map(function (r) { return company(r, 'Manufacturer\'s representative'); }).join('');
      h += C.team.ins.map(person).join('');
    }
    res.innerHTML = h; res.scrollTop = 0;
  }
  function pickProduct(p) {
    prod = p; var bu = C.products[p].bu;
    [].forEach.call(document.querySelectorAll('.pt'), function (b) { var on = b.getAttribute('data-p') === p; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    map.setAttribute('data-bu', bu === 'bio' ? 'dhs' : bu); leg.hidden = bu !== 'ins';
    render();
    if (!state) s2.scrollIntoView({ behavior: 'smooth', block: 'start' }); else if (window.matchMedia('(max-width:1000px)').matches) res.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  function pickState(id, scroll) {
    if (!C.regions[id]) return;
    state = id; sel.value = id;
    [].forEach.call(document.querySelectorAll('.namap .on'), function (n) { n.classList.remove('on'); });
    [].forEach.call(document.querySelectorAll('.namap [data-id="' + id + '"]'), function (n) { n.classList.add('on'); });
    if (!prod) { res.innerHTML = '<div class="cwait"><p class="wt">' + esc(C.regions[id].name) + ' selected.</p><p>Now pick your product in step 1. Your contact appears here.</p></div>'; if (scroll) document.getElementById('s1').scrollIntoView({ behavior: 'smooth', block: 'start' }); return; }
    render();
    if (scroll && window.matchMedia('(max-width:1000px)').matches) res.scrollIntoView({ behavior: 'smooth', block: 'start' });
    try { history.replaceState(null, '', '#' + prod + '-' + id.toLowerCase()); } catch (e) {}
  }
  [].forEach.call(document.querySelectorAll('.pt'), function (b) { b.addEventListener('click', function () { pickProduct(b.getAttribute('data-p')); }); });
  [].forEach.call(document.querySelectorAll('.namap [data-id]'), function (n) {
    n.addEventListener('click', function () { pickState(n.getAttribute('data-id'), true); });
    n.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); pickState(n.getAttribute('data-id'), true); } });
  });
  res.addEventListener('click', function (ev) { if (ev.target.classList.contains('rchg')) document.getElementById('s1').scrollIntoView({ behavior: 'smooth', block: 'start' }); });
  sel.addEventListener('change', function () { if (sel.value) pickState(sel.value, true); });
  function fromHash() {
    var m = /^#([a-z-]+)-([a-z]{2})$/.exec(location.hash || '');
    if (m && C.products[m[1]]) { pickProduct(m[1]); pickState(m[2].toUpperCase(), false); }
    else if (C.products[(location.hash || '').slice(1)]) pickProduct(location.hash.slice(1));
  }
  window.addEventListener('hashchange', fromHash); fromHash();
})();
