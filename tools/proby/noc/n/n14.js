// Hrabia przychodzi do światła: lampa w górze w różnych salach
require('/home/user/w/n/lib.js');
const{sh,st,zamknij}=mk(ev,shot);
 const M=JSON.parse(process.env.M||'[[3,1.6,5,1.2,"hall"]]');
 await ev(async()=>{const G=window.G;G.god=false;await B.tick(20);for(let i=0;i<200&&!G.X.hrS().h;i++){await B.tick(1);await new Promise(r=>setTimeout(r,50));}});
 for(const [x,y,z,yaw,n] of M){
  await ev(async([x,y,z,yaw,n])=>{const G=window.G;await G.place(x,y,z,yaw,[n]);await B.tick(20);window.LOG=[];G.lamp.q=1;B.lamp(true);},[x,y,z,yaw,n]);
  const r=await ev(async()=>{const G=window.G,L=G.lamp,o=[];let t=0,z=0,wid=0;for(let i=0;i<30*34&&!wid;i++){await B.tick(1);t+=1/30;if(L.q<.25)L.q=1;await 0;const h=G.hr;if(h&&h.a.vis&&!z){z=1;o.push('przyszedł '+t.toFixed(1)+' d='+Math.hypot(h.o.position.x-G.p.x,h.o.position.z-G.p.z).toFixed(1)+' '+[h.o.position.x,h.o.position.y,h.o.position.z].map(v=>v.toFixed(1)));wid=1;}}return o.join('; ')||('nie przyszedł po '+t.toFixed(0)+' '+JSON.stringify(G.X.hrS())+JSON.stringify([L.up,L.r,L.q,G.full,G.wv,G.dead,G.hid,!!G.camF,G.lockMove,G.X.iz.wPrac(),!!G.X.A.turon]));});
  console.log(n,r);
  await ev(async()=>{const G=window.G,h=G.hr;if(h){const o=h.o.position;G.p.yaw=Math.atan2(-(o.x-G.p.x),-(o.z-G.p.z));G.p.pitch=-.02;for(let i=0;i<20;i++)await B.tick(1);}});await sh('hr_'+n+'1');
  // odwraca się i liczy kroki
  const r2=await ev(async()=>{const G=window.G,h=G.hr;if(!h)return'brak';const o=[];const d=()=>Math.hypot(h.o.position.x-G.p.x,h.o.position.z-G.p.z);const y=G.p.yaw;G.p.yaw=y+Math.PI;let t=0,k=d();for(let i=0;i<30*5;i++){await B.tick(1);t+=1/30;G.lamp.q=1;await 0;if(d()<2.6)break;}o.push('po odwróceniu '+t.toFixed(1)+' s d='+d().toFixed(2));G.p.yaw=Math.atan2(-(h.o.position.x-G.p.x),-(h.o.position.z-G.p.z));for(let i=0;i<12;i++)await B.tick(1);return o.join();});console.log(n,r2);await sh('hr_'+n+'2');
  // gasi lampę
  const r3=await ev(async()=>{const G=window.G,h=G.hr;if(!h)return'brak';B.lamp(false);let t=0;for(let i=0;i<90&&G.hr;i++){await B.tick(1);t+=1/30;await 0;}return'zniknął po '+t.toFixed(1)+' s; dead='+!!G.dead+' fearMin='+G.fearMin;});console.log(n,r3);
 }
 // zostaje w świetle i nie patrzy: łapie
 if(process.env.ZLAP){const r=await ev(async()=>{const G=window.G;let t=0;B.lamp(true);for(let i=0;i<30*45;i++){await B.tick(1);t+=1/30;if(G.lamp.q<.3)G.lamp.q=1;const h=G.hr;if(h&&h.a.vis)G.p.yaw=Math.atan2((h.o.position.x-G.p.x),(h.o.position.z-G.p.z));await 0;if(G.dead)break;}return'dead='+G.dead+' po '+t.toFixed(1);});console.log(r);for(const s of[.4,1,1.2,2]){await st(s);await sh('zl_'+s);}await ev(()=>new Promise(r=>setTimeout(r,6000)));await st(2);await sh('zl_po');console.log(await ev(()=>JSON.stringify({zyc:G.f.zyc,p:[G.p.x,G.p.y,G.p.z].map(v=>+v.toFixed(1)),dead:G.dead,ch:G.ch})));}

