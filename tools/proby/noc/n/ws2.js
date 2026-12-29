// odbicie gracza na wprost lustra
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{G.god=true;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}
 await G.place(23.6,1.6,5.7,-1.57,['mir']);for(let i=0;i<40&&!(G.mir&&G.mir.ch.length>6);i++){await B.tick(3);await new Promise(r=>setTimeout(r,60));}});
await ev(async()=>{await B.go(30.5,5.5,{max:12});G.p.yaw=0;G.p.pitch=-.02;await B.tick(14);});await sh('od1');
console.log(await ev(async()=>{let n=0;for(;n<150&&!G.quiet;n++)await B.tick(1);await B.tick(84);return'po klatkach '+n+' quiet '+G.quiet+' f.lus '+G.f.lus;}));await sh('od2');
await ev(async()=>{for(let i=0;i<40&&!(G.mir.u&&G.mir.ch.some(c=>c.o.position.z<6&&c!==G.mir.ch[0]));i++)await B.tick(1);await B.tick(6);});await sh('od3');
console.log(await ev(async()=>{await B.tick(100);return'lus '+G.f.lus+' ch '+G.mir.ch.length+' bledy '+(window.__err||'');}));await sh('od4');
