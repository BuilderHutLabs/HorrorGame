// błazen: sama końcówka rozmowy, po zapaleniu lampy (KA = kąty patrzenia względem fotela)
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const TG=process.env.TG||'bk';
await ev(async()=>{for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}const G=window.G;await G.place(.2,1.6,-10.8,0);const c=G.X.bl.C,p=G.p;const look=()=>{p.yaw=Math.atan2(-(c[0]-p.x),-(c[2]-p.z));p.pitch=-.1;};
 const cz=async(s,w)=>{for(let i=0;i<s*30;i++){look();G.lamp.up=false;await B.tick(1);if(i%3===0)await new Promise(r=>setTimeout(r,5));if(w&&w())return true;}};await cz(14,()=>document.querySelectorAll('#liL button').length);document.querySelectorAll('#liL button')[1].click();await cz(14,()=>/zapal/.test(document.getElementById('sub')?.textContent||''));await cz(1.7);});
console.log('przed',JSON.stringify(await ev(()=>window.G.ai.mobs.filter(m=>m.ko).map(m=>m.gone?0:+Math.hypot(m.x-G.p.x,m.z-G.p.z).toFixed(1)))));
await ev(async()=>{const G=window.G;G.lamp.up=true;await B.tick(10);B.draw();});await ev(async()=>{B.draw();await B.tick(4);B.draw();});await sh(TG+0);
for(const[i,a]of(process.env.KA||'1.2,2.4,3.6').split(',').entries()){await ev(async a=>{const G=window.G;for(let i=0;i<8;i++){G.p.yaw=a;await B.tick(1);}B.draw();},+a);await sh(TG+(i+1));}
