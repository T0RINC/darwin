// Freezes every stage the scheduler can build: bank.json's "frozen" list keeps the old stages exactly and appends the new ones.
// Run: node freeze.js && python3 build.py && node checkbank.js
const {JSDOM,VirtualConsole}=require(require.resolve('jsdom',{paths:[process.cwd(),__dirname]}));const fs=require('fs');
const w=new JSDOM(fs.readFileSync(__dirname+'/index.html','utf8'),{runScripts:'dangerously',url:'https://x.test/',virtualConsole:new VirtualConsole(),pretendToBeVisual:true}).window;
setTimeout(()=>{
const stages=w.eval('SCHEDULE.map(d=>[d.round.map(q=>q.q),d.rider.name])');
const bank=JSON.parse(fs.readFileSync(__dirname+'/bank.json','utf8'));const old=bank.frozen||[];
if(JSON.stringify(stages.slice(0,old.length))!==JSON.stringify(old)){console.error('Frozen stages would change. Stopping.');process.exit(1)}
bank.frozen=stages;fs.writeFileSync(__dirname+'/bank.json',JSON.stringify(bank,null,1));
console.log('frozen',old.length,'→',stages.length);process.exit(0)},300);
