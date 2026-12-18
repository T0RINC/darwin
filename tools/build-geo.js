// Builds geo-data.js: every country outline from Natural Earth 1:50m (public domain), simplified,
// with the United Kingdom split into its home nations. Run with node from a folder that has
// world-atlas, topojson-client, polygon-clipping and mapshaper installed: node build-geo.js OUTFILE
const path = require('path');
const req = m => require(require.resolve(m, { paths: [process.cwd()] }));
const topo = req('world-atlas/countries-50m.json');
const { feature } = req('topojson-client');
const pc = req('polygon-clipping');
const mapshaper = req('mapshaper');
const fs = require('fs');

// Natural Earth's short labels, written out in full.
const NAMES = {
  'Antigua and Barb.': 'Antigua and Barbuda', 'Bosnia and Herz.': 'Bosnia and Herzegovina',
  'Br. Indian Ocean Ter.': 'British Indian Ocean Territory', 'British Virgin Is.': 'Virgin Islands',
  'Cayman Is.': 'Cayman Islands', 'Central African Rep.': 'Central African Republic', 'Cook Is.': 'Cook Islands',
  'Dem. Rep. Congo': 'DR Congo', 'Congo': 'Republic of the Congo', 'Dominican Rep.': 'Dominican Republic',
  'Eq. Guinea': 'Equatorial Guinea', 'Faeroe Is.': 'Faroe Islands', 'Falkland Is.': 'Falkland Islands',
  'Fr. Polynesia': 'French Polynesia', 'Fr. S. Antarctic Lands': 'French Southern Lands',
  'Heard I. and McDonald Is.': 'Heard Island', 'Indian Ocean Ter.': 'Christmas Island',
  'Marshall Is.': 'Marshall Islands', 'N. Cyprus': 'Northern Cyprus', 'N. Mariana Is.': 'Northern Mariana Islands',
  'Pitcairn Is.': 'Pitcairn Islands', 'S. Geo. and the Is.': 'South Georgia', 'S. Sudan': 'South Sudan',
  'Solomon Is.': 'Solomon Islands', 'St-Barthélemy': 'Saint Barthélemy', 'St-Martin': 'Saint Martin',
  'St. Kitts and Nevis': 'Saint Kitts and Nevis', 'St. Pierre and Miquelon': 'Saint Pierre and Miquelon',
  'St. Vin. and Gren.': 'Saint Vincent and the Grenadines', 'São Tomé and Principe': 'São Tomé and Príncipe',
  'Turks and Caicos Is.': 'Turks and Caicos Islands', 'U.S. Virgin Is.': 'US Virgin Islands',
  'United States of America': 'United States', 'W. Sahara': 'Western Sahara', 'Wallis and Futuna Is.': 'Wallis and Futuna',
  'eSwatini': 'Eswatini', 'Macedonia': 'North Macedonia', 'Ashmore and Cartier Is.': 'Ashmore and Cartier Islands',
  'Cabo Verde': 'Cape Verde', 'Siachen Glacier': 'Siachen Glacier', 'Åland': 'Åland'
};

const feats = feature(topo, topo.objects.countries).features;
const out = {};
const add = (name, geom) => {
  const polys = geom.type === 'Polygon' ? [geom.coordinates] : geom.coordinates;
  out[name] = (out[name] || []).concat(polys);
};
for (const f of feats) {
  if (!f.geometry) continue;
  const name = NAMES[f.properties.name] || f.properties.name;
  if (name === 'United Kingdom') continue;
  add(name, f.geometry);
}

// The home nations, cut from the United Kingdom outline along their land borders.
const uk = feats.find(f => f.properties.name === 'United Kingdom').geometry;
const ukPolys = uk.type === 'Polygon' ? [uk.coordinates] : uk.coordinates;
const box = (x0, y0, x1, y1) => [[[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]];
const NI = box(-8.4, 53.9, -5.35, 55.5);
const WALES = [[[-2.70, 51.45], [-2.66, 51.62], [-2.65, 51.80], [-2.95, 51.90], [-3.10, 51.98], [-3.00, 52.12], [-3.20, 52.30],
  [-3.00, 52.42], [-3.15, 52.58], [-3.02, 52.70], [-3.13, 52.85], [-2.73, 52.95], [-2.73, 53.00], [-2.93, 53.18], [-3.08, 53.26],
  [-3.30, 53.40], [-3.35, 53.60], [-6.0, 53.60], [-6.0, 51.30], [-2.70, 51.45]]];
const SCOT = [[[-9, 54.2], [-5.2, 54.4], [-4.0, 54.6], [-3.6, 54.85], [-3.40, 54.90], [-3.05, 54.98], [-2.95, 55.03], [-2.70, 55.10],
  [-2.50, 55.20], [-2.30, 55.30], [-2.20, 55.45], [-2.30, 55.63], [-2.10, 55.72], [-2.03, 55.81], [0, 55.95], [0, 62], [-9, 62], [-9, 54.2]]];
let rest = ukPolys;
const ni = pc.intersection(rest, NI); rest = pc.difference(rest, NI);
const wa = pc.intersection(rest, WALES); rest = pc.difference(rest, WALES);
const sc = pc.intersection(rest, SCOT); rest = pc.difference(rest, SCOT);
out['Northern Ireland'] = ni; out['Wales'] = wa; out['Scotland'] = sc; out['England'] = rest;

// Simplify every outline together, keeping small islands (Mauritius, the Galápagos, Seychelles…).
const fc = { type: 'FeatureCollection', features: Object.entries(out).map(([n, p]) => ({ type: 'Feature', properties: { n }, geometry: { type: 'MultiPolygon', coordinates: p } })) };
mapshaper.applyCommands('-i in.json -simplify interval=1800 keep-shapes -o out.json format=geojson', { 'in.json': JSON.stringify(fc) }, (err, res) => {
  if (err) throw err;
  const gj = JSON.parse(res['out.json']);
  // Each ring: points at 0.01° steps, stored as deltas in a compact text code.
  const Q = 100;
  const enc = n => { n = n < 0 ? (-n << 1) - 1 : n << 1; let s = ''; do { let c = n & 31; n >>= 5; if (n) c |= 32; s += String.fromCharCode(c + 63); } while (n); return s; };
  const geo = {};
  let pts = 0;
  for (const f of gj.features) {
    const g = f.geometry; if (!g) continue;
    const polys = g.type === 'Polygon' ? [g.coordinates] : g.coordinates;
    const rings = [];
    for (const poly of polys) for (const ring of poly) {
      let px = 0, py = 0, s = '';
      let r = ring.slice(0, -1);
      if (r.length < 3) continue;
      // A ring that runs across the date line (Fiji, Chukotka) is kept whole by moving its western half past 180°.
      const los = r.map(p => p[0]);
      if (Math.max(...los) - Math.min(...los) > 180) r = r.map(([lo, la]) => [lo < 0 ? lo + 360 : lo, la]);
      for (const [lo, la] of r) { const x = Math.round(lo * Q), y = Math.round(Math.max(-85, la) * Q); if (s && x === px && y === py) continue; s += enc(x - px) + enc(y - py); px = x; py = y; pts++; }
      rings.push(s);
    }
    geo[f.properties.n] = rings.join(' ');
  }
  const js = '// Country outlines: Natural Earth 1:50m (public domain), simplified. The United Kingdom is drawn as its four home nations.\n' +
    'const GEO_RAW=' + JSON.stringify(geo) + ';\n';
  fs.writeFileSync(process.argv[2] || 'geo-data.js', js);
  console.log('countries', Object.keys(geo).length, 'points', pts, 'bytes', js.length);
});
