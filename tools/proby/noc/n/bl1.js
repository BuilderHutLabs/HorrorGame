// błazen w sali balowej: MO=1 pełna rozmowa z zapaleniem lampy, MO=2 lampa w połowie, MO=3 nikt nie zapala
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
const MO=+(process.env.MO||1),TG='bl'+MO;
await ev(async w=>{if(w)window.G.who=w;window.addEventListener('unhandledrejection',e=>{window.__err=String(e.reason?.stack||e.reason).slice(0,400);});for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}},process.env.WHO||'');
const L=JSON.stringify,T=(s,o={})=>ev(async([s,o])=>{const G=window.G,p=G.p,X=G.X;const c=X.bl.C;for(let i=0;i<s*30;i++){if(o.na){p.yaw=Math.atan2(-(c[0]-p.x),-(c[2]-p.z));p.pitch=o.pit??-.12;}if(o.yaw!=null)p.yaw=o.yaw;if(o.lamp!=null)G.lamp.up=!!o.lamp;await B.tick(1);if(i%3===0)await new Promise(r=>setTimeout(r,6));}const N=G.ai.mobs.filter(m=>m.ko);return{t:+G.t.toFixed(1),cur:G.W.cur,b:X.bl.stan(),r:N.map(m=>m.gone?0:+Math.hypot(m.x-p.x,m.z-p.z).toFixed(1)),pyt:G.f.pyt,sc:G.scena,dead:G.dead,L:+G.lamp.r.toFixed(1),sub:document.getElementById('sub')?.textContent?.slice(0,60),li:[...document.querySelectorAll('#liL button')].map(b=>b.textContent).join('/').slice(0,80),err:window.__err};},[s,o]);
await ev(async()=>{const G=window.G;await G.place(0,1.6,-10.2,0);for(let i=0;i<50;i++){G.lamp.up=false;await B.tick(1);await new Promise(r=>setTimeout(r,15));}});
console.log('a',L(await T(1,{na:1,pit:-.06})));await sh(TG+'a');
if(MO===1){await ev(async()=>{const G=window.G;await G.place(.5,1.6,-11.6,0);});console.log('a2',L(await T(1.5,{na:1})));await sh(TG+'b');}
await ev(async()=>{const G=window.G;await G.place(.2,1.6,-10.8,0);});console.log('b',L(await T(1.4,{na:1})));console.log('c',L(await T(2,{na:1})));await sh(TG+'c');
for(let i=0;i<14;i++){const r=await T(1,{na:1});console.log('.',L(r));if(r.li)break;}await sh(TG+'d');
if(MO===2){console.log('lampa',L(await T(1.2,{lamp:1})));await sh(TG+'e');console.log(L(await T(4)));return;}
await ev(()=>document.querySelectorAll('#liL button')[1].click());for(let i=0;i<16;i++){const r=await T(1,{na:1});console.log(',',L(r));if(/zapal/.test(r.sub))break;}
if(MO===3){for(let i=0;i<8;i++){const r=await T(1);console.log('!',L(r));if(r.dead)break;}await sh(TG+'f');return;}
await T(1.6,{na:1});await T(.4,{lamp:1});await sh(TG+'g');console.log('g',L(await T(1,{})));await sh(TG+'h');await T(1.2,{yaw:2.2});await sh(TG+'i');console.log('i',L(await T(1,{yaw:3.6})));await sh(TG+'j');
