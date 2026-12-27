// Prüft Live-Reiter und Schutz vor verwechselten Partien: node test/live.js
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),assert=require('assert'),D=path.resolve(__dirname,'..')+'/';
const at='2026-12-27T14:05:00+01:00',W='World Darts Championship',m=(a,b,start)=>({date:start.slice(0,10),start,event:W,round:'3. Runde',a,b,status:'planned'});
const items=[m('Adam Gawlas','Jermaine Wattimena','2026-12-27T13:45:00+01:00'),m('Cor Dekker','Kevin Doets','2026-12-27T15:15:00+01:00'),m('Ross Smith','Niels Zonneveld','2026-12-28T20:15:00+01:00')];
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:390,height:844}}),err=[];p.on('pageerror',e=>err.push(e.message));await p.clock.install({time:new Date(at)});
await p.addInitScript(items=>{window.sets={};window.live=[];window.claude={use:async n=>n==='db'?{doc:q=>({set:async v=>{sets[q]=v},get:async()=>({exists:false}),onSnapshot(){}}),collection:k=>({onSnapshot:f=>f({docs:k==='feed'?[{id:'matches',data:()=>({asOf:new Date().toISOString(),items,sources:[]})}]:[]})})}:n==='sample'?{limits:async()=>({webSearch:true}),json:async q=>{window.q=q;return q.includes('genau jetzt')?{items:window.live,sources:['https://www.sport1.de/']}:{items:[{date:'2026-12-28',a:'Raymond Smith',b:'Niels Zonneveld',event:'x',status:'planned'},{date:'2026-12-29',a:'Neu A',b:'Neu B',event:'x',status:'planned'}],sources:['https://www.sport1.de/']}}}:null}},items);
await p.goto('file://'+D+'index.html#live');await p.clock.runFor(500);const T=s=>p.locator(s).innerText(),go=async s=>{await p.click(s);await p.clock.runFor(500)};
assert.match(await T('#hero'),/Läuft laut Spielplan/);assert.match(await T('#live'),/Gawlas[^]*Wattimena/);
await go('[data-r=live]');assert.match(await T('#live'),/keinen aktuellen Stand gefunden/);assert.match(await p.evaluate(()=>q),/Adam Gawlas gegen Jermaine Wattimena/);
fs.mkdirSync(D+'test/bilder',{recursive:true});await p.screenshot({path:D+'test/bilder/live.png'});
await p.evaluate(()=>live=[{date:'2026-12-27',event:'WM',round:'3. Runde',a:'Adam Gawlas',b:'Jermaine Wattimena',sa:0,sb:1,legs:'1:2'}]);await go('[data-r=live]');assert.match(await T('#hero'),/Jetzt live[^]*0:1/);assert.match(await T('#live'),/0:1/);
await p.click('nav a[href="#spiele"]');await go('[data-r=matches]');const s=await p.evaluate(()=>sets['feed/matches'].items.map(x=>x.a));assert(!s.includes('Raymond Smith'));assert(s.includes('Neu A'));
assert.deepEqual(err,[]);await b.close();console.log('Live: alles in Ordnung')})().catch(e=>{console.error(e.message);process.exit(1)});
