// przegląd postaci: PO='vol1,vol3,dom1,helena' z przodu i z tyłu
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{window.G.god=true;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}});
const P=(process.env.PO||'vol1,vol3,dom1,helena').split(',');
console.log(await ev(async P=>{const G=window.G,X=G.X;await G.place(0,1.6,7.2,0);G.lamp.up=true;for(const m of [...G.ai.mobs])G.ai.rm?.(m);const o=[];let i=0;for(const n of P){const a=await X.im.dodaj(n,2,-1.8+i*1.2,1.6,3.9,0);a.vis=true;o.push(n+':'+!!a.J.rig);const b=await X.im.dodaj(n,2,-1.8+i*1.2,1.6,2.0,Math.PI);b.vis=true;i++;}for(let i=0;i<40;i++){G.lamp.q=1;G.p.yaw=0;G.p.pitch=-.05;await B.tick(1);await new Promise(r=>setTimeout(r,12));}return o.join(' ');},P));
await sh('po1');await ev(async()=>{const G=window.G;await G.place(0,1.6,-1.2,Math.PI);for(let i=0;i<30;i++){G.lamp.up=true;G.p.yaw=Math.PI;G.p.pitch=-.05;await B.tick(1);await new Promise(r=>setTimeout(r,12));}});await sh('po2');
