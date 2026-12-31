// Błazen siedzi w fotelu na środku sali balowej, ale tylko po ciemku: przez płomień lampy podgląda gospodarz.
// Ma ubranie i głos gracza, pamięta, jak gracz zginął, i odpowie na jedno pytanie w całej grze. Kiedy mówi, w ciemności ktoś podchodzi.
// Lampa zatrzymuje tych, którzy podeszli, ale wtedy jego już nie ma.
// Flagi: pyt {1, 2, 3} zadane pytanie, bzo wysłuchane pierwsze zdanie, bz6 powiedział, że to już wszystko.
import * as THREE from 'three';
import {S} from './audio.js';
import {ui} from './ui.js';
import {loadChar,mkChar} from './chars.js';
import {T as TX,tx} from './text.js';
import {poza} from './imie.js';
const R=Math.random,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
const C=[0,1.6,-13.3],PYTANIA=['Kto napisał „Nie jedź”?','Kto zatrzymał zegar?','Kogo szuka Turoń?'];
// kto podchodzi: [kto, kąt od tego, w którą stronę patrzy gracz, jak blisko stanie na końcu]
const KTO=[['swan',PI2(.5),1.25],['cat',PI2(-.45),1.3],['peacock',.62,1.5],['dom2',-.66,1.55],['vol3',1.5,1.35],['stork',-1.55,1.4],['moon',.2,2.3]];
function PI2(a){return Math.PI+a;}
export function blazen(X,D_,I){const{G,W,A,L,p,H,PI,cl,sst,bg,iz}=X,f=G.f,lat=f.lat,q={};let a=null,CZ=null,nie=0,kg=0,gl=0,rozm=0,mw=0,cel=[0,.62,.16];
 const ciemno=()=>!L.up&&L.r<.8&&!G.full,g=[C[0],C[1]+1.05,C[2]+.12],turon=()=>A.turon&&!A.turon.off&&(A.turon.hot||A.turon.nd<8);
 X.przy('ball',Z=>{let ok=1;X.prop('fotel',...C,0,0,0,1,1);const s=[C[0],C[2],.44,-1,C[1],C[1]+1.1,1];Z.xs.push(s);X.zap(()=>{ok=0;const i=Z.xs.indexOf(s);if(i>=0)Z.xs.splice(i,1);if(a)G.rm(a);if(CZ)W.kill(CZ),CZ.removeFromParent();a=CZ=null;if(G.ghost===gh)G.ghost=null;});
  const pusty=()=>X.prop('czapka',C[0]+.04,C[1]+.50,C[2]+.10,.5,.35,.2,1,1);if(f.pyt){pusty();return;}
  bg(async()=>{const J=await loadChar(G.who==='t'?'vol4':'vol1'),c=mkChar(J,1,'a');await c.m.p;if(!ok)return;c.at(C[0],C[1],C[2]+.05,0,Z);c.vis=false;c.siad(1,.47);poza(c,G.who==='t'?[[1,.34,-.80,.42],[2,-.30,-.42,.86],[3,-.5,-.6,.6],[6,-.34,-.80,.42],[7,.30,-.42,.86],[8,.5,-.6,.6]]:[[1,.36,-.82,.36],[2,-.38,-.36,.85],[3,-.5,-.5,.6],[6,-.36,-.82,.36],[7,.38,-.36,.85],[8,.5,-.5,.6]]);G.sc.add(c.o);G.actors.push(c);a=c;CZ=W.item('czapka');CZ.zone(Z);CZ.matrixAutoUpdate=false;CZ.visible=false;G.sc.add(CZ);const E=c.J.rig.e[0];gl=new THREE.Matrix4().makeTranslation(0,E[1]+.035,E[2]-.088);c.light();});});
 // chłodne światło nad fotelem: widać, że ktoś tu siedzi, i nic więcej
 const gh={x:C[0]+.9,y:C[1]+2.7,z:C[2]+1.5,R:6.5,k:0,c:[.40,.54,.92],st:1};
 const brzek=(v=.5)=>iz.brzek(...g,{vol:v,ref:3});
 let bt=2,po=0;bg(()=>G.until(dt=>{const tu=W.cur==='ball';if(!a){if(G.ghost===gh)G.ghost=null;return false;}const d=H(p.x-C[0],p.z-C[2]),wid=A.seen({x:C[0],y:C[1]-.4,z:C[2]});
   // kto zapali przy nim lampę, ten go traci; wraca dopiero wtedy, gdy nikt nie patrzy na fotel
   if(L.up&&d<9||turon())nie=Math.max(nie,G.t+4);const jest=tu&&ciemno()&&G.t>nie&&!f.pyt||rozm===2;if(jest!==a.vis&&(!jest||!wid||rozm===2||po===0)){a.vis=jest;po=1;if(jest)a.light();}
   CZ.visible=a.vis&&a.o.visible;kg+=((a.vis&&ciemno()?1:0)-kg)*Math.min(1,dt*2.5);gh.k=.62*kg;if(kg>.02&&tu){if(!G.ghost)G.ghost=gh;}else if(G.ghost===gh)G.ghost=null;
   if(!a.vis){return false;}
   // głowa zwisa, a potem idzie za graczem
   if(!rozm)cel=d<5.4?[cl(wr(Math.atan2(p.x-C[0],p.z-C[2])),-1.1,1.1),.30,.10]:[0,.62,.16];const k=Math.min(1,dt*(rozm?5:1.6)),t=G.t;for(let i=0;i<3;i++)a.L[i]+=(cel[i]+(rozm===2?.055*mw*Math.sin(t*(5.1+1.7*i))*Math.sin(t*2.3+i):0)-a.L[i])*k;a.licz();a.o.updateMatrixWorld(true);CZ.matrix.copy(a.o.matrixWorld).multiply(a.m.u.uBn.value[5]).multiply(gl);CZ.matrixWorldNeedsUpdate=true;
   if((bt-=dt)<0&&d<14){bt=rozm?2.4+2*R():5+4*R();brzek(rozm?.35:.6);}
   if(!rozm&&d<3.1&&G.t>q.cd&&Math.abs(wr(Math.atan2(C[0]-p.x,C[2]-p.z)-Math.atan2(-Math.sin(p.yaw),-Math.cos(p.yaw))))<.9&&!G.mowi&&!G.scena&&!G.dead&&!G.camF&&!(G.lockMove>0)&&!G.hid&&!turon()){rozm=1;bg(rozmowa);}return false;}));q.cd=0;
 // ---------- rozmowa ----------
 const rozmowa=async()=>{G.scena=1;let blisko=8.5,stop=0,M=[],koniec=0;const przer=()=>stop||(stop=G.dead?3:L.up?1:H(p.x-C[0],p.z-C[2])>5.8||W.cur!=='ball'?2:0);S.music(null,{fade:2.5});
  // mówi, dopóki jest ciemno i dopóki ktoś przy nim stoi
  const mow=async id=>{if(przer())return false;const d=S.voice(id,{pos:g,ref:3.2,w:G.who})||0;ui.sub('',tx(TX[id][1],G.who));mw=1;let t=0;await G.until(dt=>{t+=dt;return przer()||t>Math.max(1.6,d)+.3;});ui.sub('','');mw=0;if(stop)S.milcz();return!stop;};
  const p0=[p.x,p.z],y0=p.yaw;bg(async()=>{const N=await X.guests(KTO.map(([n],i)=>[n,p0[0],p0[1],-20-i,0,{pat:0,sh:0}]));if(koniec){for(const m of N)A.rm(m);return;}N.forEach((m,i)=>{m.a=y0+KTO[i][1]+.12*(R()-.5);m.ko=KTO[i][2];m.r=99;m.tk=.4+.5*i;m.gone=1;});M.push(...N);});
  // podchodzą skokami, każdy z innej strony; dopóki jest ciemno, słychać tylko kroki i jedwab
  const stan=(m,r)=>{for(const da of[0,.22,-.22,.45,-.45,.7,-.7]){const u=m.a+da,x=p.x-Math.sin(u)*r,z=p.z-Math.cos(u)*r,v={x,y:C[1],z};W.push(v,.36,2);if(H(v.x-x,v.z-z)>.3||Math.abs(W.ground(v.x,v.z,C[1]+.2,2,.5,1)-C[1])>.2||H(v.x-C[0],v.z-C[2])<.9||M.some(n=>n!==m&&!n.gone&&H(n.x-v.x,n.z-v.z)<.8))continue;m.x=v.x;m.z=v.z;m.y=C[1];m.r=r;m.gone=0;m.ry=Math.atan2(p.x-m.x,p.z-m.z);m.c.o.position.set(m.x,m.y,m.z);m.c.o.rotation.y=m.ry;m.c.light();return true;}return false;};
  bg(()=>G.until(dt=>{if(koniec||stop)return true;for(const m of M){if((m.tk-=dt)>0)continue;m.tk=1.1+1.3*R();const r=Math.max(m.ko,blisko*(.9+.25*R()));if(m.r-r<.25&&!m.gone)continue;if(!stan(m,Math.max(r,m.gone?blisko:m.r-1.6)))continue;const v={x:m.x,y:m.y+.2,z:m.z},b=cl(1.1-m.r/9,.2,1);S.at(R()<.5?'silk':'st'+(1+(R()*6|0)),v,{vol:.4+.6*b,rate:.8+.15*R(),ref:3,occ:0});if(m.r<2.2&&R()<.5)S.at('wydech',{x:m.x,y:m.y+1.5,z:m.z},{vol:.5,rate:.9+.2*R(),ref:1.4,occ:0});}G.fearMin=cl(.62-blisko*.075,0,.6);return false;}));
  try{cel=[cl(wr(Math.atan2(p.x-C[0],p.z-C[2])),-1.1,1.1),.42,.1];brzek(.7);await G.wait(.7);if(przer())return;rozm=2;cel=[cl(wr(Math.atan2(p.x-C[0],p.z-C[2])),-1.1,1.1),-.06,-.12];
   if(!f.bzo){const id={guest:'bz2',count:'bz3',turon:'bz1'}[f.zl?.k||f.zl0?.k]||'bz0';if(!await mow(id))return;f.bzo=1;X.zapis();}blisko=6.4;await G.wait(.35);if(!await mow('bz4'))return;blisko=5;
   const t0=G.t,i=await ui.lista('',PYTANIA,{x:'Nic nie mów',stop:()=>{const t=G.t-t0;blisko=Math.max(2.9,5-t*.17);return!!przer()||t>16;}});if(przer())return;
   if(i<0){cel=[0,.62,.16];if(G.t-t0>16)await mow('bz5');return;}
   f.pyt=i+1;q.cd=G.t+99;X.zapis();cel[2]=.2;blisko=2.9;bg(async()=>{await G.wait(2.4);if(!koniec)blisko=2.1;});await mow('bq'+f.pyt);if(stop===2||G.dead)return;blisko=1.2;await G.wait(.4);if(!stop)await mow('bz5');for(const m of M)m.tk=Math.min(m.tk,.25*R());
   // ciemność, w której nikt już nie mówi
   if(!stop){let c=0;const DL=[7,5,4][lat];await G.until(dt=>{c+=dt;G.fearMin=.6+.35*cl(c/DL,0,1);return przer()||c>DL;});if(!stop){const m=M.filter(m=>!m.gone).sort((a,b)=>H(a.x-p.x,a.z-p.z)-H(b.x-p.x,b.z-p.z))[0];if(!lat||!m){S.play('lampup');L.up=true;stop=1;}else{G.fearMin=0;stop=3;G.caught('guest',m);return;}}}}
  finally{koniec=1;rozm=0;a&&(a.vis=false);nie=G.t+8;q.cd=Math.max(q.cd,G.t+6);G.fearMin=0;G.scena=0;S.stop('oddech');if(!G.dead)S.music('groza',{vol:.24,fade:6});if(f.pyt){let w=0;bg(async()=>{await G.until(dt=>(w+=dt)>.6);if(W.Z.ball&&a){G.rm(a);a=null;if(CZ){W.kill(CZ);CZ.removeFromParent();CZ=null;}X.prop('czapka',C[0]+.04,C[1]+.50,C[2]+.10,.5,.35,.2,1,1);}});}
   bg(()=>krag(M));X.zapis();}};
 // światło odsłania tych, którzy zdążyli podejść. Stoją, dopóki się świeci, i znikają, kiedy nikt nie patrzy
 const krag=async M=>{const N=M.filter(m=>!m.gone);for(const m of M)if(m.gone)A.rm(m);if(!N.length)return;if(L.up&&!G.dead){await G.wait(.25);const b=N.some(m=>m.r<2.6);S.play('cue_reveal',{vol:b?1:.6});G.shock=Math.max(G.shock,b?1:.4);G.shake=Math.max(G.shake,b?.35:.1);navigator.vibrate?.([50,30,120]);}
  let t=0,c=0;await G.until(dt=>{t+=dt;c=L.up?0:c+dt;for(let i=N.length-1;i>=0;i--){const m=N[i],d=H(m.x-p.x,m.z-p.z);m.pat=1;if(G.dead||t>4&&d>5.5&&!A.seen(m)||t>40){A.rm(m);N.splice(i,1);}}
   // kto przy nich opuści lampę, sam się prosi
   if(N.length&&c>1.6&&!G.hid){const m=N.find(m=>H(m.x-p.x,m.z-p.z)<2);if(m&&lat&&!G.god){c=0;G.caught('guest',m);}}return!N.length;});};
 // ---------- pusty fotel ----------
 bg(()=>G.until(()=>{if(!f.pyt||f.bz6)return!!f.bz6;if(W.cur!=='ball'||!ciemno()||G.t<nie+4||G.mowi||G.scena||H(p.x-C[0],p.z-C[2])>2.9||turon())return false;f.bz6=1;bg(async()=>{brzek(.8);await G.wait(.8);await G.line('bz6',{pos:g,ref:3.2});X.zapis();});return true;}));
 // dzwonki zza drzwi sali balowej, dopóki nikt go nie znalazł
 let dz=6;bg(()=>G.until(dt=>{if(f.bzo||f.pyt)return true;if(!f.fh2||W.cur!=='hall'||p.y>4||p.y<1||G.scena||G.mowi||G.dead||turon())return false;if((dz-=dt)>0)return false;dz=22+14*R();bg(async()=>{for(let i=0;i<4;i++){iz.brzek(0,2.7,-7.4,{vol:.75-.12*i,ref:4});await G.wait(.42+.1*i);}});return false;}));
 q.C=C;q.stan=()=>({vis:a?.vis,rozm,nie,kg});return X.bl=q;}
