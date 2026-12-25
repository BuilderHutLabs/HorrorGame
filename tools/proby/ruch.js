// dwóch gości idzie do gracza po ciemku po płaskim: 12 klatek co 0,13 s
await ev(()=>{G.ai.clear(true);G.god=true;G.ai.still=false;});await ev(()=>B.tick(60));
await ev(async()=>{G.ai.clear(true);G.X.zegar?.(null);G.safe=null;Object.assign(G.p,{x:-8.2,z:6.,y:1.6,yaw:-Math.PI/2,pitch:-.05});await B.lamp(false);await B.tick(50);Object.assign(G.p,{x:-8.2,z:6.});window.M1=await G.ai.guest('vol2',-3.4,1.6,5.2,0,{act:true,sp:.95});window.M2=await G.ai.guest('fox',-3.0,1.6,6.9,0,{act:true,sp:.95});await B.tick(26);});
let n=0;for(let i=0;i<12;i++){await ev(async()=>{await B.tick(4);G.p.x=-8.2;G.p.z=6.;G.p.yaw=-Math.PI/2;G.p.pitch=-.05;G.exT=0;G.ad=.2;G.draw();});await shot('ru'+n++);}
console.log(await ev(()=>JSON.stringify([M1.x,M1.z,M1.w,M2.x])));
