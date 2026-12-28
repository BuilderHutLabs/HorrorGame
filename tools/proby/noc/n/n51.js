require('/home/user/w/n/lib.js');const{sh,st}=mk(ev,shot);
// dyżur: po schodach naprzeciw Turoniowi
console.log(await ev(async()=>{await B.tick(30);G.f.szt=1;G.X.iz.dzwignia(1);await B.tick(30);G.god=false;await G.place(-19.55,7.6,-2.75,Math.PI/2,['tow']);const u=window.__ui,p=G.p;u.inp.tick=null;u.inp.keys={};let i=0;for(;i<400&&!G.dead;i++){const a=Math.atan2(-(p.z+3.5),p.x+19.6),b=a-.55,tx=-19.6+.68*Math.cos(b),tz=-3.5-.68*Math.sin(b);p.yaw=Math.atan2(-(tx-p.x),-(tz-p.z));u.inp.my=-1;await B.tick(1);if(G.lockMove>1)break;}u.inp.my=0;return i+' y='+p.y.toFixed(2)+' lock '+G.lockMove;}));
await st(.8);await sh('a');for(let i=0;i<6;i++){await ev(async()=>{for(let i=0;i<9;i++){await B.tick(1);await new Promise(r=>setTimeout(r,33));}});if(i%2)await sh('b'+i);}
await ev(async()=>{for(let i=0;i<30*24&&G.dead||G.lockMove>1;i++){if(i>900)break;await B.tick(1);await new Promise(r=>setTimeout(r,20));}});await sh('po');
console.log(await ev(()=>JSON.stringify({ch:G.ch,zyc:G.f.zyc,dead:G.dead,p:[G.p.x,G.p.y,G.p.z].map(v=>+v.toFixed(1)),lock:G.lockMove,tur:!!G.X.A.turon})));
