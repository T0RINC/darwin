// ---------- The voyage: HMS Beagle, 1831 to 1836 ----------
// 21 ports after Plymouth, one for every 25 points; every point moves the ship a little along the real route.
// Longitudes keep running west past the date line, so the track is drawn twice (once shifted by 360°) and wraps.
const VOY=initDef('voyage',{lon:[-180,180],lat:[-60,66],k:1.3,refs:[],seas:[]});
const PORTS=[
{n:'Plymouth',d:'December 1831',ll:[50.3,-4.2]},
{n:'Santiago, Cape Verde',d:'January 1832',ll:[14.9,-23.5],via:[[47,-9],[36,-14],[27,-17.5]]},
{n:'St Paul’s Rocks',d:'February 1832',ll:[0.9,-29.4]},
{n:'Bahia',d:'February 1832',ll:[-13,-38.2],via:[[-3.9,-32.3]]},
{n:'Rio de Janeiro',d:'April 1832',ll:[-23.1,-43.1],via:[[-18,-37.4]]},
{n:'Montevideo',d:'July 1832',ll:[-35,-56],via:[[-30,-47.5],[-35.4,-53.8]]},
{n:'Punta Alta',d:'September 1832',ll:[-39.1,-61.9],via:[[-37.5,-56.6]]},
{n:'Tierra del Fuego',d:'December 1832',ll:[-55.2,-66.6],via:[[-42.5,-61.5],[-48,-64.8],[-53,-65.6]]},
{n:'Port Desire',d:'January 1834',ll:[-47.8,-65.6],via:[[-52.2,-64.8]]},
{n:'Chiloé',d:'June 1834',ll:[-42.5,-74.6],via:[[-50.5,-67.4],[-52.5,-69.2],[-53.6,-70.9],[-53.1,-73],[-52.6,-75.2],[-47.5,-76.2]]},
{n:'Valparaíso',d:'July 1834',ll:[-33,-71.8],via:[[-37,-74.1]]},
{n:'Callao, Peru',d:'July 1835',ll:[-12.1,-77.3],via:[[-25,-71.3],[-18,-72.4]]},
{n:'Galápagos Islands',d:'September 1835',ll:[-0.9,-89.6],via:[[-6,-82]]},
{n:'Tahiti',d:'November 1835',ll:[-17.6,-149.6],via:[[-9,-112],[-15,-133]]},
{n:'Bay of Islands, New Zealand',d:'December 1835',ll:[-35.1,-185.6],via:[[-25,-165],[-32,-179]]},
{n:'Sydney',d:'January 1836',ll:[-33.9,-208.6],via:[[-34.1,-187.5],[-35,-196]]},
{n:'Hobart',d:'February 1836',ll:[-43,-212.4],via:[[-38.5,-209.6],[-41,-211]]},
{n:'King George Sound',d:'March 1836',ll:[-35.2,-242],via:[[-44.2,-213.8],[-40.5,-220],[-36.6,-231]]},
{n:'Cocos (Keeling) Islands',d:'April 1836',ll:[-12.1,-263.1],via:[[-29,-250],[-20,-259]]},
{n:'Mauritius',d:'April 1836',ll:[-20.1,-302.6],via:[[-16.5,-281]]},
{n:'Cape of Good Hope',d:'May 1836',ll:[-34.6,-341.6],via:[[-27.6,-314.5],[-33.2,-326],[-35.3,-336]]},
{n:'Falmouth',d:'October 1836',ll:[50,-365.1],via:[[-28,-355],[-16,-365.7],[-7.9,-374.4],[-13.3,-398.2],[-8,-394.7],[10,-391],[25,-388.5],[38.6,-387.2],[46,-371]]}
];
// The track as one polyline in projected units (x may run below 0), with the distance along it to every port.
const TRACK=(()=>{const pts=[],at=[];let L=0,prev=null;const push=ll=>{const p=[(ll[1]-VOY.lon[0])*VOY.sx,(VOY.lat[1]-ll[0])*VOY.sy];if(prev)L+=Math.hypot(p[0]-prev[0],p[1]-prev[1]);pts.push([p[0],p[1],L]);prev=p};
PORTS.forEach(P=>{(P.via||[]).forEach(push);push(P.ll);at.push(L)});return {pts,at}})();
const wrapX=x=>((x%600)+600)%600;
function trackAt(len){const P=TRACK.pts;let i=1;while(i<P.length-1&&P[i][2]<len)i++;const a=P[i-1],b=P[i],t=b[2]>a[2]?Math.min(1,Math.max(0,(len-a[2])/(b[2]-a[2]))):0;return {x:a[0]+(b[0]-a[0])*t,y:a[1]+(b[1]-a[1])*t,dx:b[0]-a[0]}}
// Score to distance sailed: each 25 points is one leg, and the points inside a leg move the ship part of the way.
const progOf=s=>Math.min(21,Math.max(0,s/PER));
function lenOf(p){const i=Math.floor(p),A=TRACK.at;if(i>=21)return A[21];return A[i]+(A[i+1]-A[i])*(p-i)}
function placeName(hp){hp=Math.max(0,Math.min(21,hp));return PORTS[hp].n}

