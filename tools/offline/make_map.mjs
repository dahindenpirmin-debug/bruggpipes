// Offline: builds data/map-na.json (SVG paths of US states and Canadian provinces) from Natural Earth (public domain) via sane-topojson.
// Run: cd <dir with node_modules sane-topojson topojson-client d3-geo> && node make_map.mjs <out.json>
import fs from 'fs';
import {feature} from 'topojson-client';
import {presimplify, simplify, quantile} from 'topojson-simplify';
import {geoConicConformal, geoPath} from 'd3-geo';
let topo = JSON.parse(fs.readFileSync('node_modules/sane-topojson/dist/north-america_50m.json'));
topo = presimplify(topo); topo = simplify(topo, quantile(topo, 0.35));
const subs = feature(topo, topo.objects.subunits).features;
const W = 1000, H = 760;
const main = subs.filter(f => f.id !== 'HI');
const proj = geoConicConformal().rotate([100, 0]).parallels([33, 60]);
proj.fitExtent([[10, 10], [W - 10, H - 10]], {type: 'FeatureCollection', features: main});
const path = geoPath(proj).digits(1);
const out = {w: W, h: H, regions: []};
for (const f of main) {
  const c = path.centroid(f), b = path.bounds(f);
  out.regions.push({id: f.id, d: path(f), cx: +c[0].toFixed(1), cy: +c[1].toFixed(1), area: Math.round(path.area(f)), bw: Math.round(b[1][0] - b[0][0])});
}
// Hawaii inset, bottom left
const hi = subs.find(f => f.id === 'HI');
const ph = geoConicConformal().rotate([157, 0]).parallels([18, 23]);
ph.fitExtent([[150, H - 120], [310, H - 30]], hi);
const hp = geoPath(ph).digits(1), hc = hp.centroid(hi);
out.regions.push({id: 'HI', d: hp(hi), cx: +hc[0].toFixed(1), cy: +hc[1].toFixed(1), area: Math.round(hp.area(hi)), inset: [140, H - 128, 180, 106]});
const SMALL = ['VT','NH','MA','RI','CT','NJ','DE','MD','DC'];
let y0 = 478;
for (const id of SMALL) { const r = out.regions.find(x => x.id === id); r.callout = [930, y0]; y0 += 27; }
fs.writeFileSync(process.argv[2], JSON.stringify(out));
console.log(out.regions.length, 'regions', JSON.stringify(out).length, 'bytes');
