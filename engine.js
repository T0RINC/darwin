// ---------- Darwin engine (rules from Huez and Geoly) ----------
const $=id=>document.getElementById(id);
const pad=n=>String(n).padStart(2,'0');
const NOW=new Date();
const TODAY=`${NOW.getFullYear()}-${pad(NOW.getMonth()+1)}-${pad(NOW.getDate())}`;
const XMAS=TODAY.slice(5)>='12-21'||TODAY.slice(5)<='01-01'||/[?&]xmas\b/.test(location.search),XMAS_DAY=d=>d.slice(5)==='12-25';
if(XMAS)document.documentElement.classList.add('xmas');
const EPOCH=Date.UTC(2026,11,18); // Stage 1 is the launch day; one stage a day
const dayIdx=ds=>{const [y,m,d]=ds.split('-').map(Number);return Math.round((Date.UTC(y,m-1,d)-EPOCH)/864e5)};
const dateOf=i=>{const t=new Date(EPOCH+i*864e5);return `${t.getUTCFullYear()}-${pad(t.getUTCMonth()+1)}-${pad(t.getUTCDate())}`};
const labelOf=ds=>{const [y,m,d]=ds.split('-').map(Number);return new Date(Date.UTC(y,m-1,d)).toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short',timeZone:'UTC'})};
const PER=25,TIME=30;
const INK='#2a2119',PAPER='#f4ecd9',SEA='#e4e5d6',LAND='#eadcbc',RED='#9b3423',GREEN='#3f6b5c';
const TODAY_N=Math.max(0,dayIdx(TODAY));
const SEED=JSON.parse(document.getElementById('seed').textContent);

// ---------- Bank: prompts, map rounds and mysteries. Published stages are frozen by question text. ----------
const TEXT=SEED.prompts.map(p=>({q:p.q,themes:p.themes||[],a:p.a}));
const MAPQS=SEED.maps.map(m=>({map:m.map,q:m.q,ll:m.ll||null,name:m.name||null,countries:m.countries||null,view:m.view||null,themes:m.themes||[]}));
const MYSTERIES=SEED.mysteries.map(r=>({name:r.name,al:r.al||[],kind:r.kind||'',clues:r.clues}));
const FROZEN=SEED.frozen||[];
const TOUGH=q=>q.themes.includes('tough');
// Variety and balance rules for every stage from Stage 4 on (Stages 1–3 were set before them):
// no theme twice; at most 2 animal prompts (mammals, birds, reptiles, fish, invertebrates); at most 1 hard prompt
// (tagged 'tough', or even its easiest answer scores 20+); at least 1 plants or fungi prompt; at least 1 prompt that is
// neither animals nor plants. The map round avoids the stage's themes and the previous stage's map, and is not about
// animals when the stage already has 2 animal prompts. Stages after the frozen ones are dealt from unused questions in bank order.
const ZOO=new Set(['mammals','birds','reptiles','fish','invertebrates']),PLANTS=new Set(['plants','fungi']);
function themeSet(q){return new Set(q.themes.filter(t=>t!=='tough'))}
const isZoo=q=>[...themeSet(q)].some(t=>ZOO.has(t)),isPlant=q=>[...themeSet(q)].some(t=>PLANTS.has(t));
const HARD=q=>TOUGH(q)||(!!q.a&&Math.min(...q.a.map(a=>a.p))>=20);
function stageOK(ps,m){const th=ps.flatMap(q=>[...themeSet(q)]);const out=[];
if(th.some((t,j)=>th.indexOf(t)!==j))out.push('repeats a theme');
if(ps.filter(isZoo).length>2)out.push('more than 2 animal prompts');
if(ps.filter(HARD).length>1)out.push('more than 1 hard prompt');
if(!ps.some(isPlant))out.push('no plants or fungi prompt');
if(!ps.some(q=>!isZoo(q)&&!isPlant(q)))out.push('no prompt beyond animals and plants');
if(m&&ps.filter(isZoo).length>=2&&isZoo(m))out.push('animal map round in a stage with 2 animal prompts');
return out}
const SCHEDULE=(()=>{
const byQ=new Map([...TEXT,...MAPQS].map(q=>[q.q,q])),byM=new Map(MYSTERIES.map(r=>[r.name,r]));
const days=FROZEN.map(([qs,r])=>({round:qs.map(t=>byQ.get(t)),rider:byM.get(r)}));
const usedQ=new Set(FROZEN.flatMap(f=>f[0])),usedM=new Set(FROZEN.map(f=>f[1]));
const pool=TEXT.filter(q=>!usedQ.has(q.q)),maps=MAPQS.filter(q=>!usedQ.has(q.q));
const myst=[...MYSTERIES.filter(r=>!usedM.has(r.name)),...MYSTERIES];
let prevMap=days.length?(days[days.length-1].round.find(q=>q&&q.map)||{}).map:null,mi0=0;
while(pool.length>=5&&maps.length){
const picks=[];
const ok=q=>{const used=new Set(picks.flatMap(x=>[...themeSet(x)]));return ![...themeSet(q)].some(t=>used.has(t))&&!(isZoo(q)&&picks.filter(isZoo).length>=2)&&!(HARD(q)&&picks.some(HARD))};
const take=f=>{const k=pool.findIndex(q=>f(q)&&ok(q));if(k>=0)picks.push(pool.splice(k,1)[0]);return k>=0};
take(isPlant);take(q=>!isZoo(q)&&!isPlant(q));while(picks.length<5&&take(()=>true));
// A stage that can't keep the rules waits for new questions: its picks go back to the pool.
if(picks.length<5||stageOK(picks).length){pool.unshift(...picks);break}
const used=new Set(picks.flatMap(x=>[...themeSet(x)])),z=picks.filter(isZoo).length;
const mi=maps.findIndex(m=>![...themeSet(m)].some(t=>used.has(t))&&m.map!==prevMap&&!(z>=2&&isZoo(m)));
if(mi<0){pool.unshift(...picks);break}
const m=maps.splice(mi,1)[0];prevMap=m.map;
days.push({round:[...picks,m],rider:myst[mi0++%myst.length]})}
return days})();
function stageFor(ds){const n=Math.max(0,dayIdx(ds)),d=SCHEDULE.length?SCHEDULE[n%SCHEDULE.length]:{round:[],rider:null};return {n,round:d.round,rider:d.rider}}
let ROUND,RIDER,STAGE_DAY,STAGE_N,MAPVB=null;
function setStage(ds){const s=stageFor(ds);ROUND=s.round;RIDER=s.rider;STAGE_DAY=ds;STAGE_N=s.n}

// ---------- Matching ----------
const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[łŁ]/g,'l').replace(/æ/g,'ae').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
// Every alias maps to one canonical answer: common and scientific names (orca, killer whale, Orcinus orca) score the same.
const keys=a=>[a.n,...(a.al||[])].map(norm);
const find=(list,n)=>list.find(a=>keys(a).includes(n));
function lev(a,b){const m=a.length,n=b.length;let p=Array.from({length:n+1},(_,j)=>j);for(let i=1;i<=m;i++){const c=[i];for(let j=1;j<=n;j++)c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));p=c}return p[n]}
function cands(list,n){
if(n.length<3)return[];
const out=[];
for(const a of list){let bd=1e9;
for(const k of keys(a))for(const s of new Set([k,...k.split(' ').filter(w=>w.length>=4)])){if(s.length<3)continue;const d=lev(n,s),tol=Math.max(1,Math.floor(s.length/3));if(d<=tol&&d<bd)bd=d}
if(bd<1e9)out.push([bd,a])}
return out.sort((x,y)=>x[0]-y[0]).slice(0,3).map(x=>x[1])}
const TIERS=[[0,'Missed','⚫'],[10,'Common','⚪'],[30,'Uncommon','🟢'],[50,'Rare','🔵'],[80,'Very rare','🟣'],[100,'Holotype','🟡']];
const tierOf=p=>p<=0?TIERS[0]:TIERS.find((t,i)=>i>0&&p<=t[0])||TIERS[5];
function hav(a,b){const t=x=>x*Math.PI/180;const dl=t(b[0]-a[0]),dn=t(b[1]-a[1]);const q=Math.sin(dl/2)**2+Math.cos(t(a[0]))*Math.cos(t(b[0]))*Math.sin(dn/2)**2;return 2*6371*Math.asin(Math.sqrt(q))}
const hpOf=s=>Math.min(21,Math.floor(s/PER));

