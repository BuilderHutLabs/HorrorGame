// po złapaniu: kiedy pobudka, ile świec, czy da się dalej grać (bez zrzutów w trakcie, z czasem rzeczywistym)
require('/home/user/w/n/lib.js');const{sh,st}=mk(ev,shot);const T0=Date.now(),cz=()=>((Date.now()-T0)/1000).toFixed(1)+'s';
console.log(cz(),await ev(async()=>{G.god=false;await B.tick(20);await G.place(13,1.6,6.8,1.5,['dining','hall']);await B.tick(10);const A=G.X.A;for(let i=0;i<400&&!A.turon;i++)await B.tick(1);const T=A.turon;if(!T)return'brak';T.x=15.5;T.z=6.8;T.y=1.6;A.grace=0;A.spot(T,'blisko',1);B.face(15.5,6.8);let t=0;for(;t<14&&!G.dead;t+=1/30)await B.tick(1);return'złapany po '+t.toFixed(1)+' tryb '+T.mode;}));
for(let k=0;k<6;k++)console.log(cz(),await ev(async()=>{for(let i=0;i<60;i++){await B.tick(1);if(i%6==0)await new Promise(r=>setTimeout(r,10));}return JSON.stringify({t:+B.t.toFixed(0),ch:G.ch,zyc:G.f.zyc,dead:G.dead,p:[G.p.x,G.p.y,G.p.z].map(v=>+v.toFixed(1)),lock:G.lockMove});}));
await sh('po');console.log(cz(),'zrzut');
console.log(cz(),await ev(async()=>{const r=[await B.go(-13,-4.8,{y:7.6,r:.4,max:10})];return JSON.stringify([r,G.f.zyc,[G.p.x,G.p.y,G.p.z].map(v=>+v.toFixed(1)),B.out()]);}));
