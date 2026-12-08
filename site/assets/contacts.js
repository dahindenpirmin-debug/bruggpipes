(function () {
  var el = document.getElementById('cdata'); if (!el) return;
  var C = JSON.parse(el.textContent), panel = document.getElementById('cpanel'), sel = document.getElementById('csel');
  function esc(s) { return String(s || '').replace(/[&<>"']/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); }
  function tel(p) { var d = String(p || '').replace(/x.*$/i, '').replace(/[^0-9]/g, ''); if (d.length === 10) d = '1' + d; return d ? '+' + d : ''; }
  function card(x, tag) {
    var h = '<div class="cc-card">' + (tag ? '<span class="ctag">' + esc(tag) + '</span>' : '') + '<b>' + esc(x.company) + '</b>';
    if (x.person) h += '<span class="who">' + esc(x.person) + '</span><br>';
    if (x.title) h += '<span class="where">' + esc(x.title) + '</span><br>';
    if (x.city && !x.title) h += '<span class="where">' + esc(x.city) + ', ' + esc(x.state) + '</span>';
    h += '<div class="ln">';
    if (x.phone) h += '<a href="tel:' + tel(x.phone) + '">' + esc(x.phone) + '</a>';
    if (x.email) h += '<a href="mailto:' + esc(x.email) + '">' + esc(x.email) + '</a>';
    if (x.web) h += '<a href="' + esc(x.web) + '" target="_blank" rel="noopener noreferrer">Website</a>';
    return h + '</div></div>';
  }
  function reps(id) {
    var by = {};
    C.reps.forEach(function (r) {
      if (r.covers.indexOf(id) < 0) return;
      var k = (r.person + '|' + r.email).toLowerCase(), o = by[k];
      if (!o || r.covers.length < o.covers.length) by[k] = r;
    });
    return Object.keys(by).map(function (k) { return by[k]; });
  }
  var hq = { ins: C.hq.filter(function (x) { return x.bu === 'INS'; }), dhs: C.hq.filter(function (x) { return x.bu === 'DHS'; }) };
  function show(id, focusPanel) {
    var R = C.regions[id]; if (!R) return;
    [].forEach.call(document.querySelectorAll('.namap .on'), function (n) { n.classList.remove('on'); });
    [].forEach.call(document.querySelectorAll('.namap [data-id="' + id + '"]'), function (n) { n.classList.add('on'); });
    sel.value = id;
    var ds = C.distributors.filter(function (d) { return d.state === id; }), rs = reps(id);
    var h = '<h2>' + esc(R.name) + '</h2><p class="cc">' + (R.country === 'CA' ? 'Canada' : 'United States') + '</p>';
    h += '<h3>Fuel systems: SECON-X and FLEXWELL-HL</h3>';
    if (ds.length) h += ds.map(function (d) { return card(d, 'Distributor'); }).join('');
    else h += '<p class="cc-none">No local distributor listed. Your representative or BRUGG Pipes will connect you.</p>';
    if (rs.length) h += rs.map(function (r) { return card(r, "Manufacturer's representative"); }).join('');
    h += hq.ins.map(function (x) { return card(x, 'BRUGG Pipes, industry'); }).join('');
    h += '<h3>District heating and cooling</h3><p class="cc-none">PREMANT, CASAFLEX, CALPEX, ARMOPEX and BIOFLEX are sold directly by BRUGG Pipes.</p>';
    h += hq.dhs.map(function (x) { return card(x, 'BRUGG Pipes, district energy'); }).join('');
    panel.innerHTML = h; panel.scrollTop = 0;
    if (focusPanel && window.matchMedia('(max-width:1000px)').matches) panel.scrollIntoView({ behavior: 'smooth', block: 'start' });
    try { history.replaceState(null, '', '#' + id.toLowerCase()); } catch (e) {}
  }
  [].forEach.call(document.querySelectorAll('.namap [data-id]'), function (n) {
    n.addEventListener('click', function () { show(n.getAttribute('data-id'), true); });
    n.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); show(n.getAttribute('data-id'), true); } });
  });
  sel.addEventListener('change', function () { if (sel.value) show(sel.value, true); });
  var team = document.getElementById('cteam');
  if (team) team.innerHTML = hq.dhs.map(function (x) { return card(x, 'District heating and cooling'); }).join('') + hq.ins.map(function (x) { return card(x, 'Fuel systems'); }).join('');
  function fromHash() { var m = (location.hash || '').slice(1).toUpperCase(); if (C.regions[m]) show(m, false); }
  window.addEventListener('hashchange', fromHash); fromHash();
})();