// ---------- The voyage in place of the answer box ----------
function showVoyageHere(){
const to=S.score,from=S.prevScore==null?to:Math.min(S.prevScore,to);
$('climbwrap').hidden=false;$('climbcard').hidden=true;
animateVoyage($('climbanim'),from,to,()=>climbFor(to,$('climbanim')))}
function hideVoyageHere(){ANIM_ID++;$('climbwrap').hidden=true;$('climbanim').innerHTML='';$('climbcard').hidden=false;if(S&&S.mode&&S.mode!=='done'&&!S.bonus)climbFor(S.score||0)}

// ---------- Game flow ----------
let S={};
const fresh=()=>({mode:'prompt',i:0,score:0,log:[],k:0,mys:null,wrong:[]});
const keyFor=ds=>'darwin:'+ds;
const saved=ds=>{try{return JSON.parse(localStorage.getItem(keyFor(ds)))}catch(e){return null}};
const save=v=>{try{localStorage.setItem(keyFor(v.day),JSON.stringify(v))}catch(e){}};
function show(id){['home','play','result'].forEach(s=>$(s).hidden=s!==id);if(id!=='play')hideVoyageHere();$('archive').hidden=$('bonus').hidden=id==='play'}
function renderPast(){
const rows=[];
for(let n=TODAY_N-1;n>=0;n--){const ds=dateOf(n),v=saved(ds);
rows.push(`<li><span class="d">Stage ${n+1}<small>${labelOf(ds)}</small></span>${v?`<span class="muted">${v.score} pts · ${placeName(v.hp)}</span><button class="ghost" data-day="${ds}">Answers</button>`:`<button data-day="${ds}">Set sail</button>`}</li>`)}
$('past').innerHTML=rows.join('')||'<li class="muted">No past stages yet.</li>';
$('past').querySelectorAll('button').forEach(b=>b.onclick=()=>openStage(b.dataset.day))}
// ---------- Streak: days in a row you've played that day's stage (catching up on old stages doesn't count) ----------
function onDay(n){const ds=dateOf(n),v=saved(ds);return !!v&&(!v.on||v.on===ds)}
function streak(){let n=onDay(TODAY_N)?TODAY_N:TODAY_N-1,c=0;while(n>=0&&onDay(n)){c++;n--}let best=0,run=0;for(let i=0;i<=TODAY_N;i++){run=onDay(i)?run+1:0;best=Math.max(best,run)}return {cur:c,best,today:onDay(TODAY_N)}}
function streakLine(){const s=streak();if(!s.cur)return s.best>1?`Best streak: ${s.best} days`:'';const d=s.cur===1?'1 day':`${s.cur} days`;
return s.today?`🔥 ${d} in a row${s.best>s.cur?` · best ${s.best}`:''}`:`🔥 ${d} in a row. Play today’s stage to keep it going.`}
function home(){
setStage(TODAY);show('home');
$('hdrStage').innerHTML=`Stage ${TODAY_N+1}<br>${labelOf(TODAY)}`;
$('homeLabel').textContent=XMAS_DAY(TODAY)?`Christmas Day · Stage ${TODAY_N+1} 🎄`:`Today · Stage ${TODAY_N+1}`;
const v=saved(TODAY);
$('homemsg').textContent=v?`You’ve played today’s stage: ${v.score} points, as far as ${placeName(v.hp)}.`:'';
$('start').textContent=v?'See your stage':'Set sail';
$('streak').textContent=streakLine();
climbFor(v?v.score:0);
renderPast();bonusBest();
$('homelb').hidden=!API_ON;if(API_ON)loadBoard(TODAY_N+1,'homeboard',5);$('giveup').textContent='Give up';
try{window.scrollTo(0,0)}catch(e){}}
function openStage(ds){setStage(ds);const v=saved(ds);if(v)showResult(v);else{S=fresh();S.day=ds;nextPrompt()}try{window.scrollTo(0,0)}catch(e){}}

