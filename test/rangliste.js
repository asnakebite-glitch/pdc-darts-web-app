// Prüft, welche Ranglisten der Aktualisieren-Knopf annimmt: node test/rangliste.js
const fs=require('fs'),path=require('path'),assert=require('assert'),D=path.resolve(__dirname,'..');
const h=fs.readFileSync(D+'/index.html','utf8'),line=s=>h.slice(h.indexOf(s),h.indexOf('\n',h.indexOf(s)));
const a=h.indexOf('function rankMerge('),b=h.indexOf('async function save(',a);
const arr=x=>Array.isArray(x)?x:[],num=x=>typeof x==='number'&&isFinite(x);
const rankMerge=new Function('arr','num',line('const slug=')+'\n'+h.slice(a,b)+'return rankMerge')(arr,num);
const o=JSON.parse(fs.readFileSync(D+'/daten/feed/rankingWorld.json')),day='2026-12-25';
const mk=(n,f)=>o.rows.slice(0,n).map(x=>({...x,...f?.(x)})),go=(rows,asOf=day)=>rankMerge(o,{asOf,rows,sources:[]});
assert.equal(go(mk(32)).rows.length,o.rows.length);
assert.equal(go(mk(32,()=>({nat:null}))).rows[0].nat,'ENG');
for(const[name,r]of[['ohne Preisgeld',go(mk(32,()=>({money:null})))],['mit Lücke',go(mk(33).filter(x=>x.r!==30))],['älterer Stand',go(mk(32),'2026-11-29')],['ohne Datum',go(mk(32),null)],['zu kurz',go(mk(16))]])assert.equal(r,null,name);
console.log('Rangliste: alles in Ordnung');
