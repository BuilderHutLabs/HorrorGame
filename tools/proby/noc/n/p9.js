// klucz i maska niedźwiedzia na podłodze, podniesienie i obejrzenie
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{window.G.god=true;window.TRZYMAJ=1;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}});
const na=(x,y,z,tx,ty,tz,l,n)=>ev(async([x,y,z,tx,ty,tz,l,n])=>{const G=window.G;const yaw=Math.atan2(-(tx-x),-(tz-z)),pit=Math.atan2(ty-(y+1.6),Math.hypot(tx-x,tz-z));await G.place(x,y,z,yaw);G.lamp.up=!!l;G.lamp.q=1;for(let i=0;i<(n||45);i++){G.p.yaw=yaw;G.p.pitch=pit;await B.tick(1);if(i%3===0)await new Promise(r=>setTimeout(r,8));}return{cur:G.W.cur,use:G.cur?(typeof G.cur.label==='function'?G.cur.label():G.cur.label):null,eq:G.f.eq};},[x,y,z,tx,ty,tz,l,n]);
const uz=()=>ev(async()=>{const G=window.G;window.__ui.inp.use=true;for(let i=0;i<24;i++){await B.tick(1);await new Promise(r=>setTimeout(r,20));}return{rece:G.rece.on&&G.rece.id,eq:G.f.eq,kn:G.f.kn};});
const K=[-14.25,1.6,5.13],M=[16.58,1.6,6.64];
if(process.env.CO==='k'){console.log(JSON.stringify(await na(-13.1,1.6,5.9,...K,1)));await sh('p9a');console.log(JSON.stringify(await na(-13.1,1.6,5.9,...K,0)));await sh('p9b');console.log(JSON.stringify(await uz()));await sh('p9c');await zamknij();}
else{console.log(JSON.stringify(await na(15.4,1.6,6.9,...M,1)));await sh('p9d');console.log(JSON.stringify(await na(15.4,1.6,6.9,...M,0)));await sh('p9e');console.log(JSON.stringify(await uz()));await sh('p9f');await ev(async()=>{window.G.rece.odwroc?.();for(let i=0;i<30;i++){await B.tick(1);await new Promise(r=>setTimeout(r,10));}});await sh('p9g');}
