// widoki z dowolnych miejsc: WI='nazwa|strefy|x,y,z|tx,ty,tz|l' (l = lampa w górze), rozdzielone ';'
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{G.god=true;await B.tick(20);});
for(const q of process.env.WI.split(';')){const[n,s,a,b,l]=q.split('|');console.log(n,await ev(async([s,a,b,l])=>{const[x,y,z]=a,[tx,ty,tz]=b;await G.place(x,y,z,Math.atan2(-(tx-x),-(tz-z)),s.split(','));if(l){G.lamp.q=1;await B.lamp(true);}else await B.lamp(false);await B.tick(l?16:6);const p=G.p;p.x=x;p.z=z;p.vx=p.vz=0;p.yaw=Math.atan2(-(tx-x),-(tz-z));p.pitch=Math.atan2(ty-p.y-1.62,Math.hypot(tx-x,tz-z));await B.tick(2);return[G.W.cur,p.x,p.y,p.z].map(v=>v.toFixed?+v.toFixed(2):v).join(' ');},[s,a.split(',').map(Number),b.split(',').map(Number),l]));await sh(n);}
