// Exports the bank in play order to bank.tsv (Stage, Date, Type, Map, Question or mystery, Answers (points) or clues, Also accepted).
const {JSDOM,VirtualConsole}=require(require.resolve('jsdom',{paths:[process.cwd(),__dirname]}));const fs=require('fs');
const w=new JSDOM(fs.readFileSync(__dirname+'/index.html','utf8'),{runScripts:'dangerously',url:'https://x.test/',virtualConsole:new VirtualConsole(),pretendToBeVisual:true}).window;
setTimeout(()=>{
const rows=w.eval(`(()=>{const out=[['Stage','Date','Type','Map','Question or mystery','Answers (points) or clues, hardest first','Also accepted, or the pin']];SCHEDULE.forEach((d,n)=>{const ds=dateOf(n);d.round.forEach(q=>{
const type=q.map?(q.countries?'Map: any country':'Map: place'):(TOUGH(q)?'Prompt (tough)':'Prompt');
const ans=q.a?q.a.slice().sort((x,y)=>x.p-y.p).map(a=>a.n+' ('+a.p+')').join('; '):q.countries?Object.entries(q.countries).map(([c,p])=>c+' ('+p+')').join('; '):q.name;
const al=q.a?q.a.filter(a=>a.al&&a.al.length).map(a=>a.n+': '+a.al.join(', ')).join(' | '):(q.ll?q.ll.join(', '):'');
out.push([n+1,ds,type,q.map?MAPNAME[q.map]:'',q.q,ans,al])});
out.push([n+1,ds,'Mystery '+d.rider.kind,'',d.rider.name,d.rider.clues.join(' / '),d.rider.al.join(', ')])});return out})()`);
fs.writeFileSync(__dirname+'/bank.tsv',rows.map(r=>r.map(c=>String(c).replace(/[\t\n]/g,' ')).join('\t')).join('\n'));
console.log(rows.length-1,'rows');process.exit(0)},300);
