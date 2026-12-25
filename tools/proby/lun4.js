// luneta: drugie spojrzenie (Zosia przy bramie), komputer
await ev(async()=>{G.god=true;await B.tick(20);G.p.x=-10.6;G.p.z=4;await B.tick(40);await G.W.need('lib');G.ai.clear(true);Object.assign(G.p,{x:-18.2,y:7,z:7.2,yaw:Math.PI,pitch:0,vx:0,vz:0,vy:0});G.p.safe=[[-18.2,7,7.2]];await B.tick(30);});
const wejdz=()=>ev(async()=>{Object.assign(G.p,{x:-18.2,y:7,z:7.2,yaw:Math.PI,pitch:0});await B.tick(4);await B.use('Spójrz',{n:60,x:-18.2,z:8.12});for(let i=0;i<200&&!G.camF;i++)await B.tick(1);await B.tick(25);});
await wejdz();await ev(async()=>{G.exT=0;for(let i=0;i<4;i++){G.ad=.3;G.draw();}});await shot('ln0');
console.log(await ev(async()=>{await B.use('Odsuń',{n:40});for(let i=0;i<300&&(G.camF||G.lockMove>1||G.lockUse);i++)await B.tick(1);await B.tick(10);return [!!G.camF,G.W.cur,G.p.x.toFixed(2),G.p.y,G.lockMove,G.lockUse,G.lamp.ban,G.actors.length].join(' ');}));
await wejdz();await ev(async()=>{await B.tick(20);G.exT=0;for(let i=0;i<4;i++){G.ad=.3;G.draw();}});await shot('ln1');
await ev(async()=>{__ui.inp.lamp=true;await B.tick(20);G.exT=0;for(let i=0;i<4;i++){G.ad=.3;G.draw();}});await shot('ln2');
await ev(async()=>{await B.tick(130);G.exT=0;for(let i=0;i<4;i++){G.ad=.3;G.draw();}});await shot('ln3');
console.log(await ev(()=>[G.full,!!G.camF,B.log.slice(-4).join(' / ')].join(' ')));
console.log(await ev(async()=>{await B.use('Odsuń',{n:40});for(let i=0;i<300&&(G.camF||G.lockMove>1||G.lockUse);i++)await B.tick(1);await B.tick(10);return [!!G.camF,G.W.cur,G.p.x.toFixed(2),G.p.y,G.lockMove,G.lockUse,G.lamp.ban,G.actors.length].join(' ');}));
