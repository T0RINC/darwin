// ---------- Maps: engraved charts drawn from real country outlines ----------
// GEO_RAW (geo-data.js) holds every outline. Each map is a frame on the same data with its own projection,
// reference places and ocean labels. A pin is scored with a true point-in-polygon test.
const GEO=(()=>{const g={};const dec=s=>{const out=[];let i=0,x=0,y=0;const nx=()=>{let r=0,sh=0,c;do{c=s.charCodeAt(i++)-63;r|=(c&31)<<sh;sh+=5}while(c&32);return r&1?-((r+1)>>1):r>>1};while(i<s.length){x+=nx();y+=nx();out.push([x/100,y/100])}return out};
for(const [n,raw] of Object.entries(GEO_RAW)){const rings=raw.split(' ').filter(Boolean).map(dec);let b=[180,90,-180,-90];for(const r of rings)for(const [lo,la] of r){if(lo<b[0])b[0]=lo;if(la<b[1])b[1]=la;if(lo>b[2])b[2]=lo;if(la>b[3])b[3]=la}g[n]={rings,b}}return g})();
// Places that are claimed by more than one country: a pin there never scores.
const DISPUTED_NAMES=['Western Sahara','Northern Cyprus','Somaliland','Kosovo','Taiwan','Siachen Glacier','Falkland Islands','Israel','Palestine'];
const DISPUTED_BOXES=[[44.3,46.2,32.4,36.7],[32.3,37.1,73.0,80.5],[26.6,29.5,91.5,97.5],[42.0,43.6,40.0,44.6],[39.2,40.3,46.2,47.3],[46.5,48.2,28.9,30.2]];
// Regions that are not countries: they show on the map but never count as one.
const NOT_COUNTRY=new Set(['Antarctica','French Southern Lands','Heard Island','Ashmore and Cartier Islands']);

