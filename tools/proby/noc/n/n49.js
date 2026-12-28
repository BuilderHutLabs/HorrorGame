require('/home/user/w/n/lib.js');const{sh,st}=mk(ev,shot);
// figurki z bliska
await ev(async()=>{G.god=true;await G.place(-16.2,7.6,-2.3,0,['tow','hall']);B.face(-16.7,-3.7);await B.tick(30);const T=await G.X.A.spawn(3.4,5.4,1.6,null,{prac:0});T.calm=1;await B.tick(90);T.x=3.4;T.z=5.4;await B.tick(60);const m=G.actors.find(a=>a.o.scale.x<.1);window.M=m.o.position;G.ghost={x:-16.7,y:9,z:-3.2,R:2.4,k:.9,c:[1,.7,.42]};G.camF=c=>{c.position.set(M.x,M.y+.22,M.z+.30);c.rotation.set(-.55,0,0,'YXZ');};});await sh('t');
await ev(()=>{G.camF=c=>{const D=G.W.Z.tow.J.marks.doll,k=D[3],p=G.p;c.position.set(D[0]+p.x*k,D[1]+p.y*k+.18,D[2]+p.z*k+.26);c.rotation.set(-.5,0,0,'YXZ');};G.p.yaw=Math.PI-.4;});await st(.1);await sh('g');
await ev(async()=>{G.camF=null;G.ghost=null;await G.place(-11.4,7.6,-3.0,0,['tow']);B.face(-10.7,-2.32);G.p.pitch=-.75;await B.tick(60);});await sh('m');
