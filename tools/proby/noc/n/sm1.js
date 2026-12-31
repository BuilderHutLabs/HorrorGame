// śmierć i powrót: goście, Hrabia i Turoń zabierają po świecy, a po trzeciej jest bal i noc od nowa
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const ILE=+(process.env.ILE||2);
await ev(async()=>{for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}});
for(let k=0;k<ILE;k++){
 console.log(k,JSON.stringify(await ev(async k=>{const G=window.G;G.god=false;G.X.A.grace=0;const z0=G.f.zyc,n0=G.f.nc||0;await G.place(-5,7.6,7.7,1.57,['hall']);await B.tick(6);
   const T=await G.X.A.spawn(-7.6,7.7,7.6,null,{prac:0});G.X.A.grace=0;G.caught('turon',T.c);let t=0;while(t<900&&!(G.f.nc>n0&&!G.dead&&G.lockMove<=0&&!G.camF)){await B.tick(1);t++;await new Promise(r=>setTimeout(r,8));if(G.bal)break;}
   return{t,zyc:[z0,G.f.zyc],nc:G.f.nc,zl:G.f.zl,p:[G.p.x,G.p.y,G.p.z].map(v=>+v.toFixed(2)),bal:G.bal,ch:G.ch,sv:JSON.parse(localStorage.getItem('ostatki3.save')||'{}').ch};},k)));await sh('sm'+k);}