function nextPrompt(){
if(S.i>=ROUND.length){if(S.bonus)return finishBonus();startMystery(0);return}
const cur=ROUND[S.i];
Object.assign(S,{mode:'prompt',t:TIME,ended:false,guess:null,mapClimb:false});hideVoyageHere();
show('play');
$('pnum').innerHTML=`${pad(S.i+1)}<span> / ${pad(ROUND.length+(S.bonus?0:1))}</span>`;
$('pkind').textContent=S.bonus?`Off the chart · ${MAPNAME[cur.map]}`:cur.map?`Map round · ${MAPNAME[cur.map]}`:(STAGE_DAY===TODAY?'Prompt':`Stage ${STAGE_N+1} · prompt`);
$('barwrap').hidden=false;$('prompt').textContent=cur.q;$('fb').innerHTML='';
$('clues').hidden=true;$('wrong').innerHTML='';$('giveup').hidden=true;$('next').hidden=true;
$('mapwrap').hidden=!cur.map;$('answerrow').hidden=!!cur.map;
if(cur.map){const def=MAPDEF[cur.map];MAPVB=viewOf(def,cur.view);MAPBASE={...MAPVB};S.rv=null;$('mapbox').innerHTML=mapSVG(def,MAPVB);$('lockpin').disabled=true;initZoom();setTouch()}
else{$('ans').disabled=false;$('go').disabled=false;$('ans').value='';$('ans').placeholder='Your one answer';try{$('ans').focus({preventScroll:true})}catch(e){}}
tickUI();clearInterval(S.tid);S.tid=setInterval(tick,100)}
function tickUI(){$('tbar').style.width=Math.max(0,S.t/TIME*100)+'%';$('ptimer').textContent=Math.ceil(Math.max(0,S.t))+'s'}
function tick(){S.t-=.1;tickUI();if(S.t<=0){clearInterval(S.tid);timeUp()}}
function timeUp(){
if(S.ended)return;const cur=ROUND[S.i];
if(cur.map&&S.guess)return finishMap();
lock({qi:S.i,a:cur.map?'No pin':'No answer',p:0},`<span class="tier">Out of time</span>`);
if(cur.map)revealMap(cur,MAPDEF[cur.map],null)}
function lock(entry,html){
S.ended=true;clearInterval(S.tid);
S.prevScore=S.score;S.log.push(entry);S.score+=entry.p;
$('fb').innerHTML=html;
$('ans').disabled=true;$('go').disabled=true;$('lockpin').disabled=true;
$('next').hidden=false;$('next').textContent=S.i>=ROUND.length-1?(S.bonus?'See your score →':'Mystery round →'):'Next →';
if(!S.bonus&&!ROUND[S.i].map){$('answerrow').hidden=true;showVoyageHere()}}
// During play only the score shows. Every answer comes out on the results card.
function lockText(a,typed){
const t=tierOf(a.p);
const as=typed&&norm(typed)!==norm(a.n)?` <span class="muted">(counted as ${a.n})</span>`:'';
lock({qi:S.i,a:a.n,p:a.p},`<span class="tier">${t[2]} ${t[1]}</span> · ${a.n} · +${a.p}${as}`)}
function submitText(){
if(S.ended)return;const cur=ROUND[S.i];
const raw=$('ans').value,n=norm(raw);if(!n)return;
const m=find(cur.a,n);if(m)return lockText(m,raw);
const c=cands(cur.a,n);
if(c.length){
$('fb').innerHTML='Did you mean…<div class="picks">'+c.map((a,i)=>`<button data-i="${i}">${a.n}</button>`).join('')+'</div>';
$('fb').querySelectorAll('.picks button').forEach(b=>b.onclick=()=>lockText(c[+b.dataset.i],null));
}else $('fb').textContent='Not on the list. Your answer is still open.';
$('ans').select()}

