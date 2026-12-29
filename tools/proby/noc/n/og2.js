// ogród: latarnia nad żywopłotem, Hrabia z bliska, klapa, spiżarnia
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const e=async f=>console.log(await ev(f));
await ev(async()=>{G.god=true;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}
 await G.place(1.75,0,-40.4,0,['gar']);for(let i=0;i<60&&!G.X.og.hr;i++){await B.tick(2);await new Promise(r=>setTimeout(r,60));}await B.tick(10);});
if(process.env.CZ==='1'){
await ev(async()=>{const o=G.X.og.hr.o.position;await G.place(-1.75,0,-46.6,0,['gar']);o.set(-1.75,0,-57.75);G.p.yaw=0;G.p.pitch=.12;await B.tick(4);});await sh('la1');
await ev(async()=>{const o=G.X.og.hr.o.position;await G.place(5.25,0,-54.25,-1.57,['gar']);o.set(12.25,0,-54.25);G.X.og.hr.a.o.rotation.y=-1.57;await B.tick(12);});await sh('la2');
await ev(async()=>{const o=G.X.og.hr.o.position;G.p.z=-53.2;o.set(8.6,0,-54.25);G.X.og.hr.a.o.rotation.y=-1.57;await B.tick(3);});await sh('la3');
await ev(async()=>{const o=G.X.og.hr.o.position;G.lamp.q=1;await B.lamp(true);o.set(10.6,0,-54.25);await B.tick(14);});await sh('la4');}
else{
await ev(async()=>{await G.place(4.6,0,-73.3,3.14,['gar']);G.p.pitch=-.85;await B.tick(8);});await sh('lb1');
await e(async()=>{const c=G.cur;const l=c&&(typeof c.label==='function'?c.label():c.label);const r=await B.use('Otwórz klapę',{n:20});await B.tick(50);return l+' klapa '+r;});await sh('lb2');
await e(async()=>{const r=await B.use('Zejdź na dół',{n:20});for(let i=0;i<80&&G.W.cur!=='kit';i++){await B.tick(3);await new Promise(r=>setTimeout(r,40));}await B.tick(60);return' zejście '+r+' '+G.W.cur+' '+[G.p.x,G.p.y,G.p.z].map(v=>v.toFixed(1))+' lod '+G.f.lod+' bledy '+(window.__err||'');});await sh('lb3');
await ev(async()=>{G.X.odnow('kit');G.p.z=-2.6;G.p.yaw=3.14;G.p.pitch=.5;G.lamp.q=1;G.lamp.lock=0;await B.lamp(true);await B.tick(12);});await sh('lb4');}
