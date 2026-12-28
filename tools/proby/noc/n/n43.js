require('/home/user/w/n/lib.js');const{sh,st}=mk(ev,shot);
// strych: co tam widać, z lampą i bez
let i=0;for(const[x,z,yaw,l]of[[-18.2,-3.5,-1.57,0],[-18.2,-3.5,-1.57,1],[-16.5,-1.5,-.6,1],[-15,0,2.6,1],[-11.2,-1.5,1.57,1],[-8,-1,-1.57,1],[-19.6,-1.2,0,0]]){await ev(async([x,z,yaw,l])=>{G.god=true;await G.place(x,14.2,z,yaw,['tow']);await B.tick(8);B.lamp(!!l);await B.tick(30);},[x,z,yaw,l]);await sh('st'+i++);}
console.log(await ev(()=>JSON.stringify([G.p.x,G.p.y,G.p.z,G.X.eq.rz&&Object.keys(G.X.eq.rz)])));
