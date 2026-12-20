// Bank guard: run before every push (node checkbank.js). Needs jsdom (npm i jsdom).
// Fails on: unbalanced stages from Stage 4 (see stageOK in engine.js), frozen stages that no longer resolve, duplicate questions, a question used twice, a question with under 3 answers,
// open-ended dates, banned wording, a stage that breaks the variety rules, and map rounds whose right countries can't be reached.
const {JSDOM,VirtualConsole}=require(require.resolve('jsdom',{paths:[process.cwd(),__dirname]}));const fs=require('fs');const vc=new VirtualConsole();
const w=new JSDOM(fs.readFileSync(process.argv[2]||__dirname+'/index.html','utf8'),{runScripts:'dangerously',url:'https://x.test/',virtualConsole:vc,pretendToBeVisual:true}).window;
setTimeout(()=>{const r=w.eval(`(()=>{
 const unresolved=SCHEDULE.slice(0,FROZEN.length).map((d,i)=>d.round.some(q=>!q)||!d.rider?i+1:0).filter(Boolean);
 const all=[...TEXT,...MAPQS].map(q=>norm(q.q));const duplicateQuestions=[...new Set(all.filter((q,i)=>all.indexOf(q)!==i))];
 const seen=SCHEDULE.flatMap(d=>d.round.filter(Boolean).map(q=>q.q));const usedTwice=[...new Set(seen.filter((q,i)=>seen.indexOf(q)!==i))];
 const underThreeAnswers=[...TEXT.filter(q=>q.a.length<3).map(q=>q.q),...MAPQS.filter(q=>q.countries&&Object.keys(q.countries).length<3).map(q=>q.q)];
 const dupAnswers=TEXT.flatMap(q=>{const k=q.a.flatMap(a=>[...new Set(keys(a))]);return [...new Set(k.filter((x,i)=>k.indexOf(x)!==i))].map(x=>q.q+' → '+x)});
 const badPoints=TEXT.flatMap(q=>q.a.filter(a=>!(a.p>=5&&a.p<=95)).map(a=>q.q+' → '+a.n));
 const openEndedDates=[...TEXT,...MAPQS].filter(q=>/since \\d{4}|onwards|to date|so far|to the present|until now|\\d{4}\\s*[–-]\\s*(?!\\d)/i.test(q.q)).map(q=>q.q);
 const text=[...TEXT.flatMap(q=>[q.q,...q.a.flatMap(a=>[a.n,...(a.al||[])])]),...MAPQS.flatMap(q=>[q.q,q.name||'',...Object.keys(q.countries||{})]),...MYSTERIES.flatMap(r=>[r.name,...r.clues])];
 const bannedWords=text.filter(t=>/United Kingdom|British|Great Britain|\\bUK\\b|Israel|Palestin/i.test(t));
 const thinMysteries=MYSTERIES.filter(r=>r.clues.length<5).map(r=>r.name);
 const variety=SCHEDULE.flatMap((d,i)=>{const ps=d.round.filter(q=>q&&!q.map),m=d.round.find(q=>q&&q.map),out=[];if(ps.length!==5||!m||d.round[5]!==m)out.push('stage '+(i+1)+': needs 5 prompts then a map round');
  const th=ps.flatMap(q=>[...themeSet(q)]);const rep=th.filter((t,j)=>th.indexOf(t)!==j);if(rep.length)out.push('stage '+(i+1)+': repeats theme '+[...new Set(rep)].join(', '));
  if(ps.filter(TOUGH).length>1)out.push('stage '+(i+1)+': more than one tough prompt');
  if(i>=3)stageOK(ps,m).forEach(x=>out.push('stage '+(i+1)+': '+x));return out});
 const mapIssues=MAPQS.flatMap(q=>{const def=MAPDEF[q.map],out=[];if(!def)return ['no such map: '+q.map];
  if(q.ll){const v=q.view||[def.lon[0],def.lon[1],def.lat[0],def.lat[1]];if(q.ll[1]<v[0]||q.ll[1]>v[1]||q.ll[0]<v[2]||q.ll[0]>v[3])out.push('off the map: '+q.q);
   if(disputedAt(def,q.ll))out.push('disputed: '+q.q);if(!countryAt(def,q.ll,1))out.push('no country at the answer: '+q.q)}
  if(q.countries)for(const c of Object.keys(q.countries))if(!reachable(def,c,q.view))out.push('not reachable on '+q.map+': '+c+' in '+q.q);
  if(!q.ll&&!q.countries)out.push('no answer: '+q.q);return out});
 return {stages:SCHEDULE.length,frozen:FROZEN.length,unresolved,duplicateQuestions,usedTwice,underThreeAnswers,dupAnswers,badPoints,openEndedDates,bannedWords,thinMysteries,variety,mapIssues}})()`);
 console.log(JSON.stringify(r,null,1));
 const bad=Object.entries(r).some(([k,v])=>Array.isArray(v)&&v.length);process.exit(bad?1:0)},300);
