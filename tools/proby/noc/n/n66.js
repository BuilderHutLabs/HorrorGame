// domek od pierwszej w nocy: bez lampy pusto, z lampą figurka, po trzeciej ktoś za plecami gracza w domku
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const g=+(process.env.GO||1);
console.log(JSON.stringify(await ev(async()=>{G.god=true;await B.tick(40);await B.go(-16.6,-3.0,{y:7.6,r:.3,max:8});B.face(-16.7,-4.2);return[await B.use('Pochyl',{n:20}),G.f.godz,B.out()];})));
await ev(async()=>{for(let i=0;i<40;i++)await B.tick(1);});
const sz=()=>ev(async()=>{const D=G.W.Z.tow.J.marks.doll;const A=G.actors.filter(a=>a.o.scale.x<.1);return A.map(a=>[a.vis,((a.o.position.x-D[0])/(D[3]||.0156522)).toFixed(1),((a.o.position.y-D[1])/(D[3]||.0156522)).toFixed(1),((a.o.position.z-D[2])/(D[3]||.0156522)).toFixed(1)].join(','));});
console.log('bez lampy',JSON.stringify(await sz()));await sh('ciemno');
await ev(async()=>{G.lamp.q=1;window.__ui.inp.lamp=true;for(let i=0;i<24;i++)await B.tick(1);});console.log('z lampą',JSON.stringify(await sz()),JSON.stringify(await ev(()=>[G.lamp.up,G.lamp.r.toFixed(1)])));await sh('lampa');
if(g>=3){console.log(JSON.stringify(await ev(async()=>{let i=0;for(;i<30*25&&!G.f.plc;i++)await B.tick(1);await B.tick(14);return[(i/30).toFixed(1),G.f.plc,B.out()];})));console.log('za plecami',JSON.stringify(await sz()),JSON.stringify(await ev(()=>[G.p.x,G.p.y,G.p.z,G.p.yaw].map(v=>+v.toFixed(1)))));await sh('plecy');await ev(()=>B.tick(60));console.log('po',JSON.stringify(await sz()));}
