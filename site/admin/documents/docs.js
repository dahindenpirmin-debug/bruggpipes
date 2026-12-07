(function () {
  var fp = document.getElementById('fp'), fs = document.getElementById('fs'), fi = document.getElementById('fi'), fq = document.getElementById('fq'), cnt = document.getElementById('cnt');
  var rows = [].slice.call(document.querySelectorAll('#tb tr'));
  function run() {
    var p = fp.value, s = fs.value, i = fi.checked, q = fq.value.trim().toLowerCase(), n = 0;
    rows.forEach(function (r) {
      var show = (!p || r.dataset.p === p) && (!s || r.dataset.s === s) && (!i || r.dataset.i === '1') && (!q || r.dataset.q.indexOf(q) > -1);
      r.hidden = !show; if (show) n++;
    });
    cnt.textContent = n + ' of ' + rows.length + ' documents';
  }
  try { var u = new URLSearchParams(location.search); if (u.get('product')) fp.value = u.get('product'); if (u.get('issues')) fi.checked = true; } catch (e) {}
  [fp, fs, fi].forEach(function (x) { x.addEventListener('change', run); }); fq.addEventListener('input', run); run();
})();
