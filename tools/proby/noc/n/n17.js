// przegrany dyżur: gracz nic nie robi; ZYC=1 → bal
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
console.log(await ev(async()=>{const r=[];let t=0;await B.tick(20);for(;t<60&&!G.dead;t+=1/30){await B.tick(1);await 0;}r.push('złapany po '+t.toFixed(0)+' s, zyc='+G.f.zyc);return r.join();}));
for(let i=0;i<Number(process.env.K||7);i++){await ev(async()=>{for(let i=0;i<24;i++){await B.tick(1);await new Promise(r=>setTimeout(r,33));}});await sh('s'+i);}
await ev(async()=>{for(let i=0;i<30*9;i++){await B.tick(1);await new Promise(r=>setTimeout(r,15));}});await sh('po');
console.log(await ev(()=>JSON.stringify({ch:G.ch,zyc:G.f.zyc,godz:G.f.godz,dead:G.dead,full:G.full,p:[G.p.x,G.p.y,G.p.z].map(v=>+v.toFixed(1)),lock:G.lockMove,nap:document.body.innerText.replace(/\s+/g,' ').slice(0,300)})+' '+B.out()));