const MAPDEF={
world:{lon:[-180,180],lat:[-58,80],k:1.25,D:900,refs:[['London',51.5,-0.13],['Cairo',30.04,31.24],['Nairobi',-1.29,36.82],['Cape Town',-33.92,18.42],['Mumbai',19.08,72.88],['Beijing',39.9,116.4],['Tokyo',35.68,139.7],['Sydney',-33.87,151.2],['Lima',-12.05,-77.04],['Rio de Janeiro',-22.9,-43.2],['Mexico City',19.43,-99.13],['New York',40.71,-74.0],['Honolulu',21.3,-157.86]],
 seas:[['Pacific Ocean',-5,-140],['Atlantic Ocean',25,-42],['Indian Ocean',-22,78],['Southern Ocean',-52,20],['Arctic Ocean',76,-5]]},
americas:{lon:[-170,-28],lat:[-57,72],k:1,D:500,refs:[['Anchorage',61.2,-149.9],['Vancouver',49.28,-123.12],['New York',40.71,-74.0],['Miami',25.76,-80.19],['Mexico City',19.43,-99.13],['Panama City',8.98,-79.52],['Quito',-0.18,-78.47],['Manaus',-3.12,-60.02],['Lima',-12.05,-77.04],['Rio de Janeiro',-22.9,-43.2],['Buenos Aires',-34.6,-58.38],['Santiago',-33.45,-70.67]],
 seas:[['Pacific Ocean',8,-130],['Atlantic Ocean',28,-52],['Caribbean Sea',15,-75],['Gulf of Mexico',25,-91]]},
africa:{lon:[-26,64],lat:[-37,38],k:1,D:400,refs:[['Cairo',30.04,31.24],['Dakar',14.69,-17.44],['Lagos',6.52,3.38],['Kinshasa',-4.44,15.27],['Addis Ababa',9.03,38.74],['Nairobi',-1.29,36.82],['Dar es Salaam',-6.79,39.21],['Antananarivo',-18.88,47.51],['Johannesburg',-26.2,28.05],['Cape Town',-33.92,18.42],['Marrakesh',31.63,-8.0],['Riyadh',24.71,46.68]],
 seas:[['Atlantic Ocean',-5,-15],['Indian Ocean',-15,56],['Mediterranean Sea',34.4,18],['Red Sea',20,38.4]]},
europe:{lon:[-26,45],lat:[34,72],k:1/Math.cos(53*Math.PI/180),D:220,refs:[['Reykjavík',64.15,-21.94],['Edinburgh',55.95,-3.19],['London',51.5,-0.13],['Paris',48.86,2.35],['Madrid',40.42,-3.7],['Geneva',46.2,6.14],['Berlin',52.52,13.4],['Rome',41.9,12.5],['Stockholm',59.33,18.07],['Warsaw',52.23,21.01],['Athens',37.98,23.73],['Istanbul',41.01,28.98],['Moscow',55.76,37.62]],
 seas:[['Atlantic Ocean',47,-18],['North Sea',56.3,3.2],['Mediterranean Sea',35.6,17],['Norwegian Sea',68,2],['Baltic Sea',57.5,19.6]]},
asia:{lon:[58,150],lat:[-12,56],k:1/Math.cos(22*Math.PI/180),D:450,refs:[['Delhi',28.61,77.21],['Mumbai',19.08,72.88],['Kathmandu',27.72,85.32],['Colombo',6.93,79.86],['Bangkok',13.76,100.5],['Kuala Lumpur',3.14,101.69],['Jakarta',-6.2,106.85],['Manila',14.6,120.98],['Hong Kong',22.32,114.17],['Beijing',39.9,116.4],['Seoul',37.57,126.98],['Tokyo',35.68,139.7],['Ulaanbaatar',47.89,106.91]],
 seas:[['Indian Ocean',-6,80],['South China Sea',13,114],['Bay of Bengal',14,88.5],['Pacific Ocean',22,140],['Arabian Sea',15,64.5]]},
oceania:{lon:[94,180],lat:[-50,12],k:1/Math.cos(20*Math.PI/180),D:450,refs:[['Jakarta',-6.2,106.85],['Darwin',-12.46,130.84],['Port Moresby',-9.44,147.18],['Cairns',-16.92,145.77],['Perth',-31.95,115.86],['Adelaide',-34.93,138.6],['Sydney',-33.87,151.2],['Hobart',-42.88,147.33],['Auckland',-36.85,174.76],['Christchurch',-43.53,172.64],['Nouméa',-22.27,166.44],['Suva',-18.14,178.44]],
 seas:[['Indian Ocean',-30,102],['Coral Sea',-16,155],['Tasman Sea',-38,160],['Pacific Ocean',2,165],['Timor Sea',-11.5,126]]}
};
const MAPNAME={world:'The world',americas:'The Americas',africa:'Africa and Arabia',europe:'Europe',asia:'Asia',oceania:'Australasia and the Pacific'};
// Each frame is 600 wide; height follows from its spread of latitude and its vertical stretch k.
function initDef(key,def){def.key=key;def.sx=600/(def.lon[1]-def.lon[0]);def.sy=def.sx*def.k;def.H=Math.round((def.lat[1]-def.lat[0])*def.sy);
const m=4;def.names=Object.keys(GEO).filter(n=>{const b=GEO[n].b;return b[2]>=def.lon[0]-m&&b[0]<=def.lon[1]+m&&b[3]>=def.lat[0]-m&&b[1]<=def.lat[1]+m});return def}
for(const [key,def] of Object.entries(MAPDEF))initDef(key,def);
function proj(def,lat,lon){return [(lon-def.lon[0])*def.sx,(def.lat[1]-lat)*def.sy]}
function unproj(def,x,y){return [def.lat[1]-y/def.sy,def.lon[0]+x/def.sx]}
// Projected outlines, built once per map. Drawing uses a lighter copy for the current zoom and skips what is off screen;
// scoring always uses the full outline. Countries too small to see at full view also get a dot so they can be found.
function prep(def){if(def.poly)return;def.poly={};def.rings=[];def.dots=[];
for(const n of def.names){const P=GEO[n].rings.map(r=>r.map(([lo,la])=>proj(def,la,lo)));def.poly[n]=P;
for(const r of P){let b=[1e9,1e9,-1e9,-1e9];for(const [x,y] of r){if(x<b[0])b[0]=x;if(y<b[1])b[1]=y;if(x>b[2])b[2]=x;if(y>b[3])b[3]=y}def.rings.push({n,r,b})}
const b=GEO[n].b,[x0,y0]=proj(def,b[3],b[0]),[x1,y1]=proj(def,b[1],b[2]);if(Math.max(x1-x0,y1-y0)<2.6&&!NOT_COUNTRY.has(n))def.dots.push([n,(x0+x1)/2,(y0+y1)/2])}
const st=def.key==='world'||def.key==='voyage'?15:10;let g='';
for(let lo=Math.ceil(def.lon[0]/st)*st;lo<=def.lon[1];lo+=st){const [x]=proj(def,0,lo);g+=`M${x.toFixed(1)} 0V${def.H}`}
for(let la=Math.ceil(def.lat[0]/st)*st;la<=def.lat[1];la+=st){const [,y]=proj(def,la,0);g+=`M0 ${y.toFixed(1)}H600`}
def.grat=g;def.cache={}}
function ringD(r,tol){let s='',lx=1e9,ly=1e9,k=0;const d=tol>=.5?0:1;for(let i=0;i<r.length;i++){const [x,y]=r[i];if(i&&i<r.length-1&&Math.abs(x-lx)<tol&&Math.abs(y-ly)<tol)continue;s+=(k?'L':'M')+x.toFixed(d)+' '+y.toFixed(d);lx=x;ly=y;k++}return k>=3?s+'Z':''}
// The land path for a view: lod is the zoom level (1 = whole map), rings outside the view are left out.
function landPath(def,vb,name){prep(def);const K=vb.w/600,lv=Math.max(0,Math.round(-Math.log2(K))),tol=.45/Math.pow(2,lv);
const key=(name||'*')+lv+(lv?`:${Math.floor(vb.x/vb.w*2)},${Math.floor(vb.y/vb.h*2)}`:'');if(def.cache[key])return def.cache[key];
const m=lv?vb.w*.6:24,x0=vb.x-m,x1=vb.x+vb.w+m,y0=vb.y-m,y1=vb.y+vb.h+m;let s='';
for(const R of def.rings){if(name&&R.n!==name)continue;if(R.b[2]<x0||R.b[0]>x1||R.b[3]<y0||R.b[1]>y1)continue;s+=ringD(R.r,tol)}
const ks=Object.keys(def.cache);if(ks.length>40)delete def.cache[ks[0]];return def.cache[key]=s}
let MAPK=1;
const PIN='M0 0C-4 -6 -10 -12 -10 -19A10 10 0 1 1 10 -19C10 -12 4 -6 0 0Z';
function viewOf(def,view){if(!view)return {x:0,y:0,w:600,h:def.H};const [x0,y0]=proj(def,view[3],view[0]),[x1,y1]=proj(def,view[2],view[1]);return {x:x0,y:y0,w:x1-x0,h:y1-y0}}
function mapSVG(def,vb){prep(def);vb=vb||viewOf(def,null);MAPK=vb.w/600;const K=MAPK,f=v=>(v*K).toFixed(2),land=landPath(def,vb);
const refs=def.refs.map(([n,la,lo])=>{const [x,y]=proj(def,la,lo);return `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${f(2.1)}" fill="${INK}"/><text x="${(x+4.5*K).toFixed(1)}" y="${(y+3.4*K).toFixed(1)}" class="ref" style="font-size:${f(10)}px">${n}</text>`}).join('');
const seas=def.seas.map(([n,la,lo])=>{const [x,y]=proj(def,la,lo);return `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" text-anchor="middle" class="sea" style="font-size:${f(10.5)}px;letter-spacing:${f(2.6)}px">${n}</text>`}).join('');
const dots=def.dots.map(([n,x,y])=>`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${f(1.8)}" fill="${LAND}" stroke="${INK}" stroke-width="${f(.8)}"/>`).join('');
const id='m'+def.key;
return `<svg viewBox="${vb.x.toFixed(1)} ${vb.y.toFixed(1)} ${vb.w.toFixed(1)} ${vb.h.toFixed(1)}" role="img" aria-label="Engraved map of ${MAPNAME[def.key]}">
<defs><pattern id="${id}h" width="${f(5)}" height="${f(5)}" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><line x1="0" y1="0" x2="0" y2="${f(5)}" stroke="var(--hatch,#3e6b63)" stroke-width="${f(1.4)}"/></pattern><clipPath id="${id}c"><path id="mclipd" d=""/></clipPath><path id="${id}L" d="${land}"/></defs>
<rect x="${(vb.x-50).toFixed(1)}" y="${(vb.y-50).toFixed(1)}" width="${(vb.w+100).toFixed(1)}" height="${(vb.h+100).toFixed(1)}" fill="${SEA}"/>
<path d="${def.grat}" stroke="${INK}" stroke-width="${f(.5)}" stroke-opacity=".16" fill="none"/>
<g fill="none" stroke-linejoin="round"><use href="#${id}L" stroke="${INK}" stroke-opacity=".13" stroke-width="${f(11)}"/><use href="#${id}L" stroke="${SEA}" stroke-width="${f(9)}"/><use href="#${id}L" stroke="${INK}" stroke-opacity=".2" stroke-width="${f(6)}"/><use href="#${id}L" stroke="${SEA}" stroke-width="${f(4.2)}"/></g>
<use href="#${id}L" fill="${LAND}" fill-rule="evenodd"/>
<g id="mflag" clip-path="url(#${id}c)"></g>
<use href="#${id}L" fill="none" stroke="${INK}" stroke-width="${f(.5)}" stroke-opacity=".5" stroke-dasharray="${f(2)} ${f(1.6)}"/>
<use href="#${id}L" fill="none" stroke="${INK}" stroke-width="${f(.85)}" stroke-linejoin="round" stroke-opacity=".85"/>
${dots}<g>${seas}</g><g>${refs}</g>
<g id="mtruth"></g><g id="mpins"></g></svg>`}
function pinSVG(x,y,col){return `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${MAPK.toFixed(4)})"><path d="${PIN}" fill="${col}" stroke="${INK}" stroke-width="1.6"/><circle cy="-19" r="3.6" fill="${PAPER}" stroke="${INK}" stroke-width="1.2"/></g>`}
function drawPins(){const g=document.getElementById('mpins');if(!g)return;const def=MAPDEF[ROUND[S.i].map];g.innerHTML=S.guess?pinSVG(...proj(def,...S.guess),RED):''}
function regionOf(def,name){prep(def);if(!def.poly[name])return null;return {d:landPath(def,MAPVB||viewOf(def,null),name)}}
// After locking: hatch the pinned country (green if right, red if not), and for a place, show where it really is.
function revealMap(cur,def,country,good){
S.rv=[cur,def,country,good];
if(country){const reg=regionOf(def,country);if(reg){const K=MAPK;$('mclipd').setAttribute('d',reg.d);
$('mflag').innerHTML=`<rect x="-2000" y="-2000" width="5000" height="5000" fill="url(#m${def.key}h)" style="--hatch:${good===false?RED:GREEN}"/><path d="${reg.d}" fill="none" stroke="${good===false?RED:GREEN}" stroke-width="${(2.2*K).toFixed(2)}"/>`}}
if(cur.ll){
const [tx,ty]=proj(def,...cur.ll);let s='';const K=MAPK,vb=MAPVB||{x:0,y:0,w:600,h:def.H};
if(S.guess){const [gx,gy]=proj(def,...S.guess);s+=`<line x1="${gx.toFixed(1)}" y1="${(gy-12*K).toFixed(1)}" x2="${tx.toFixed(1)}" y2="${(ty-12*K).toFixed(1)}" stroke="${INK}" stroke-width="${(1.4*K).toFixed(2)}" stroke-dasharray="${(4*K).toFixed(1)} ${(4*K).toFixed(1)}"/>`}
const lw=(cur.name.length*6.6+18)*K,lh=21*K,lx=Math.min(vb.x+vb.w-lw-4*K,Math.max(vb.x+4*K,tx-lw/2)),ly=Math.max(vb.y+4*K,ty-56*K);
s+=pinSVG(tx,ty,GREEN)+`<rect x="${lx.toFixed(1)}" y="${ly.toFixed(1)}" width="${lw.toFixed(1)}" height="${lh.toFixed(1)}" fill="${PAPER}" stroke="${INK}" stroke-width="${(1*K).toFixed(2)}"/><text x="${(lx+lw/2).toFixed(1)}" y="${(ly+14.5*K).toFixed(1)}" text-anchor="middle" class="tlabel" style="font-size:${(11*K).toFixed(2)}px">${cur.name}</text>`;
$('mtruth').innerHTML=s}}

