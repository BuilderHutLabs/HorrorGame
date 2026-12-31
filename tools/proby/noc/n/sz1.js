// szatnia: przejście przez rzędy okryć (klatki co chwilę) i widok z boku na okrycia, które same się rozsuwają
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const V=process.env.V||'idz';
await ev(async()=>{G.god=true;await B.tick(20);await G.place(1.1,-1.87,-2.2,Math.PI,['szat']);G.lamp.q=1;await B.tick(4);});
if(V!=='kto'){await ev(async v=>{G.exT=0;await B.lamp(v==='idz');await B.tick(10);},V);await sh('0');for(let i=1;i<=8;i++){await ev(async i=>{await B.go(1.1,-2.2+i*.36,{line:1,max:2,r:.08});G.p.yaw=Math.PI;G.p.pitch=0;},i);await sh(''+i);console.log(await ev(()=>[G.p.x,G.p.y,G.p.z,G.p.h,G.X.sz.schyl].map(v=>+v.toFixed(2)).join(' ')));}}
else{await ev(async()=>{await G.place(4.85,-1.87,2.1,Math.PI/2+.2,['szat']);await B.lamp(false);await B.tick(8);window.K={x:2.6,z:.2,vx:0,vz:1.15,r:.5};G.X.sz.kto.push(K);});for(let i=1;i<=6;i++){await ev(async()=>{for(let k=0;k<13;k++){K.z+=K.vz/30;await B.tick(1);}});await sh(''+i);}}
