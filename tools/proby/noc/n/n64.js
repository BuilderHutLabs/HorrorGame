// świeca przy górnych drzwiach: widok spod drzwi gabinetu, ze środka biblioteki i z galerii
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{G.god=true;await G.place(-12.2,1.6,-.5,3.14,['lib','hall']);await B.tick(130);const v=(x,y,z,tx,ty,tz)=>{const p=G.p;p.x=x;p.y=y;p.z=z;p.vx=p.vz=0;p.yaw=Math.atan2(-(tx-x),-(tz-z));p.pitch=Math.atan2(ty-y-1.62,Math.hypot(tx-x,tz-z));};window.V=v;v(-12.6,1.6,-.4,-11.6,7.2,4.6);await B.tick(2);});await sh('a');
await ev(async()=>{V(-17.4,1.6,6.4,-11.6,7.2,4.6);await B.tick(2);});await sh('b');
await ev(async()=>{V(-20.2,1.6,-3.4,-12.2,2.4,-1.5);await B.tick(2);});await sh('d');
await ev(async()=>{V(-11,7,.2,-11.2,8,4.6);await B.tick(2);});await sh('c');
console.log(await ev(()=>B.out()+G.X.A.turon?.mode));
