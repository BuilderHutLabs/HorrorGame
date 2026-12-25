// Galeria biblioteki: luneta przy oknie i szafka z katalogiem gości
import {loadChar,mkChar,Turon} from './chars.js';
import {pxH} from './fx.js';
import {MASKI} from './rzeczy.js';
import {S} from './audio.js';
import {ui,opt,touch} from './ui.js';
const PI=Math.PI,el=i=>document.getElementById(i),cl=(x,a,b)=>x<a?a:x>b?b:x,H=Math.hypot;
export function galeria(X){const {G,W,A,L,p,bg}=X,wolno=()=>!A.turon&&!G.full&&!G.camF&&!G.gold&&(A.nd??99)>3;const K={z:0,i:0,n:0};
 // ---------- katalog: jedna karta na jednego gościa ----------
 const TA=['owl','moon','swan','peacock','butterfly','bear','crow','stork','goat','cat','fox'].filter(i=>MASKI[i]);
 G.on('Wyjmij kartę',-11.16,7.9,8.24,1.9,async()=>{const z=K.z===1;if(z)K.z=2;const id=z?'zofia':TA[K.i++%TA.length];await X.note('karta',id,!z&&G.masks.includes(id),G.who);},{cos:.35,pre:()=>X.grz('karta',TA[0],G.masks.includes(TA[0]),G.who)});
 // ---------- luneta: widać bramę i samochód ----------
 // miejsca, w których stoi, kiedy znowu na niego spojrzysz: x, z, wysokość oczu kamery nad nim, pole widzenia
 const MI=[[-.95,133.6,17],[-.7,121,14],[-.9,109,16],[-1.1,99.4,24],[-1.15,92.4,40]],C=[-1.2,2.75,88];
 const patrz=async()=>{const s=[p.x,p.y,p.z,p.yaw],n=K.n++,up=L.up,q=L.q,hd=[],lm=G.lockMove,run=G.run,cl0=[G.gt,G.gp,G.gpL];let ev=null,full=false,step=0,wyj=0,cel1=[1.2,1.35,134.5],cel=cel1,a=[...cel],fv=0,t=0,mg=0,ch=0,ft=0;
  const zoom=f=>{G.fovA=(G.port?f*1.45:f)-G.fov0;};
  const mk=async(nm,x,z,ry,pz)=>{const c=mkChar(await loadChar(nm),2,pz);await c.m.p;c.at(x,0,z,ry,W.Z.front);G.sc.add(c.o);G.actors.push(c);hd.push(c);return c;};
  G.lockMove=99;G.lockUse=1;A.still=true;L.up=false;ui.play(0);ui.veil(1,.35);S.play('kartka',{vol:.4,rate:.6});try{await G.wait(.4);await G.place(-1.2,0,86,PI,['front','lib','hall']);L.ban=1;const pan=n?null:await mk('vol2',MI[0][0],MI[0][1],PI,'c0');
   // WTEDY aleją idzie korowód
   await Promise.all([['dom1',-1.9,108,2.9],['vol4',1.8,109.5,-2.95],['vol3',-1.8,114.5,3.0],['pair2',2.0,116.5,-3.],['vol1',-1.3,120.5,2.95]].map(([nm,x,z,ry])=>mk(nm,x,z,ry,'a')));const T=new Turon(await loadChar('turon'),2);await T.m.p;T.at(.1,0,113,PI,W.Z.front);T.m.u.uSha.value.x=0;G.sc.add(T.o);G.actors.push(T);hd.push(T);
   let zo=null;if(n===1){zo=await G.act('zosia',.2,0,122.6,PI,'wave',3);hd.push(zo);}
   G.camF=(c,tt)=>{const y=cl(p.yaw-PI,-.5,.5)*.22,x=cl(p.pitch,-.5,.5)*.16;c.position.set(...C);const dx=a[0]-C[0],dy=a[1]-C[1],dz=a[2]-C[2];c.rotation.set(Math.atan2(dy,H(dx,dz))+x+.0016*Math.sin(tt*1.3)+.0010*Math.sin(tt*3.1),Math.atan2(-dx,-dz)+y+.0018*Math.sin(tt*.9),0);};
   p.yaw=PI;p.pitch=0;fv=17;zoom(fv);el('oko').className='on';G.lockUse=0;G.lockMove=99;G.nohand=1;ui.play(1);G.gp=G.gpL=null;ui.goal('');ui.veil(0,.5);
   G.onban=()=>{ch=1;};const u=G.on('Odsuń się',p.x,p.y+1,p.z,9,()=>{wyj=1;},{cos:-2,ry:9});ui.tip(touch?'Dotknij płomienia, żeby zobaczyć, jak było.':'Naciśnij F, żeby zobaczyć, jak było.',5);
   const mrug=async f=>{ui.veil(1,.05);await G.wait(.10);await f();ui.veil(0,.14);};
   const krok=()=>{step++;const m=MI[step];if(m&&pan){pan.o.position.set(m[0],0,m[1]);pan.v=(pan.v+1)%3;pan.pose('c'+pan.v);fv=m[2];cel1=cel=[m[0],1.45,m[1]];a=a.map((v,i)=>v+(cel[i]-v)*.75);zoom(fv);S.at('silk',{x:p.x,y:2,z:p.z+4},{vol:.25+.12*step,ref:3,occ:0});if(step>1)S.play('cue_reveal',{vol:.22+.14*step,wet:.4});G.fear=Math.max(G.fear,.15*step);}};
   if(pan){pan.light();pan.m.u.uSha.value.x=1;}for(const c of hd)c.light?.();
   await G.until(dt=>{t+=dt;mg+=dt;if(full&&!ev&&(ft+=dt)>3.6)ch=1;if(pan&&!full){const o=pan.o.position;pan.up(dt,0,.05,step>3?1:0,0,opt.calm);pan.oczy(1.2,pxH);}
    else pan?.oczy(0,pxH);T.up(dt,full?1.3:0);T.o.position.z-=full?dt*.35:0;zo?.up(dt);for(let i=0;i<3;i++)a[i]+=(cel[i]-a[i])*Math.min(1,dt*1.6);
    if(ch&&!ev){ch=0;mg=0;ft=0;ev=1;full=!full;S.play(full?'burn':'lampdn',{vol:.5});if(full)S.play('sanie',{vol:.45});bg(()=>mrug(async()=>{G.setFull(full);cel=full?[-.2,1.25,113]:cel1;a=[...cel];zoom(full?21:fv);if(pan)pan.pose(full?'a':'c'+pan.v);if(!full)krok();}).finally(()=>{ev=null;}));}
    // sam się przybliża, kiedy mrugniesz
    if(!ev&&!full&&pan&&mg>(step?3.3:5)){mg=0;ev=1;bg(()=>mrug(async()=>krok()).finally(()=>{ev=null;}));}
    return wyj||pan&&step>=MI.length;});G.off(u);G.onban=null;
   if(pan&&!wyj&&!opt.calm){// ostatni krok: stoi po drugiej stronie szkła
    ui.play(0);pan.o.position.set(C[0]+.05,1.02,C[2]+.92);pan.pose('r0');pan.up(.2,0,.0,1,0);pan.up(.2,0,.0,1,0);G.fovA=0;a=[C[0]+.05,2.62,C[2]+.92];cel=[...a];ui.veil(0,.02);S.cue('near');S.play('scare_guest',{vol:.9});G.shock=.9;G.shake=.5;G.fear=1;navigator.vibrate?.([70,30,160]);let s_=0;await G.until(dt=>{s_+=dt;pan.up(dt,0,0,1,0);pan.oczy(1.5,pxH);return s_>.62;});}
   ui.veil(1,wyj?.25:.04);await G.wait(wyj?.3:.35);
  }finally{for(const c of hd)G.rm(c);G.camF=null;G.fovA=0;G.nohand=0;G.onban=null;L.ban=0;el('oko').className='';if(G.run===run){G.setFull(false);L.up=false;L.q=Math.max(q,.6);await G.place(...s,['lib','hall']);G.lockMove=lm;G.lockUse=0;A.still=false;A.grace=Math.max(A.grace,4);[G.gt,G.gp,G.gpL]=cl0;if(G.gt)ui.goal(G.gt);ui.play(1);ui.veil(0,wyj?.4:.9);}}
  if(!wyj&&n===0){await G.wait(.9);S.at('szept',{x:p.x,y:p.y+1.5,z:p.z-1.4},{vol:1.2,ref:1.2,occ:0,wet:.3});}};
 G.on('Spójrz przez lunetę',-18.2,8.36,8.12,1.6,patrz,{cos:.2,if:wolno});return K;}