// ---------- Map zoom: pinch or scroll to zoom, drag to pan when zoomed, buttons for + / − / reset ----------
let MAPBASE=null,ZT=0;
const curMapDef=()=>{const c=ROUND&&ROUND[S.i];return c&&c.map?MAPDEF[c.map]:null};
function mapRender(){const def=curMapDef();if(!def||!MAPVB)return;$('mapbox').innerHTML=mapSVG(def,MAPVB);drawPins();if(S.rv)revealMap(...S.rv);setTouch()}
function setTouch(){const svg=$('mapbox').querySelector('svg');if(svg&&MAPBASE)svg.style.touchAction=MAPVB.w<MAPBASE.w-0.5?'none':'pan-y'}
function clampVB(){const def=curMapDef();if(!def)return;const v=MAPVB,b=MAPBASE;
const ex0=Math.min(0,b.x),ex1=Math.max(600,b.x+b.w),ey0=Math.min(0,b.y),ey1=Math.max(def.H,b.y+b.h);
v.x=v.w>=ex1-ex0?(ex0+ex1-v.w)/2:Math.min(Math.max(v.x,ex0),ex1-v.w);
v.y=v.h>=ey1-ey0?(ey0+ey1-v.h)/2:Math.min(Math.max(v.y,ey0),ey1-v.h)}
function zoomTo(cx,cy,f){const def=curMapDef();if(!def||!MAPVB)return;const a=MAPBASE.h/MAPBASE.w;
const w=Math.min(Math.max(MAPVB.w/f,MAPBASE.w/10),Math.max(MAPBASE.w,600)),h=w*a;
MAPVB={x:cx-(cx-MAPVB.x)*w/MAPVB.w,y:cy-(cy-MAPVB.y)*h/MAPVB.h,w,h};clampVB()}
function applyVB(live){const svg=$('mapbox').querySelector('svg');if(svg)svg.setAttribute('viewBox',`${MAPVB.x} ${MAPVB.y} ${MAPVB.w} ${MAPVB.h}`);setTouch();clearTimeout(ZT);ZT=setTimeout(mapRender,live?160:0)}
function toMap(e){const svg=$('mapbox').querySelector('svg'),r=svg.getBoundingClientRect();return [MAPVB.x+(e.clientX-r.left)/r.width*MAPVB.w,MAPVB.y+(e.clientY-r.top)/r.height*MAPVB.h]}
function zoomBtn(f){if(!MAPVB)return;if(f===0)MAPVB={...MAPBASE};else zoomTo(MAPVB.x+MAPVB.w/2,MAPVB.y+MAPVB.h/2,f);applyVB(false)}
function initZoom(){const box=$('mapbox');if(box.dataset.z)return;box.dataset.z='1';
const P=new Map();let moved=false,last=null,pd=0;
box.addEventListener('pointerdown',e=>{if(!curMapDef())return;P.set(e.pointerId,{x:e.clientX,y:e.clientY});
if(P.size===1){moved=false;last={x:e.clientX,y:e.clientY}}else{moved=true;const [a,b]=[...P.values()];pd=Math.hypot(a.x-b.x,a.y-b.y)}});
box.addEventListener('pointermove',e=>{if(!P.has(e.pointerId)||!box.querySelector('svg'))return;P.set(e.pointerId,{x:e.clientX,y:e.clientY});
if(P.size>=2){const [a,b]=[...P.values()],d=Math.hypot(a.x-b.x,a.y-b.y);if(pd>0&&d>0){const [cx,cy]=toMap({clientX:(a.x+b.x)/2,clientY:(a.y+b.y)/2});zoomTo(cx,cy,d/pd);applyVB(true)}pd=d;return}
if(!last)return;const dx=e.clientX-last.x,dy=e.clientY-last.y;if(!moved&&Math.hypot(dx,dy)<7)return;moved=true;
if(MAPVB.w>=MAPBASE.w-0.5)return;const r=box.querySelector('svg').getBoundingClientRect();
MAPVB.x-=dx/r.width*MAPVB.w;MAPVB.y-=dy/r.height*MAPVB.h;clampVB();last={x:e.clientX,y:e.clientY};applyVB(true)});
const end=e=>{const tap=e.type==='pointerup'&&P.size===1&&!moved&&P.has(e.pointerId);P.delete(e.pointerId);
if(P.size===1){const v=[...P.values()][0];last={x:v.x,y:v.y}}if(tap)onMapTap(e)};
box.addEventListener('pointerup',end);box.addEventListener('pointercancel',end);
box.addEventListener('wheel',e=>{if(!curMapDef()||!MAPVB)return;e.preventDefault();const [cx,cy]=toMap(e);zoomTo(cx,cy,Math.exp(-e.deltaY*0.0015));applyVB(true)},{passive:false});
$('zin').onclick=()=>zoomBtn(1.6);$('zout').onclick=()=>zoomBtn(1/1.6);$('zreset').onclick=()=>zoomBtn(0)}
function onMapTap(e){if(S.ended)return;const def=MAPDEF[ROUND[S.i].map];const [x,y]=toMap(e);S.guess=unproj(def,x,y);S.gk=MAPK;drawPins();$('lockpin').disabled=false}
function finishMap(){
if(S.ended||!S.guess)return;const cur=ROUND[S.i],def=MAPDEF[cur.map];
const dz=disputedAt(def,S.guess),c=dz?null:countryAt(def,S.guess,S.gk);
if(cur.countries){
if(dz){lock({qi:S.i,a:'Pinned a spot that doesn’t count',p:0},`<span class="tier">${tierOf(0)[2]} ${tierOf(0)[1]}</span> · That spot doesn’t count in this round · +0`);return revealMap(cur,def,null)}
const p=c&&cur.countries[c]!=null?cur.countries[c]:0;const t=tierOf(p);
lock({qi:S.i,a:c?`Pinned ${c}`:'Pinned the open sea',p,c},`<span class="tier">${t[2]} ${t[1]}</span> · ${c?(p?c:`${c}, not one of them`):'That’s open sea'} · +${p}`);
return revealMap(cur,def,c,p>0)}
// Score falls away smoothly with distance; landing in the right country adds 5.
const d=Math.round(hav(S.guess,cur.ll)),tc=countryAt(def,cur.ll,1);
const same=!dz&&tc&&c===tc;
const p=Math.round(80*Math.exp(-d/def.D)/5)*5+(same?5:0);const t=tierOf(p);
lock({qi:S.i,a:`${d.toLocaleString('en-GB')} km off`,p},`<span class="tier">${t[2]} ${t[1]}</span> · ${d.toLocaleString('en-GB')} km off · +${same?p-5:p}${same?' (+5 right country)':''}`);
revealMap(cur,def,same?tc:null,true)}

