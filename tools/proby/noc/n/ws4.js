// Turoń w lustrach po ciemku i koszt rysowania
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{G.god=true;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}
 await G.place(27.4,1.6,4.6,-.35,['mir']);for(let i=0;i<40&&!(G.mir&&G.mir.ch.length>6);i++){await B.tick(3);await new Promise(r=>setTimeout(r,60));}for(let i=0;i<200&&!G.X.A.turon;i++){await B.tick(3);await new Promise(r=>setTimeout(r,10));}
 const T=G.X.A.turon;if(T){T.x=29.8;T.z=6.6;T.y=1.6;T.calm=1;}await B.tick(5);if(T){T.x=29.6;T.z=6.5;}await B.tick(1);});await sh('tl1');
console.log(await ev(async()=>{const T=G.X.A.turon,R=G.r||G.ren||G.renderer;const t=[];for(let i=0;i<6;i++){const a=performance.now();G.draw();t.push(performance.now()-a);}return'turon '+(T?T.mode+' '+[T.x,T.y,T.z].map(v=>v.toFixed(1)):'brak')+' rysowanie '+t.map(v=>v.toFixed(0))+' rt '+(G.mir.rt?G.mir.rt.width+'x'+G.mir.rt.height:'')+' ekran '+innerWidth+'x'+innerHeight;}));
