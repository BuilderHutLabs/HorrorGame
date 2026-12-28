require('/home/user/w/n/lib.js');const{sh,st}=mk(ev,shot);
// domek dla lalek: figurki, rozglądanie, wyjście
await ev(async()=>{G.god=true;await G.place(-16.2,7.6,-2.3,0,['tow','hall']);B.face(-16.7,-3.7);G.p.pitch=-.5;await B.tick(60);});await sh('obok');
console.log(await ev(async()=>JSON.stringify(await B.use('Pochyl się',{x:-16.7,z:-3.7}))));await st(1);await sh('srodek');
const pan=(a,b)=>ev(([a,b])=>{const i=window.__ui.inp;i.lx+=a;i.ly+=b;},[a,b]);
await pan(-4,0);await st(.8);await sh('lewo');await pan(8,0);await st(.8);await sh('prawo');
console.log(await ev(()=>JSON.stringify([G.cam.position.toArray().map(v=>+v.toFixed(2)),G.p.yaw.toFixed(2),!!G.zdomku,G.lockMove,G.cur&&G.cur.label()])));
// Turoń w jadalni na górze i na dole
await ev(async()=>{const T=await G.X.A.spawn(13.4,6.4,1.6,null,{prac:0});T.calm=1;});await st(3);await sh('turon');
console.log(await ev(async()=>JSON.stringify(await B.use('Odejdź od domku'))));await st(1);console.log(await ev(()=>JSON.stringify([!!G.camF,!!G.zdomku,!!G.lookF,G.lockMove,!!G.ghost])));
await ev(async()=>{B.lamp(true);await B.tick(20);await B.use('Pochyl się',{x:-16.7,z:-3.7});});await st(1.2);await sh('lampa');
