// Runs every frame of film.html against a dummy canvas: catches script errors and lists when each label, arrow and ring appears.
// WK=<work dir> node events.mjs  -> $WK/events.json
import fs from 'fs';import vm from 'vm';
const WK=process.env.WK,src=fs.readFileSync('film.html','utf8').match(/<script>([\s\S]*)<\/script>/)[1];
const ctx=()=>new Proxy({},{get:(o,k)=>k in o?o[k]:k=='measureText'?s=>({width:s.length*40}):k.toString().startsWith('create')?()=>({addColorStop(){}}):()=>{},set:(o,k,v)=>{o[k]=v;return true}});
const cv=()=>({width:0,height:0,getContext:()=>ctx()});const logs=new Set();
const g=vm.createContext({console:{log:(...a)=>logs.add(a.join(' '))},document:{getElementById:cv,createElement:cv,fonts:{add(){}}},FontFace:class{async load(){return this}},Image:class{constructor(){this.width=1000;this.height=800}async decode(){}}});
vm.runInContext(src+`
globalThis.EV=[];const seen=new Set();function ev(kind,key,p,n){const k=cur.id+'|'+kind+'|'+key;if(p>0&&!seen.has(k)){seen.add(k);if(l>.05||kind=='pop')EV.push({t:+t.toFixed(3),shot:cur.id,kind,n})}}
const _t=txt,_a=arrow,_r=ring;txt=(s,x,y,z,o={})=>{if(o.pop!=null)ev('pop',s+Math.round(x/200),o.pop,z);else if(o.p!=null)ev('write',s,o.p,String(s).length);_t(s,x,y,z,o)};
arrow=(a,b,c1,d,o={})=>{ev('arrow',Math.round(c1/120)+','+Math.round(d/160),o.p??1,1);_a(a,b,c1,d,o)};
ring=(x,y,a,b,o={})=>{if(o.p!=null)ev('ring',Math.round(x/100),o.p,1);_r(x,y,a,b,o)};
globalThis.go=async(tl,env)=>{const dur=await boot(tl,env);const bad={};for(let i=0;i<dur*30;i++){try{draw(i/30)}catch(e){bad[cur.id]=bad[cur.id]||e.message}}return{dur,bad,EV,shots:SH.map(s=>[s.id,s.a,s.b])}}`,g);
g.TLJ=fs.readFileSync('timeline.json','utf8');g.ENJ=fs.readFileSync(WK+'/env.json','utf8');
const r=await vm.runInContext('go(JSON.parse(TLJ),JSON.parse(ENJ))',g);fs.writeFileSync(WK+'/events.json',JSON.stringify(r));
console.log('dur',r.dur,'shots',r.shots.length,'events',r.EV.length,'errors',JSON.stringify(r.bad));for(const x of logs)console.log(x);
