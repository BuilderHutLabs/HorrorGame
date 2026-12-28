require('/home/user/w/n/lib.js');const{sh,st}=mk(ev,shot);
console.log(await ev(async()=>{G.god=false;await B.tick(20);await G.place(13,1.6,6.8,1.5,['dining','hall']);await B.tick(10);const A=G.X.A;for(let i=0;i<400&&!A.turon;i++)await B.tick(1);const T=A.turon;if(!T)return'brak';T.x=15.5;T.z=6.8;T.y=1.6;A.grace=0;A.spot(T,'blisko',1);B.face(15.5,6.8);let t=0;for(;t<14&&!G.dead;t+=1/30)await B.tick(1);return'złapany po '+t.toFixed(1)+' tryb '+T.mode+' eq '+JSON.stringify(G.f.eq);}));
for(let i=0;i<6;i++){await ev(async()=>{for(let i=0;i<9;i++){await B.tick(1);await new Promise(r=>setTimeout(r,33));}});await sh('s'+i);}
await ev(async()=>{for(let i=0;i<30*9;i++){await B.tick(1);await new Promise(r=>setTimeout(r,20));}});await sh('po');
console.log(await ev(()=>JSON.stringify({ch:G.ch,zyc:G.f.zyc,eq:G.f.eq,dead:G.dead,p:[G.p.x,G.p.y,G.p.z].map(v=>+v.toFixed(1)),lock:G.lockMove,tow:G.W.D.tow.lock,T:G.X.A.turon&&[G.X.A.turon.mode,G.X.A.turon.x.toFixed(0),G.X.A.turon.y.toFixed(0)]})));
