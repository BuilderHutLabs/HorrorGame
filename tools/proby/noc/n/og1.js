// sala balowa: taniec, cisza, ruch w ciszy, przeciąg
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const e=async f=>console.log(await ev(f));
await ev(async()=>{G.god=true;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}
 await G.place(0,1.6,-10.9,0,['ball']);for(let i=0;i<60&&G.X.A.mobs.length<8;i++){await B.tick(2);await new Promise(r=>setTimeout(r,60));}await B.tick(60);});await sh('ta1');
await e(async()=>{let n=0;const M=G.X.A.mobs.filter(m=>m.sh===19);for(;n<400;n++){await B.tick(1);if(M.some(m=>m.hl===undefined))break;}await B.tick(14);return'cisza po '+(n/30).toFixed(1)+' s, gości '+M.length;});await sh('ta2');
await e(async()=>{const M=G.X.A.mobs.filter(m=>m.sh===19),d=()=>Math.min(...M.map(m=>Math.hypot(m.x-G.p.x,m.z-G.p.z))).toFixed(1);const a=d();await B.tick(12);const b=d();let r=await B.go(0,-13.6,{max:1.4,line:1});return'odległość: stoi '+a+'→'+b+', po ruchu '+d()+' strach '+(G.fearMin||0).toFixed(2);});await sh('ta3');
await e(async()=>{const M=G.X.A.mobs.filter(m=>m.sh===19);let n=0;for(;n<300;n++){await B.tick(1);if(M.every(m=>m.hl===0))break;}await B.tick(45);G.lamp.q=1;await B.lamp(true);await B.tick(20);return'gra znowu po '+(n/30).toFixed(1);});await sh('ta4');
await e(async()=>{await B.tick(60);return'lampa po 2 s '+G.lamp.up+' bledy '+(window.__err||'');});
