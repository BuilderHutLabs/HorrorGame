// Szatnia pod sienią: okrycia na wieszakach mają wagę. Rozsuwają się przed kimś, kto idzie, i kołyszą się za nim jeszcze chwilę.
// Tak samo rozsuwają się przed Turoniem, przed wroną i przed kimś, kogo nie widać: po samych płaszczach widać, że ktoś idzie.
import {U,KOL} from './gl.js';
import {S} from './audio.js';
const H=Math.hypot,cl=(x,a,b)=>x<a?a:x>b?b:x,rnd=Math.random;
export const FS=-1.87,HAK=FS+1.68;                                     // podłoga i wysokość drążków
export const RZ=[-2.91,-1.47,-.03,1.41,2.84,4.28,5.72,7.16],XA=-7.75,XB=4.15;   // rzędy wieszaków i ich końce
export function szatnia(X){
 const{G}=X,W=G.W,p=G.p,q=X.sz={kto:[],n:0,ruch:0};let C=null,N=0,maly=-1,ost=null;
 // stan okrycia: x,z środka, wychylenie, prędkość, skręt, prędkość skrętu, faza
 const wczytaj=Z=>{const e=Z.J.extra.find(e=>e[0]==='okrycia');if(!e)return;N=e[2].length;maly=e[3];C=e[2].map(([x,z],i)=>({x,z,i,ox:0,oz:0,vx:0,vz:0,a:0,w:0,f:rnd()*6.28,r:RZ.findIndex(r=>Math.abs(r-z)<.2)}));q.C=C;q.maly=maly;
  for(const c of C)KOL.set([c.x,c.z,c.i===maly?FS+1.02:HAK,c.i===maly?0:.55],(256+c.i)*4);for(let i=N;i<256;i++)KOL[(256+i)*4+2]=-99;pisz();};
 const pisz=()=>{for(const c of C)KOL.set([c.ox,c.oz,c.a,0],c.i*4);U.tKol.value.needsUpdate=true;};
 // pchnięcie: okrycie odsuwa się od środka idącego, a to, co ma wprost przed sobą, zjeżdża na bok
 const pchnij=(k,dt)=>{const r=k.r||.50,sp=H(k.vx||0,k.vz||0);let m=0;for(const c of C){const dx=c.x+c.ox*.8-k.x,dz=c.z+c.oz*.8-k.z,d=H(dx,dz);if(d>r)continue;let nx=dx/(d||1),nz=dz/(d||1);if(sp>.15){const ux=k.vx/sp,uz=k.vz/sp;let l=nx*-uz+nz*ux;const s=l||(c.i%2?1:-1);l=Math.sign(s)*Math.max(.62,Math.abs(l));const f=(nx*ux+nz*uz)*.55;nx=-uz*l+ux*f;nz=ux*l+uz*f;const n=H(nx,nz)||1;nx/=n;nz/=n;}
   const o=r-d,F=o*62+sp*3.2;c.vx+=nx*F*dt*(c.i===maly?.35:1);c.vz+=nz*F*dt;c.w+=(nx*(c.r%2?1:-1)*2.2+nz*1.4)*Math.min(1.4,.5+sp)*dt*3.2;c.dot=1;m=Math.max(m,o/r*Math.min(1,sp/2));}return m;};
 let cisza=0,zam=0;
 q.tick=dt=>{const Z=W.Z.szat;if(Z!==ost){ost=Z;C=null;if(Z)wczytaj(Z);}if(!C||!W.vis.has('szat')){if(q.schyl||G.cof){q.schyl=0;G.schyl=G.cof=0;}return;}dt=Math.min(dt,.05);for(const c of C)c.dot=0;
  const wn=p.y<FS+1.2,T=G.ai.turon,L=[];if(wn&&!G.camF)L.push({x:p.x,z:p.z,vx:p.vx,vz:p.vz,r:p.cr?.44:.50,ja:1});if(T&&!T.off&&T.y<FS+1.2)L.push({x:T.x,z:T.z,vx:(T.x-(q.tx??T.x))/dt,vz:(T.z-(q.tz??T.z))/dt,r:.66,g:1});if(T){q.tx=T.x;q.tz=T.z;}
  for(const m of G.ai.mobs)if(m!==T&&m.y<FS+1.2&&!m.off){L.push({x:m.x,z:m.z,vx:(m.x-(m.kx??m.x))/dt,vz:(m.z-(m.kz??m.z))/dt,r:.46});m.kx=m.x;m.kz=m.z;}
  for(const k of q.kto)L.push(k);
  // wyciągnięta lampa rozchyla sukno, a kiedy jest ciasno, ręka ją cofa
  let bl=0;if(wn){const sx=-Math.sin(p.yaw),sz=-Math.cos(p.yaw);for(const c of C){const dx=c.x+c.ox*.7-p.x,dz=c.z+c.oz*.7-p.z,a=dx*sx+dz*sz,b=Math.abs(dx*sz-dz*sx);if(a>0&&a<1.15&&b<.42)bl=Math.max(bl,1-cl((a-.62)/.45,0,1));}if(G.lamp.up){const f=U.uL.value;L.push({x:f.x,z:f.z,vx:0,vz:0,r:.30});}}G.cof=(G.cof||0)+(bl-(G.cof||0))*Math.min(1,dt*6);let mj=0,ob=0,on=null;for(const k of L){const m=pchnij(k,dt);if(k.ja)mj=m;else if(m>ob){ob=m;on=k;}}
  // wahadło: ciężar, sprężyna drążka, opór; drobny przeciąg nie daje im całkiem zamrzeć
  const t=G.t;q.ruch=0;for(const c of C){const k=c.i===maly?16:9.6,b=c.dot?3.2:.95;c.vx+=(-c.ox*k-c.vx*b+.05*Math.sin(t*.63+c.f))*dt;c.vz+=(-c.oz*k-c.vz*b+.07*Math.sin(t*.81+c.f*1.7))*dt;c.ox=cl(c.ox+c.vx*dt,-.46,.46);c.oz=cl(c.oz+c.vz*dt,-.46,.46);c.w+=(-c.a*7.5-c.w*(c.dot?2.6:1.05))*dt;c.a=cl(c.a+c.w*dt,-1.25,1.25);if(!c.dot)q.ruch=Math.max(q.ruch,H(c.vx,c.vz));}
  pisz();
  // szelest: pod ręką gracza i ten, który słychać z boku
  if((cisza-=dt)<0&&mj>.10&&p.sp>.4){cisza=.34+rnd()*.12;S.play('silk',{vol:cl(mj*1.5,.18,.62)*(p.cr?.45:1),rate:.72+rnd()*.22});if(p.run)G.noise(p.x,p.z,4.5);}
  if((zam-=dt)<0&&ob>.06&&on){zam=.36+rnd()*.14;S.at('silk',{x:on.x,y:FS+1,z:on.z},{vol:cl(ob*1.7,.3,1),ref:2.4,rate:.66+rnd()*.2,occ:0});}
  // pod drążkiem trzeba schylić głowę
  let s=0;if(wn&&p.x>XA-.12&&p.x<XB+.12)for(const r of RZ)s=Math.max(s,1-cl((Math.abs(p.z-r)-.20)/.34,0,1));q.schyl=s;G.schyl=s*(p.cr?0:.46);};
 return q;}
