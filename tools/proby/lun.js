await ev(async()=>{G.god=true;await B.tick(20);G.p.x=-10.6;G.p.z=4;await B.tick(40);await G.W.need('lib');G.ai.clear(true);Object.assign(G.p,{x:-18.2,y:7,z:7.2,yaw:Math.PI,pitch:0,vx:0,vz:0,vy:0});G.p.safe=[[-18.2,7,7.2]];await B.tick(30);await B.use('Spójrz',{n:60,x:-18.2,z:8.12});for(let i=0;i<200&&!G.camF;i++)await B.tick(1);await B.tick(25);G.exT=0;for(let i=0;i<6;i++){G.ad=.3;G.draw();}});
const st=()=>ev(()=>JSON.stringify([!!G.camF,G.cam.fov.toFixed(1),G.W.cur,G.full,G.actors.filter(a=>a.rg).map(a=>a.o.position.z.toFixed(1))[0]]));let n=1;await shot('lu1');
const rys=()=>ev(async()=>{G.exT=0;for(let i=0;i<4;i++){G.ad=.3;G.draw();}});
for(const w of[165,100]){await ev(async w=>{await B.tick(w);},w);await rys();n++;console.log(n,await st());await shot('lu'+n);}
await ev(async()=>{__ui.inp.lamp=true;await B.tick(24);});await rys();n++;console.log(n,await st());await shot('lu'+n);
for(const w of[105,14,96,4]){await ev(async w=>{await B.tick(w);},w);await rys();n++;console.log(n,await st());await shot('lu'+n);}
for(let i=0;i<40;i++){const o=await ev(async()=>{await B.tick(4);return !G.camF||G.fovA===0;});if(o)break;}await ev(async()=>{for(let i=0;i<2;i++){G.ad=.3;G.draw();}});n++;console.log(n,await st());await shot('lu'+n);
await ev(async()=>{await B.tick(60);});await rys();n++;console.log(n,await st());await shot('lu'+n);
console.log(await ev(()=>JSON.stringify([!!G.camF,G.W.cur,G.p.x,G.p.y,G.p.z,G.lockMove,G.lamp.ban,G.full,document.getElementById('goal').textContent,B.log.slice(-3)])));