function startMystery(k){
Object.assign(S,{mode:'mystery',k:k||0,ended:false});clearInterval(S.tid);hideVoyageHere();
if(!RIDER){finishMystery(false);return}
show('play');
$('pnum').innerHTML=`${pad(ROUND.length+1)}<span> / ${pad(ROUND.length+1)}</span>`;
$('pkind').textContent=RIDER.kind?`Mystery ${RIDER.kind}`:'Mystery';$('ptimer').textContent='';$('barwrap').hidden=true;
$('prompt').textContent=`Who or what is it? Each wrong guess reveals another clue, hardest first.`;
$('mapwrap').hidden=true;$('answerrow').hidden=false;$('fb').innerHTML='';
$('ans').disabled=false;$('go').disabled=false;$('ans').value='';$('ans').placeholder='Name it';
$('next').hidden=true;$('giveup').hidden=false;
S.wrong=S.wrong||[];renderClues();try{$('ans').focus({preventScroll:true})}catch(e){}}
function renderClues(){$('clues').hidden=false;$('clues').innerHTML=RIDER.clues.slice(0,S.k+1).map(c=>`<li>${c}</li>`).join('');$('wrong').innerHTML=(S.wrong||[]).map(w=>`<s>${w}</s>`).join('')}
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const PEOPLE=(()=>{const m=new Map();for(const q of TEXT)for(const a of q.a)m.set(a.n,a);for(const r of MYSTERIES)m.set(r.name,{n:r.name,al:r.al});return [...m.values()]})();
function fullName(raw){const n=norm(raw),m=find(PEOPLE,n);return m?m.n:esc(raw.trim())}
function mysterySubmit(){
if(S.ended)return;const n=norm($('ans').value);if(!n)return;
const list=[{n:RIDER.name,al:RIDER.al}];
if(find(list,n)||cands(list,n).length)return finishMystery(true);
S.wrong.push(fullName($('ans').value));S.k++;
if(S.k>=RIDER.clues.length){S.k=RIDER.clues.length-1;renderClues();return finishMystery(false)}
$('fb').textContent='Not that. Here’s another clue.';$('ans').value='';renderClues()}
function finishMystery(won){
if(S.ended)return;S.ended=true;
const name=RIDER?RIDER.name:'the mystery';
const p=won?Math.max(25,100-15*S.k):0;
S.prevScore=S.score;S.mys={won,k:S.k,p,name};S.score+=p;
S.log.push({qi:-1,a:won?`${name} in ${S.k+1} clue${S.k?'s':''}`:`It was ${name}`,p,wrong:S.wrong||[]});
$('clues').innerHTML=RIDER?RIDER.clues.map(c=>`<li>${c}</li>`).join(''):'';
$('fb').innerHTML=won?`<span class="tier">Identified</span> · ${name} · +${p}`:`<span class="tier">Unlucky</span> · it was ${name}.`;
$('ans').disabled=true;$('go').disabled=true;$('giveup').hidden=true;$('answerrow').hidden=true;
$('next').hidden=false;$('next').textContent='See your voyage →';
showVoyageHere()}

