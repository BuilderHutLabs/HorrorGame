// wrona przy małym płaszczyku z bliska: obrót głowy
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{window.G.god=true;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}const G=window.G;await G.place(-2.35,-1.87,.7,0);G.f.ks={3:1,9:1,11:1};});
const T=(s,o={})=>ev(async([s,o])=>{const G=window.G;for(let i=0;i<s*30;i++){if(o.yaw!=null){G.p.yaw=o.yaw;G.p.pitch=o.pit||0;}if(o.lamp!=null)G.lamp.up=!!o.lamp;await B.tick(1);if(i%4===0)await new Promise(r=>setTimeout(r,5));}const w=G.X.wr?.jest();return{t:+G.t.toFixed(1),fh2:G.f.fh2,w:w&&[w.x,w.z,w.lit,w.kr,w.c.L[0]].map(v=>typeof v==='number'?+v.toFixed(2):v)};},[s,o]);
const LP=+(process.env.LP||0);
await T(5.2);await ev(async lp=>{const G=window.G;await G.place(-6.3,-1.87,6.46,1.57);G.lamp.up=!!lp;},LP);
for(const[s,n]of[[.5,'a'],[1.6,'b'],[.5,'c'],[.6,'d'],[.6,'e'],[.5,'f']]){console.log(n,JSON.stringify(await T(s,{yaw:1.57,pit:.02,lamp:LP})));await sh('p4z'+n+LP);}