// ---------- Which country is a pin in? ----------
function inRings(P,x,y){let c=false;for(const r of P)for(let i=0,j=r.length-1;i<r.length;j=i++){const [xi,yi]=r[i],[xj,yj]=r[j];if((yi>y)!==(yj>y)&&x<(xj-xi)*(y-yi)/(yj-yi)+xi)c=!c}return c}
function landAt(def,[lat,lon]){prep(def);const [x,y]=proj(def,lat,lon);for(const n of def.names){const b=GEO[n].b;if(lon<b[0]||lon>b[2]||lat<b[1]||lat>b[3])continue;if(inRings(def.poly[n],x,y))return n}return null}
function segD(px,py,ax,ay,bx,by){const dx=bx-ax,dy=by-ay,l=dx*dx+dy*dy;let t=l?((px-ax)*dx+(py-ay)*dy)/l:0;t=Math.max(0,Math.min(1,t));return Math.hypot(px-ax-t*dx,py-ay-t*dy)}
// A pin in the sea just off a coast counts for that country: within 40 km, or a few screen pixels when zoomed out.
function nearestCountry(def,[lat,lon],kk){prep(def);const [x,y]=proj(def,lat,lon);const km=40*def.sx/111*Math.max(.35,Math.cos(lat*Math.PI/180));const tol=Math.max(km,9*(kk||1));let best=null,bd=tol;
for(const n of def.names){const b=GEO[n].b,[bx0,by0]=proj(def,b[3],b[0]),[bx1,by1]=proj(def,b[1],b[2]);if(x<bx0-bd||x>bx1+bd||y<by0-bd||y>by1+bd)continue;
for(const r of def.poly[n])for(let i=0,j=r.length-1;i<r.length;j=i++){const d=segD(x,y,r[j][0],r[j][1],r[i][0],r[i][1]);if(d<bd){bd=d;best=n}}}
return best}
function countryAt(def,ll,kk){const n=landAt(def,ll)||nearestCountry(def,ll,kk);return n&&!NOT_COUNTRY.has(n)?n:null}
function disputedAt(def,ll){if(DISPUTED_BOXES.some(b=>ll[0]>=b[0]&&ll[0]<=b[1]&&ll[1]>=b[2]&&ll[1]<=b[3]))return true;const n=landAt(def,ll)||nearestCountry(def,ll);return !!n&&DISPUTED_NAMES.includes(n)}
// Used by the bank guard: is this country drawn, and big enough to find, inside this map (or its zoomed view)?
function reachable(def,name,view){const g=GEO[name];if(!g||NOT_COUNTRY.has(name)||DISPUTED_NAMES.includes(name))return false;const L=view?[view[0],view[1]]:def.lon,A=view?[view[2],view[3]]:def.lat;
return g.rings.some(r=>r.some(([lo,la])=>lo>=L[0]&&lo<=L[1]&&la>=A[0]&&la<=A[1]))}
