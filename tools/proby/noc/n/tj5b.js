// pościg w murze: Turoń tuż za graczem, szafa, tylna ścianka, schody albo wnęka
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
console.log(await ev(async()=>{const o=[];await B.tick(20);G.fall=0;let zl=0;const c0=G.caught.bind(G);G.caught=(...a)=>{if(!zl)o.push('ZŁAPANY t='+B.t.toFixed(1)+' '+[G.p.x,G.p.z,G.p.y].map(v=>v.toFixed(1)));zl=1;G.dead=0;};G.X.zapis=()=>{};
 await G.place(-19.7,1.6,-7.9,Math.PI/2,['lib']);await B.tick(10);G.f.tur=1;const A=G.X.A;const T=await A.spawn(-14.6,-6.5,1.6,null,{prac:0});T.mode='rwie';T.hot=5;T.tx=G.p.x;T.tz=G.p.z;B.face(-21,-7.9);await B.use('Schowaj się',{n:20});await B.tick(3);o.push('tryb '+[T.mode,T.nd?.toFixed(1),!!G.hid].join());if(T.mode!=='rwie'){T.mode='rwie';}
 const{inp}=await import('./src/ui.js');inp.toss=true;for(let i=0;i<30;i++){await B.tick(1);await new Promise(r=>setTimeout(r,20));}o.push('w murze '+G.W.cur+' pogoń '+!!G.X.pj.gon()+' T='+(!!A.turon));
 const T2=()=>A.turon?[A.turon.x,A.turon.z,A.turon.y].map(v=>v.toFixed(1)).join():'-';
 const go=async(x,z,q={})=>{const r=await B.go(x,z,{r:.35,run:1,line:1,max:12,...q});o.push([x,z,r,'t'+B.t.toFixed(1),'y'+G.p.y.toFixed(1),'T '+T2(),'V'+(G.fear||0).toFixed(1),zl?'!':''].join(' '));};
 const TR=[[-23.3,-8.4],[-27.5,-8.35],[-27.5,-7.25],[-22.6,-7.2],[-22.6,-3.4],[-36,-3.4],[-36,-5.2],[-41.1,-5.2],[-41.1,-7.4,'stop']];for(const[x,z,k]of TR){if(zl)break;await go(x,z,{cr:!!k});if(k==='stop'){for(let i=0;i<12&&!zl;i++){await B.tick(30);o.push('czeka T '+T2()+' '+!!G.X.pj.gon());}}}
 return o.join('\n');}));await sh('koniec');
