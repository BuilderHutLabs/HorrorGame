// galeria luster: odbicie, pękanie; oranżeria: klucz, szyby (widoki)
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{G.god=true;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}
 await G.place(23.6,1.6,5.7,-1.57,['mir']);for(let i=0;i<40&&!(G.mir&&G.mir.ch.length>6);i++){await B.tick(3);await new Promise(r=>setTimeout(r,60));}});
if(process.env.CZ!=='2'){
await ev(async()=>{G.p.yaw=-.9;G.p.pitch=0;await B.tick(8);});await sh('lu1');
await ev(async()=>{await B.go(29.6,5.3,{max:12});G.p.yaw=.12;await B.tick(20);});await sh('lu2');
console.log(await ev(async()=>{for(let i=0;i<30*4&&!G.quiet;i++)await B.tick(1);await B.tick(75);return'quiet '+G.quiet+' f.lus '+G.f.lus;}));await sh('lu3');
await ev(async()=>{for(let i=0;i<120;i++){await B.tick(1);if(G.mir.u&&Math.max(...G.mir.u.uCr.value)>0)break;}});await sh('lu4');
console.log(await ev(async()=>{await B.tick(80);return'lus '+G.f.lus+' ch '+G.mir.ch.length+' bledy '+(window.__err||'');}));await sh('lu5');}
else{
await ev(async()=>{await G.place(57.2,1.6,3,1.57,['ora']);G.lamp.q=1;await B.tick(10);});await sh('or1');
await ev(async()=>{await B.lamp(true);await B.tick(12);});await sh('or2');
console.log(await ev(async()=>{const r=await B.go(51.75,3,{y:2.22,r:.25,line:1,max:14});await B.tick(4);B.face(51.05,3.4);G.p.pitch=-.05;await B.tick(6);return r+' '+[G.p.x,G.p.y,G.p.z].map(v=>v.toFixed(2))+' '+(G.cur&&(G.cur.label?.call?G.cur.label():G.cur.label));}));await sh('or3');
console.log(await ev(async()=>{const r=await B.use('Weź klucz',{n:40});await B.lamp(false);await B.tick(30*8);G.p.yaw=-1.57;G.p.pitch=0;await B.tick(4);return r+' '+JSON.stringify(G.f.eq)+' mobs '+G.X.A.mobs.length;}));await sh('or4');
await ev(async()=>{G.p.yaw=3.1;await B.tick(4);});await sh('or5');}
