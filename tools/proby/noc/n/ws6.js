require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const e=async f=>console.log(await ev(f));
await ev(async()=>{G.god=true;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}});
const v=async(n,x,y,z,yaw,pi,zs)=>{await ev(async a=>{await G.place(a[1],a[2],a[3],a[4],a[6]);G.p.pitch=a[5];await B.tick(8);},[n,x,y,z,yaw,pi,zs]);await sh(n);};
await v('sc2',49.9,1.6,-4.7,1.57,-.35,['ora','kit']);await v('sc4',44.4,1.6,-3.75,3.14,-.15,['ora']);await v('sc5',34.4,1.6,6.6,3.14,-.05,['mir']);
await ev(async()=>{await G.place(49.9,1.6,-4.7,1.57,['ora','kit']);G.lamp.q=1;await B.lamp(true);await B.tick(16);G.p.pitch=-.3;await B.tick(2);});await sh('sc6');
