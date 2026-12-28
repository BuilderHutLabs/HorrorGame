// kreski przy drzwiach, szpara w drzwiach, stolik z bliska
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await st(9);await zamknij();await st(2);
const pose=(x,y,z,yaw,pitch,n)=>ev(async([x,y,z,yaw,pitch,n])=>{G.p.x=x;G.p.y=y;G.p.z=z;G.p.yaw=yaw;G.p.pitch=pitch;await B.tick(n||4);},[x,y,z,yaw,pitch,n]);
await pose(0,1.6,15.5,0,.02);await sh('k1');await pose(-1.4,1.6,11.0,.42,.05);await sh('k2');await pose(0,1.6,10.7,0,-.02);await sh('k3');
