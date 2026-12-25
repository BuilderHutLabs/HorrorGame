// goście w ciemności i w świetle: ID="vol2,dom1" ; robi zdjęcia sh/go_<id>_{c,r,l}
const IDS=(process.env.ID||'vol2,vol1,death,dom1').split(','),X0=+(process.env.X||0),Z0=+(process.env.Z||-2.5);
await ev(()=>{G.ai.clear(true);G.god=true;G.ai.still=false;});await ev(()=>B.tick(200));await sleep(300);
for(const id of IDS){await ev(async([id,X,Z])=>{G.ai.clear(true);G.p.x=X;G.p.z=Z;G.p.y=1.6;G.p.yaw=0;G.p.pitch=-.05;await B.lamp(false);await B.tick(70);G.p.x=X;G.p.z=Z;const m=window.M_=await G.ai.guest(id,X+.1,1.6,Z-+(window.DD||2.6),0,{act:true,sp:0});await B.tick(90);},[id,X0,Z0]);
 await ev(async()=>{await B.tick(1);G.draw();});await shot('go_'+id+'_c');
 await ev(async()=>{M_.x=M_.hx=G.p.x;M_.z=M_.hz=G.p.z-1.15;G.p.pitch=0;await B.tick(40);M_.gb=.1;await B.tick(2);G.draw();});await shot('go_'+id+'_r');
 await ev(async()=>{M_.gb=0;M_.x=G.p.x;M_.z=G.p.z-2.6;G.p.pitch=-.05;G.lamp.q=1;await B.lamp(true);await B.tick(90);await B.tick(1);G.draw();});await shot('go_'+id+'_l');}
console.log(await ev(()=>JSON.stringify([G.p.x,G.p.z,M_.w,M_.ok,M_.lit])));