// Small engraved vignettes, unlocked as the ship reaches each port. Drawn at about 30 units wide, in ink.
const VIG=[
{at:3,ll:[-6,-47],t:'butterfly',cap:''},
{at:5,ll:[-31,-24],t:'whale',cap:''},
{at:6,ll:[-26,-64],t:'sloth',cap:'Megatherium'},
{at:8,ll:[-48,-58],t:'rhea',cap:''},
{at:10,ll:[-17,-71],t:'condor',cap:''},
{at:12,ll:[9,-103],t:'tortoise',cap:'Giant tortoise'},
{at:13,ll:[-27,-149],t:'palm',cap:''},
{at:15,ll:[-25,135],t:'platypus',cap:'Platypus'},
{at:18,ll:[-3,90],t:'atoll',cap:'Coral atoll'},
{at:21,ll:[-46,-120],t:'serpent',cap:'Here be serpents'}
];
const VIGSVG={
butterfly:'<path d="M0 0C-4 -10 -15 -12 -14 -3C-13 3 -5 2 0 0C-5 4 -11 9 -7 12C-3 14 -1 6 0 0C1 6 3 14 7 12C11 9 5 4 0 0C5 2 13 3 14 -3C15 -12 4 -10 0 0Z" fill="var(--ochre)" fill-opacity=".55"/><path d="M0 -3V8M0 -3L-3 -9M0 -3L3 -9"/>',
whale:'<path d="M-18 2C-14 -6 2 -8 10 -3C13 -1 15 -3 17 -6C17 -2 16 1 13 3C16 4 18 6 18 8C14 6 12 5 10 5C2 9 -12 9 -18 2Z" fill="var(--sea2)"/><path d="M-12 -2C-11 -9 -13 -13 -15 -15M-12 -2C-11 -10 -8 -13 -6 -14"/><circle cx="-11" cy="1" r=".8" fill="currentColor"/>',
sloth:'<path d="M-16 10C-17 2 -12 -6 -3 -7C4 -8 10 -6 13 -2C15 0 17 0 18 2C16 4 13 4 12 3L11 10M-16 10H-12V3M-6 10V2M6 10V2" fill="var(--ochre)" fill-opacity=".35"/><path d="M-12 -2C-8 -1 -4 -1 0 -2M-10 1C-6 2 -2 2 2 1M-8 4C-4 5 0 5 4 4"/>',
rhea:'<path d="M-6 0C-10 -4 -6 -10 2 -9C8 -8 10 -4 8 0C6 4 -2 5 -6 0Z" fill="var(--ochre)" fill-opacity=".35"/><path d="M6 -6C9 -12 9 -18 11 -20L14 -19M11 -20L10 -17M0 3L-2 12L-4 12M3 3L4 12L6 12"/>',
condor:'<path d="M0 0C-6 -5 -14 -6 -22 -3C-16 -2 -12 1 -8 1C-12 2 -14 4 -15 6C-9 4 -4 3 0 2C4 3 9 4 15 6C14 4 12 2 8 1C12 1 16 -2 22 -3C14 -6 6 -5 0 0Z" fill="currentColor" fill-opacity=".75"/><path d="M0 0L2 -3L4 -2"/>',
tortoise:'<path d="M-15 4C-15 -6 -7 -11 0 -11C7 -11 15 -6 15 4Z" fill="var(--ochre)" fill-opacity=".4"/><path d="M-8 4L-7 -4L0 -8L7 -4L8 4M-7 -4H7M0 -8V4M-15 4H15M15 1C18 -2 21 -4 23 -3C24 -1 21 1 18 1M-11 4V8M-4 4V8M4 4V8M11 4V8"/>',
palm:'<path d="M0 12C1 4 2 -2 0 -8"/><path d="M0 -8C-4 -12 -10 -11 -13 -7C-8 -9 -4 -8 0 -8C-2 -13 -1 -17 3 -19C1 -15 1 -11 0 -8C4 -12 10 -12 13 -9C8 -9 3 -8 0 -8C4 -8 9 -5 10 -1C6 -4 3 -6 0 -8Z" fill="var(--green)" fill-opacity=".45"/><path d="M-14 12H14" stroke-dasharray="2 2"/>',
platypus:'<path d="M-12 0C-12 -5 -4 -7 4 -6C10 -5 12 -2 12 1C12 4 6 6 -2 6C-8 6 -12 4 -12 0Z" fill="var(--ochre)" fill-opacity=".4"/><path d="M12 -2C15 -3 19 -3 20 -1C19 1 15 1 12 1M-12 0C-16 -1 -19 1 -20 4C-17 4 -14 3 -12 2M-6 6L-8 9M4 6L6 9"/><circle cx="10" cy="-2.5" r=".8" fill="currentColor"/>',
atoll:'<ellipse cx="0" cy="0" rx="16" ry="8" fill="var(--sea2)" stroke-width="3.2" stroke="var(--ochre)" stroke-opacity=".55"/><ellipse cx="0" cy="0" rx="16" ry="8"/><ellipse cx="0" cy="0" rx="11.5" ry="4.8" stroke-dasharray="1.6 1.6"/><path d="M10 -6C10 -9 11 -12 12 -13M12 -13C10 -14 8 -13 7 -12M12 -13C14 -14 16 -13 17 -11"/>',
serpent:'<path d="M-24 4C-20 -4 -14 -4 -11 3C-8 10 -2 10 1 3C4 -4 10 -4 13 3C15 7 18 8 21 5C23 3 25 -2 22 -5C20 -7 17 -6 16 -4" fill="none" stroke-width="3.4" stroke="var(--green)" stroke-opacity=".5"/><path d="M-24 4C-20 -4 -14 -4 -11 3C-8 10 -2 10 1 3C4 -4 10 -4 13 3C15 7 18 8 21 5C23 3 25 -2 22 -5C20 -7 17 -6 16 -4"/><path d="M22 -5L26 -7M23 -3L27 -2"/><circle cx="20" cy="-4" r=".9" fill="currentColor"/><path d="M-28 8C-25 9 -22 8 -20 6M-6 11C-3 12 0 11 2 9M8 11C11 12 14 11 16 9" stroke-opacity=".5"/>'
};
function vigAt(v){const [x,y]=[(v.ll[1]-VOY.lon[0])*VOY.sx,(VOY.lat[1]-v.ll[0])*VOY.sy];return [wrapX(x),y]}
// A two-masted brig, in ink, facing right; flipped when sailing west.
const SHIP='<path d="M-11 0H11L8 4H-8Z" fill="currentColor"/><path d="M-3 0V-17M5 0V-14" stroke-width="1.1"/><path d="M-3 -16C-7 -12 -7 -7 -3 -3Z M-3 -16C1 -12 1 -7 -3 -3Z M5 -13C2 -10 2 -6 5 -3Z M5 -13C8 -10 8 -6 5 -3Z" fill="var(--paper)" stroke-width=".9"/><path d="M11 0L16 -6" stroke-width=".9"/><path d="M-3 -17L-1 -18L-3 -19" fill="var(--red)" stroke="none"/>';
let VOY_LAST=0,VOY_LAND=null;
function shipT(len){const p=trackAt(len),dir=p.dx<0?-1:1;return `translate(${wrapX(p.x).toFixed(1)} ${p.y.toFixed(1)}) scale(${dir} 1)`}
function trackPath(fromLen,toLen){const P=TRACK.pts;let s='';const pts=[];for(const p of P)if(p[2]>fromLen&&p[2]<toLen)pts.push(p);const a=trackAt(fromLen),b=trackAt(toLen);const all=[[a.x,a.y],...pts.map(p=>[p[0],p[1]]),[b.x,b.y]];
for(const off of [0,600,1200]){s+='M'+all.map(([x,y])=>(x+off).toFixed(1)+' '+y.toFixed(1)).join('L')}return s}
function drawVoyage(hp,el,len){
el=el||$('climb');if(len==null)len=lenOf(hp);hp=Math.max(0,Math.min(21,hp));
if(!VOY_LAND)VOY_LAND=landPath(VOY,{x:0,y:0,w:600,h:VOY.H});prep(VOY);
const H=VOY.H,TOP=34,TOT=H+TOP+58;
const ports=PORTS.map((P,i)=>{if(!i)return '';const x=wrapX((P.ll[1]-VOY.lon[0])*VOY.sx),y=(VOY.lat[1]-P.ll[0])*VOY.sy;const on=i<=hp;return `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${on?2.2:1.7}" fill="${on?'currentColor':'var(--paper)'}" stroke="currentColor" stroke-width=".8" ${on?'':'stroke-opacity=".45"'}/>`}).join('');
const vig=VIG.filter(v=>hp>=v.at).map(v=>{const [x,y]=vigAt(v);const fresh=v.at>VOY_LAST;return `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(.82)"><g class="${fresh?'pop':''}"><g fill="none" stroke="currentColor" stroke-width="1" stroke-linecap="round" stroke-linejoin="round">${VIGSVG[v.t]}</g>${v.cap?`<text y="${v.t==='condor'?14:20}" text-anchor="middle" class="vcap">${v.cap}</text>`:''}</g></g>`}).join('');
const [hx,hy]=[(PORTS[0].ll[1]-VOY.lon[0])*VOY.sx,(VOY.lat[1]-PORTS[0].ll[0])*VOY.sy];
const done=hp>=21,P=PORTS[hp];
el.innerHTML=`<svg viewBox="0 ${-TOP} 600 ${TOT}" role="img" aria-label="The voyage of the Beagle: ${done?'home at Falmouth':'at '+P.n}" style="color:var(--ink)">
<defs><clipPath id="vclip"><rect x="0" y="0" width="600" height="${H}"/></clipPath></defs>
<rect x="0" y="${-TOP}" width="600" height="${TOT}" fill="var(--paper)"/>
<g clip-path="url(#vclip)"><rect width="600" height="${H}" fill="var(--sea)"/>
<path d="${VOY.grat}" stroke="currentColor" stroke-width=".4" stroke-opacity=".16" fill="none"/>
<g fill="none"><path d="${VOY_LAND}" stroke="currentColor" stroke-opacity=".12" stroke-width="6"/><path d="${VOY_LAND}" stroke="var(--sea)" stroke-width="4.6"/></g>
<path d="${VOY_LAND}" fill="var(--land)" stroke="currentColor" stroke-width=".55" stroke-opacity=".8" fill-rule="evenodd"/>
<path d="${trackPath(0,TRACK.at[21])}" fill="none" stroke="currentColor" stroke-width=".9" stroke-opacity=".38" stroke-dasharray="1.2 2.6" stroke-linecap="round"/>
<path class="vdone" d="${trackPath(0,len)}" fill="none" stroke="var(--red)" stroke-width="1.5" stroke-dasharray="5 2.4"/>
${ports}<circle cx="${hx.toFixed(1)}" cy="${hy.toFixed(1)}" r="3" fill="var(--red)" stroke="currentColor" stroke-width=".8"/>
${vig}
<g class="ship" transform="${shipT(len)}" style="color:var(--ink)" stroke="currentColor">${SHIP}</g></g>
<rect x=".5" y=".5" width="599" height="${H-1}" fill="none" stroke="currentColor" stroke-width="1"/><rect x="-3" y="-3" width="606" height="${H+6}" fill="none" stroke="currentColor" stroke-width=".5" transform="translate(0 0)" style="display:none"/>
<text x="300" y="-19" text-anchor="middle" class="vtitle">The Voyage of H.M.S. Beagle</text>
<text x="300" y="-6" text-anchor="middle" class="vsub">1831 · Round the World · 1836</text>
<g transform="translate(552 ${H-36})" stroke="currentColor" fill="none" stroke-width=".8"><circle r="17" fill="var(--paper)" fill-opacity=".8"/><circle r="13" stroke-opacity=".5"/><path d="M0 -16L3 0L0 16L-3 0Z" fill="var(--paper)"/><path d="M0 -16L3 0L-3 0Z" fill="currentColor"/><path d="M-16 0L0 2.4L16 0L0 -2.4Z" stroke-opacity=".7"/><text y="-20" text-anchor="middle" class="vn" stroke="none" fill="currentColor">N</text></g>
<line x1="0" y1="${H+10}" x2="600" y2="${H+10}" stroke="currentColor" stroke-width=".5" stroke-opacity=".4"/>
<g class="vflg"><text x="18" y="${H+33}" class="vport">${done?'Home to Falmouth':P.n}</text><text x="18" y="${H+49}" class="vdate">${P.d}${done?' · the voyage is complete':hp?` · port ${hp} of 21`:' · weighing anchor'}</text></g>
<text x="582" y="${H+33}" text-anchor="end" class="vport">${done?'21':hp} / 21</text><text x="582" y="${H+49}" text-anchor="end" class="vdate">ports of call</text>
</svg>`;
VOY_LAST=hp}
function climbFor(s,el){drawVoyage(hpOf(s),el,lenOf(progOf(s)))}
// Between rounds: sail the ship on from the old spot to the new one, unlocking ports and vignettes on the way. Tap to skip.
let ANIM_ID=0;
function animateVoyage(el,fromS,toS,done){
const id=++ANIM_ID,reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
const from=hpOf(fromS),to=hpOf(toS),l0=lenOf(progOf(fromS)),l1=lenOf(progOf(toS));
const dur=reduce||l1<=l0?0:Math.min(2600,800+520*(progOf(toS)-progOf(fromS)));
let cur=from;VOY_LAST=from;drawVoyage(from,el,l0);
const t0=performance.now();let fin=false;
const finish=()=>{if(fin||id!==ANIM_ID)return;fin=true;el.onclick=null;VOY_LAST=cur;drawVoyage(to,el,l1);done&&done()};
el.onclick=finish;
const step=now=>{if(fin||id!==ANIM_ID)return;const t=dur?Math.min(1,(now-t0)/dur):1,e=t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2,len=l0+(l1-l0)*e;
let k=cur;while(k<to&&TRACK.at[k+1]<=len+.01)k++;
if(k!==cur){VOY_LAST=cur;drawVoyage(k,el,len);cur=k}
const g=el.querySelector('.ship');if(g)g.setAttribute('transform',shipT(len));const d=el.querySelector('.vdone');if(d)d.setAttribute('d',trackPath(0,len));
if(t<1)requestAnimationFrame(step);else finish()};
requestAnimationFrame(step)}
