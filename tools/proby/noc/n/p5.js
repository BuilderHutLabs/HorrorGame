// jadalnia: stół z numerami, wizytówka przy Hrabim i bez niego
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{window.G.god=true;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}});
const na=(x,y,z,yaw,pit,l,n)=>ev(async([x,y,z,yaw,pit,l,n])=>{const G=window.G;await G.place(x,y,z,yaw);G.p.pitch=pit;G.lamp.up=!!l;G.lamp.q=1;for(let i=0;i<(n||50);i++){G.p.yaw=yaw;G.p.pitch=pit;await B.tick(1);if(i%3===0)await new Promise(r=>setTimeout(r,8));}return{cur:G.W.cur,use:G.cur?(typeof G.cur.label==='function'?G.cur.label():G.cur.label):null,eq:G.f.eq,kar:G.f.kar,mobs:G.ai.mobs.length};},[x,y,z,yaw,pit,l,n]);
const T=(s,o={})=>ev(async([s,o])=>{const G=window.G;for(let i=0;i<s*30;i++){if(o.yaw!=null){G.p.yaw=o.yaw;G.p.pitch=o.pit||0;}if(o.lamp!=null)G.lamp.up=!!o.lamp;if(o.use&&i===0)window.__ui.inp.use=true;await B.tick(1);if(i%4===0)await new Promise(r=>setTimeout(r,6));}const h=G.hr;return{t:+G.t.toFixed(1),rece:G.rece.on&&G.rece.id,kar:G.f.kar,im:G.f.im,hrk:G.f.hrk,h:h&&[h.o.position.x,h.o.position.z,h.k].map(v=>+v.toFixed(2)),lista:document.querySelector('#lista')?.textContent?.slice(0,80)};},[s,o]);
await ev(()=>{window.TRZYMAJ=1;});
const m=await ev(async()=>{const I=await import('./src/imiona.js');return Object.fromEntries([3,5,7,9,11,12,15,1,16].map(n=>[n,I.miejsce(n)]));});console.log(JSON.stringify(m).slice(0,600));
console.log(JSON.stringify(await na(12.6,1.6,6.6,-.75,-.12,1)));await sh('p5a');console.log(JSON.stringify(await na(12.6,1.6,6.6,-.75,-.12,0)));await sh('p5b');
const nr=+(process.env.NR||3),k=m[nr].k,pn=k[2]<4.1;const yaw=pn?Math.PI:0,z=k[2]+(pn?-1.15:1.15);
console.log('nr',nr,JSON.stringify(await na(k[0]+.25,1.6,z,yaw+(pn?-.2:.2),-.55,1)));await sh('p5c');
console.log(JSON.stringify(await T(.6,{use:1})));await sh('p5d');console.log(JSON.stringify(await T(.7)));await sh('p5e');console.log(JSON.stringify(await T(1.2)));await sh('p5f');
await ev(async()=>{window.G.rece.odwroc?.();for(let i=0;i<30;i++){await B.tick(1);await new Promise(r=>setTimeout(r,8));}});console.log(JSON.stringify(await T(.4)));await sh('p5g');console.log(JSON.stringify(await T(2.8)));await sh('p5h');
