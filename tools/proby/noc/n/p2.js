// poniedziałek: sień o zmierzchu i po ciemku, szatnia
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{window.G.god=true;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}});
const na=(x,y,z,yaw,pit,l,n)=>ev(async([x,y,z,yaw,pit,l,n])=>{const G=window.G;await G.place(x,y,z,yaw);G.p.pitch=pit;G.lamp.up=!!l;G.lamp.q=1;for(let i=0;i<(n||60);i++){await B.tick(1);if(i%3===0)await new Promise(r=>setTimeout(r,8));}G.p.yaw=yaw;G.p.pitch=pit;return{cur:G.W.cur,day:G.day,mobs:G.ai.mobs.length,lab:document.getElementById('prompt')?.textContent,uses:G.uses.filter(u=>Math.hypot(u.x-G.p.x,u.z-G.p.z)<3&&Math.abs(u.y-G.p.y)<2.5).map(u=>typeof u.label==='function'?u.label():u.label)};},[x,y,z,yaw,pit,l,n]);
for(const w of (process.env.W||'').split('|')){const[nm,...a]=w.split(',');const v=a.map(Number);console.log(nm,JSON.stringify(await na(...v)));await sh('p2'+nm);}