// ---------- Bonus: Off the chart ----------
const BONUS_KEY='darwin:bonusbest';
function shuffled(list,seed){const R=rng(hash(seed)),a=list.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(R()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function hash(s){let h=2166136261;for(const c of String(s)){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return h>>>0}
function rng(a){return ()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function startBonus(){STAGE_DAY=null;ROUND=shuffled(MAPQS,'bonus-'+Date.now()).slice(0,10);S=fresh();S.bonus=true;nextPrompt();try{window.scrollTo(0,0)}catch(e){}}
function finishBonus(){
S.mode='bonusdone';clearInterval(S.tid);
let best=0;try{best=+localStorage.getItem(BONUS_KEY)||0;if(S.score>best)localStorage.setItem(BONUS_KEY,S.score)}catch(e){}
show('play');
$('pnum').innerHTML='';$('ptimer').textContent='';$('barwrap').hidden=true;$('pkind').textContent='Off the chart';
$('prompt').textContent=`${S.score} points from ten pins.`;
$('mapwrap').hidden=true;$('answerrow').hidden=true;
$('fb').innerHTML=(S.score>best?'<span class="tier">New best</span> · ':'')+S.log.map(e=>`${tierOf(e.p)[2]}`).join('')+(best&&S.score<=best?` · your best is ${best}`:'');
$('next').hidden=false;$('next').textContent='Play again';$('giveup').hidden=false;$('giveup').textContent='Back to Darwin'}
function bonusBest(){let b=0;try{b=+localStorage.getItem(BONUS_KEY)||0}catch(e){}$('bonusbest').hidden=!b;$('bonusbest').textContent=b?`Your best: ${b} points.`:''}

// ---------- Leaderboard: a Google Sheet behind a small Apps Script web app ----------
const API_URL='https://script.google.com/macros/s/AKfycbzG9FBIWDttG5ASL2-boxt7tugJH8DVp6GbGkJbn_RVeGPa4SEbF-R4EwSVUOJsVuQN/exec';
const API_ON=/^https:\/\/script\.google\.com\//.test(API_URL);
const NICK_KEY='darwin:nick';
// Seeded players: a varied crowd on each past and current stage, so boards never look empty. Never stored in the Sheet.
// Their scores sit on a bell curve around a typical player: the most common answer to every prompt,
// a decent map pin and the mystery solved on clue 3. Shown in grey.
const CROWD=['beetle_bob','fernhunter','kittiwake_kate','lichen_lou','mossy_mo','the_wren','dodo_dan','ammonite_annie','petrel_pete','orchid_olga','foram_fan','sporeprint','bryozoan_bea','tuatara_tim','marram','corvid_carl','sundew','gannet_gill','nudibranch','kelpie','hagfish_hal','rook_ruth','sloth_sam','axolotl_ali','birch_bark','puffin_pat','limpet','heron_harry','quagga','okapi_ola','pangolin_pip','stoat_steph','merlin_m','sea_slug_sid','wolffish','dipper_dee','Grebe','fungi_finn','plover_paula','redstart','Hermit_crab','tardigrade','Mantis_mo','kakapo_kev','Nautilus','bracken','Lyme_Rex','HMS_Beatrice'];
function crowd(stage){
const R=rng(hash('darwin-crowd-'+stage)),n=6+Math.floor(R()*7),names=shuffled(CROWD,'darwin-crowd-names-'+stage).slice(0,n);
let shown=n;const today=TODAY_N+1;
if(stage===today){const hr=NOW.getHours()+NOW.getMinutes()/60;shown=Math.round(n*Math.min(1,Math.max(.15,(hr-6)/14)))}
if(stage>today)shown=0;
const day=SCHEDULE[(stage-1)%SCHEDULE.length];if(!day)return [];
const base=day.round.filter(q=>q&&q.a).reduce((t,q)=>t+Math.min(...q.a.map(a=>a.p)),0)+40+70,sd=base*.3;
return names.slice(0,shown).map(name=>{const u=Math.max(1e-6,R()),v=R(),z=Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);const s=Math.max(20,Math.round((base+z*sd)/5)*5);return {name,score:s,hp:hpOf(s),c:1}})}
function boardHTML(rows,me){return rows.map(r=>`<li class="${me&&r.name===me?'me':''}${r.c?' c':''}"><span>${esc(String(r.name))}</span><span>${r.score} pts</span></li>`).join('')||'<li class="muted">No scores yet. Be the first.</li>'}
async function loadBoard(stage,el,limit){
if(!API_ON)return;
try{const r=await fetch(`${API_URL}?stage=${stage}`);const d=await r.json();let me='';try{me=localStorage.getItem(NICK_KEY)||''}catch(e){}const real=d.rows||[],taken=new Set(real.map(r=>norm(String(r.name))));const rows=[...real,...crowd(stage).filter(c=>!taken.has(norm(c.name)))].sort((a,b)=>b.score-a.score);$(el).innerHTML=boardHTML(rows.slice(0,limit||20),me)}
catch(e){$(el).innerHTML='<li class="muted">Leaderboard unavailable right now.</li>'}}
async function postScore(rec){
const name=$('nick').value.trim().slice(0,20);if(!name){$('lbmsg').textContent='Add a nickname first.';return}
try{localStorage.setItem(NICK_KEY,name)}catch(e){}
$('post').disabled=true;$('lbmsg').textContent='Posting…';
try{await fetch(API_URL,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({stage:dayIdx(rec.day)+1,name,score:rec.score,hp:rec.hp})});
rec.posted=name;save(rec);$('postrow').hidden=true;$('lbmsg').textContent=`Posted as ${name}.`;loadBoard(dayIdx(rec.day)+1,'board')}
catch(e){$('post').disabled=false;$('lbmsg').textContent='Couldn’t post just now. Try again in a moment.'}}
function showBoard(rec){
$('lb').hidden=!API_ON;if(!API_ON)return;
try{$('nick').value=localStorage.getItem(NICK_KEY)||''}catch(e){}
$('postrow').hidden=!!rec.posted;$('post').disabled=false;$('lbmsg').textContent=rec.posted?`Posted as ${rec.posted}.`:'';
$('post').onclick=()=>postScore(rec);loadBoard(dayIdx(rec.day)+1,'board')}

function complete(){const rec={day:STAGE_DAY,score:S.score,hp:hpOf(S.score),log:S.log,mys:S.mys,on:TODAY};save(rec);S.mode='done';showResult(rec);try{window.scrollTo(0,0)}catch(e){}}
function shareText(rec){
const dots=rec.log.filter(e=>e.qi>=0).map(e=>tierOf(e.p)[2]).join('');
const m=rec.mys?(rec.mys.won?`🔎 ${rec.mys.k+1} clue${rec.mys.k?'s':''}`:'🔎 ✗'):'';
const st=rec.day===TODAY?streak().cur:0;
return `Darwin · Stage ${dayIdx(rec.day)+1} · ${labelOf(rec.day)}${XMAS_DAY(rec.day)?' 🎄':''}\n${dots}  ${m}\n${rec.score} pts · ${rec.hp>=21?'home to Falmouth':placeName(rec.hp)} ⛵${st>1?` · 🔥${st}`:''}`}
function answersFor(q,e){
if(q.a)return q.a.slice().sort((x,y)=>x.p-y.p).map(a=>`<span class="${a.n===e.a?'on':''}">${a.n}<b>${a.p}</b></span>`).join('');
if(q.countries)return Object.entries(q.countries).sort((x,y)=>x[1]-y[1]).map(([c,p])=>`<span class="${e.c===c?'on':''}">${c}<b>${p}</b></span>`).join('');
return `<span class="on">${q.name||'Pinned'}</span>`}
function showResult(rec){
setStage(rec.day);show('result');
$('resLabel').textContent=`Stage ${STAGE_N+1} · ${labelOf(rec.day)}`;
$('finalscore').textContent=rec.score+' pts';
$('finalvirage').textContent=rec.hp>=21?'You sailed the Beagle all the way home to Falmouth.':rec.hp?`You sailed as far as ${placeName(rec.hp)}, port ${rec.hp} of 21.`:'The Beagle is still in Plymouth Sound.';
$('review').innerHTML=rec.log.map(e=>{
const t=tierOf(e.p)[2];
if(e.qi<0)return `<li><p class="rq">Mystery${RIDER&&RIDER.kind?' '+RIDER.kind:''}</p><p class="ra"><span>${t} ${e.a}</span><span>+${e.p}</span></p>${e.wrong&&e.wrong.length?`<p class="wrong">${e.wrong.map(w=>`<s>${w}</s>`).join('')}</p>`:''}</li>`;
const q=ROUND[e.qi];
return `<li><p class="rq">${q.q}</p><p class="ra"><span>${t} ${e.a}</span><span>+${e.p}</span></p><div class="chips">${answersFor(q,e)}</div></li>`}).join('');
$('sharebox').textContent=shareText(rec);$('sharemsg').textContent='';
$('resstreak').textContent=rec.day===TODAY?streakLine():'';
showBoard(rec);climbFor(rec.score);renderPast()}

$('start').onclick=()=>openStage(TODAY);
$('back').onclick=home;
$('go').onclick=()=>S.mode==='mystery'?mysterySubmit():submitText();
$('ans').addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();$('go').click()}});
$('lockpin').onclick=finishMap;
$('giveup').onclick=()=>{if(S.mode==='bonusdone')home();else finishMystery(false)};
$('next').onclick=()=>{if(S.mode==='bonusdone')return startBonus();if(S.mode==='mystery')return complete();
if(!S.bonus&&ROUND[S.i]&&ROUND[S.i].map&&!S.mapClimb){S.mapClimb=true;$('mapwrap').hidden=true;showVoyageHere();return}
S.i++;nextPrompt()};
$('bonusgo').onclick=startBonus;
$('share').onclick=async()=>{try{await navigator.clipboard.writeText($('sharebox').textContent);$('sharemsg').textContent='Copied.'}catch(e){$('sharemsg').textContent='Copy the text above.'}};

// Keep an in-progress stage across a page update.
window.claude?.hot?.snapshot?.(()=>S.mode&&S.mode!=='done'&&!S.bonus?{S:{day:S.day,mode:S.mode,i:S.i,score:S.score,log:S.log,k:S.k,mys:S.mys,wrong:S.wrong}}:{});
function boot(d){
const D=d&&d.S;
if(D&&D.mode&&D.day&&!saved(D.day)){setStage(D.day);S=Object.assign(fresh(),D);if(S.mode==='mystery')startMystery(S.k);else{S.i=S.log.length;nextPrompt()}}
else home()}
window.claude?.hot?.ready?window.claude.hot.ready(boot):boot(window.claude?.hot?.data??{});
