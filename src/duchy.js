// Duchy domu: to, co dzieje się samo, kiedy nikt nie patrzy.
// 1. Reżyser: co pół minuty wybiera zdarzenie pasujące do miejsca, nigdy w trakcie rozmów, pościgów i scen.
// 2. Rzeczy, które ruszają się stale: huśtawka, lalki, fotel, konik, portrety.
// 3. Sceny przypisane do rozdziałów: krzesło, dzwonek, piłka, organy, fortepian.
// 4. Rzeczy do obejrzenia z bliska.
import * as THREE from 'three';
import {S} from './audio.js';
import {ui,opt} from './ui.js';
import {STOP} from './game.js';
import {zoneAt} from './world.js';
const H=Math.hypot,PI=Math.PI,TAU=PI*2,rnd=Math.random,cl=(x,a,b)=>x<a?a:x>b?b:x,wr=a=>Math.atan2(Math.sin(a),Math.cos(a)),pick=L=>L[rnd()*L.length|0],ease=t=>t*t*(3-2*t);
const STEP={stone:'st',wood:'wo',grass:'gr',gravel:'zw',snow:'sn',ice:'lo',iron:'ze',water:'wa',carpet:'ca'},IN=['hall','dining','nurs','lib','mir','por','kit','ora','tow'];
// kandelabry, które stoją w obu epokach: [x, z, y płomieni]
const SW={hall:[[-9.1,-3.5,3.29],[-9.1,-2.3,3.29],[9.1,-3.5,3.29],[9.1,-2.3,3.29]],dining:[[13.,4.1,3.15],[15.9,4.1,3.15],[18.7,4.1,3.15],[13.88,-.36,3.81],[15.32,-.36,3.81]],nurs:[[14.95,-.36,9.55],[16.25,-.36,9.55],[15.3,-1.5,9.01],[16.3,-1.5,9.01]],lib:[[-15.6,3.9,3.15],[-14.8,-5.5,3.12]],kit:[[15.4,4.2,-1.07]]};
// walc na fortepianie: [nuta, ćwierćnuty]; KEY mówi, który klawisz się ugina
const WALC=[[69,2],[74,1],[77,2],[76,1],[74,1],[70,1],[67,1],[73,3],[69,2],[76,1],[79,2],[77,1],[76,1],[74,1],[73,1],[74,3]],KEY={67:2,69:2,70:3,73:4,74:4,76:5,77:5,79:6};
export function duchy(X){
 const {G,W,A,L,p}=X,D={gone:[0,0,0,0,0,0],log:[]};let tok=0,next=24,run=0,cnt={},last={},st={},swt=null;
 // ---------- czekanie: przerywa je zmiana rozdziału (U), a w zdarzeniach losowych także każda scena (Q) ----------
 const U=f=>{const t=tok;return G.until(dt=>t!==tok||f(dt)).then(v=>{if(t!==tok)throw STOP;return v;});},wt=s=>{let t=0;return U(dt=>(t+=dt)>=s);},go=f=>{Promise.resolve().then(f).catch(e=>{if(e!==STOP)console.error(e);});};
 const own=async(q,rm)=>{const t=tok,v=await q;if(t!==tok){rm(v);throw STOP;}return v;};
 const hard=()=>G.lockMove>0||G.dead||G.falling||G.hid||G.sit||G.full||G.wv||G.gold||G.camF||G.mir||G.loading||G.titleCam||L.out||G.quiet;
 let z0='';const Q=f=>U(dt=>hard()||W.cur!==z0?'x':f(dt)).then(v=>{if(v==='x')throw STOP;return v;}),qt=s=>{let t=0;return Q(dt=>(t+=dt)>=s);};
 const tur=r=>{const T=A.turon;return T&&!T.off&&(T.hot||(T.near??99)<r);},any=()=>A.turon&&!A.turon.off;
 // ---------- miejsca ----------
 const sees=(x,y,z,k=.55)=>{const c=G.cam,e=c.matrixWorld.elements,dx=x-c.position.x,dy=y-c.position.y,dz=z-c.position.z,d=H(dx,dy,dz)||1;return-(dx*e[8]+dy*e[9]+dz*e[10])/d>k;};
 const back=(d,a=0)=>({x:p.x+Math.sin(p.yaw+a)*d,z:p.z+Math.cos(p.yaw+a)*d}),fore=(d,a=0)=>back(-d,a);
 // miejsce, w którym da się stanąć i które stąd widać; e=2: wystarczy, że jest WTEDY
 const stand=(x,z,e=0)=>{const h=W.ground(x,z,p.y+.1,2,.45);if(Math.abs(h-p.y)>.35||zoneAt(x,h+.4,z)!==W.cur||W.blocked(x,z,h,.36,2)||!W.los(p.x,p.z,x,z,p.y+1.2,2))return null;if(e===2)return h;const g=W.ground(x,z,p.y+.1,1,.45);return Math.abs(g-p.y)>.35||W.blocked(x,z,h,.36,1)||!W.los(p.x,p.z,x,z,p.y+1.2,1)?null:h;};
 // połowa szerokości kadru: na telefonie trzymanym pionowo widać mniej niż 20 stopni w bok
 const hf=()=>Math.atan(Math.tan(G.cam.fov*PI/360)*G.cam.aspect);
 const spot=(d0,d1,w=.8)=>{for(let i=0;i<34;i++){const q=fore(d0+rnd()*(d1-d0),(rnd()*2-1)*w*hf()),g=stand(q.x,q.z);if(g!=null)return{x:q.x,y:g,z:q.z};}return null;};
 const door=f=>{const o=[];for(const k in W.D){const d=W.D[k];if(d.free||!d.g||k==='att'||!d.z.includes(W.cur)||Math.abs(p.y-d.y)>1.2)continue;const e=H(d.x-p.x,d.zz-p.z);if(f(d,e))o.push(d);}return o.length?pick(o):null;},dpos=d=>({x:d.x,y:d.y+1.3,z:d.zz});
 // ---------- światło, które nie jest Twoje ----------
 const glow=(x,y,z,o={})=>G.ghost={x,y,z,k:0,R:8,...o};
 // woskowe świece pod płomieniami zapalonymi TERAZ
 const wax=F=>{const g=new THREE.CylinderGeometry(.0105,.0115,.135,7),P=[],N=[],I=[];F.forEach((f,i)=>{const a=g.attributes.position.array,n=g.index.array,b=P.length/3;for(let k=0;k<a.length;k+=3){P.push(a[k]+f[0],a[k+1]+f[1]-.1375,a[k+2]+f[2]);N.push(a[k+1]/.135+.5,i);}for(const k of n)I.push(k+b);});const q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute(P,3));q.setAttribute('h',new THREE.Float32BufferAttribute(N,2));q.setIndex(I);const m=new THREE.Mesh(q,new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,uniforms:{n:{value:0}},vertexShader:'in vec2 h;out vec2 v;void main(){v=h;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'precision highp float;in vec2 v;out vec4 o;uniform float n;void main(){if(v.y>n-.5)discard;o=vec4(vec3(.62,.40,.17)*(.10+.75*v.x*v.x),1.);}'}));m.frustumCulled=false;G.sc.add(m);G.fxs.push(m);return m;};
 const gone=m=>{G.sc.remove(m);const i=G.fxs.indexOf(m);if(i>=0)G.fxs.splice(i,1);m.geometry.dispose();m.material.dispose();};
 const kand=()=>{const o=(SW[W.cur]||[]).filter(c=>{const d=H(c[0]-p.x,c[1]-p.z);return d>3.6&&d<12&&Math.abs(c[2]-p.y)<3.2&&c!==swt&&W.los(p.x,p.z,c[0]+(p.x-c[0])*.12,c[1]+(p.z-c[1])*.12,p.y+2.2,1);});return o.length?pick(o):null;};
 // ---------- zdarzenia losowe ----------
 const dz1=(d,e)=>!d.lock&&d.open===0&&d.to===0&&e>2.6&&e<10&&d.z.every(n=>W.Z[n]),dz2=(d,e)=>d.open>.95&&d.to===1&&!d.lock&&e>4.5&&e<14&&!sees(d.x,d.y+1.2,d.zz,.3),dz3=(d,e)=>d.lock===1&&d.open===0&&e>2.4&&e<9;
 const E={
  // ktoś chodzi piętro wyżej w rytmie Twoich kroków; stajesz, a on robi jeszcze jeden
  gora:{w:.9,max:4,z:['dining','mir','por','kit','nurs','lib'],async f(){const lag=[];let k=0,s=0,t0=0;const h=(x,z,v=1)=>S.at('wo',{x,y:p.y+4.6,z},{vol:1.25*v,rate:.70+rnd()*.08,occ:1,ref:3.6,wet:.9});D.step=()=>{k++;lag.push([.34,p.x,p.z]);};try{await Q(dt=>{t0+=dt;for(let i=0;i<lag.length;i++)if((lag[i][0]-=dt)<=0)h(lag[i][1],lag[i][2]),lag.splice(i--,1);s=p.sp<.25?s+dt:0;return k>=4&&s>.85||t0>15;});if(k<4)return;h(p.x,p.z,1.1);await qt(1.7);const a=rnd()*TAU;for(let i=0;i<10;i++){h(p.x+Math.sin(a)*i*.85,p.z+Math.cos(a)*i*.85);await qt(.165);}}finally{D.step=null;}}},
  // drzwi uchylają się same, a kiedy podejdziesz, otwierają się do końca
  drzwi:{w:1.4,max:5,if:()=>!!door(dz1),async f(){const d=door(dz1);if(!d)return;const at=dpos(d);S.at('locked',at,{vol:.55,rate:.66,occ:0});await qt(.8);const s=Math.sign(d.ax==='x'?p.x-d.x:p.z-d.zz)||1;d.sd=s;d.slow=.17;d.to=.42;S.at('door',at,{vol:.8,rate:.60,occ:0});let t=0;try{const n=await U(dt=>d.to!==.42?'x':H(p.x-d.x,p.z-d.zz)<1.95&&!hard()?1:(t+=dt)>30?2:0);if(n==='x')return;d.slow=.8;d.to=1;if(n===1){S.at('skrzyp',at,{vol:.8,occ:0});await wt(.55);const o=d.ax==='x'?{x:d.x-s*.9,y:p.y+1.5,z:d.zz}:{x:d.x,y:p.y+1.5,z:d.zz-s*.9};S.at('wydech',o,{vol:1.2,ref:1.5,occ:0});G.shock=Math.max(G.shock,.18);if(L.up)L.q=Math.min(L.q,.3);}await wt(1.6);}finally{d.slow=1;}}},
  // drzwi, przez które właśnie przeszedłeś, zatrzaskują się za plecami
  trzask:{w:1.,max:4,if:()=>!any()&&!!door(dz2),async f(){const d=door(dz2);if(!d)return;const at=dpos(d);S.at('skrzyp',at,{vol:.8,occ:0,ref:2.5});await qt(1.1);if(d.to!==1)return;d.slam=1;d.to=0;await U(()=>d.open<.03||d.to===1);d.slam=0;if(d.to===1)return;S.at('trzask',at,{vol:1.05,ref:4.5,occ:0});G.shake=Math.max(G.shake,.22);G.shock=Math.max(G.shock,.22);}},
  // pukanie zza zamkniętych drzwi
  pukanie:{w:.9,max:4,if:()=>!!door(dz3),async f(){const d=door(dz3);if(!d)return;const at=dpos(d);S.at('puka',at,{vol:1.1,ref:2.6,occ:0});let t=0;const n=await Q(dt=>H(p.x-d.x,p.z-d.zz)<2.2&&t>2?1:(t+=dt)>13?2:0);if(n===2){S.at('puka',at,{vol:.8,ref:2.6,occ:0,rate:.9});return;}await qt(.7);S.at('trzask',at,{vol:1.15,rate:.86,occ:0,ref:2.5});S.at('locked',at,{vol:1.,occ:0});G.shock=Math.max(G.shock,.45);G.shake=Math.max(G.shake,.35);G.fear=Math.max(G.fear,.55);await qt(1.3);S.at('szept',at,{vol:1.1,ref:1.8,occ:0});}},
  // dziecięce kroki za plecami, a potem chichot
  dziecko:{w:.9,max:4,z:[...IN,'gar'],async f(){W.ground(p.x,p.z,p.y,1,.5);const s=rnd()<.5?1:-1,m=STEP[W.gk]||'wo',y0=p.yaw,c={x:p.x,z:p.z};let q=null;for(let i=0;i<9;i++){const a=y0+s*(-1.25+2.5*i/8),x=c.x+Math.sin(a)*3.2,z=c.z+Math.cos(a)*3.2;if(sees(x,p.y+.6,z,.7))break;q={x,y:p.y+.1,z};S.at(m,q,{vol:.95,rate:1.30+rnd()*.1,ref:2.2,occ:0});await qt(.14);}if(!q)return;await qt(.4);S.at('chichot',{x:q.x,y:p.y+1,z:q.z},{vol:.95,ref:2.6,occ:0});}},
  // oddech tuż za uchem milknie, kiedy się odwrócisz
  wydech:{w:.7,max:3,z:[...IN,'cha'],async f(){const y0=p.yaw,one=()=>{const q=back(.9);S.at('wydech',{x:q.x,y:p.y+1.5,z:q.z},{vol:1.2,ref:1.2,occ:0,wet:.2});};let t=.1,i=0;const r=await Q(dt=>{if((t-=dt)<0){t=2.2;if(++i>4)return 1;one();}return Math.abs(wr(p.yaw-y0))>1.5?2:0;});if(r===2){await qt(1.2);one();if(rnd()<.4){await qt(1.);S.whisper();}}}},
  // dziecko kaszle gdzieś w ścianie
  kaszel:{w:.6,max:4,z:['hall','dining','nurs','lib','mir','por'],async f(){const a=rnd()*TAU;for(let i=0;i<2;i++){const r=8-3.2*i;S.at('kaszel',{x:p.x+Math.sin(a)*r,y:p.y+(i?1.4:3.4),z:p.z+Math.cos(a)*r},{vol:.95,ref:3.2,occ:i?0:1,wet:1.2});await qt(5.5+rnd()*3);}}},
  // kulig krąży wokół domu
  kulig:{w:.5,max:3,z:['hall','dining','mir','por','lib','nurs','front','gar'],async f(){const a0=rnd()*TAU,s=rnd()<.5?1:-1,o=W.cur==='front'||W.cur==='gar'?0:1;for(let i=0;i<2;i++){let t=0;const h=S.at('sanie',{x:p.x+Math.sin(a0)*20,y:p.y+1,z:p.z+Math.cos(a0)*20},{vol:o?1.6:1.2,ref:8,occ:o,max:99,wet:.4});if(!h)return;await Q(dt=>{t+=dt;const a=a0+s*(t+i*5)*.32;S.pos(h.pn,{x:p.x+Math.sin(a)*19,y:p.y+1,z:p.z+Math.cos(a)*19});return t>4.9;});}}},
  // palce bębnią o blat, kiedy stoisz bez ruchu
  palce:{w:.6,max:3,z:['dining','lib','kit','nurs','tow'],async f(){let s=0,t=0;const r=await Q(dt=>{s=p.sp<.2&&!L.up?s+dt:0;return s>4?1:(t+=dt)>25?2:0;});if(r===2)return;const q=back(1.9,rnd()-.5);S.at('stuk',{x:q.x,y:p.y+.9,z:q.z},{vol:1.1,ref:1.8,occ:0,wet:.3});await qt(2.6);S.at('stuk',{x:q.x,y:p.y+.9,z:q.z},{vol:1.2,rate:1.12,ref:1.8,occ:0,wet:.3});}},
  // kandelabr zapala się sam i gaśnie, kiedy podejdziesz
  swiece:{w:1.5,max:6,z:Object.keys(SW),if:()=>!L.up&&A.nd>6&&!!kand(),async f(){const c=kand();if(!c)return;const F=W.Z[W.cur].J.flames.filter(f=>H(f[0]-c[0],f[2]-c[1])<.36&&Math.abs(f[1]-c[2])<.35);if(!F.length)return;const fl=[],m=wax(F),g=glow(c[0],c[2]+.12,c[1]);swt=c;const lit=()=>L.up||H(p.x-c[0],p.z-c[1])<2.3;let out=0,t=0;try{for(const f of F){fl.push(X.spark(f[0],f[1],f[2],f[3]||.25));m.material.uniforms.n.value=fl.length;S.at('zapal',{x:f[0],y:f[1],z:f[2]},{vol:.7,rate:.9+rnd()*.2,ref:2,occ:0});const k=1.25*fl.length/F.length;let s=0;await Q(dt=>{g.k+=(k-g.k)*Math.min(1,dt*5);if(lit())out=1;return out||(s+=dt)>.42;});if(out)break;}await Q(dt=>{g.k+=(1.25-g.k)*Math.min(1,dt*4);return lit()||(t+=dt)>24;});}finally{for(const f of fl)X.unspark(f);gone(m);if(G.ghost===g)G.ghost=null;S.at('blow',{x:c[0],y:c[2],z:c[1]},{vol:1,ref:2.4,occ:0});}G.shock=Math.max(G.shock,.14);await qt(.8);S.at(rnd()<.5?'chichot':'szept',{x:c[0],y:c[2]-.3,z:c[1]},{vol:.85,ref:2.2,occ:0});}},
  // w ciemności otwierają się oczy, a po chwili drugie, bliżej
  oczy:{w:1.3,max:5,z:[...IN,'gar'],if:()=>!L.up&&A.nd>6,async f(){const m=new THREE.Mesh(new THREE.PlaneGeometry(.40,.16),new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{o:{value:0}},vertexShader:'out vec2 v;void main(){v=(uv*2.-1.)*vec2(.20,.08);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'precision highp float;in vec2 v;out vec4 c;uniform float o;void main(){vec2 q=vec2(abs(v.x)-.040,v.y);float e=max(o,.02);vec2 s=q*vec2(1.,1./e);float a=exp(-dot(s,s)*13000.)*step(.03,o),b=exp(-length(q)*70.)*o*.22;c=vec4(vec3(1.,.66,.26)*(a*1.1+b),1.);}'}));m.frustumCulled=false;m.renderOrder=7;m.visible=false;G.sc.add(m);G.fxs.push(m);const u=m.material.uniforms.o;try{for(let i=0;i<3;i++){const d=8.6-2.3*i,q=spot(d-1.2,d+1.2,i?.62:.8);if(!q)return;m.position.set(q.x,q.y+1.35-.1*i,q.z);m.visible=true;S.at('silk',m.position,{vol:.5,ref:3});let t=0,b=1.6+rnd()*2,c=0;const r=await Q(dt=>{t+=dt;m.lookAt(G.cam.position);m.scale.setScalar(Math.max(1.15,H(p.x-q.x,p.z-q.z)/3.4));b-=dt;if(b<0){b=1.4+rnd()*2.6;c=.16;}c-=dt;const w=c>0?0:Math.min(1,t*.9);u.value+=(w-u.value)*Math.min(1,dt*(c>0?30:6));return L.up||H(p.x-q.x,p.z-q.z)<d-2.4?1:t>8?2:0;});u.value=0;m.visible=false;S.at(r===1?'silk':'wo',{x:q.x,y:q.y+.2,z:q.z},{vol:.9,ref:3});await Q(()=>!L.up);await qt(2.4+rnd()*2);}S.whisper();}finally{gone(m);}}},
  // ktoś stoi na skraju światła: najpierw tyłem, potem bliżej, potem twarzą w twarz
  cien:{w:1.7,max:1,z:['hall','dining','lib','por','nurs','kit','gar'],if:()=>L.have&&!L.ban&&A.nd>7&&(G.ch||0)>2&&!tur(24),async f(){const m=await own(A.guest(pick(['vol1','vol2','vol3','vol4','dom1','dom2']),0,-60,0,0,{gone:1}),A.rm);const hide=()=>{m.x=m.z=0;m.y=-60;m.c.at(0,-60,0,0);};const put=(d,f)=>{const w=hf();for(const k of[1,.88,.76])for(const a of[0,.2,-.2,.4,-.4,.6,-.6]){const q=fore(Math.max(1.1,d*k),a*w),g=stand(q.x,q.z,2);if(g==null)continue;Object.assign(m,{x:q.x,y:g,z:q.z,ry:Math.atan2(p.x-q.x,p.z-q.z)+(f?0:PI)});m.c.at(m.x,m.y,m.z,m.ry,W.Z[W.cur]);m.c.pose('a');m.c.light();return true;}return false;};
   const up=s=>{let t=0;return Q(dt=>L.up&&L.r>.3?1:(t+=dt)>s?2:0);},dn=()=>Q(()=>!L.up&&L.r<.25?1:m.y>-50&&H(p.x-m.x,p.z-m.z)<1.5?2:0),near=async(d,f)=>{for(let i=0;i<4;i++){if(await up(70)===2)return false;if(put(d,f))return true;await dn();}return false;},out=async()=>{X.snuff(.35);G.shock=Math.max(G.shock,.3);await Q(()=>L.r<.3);hide();await qt(.5);S.whisper();};
   try{hide();await Q(()=>!L.up);if(!await near(4.3,0))return;await qt(.8);S.at('silk',m.c.o.position,{vol:.8,ref:3,occ:0});if(await dn()===2)return await out();hide();if(!await near(2.7,1))return;S.cue('reveal');G.shock=Math.max(G.shock,.4);G.fear=Math.max(G.fear,.4);if(await dn()===2)return await out();hide();if(await up(60)===2)return;if(!opt.calm&&rnd()<.6&&put(1.15,1)){m.c.pose('b');S.cue('near');G.shock=.9;G.fear=.95;G.shake=.35;navigator.vibrate?.([60,30,120]);await qt(.6);X.snuff(.3);await Q(()=>L.r<.3);hide();await qt(.7);S.whisper();}else{await qt(1.1);const q=back(.6);S.at('szept',{x:q.x,y:p.y+1.5,z:q.z},{vol:1.3,ref:1.2,occ:0});G.shock=Math.max(G.shock,.25);}}finally{A.rm(m);}}},
 };
 const start=n=>{const e=E[n];run=n;z0=W.cur;cnt[n]=(cnt[n]||0)+1;last[n]=G.t;D.log.push(n);const t=tok;go(async()=>{try{await e.f();}finally{if(t===tok){run=0;next=(26+rnd()*24)*(opt.calm?1.7:1);}}});};D.force=start;D.E=E;
 // ---------- rzeczy, które ruszają się stale ----------
 const obj=(z,n)=>W.Z[z]?.objs[n],ob=(z,n)=>W.vis.has(z)?obj(z,n):null;
 // bujanie: rusza po ciemku, zamiera w pół ruchu, kiedy padnie na nie światło; s.h to czas po popchnięciu ręką
 function rock(o,k,dt,c){const s=st[k]||(st[k]={t:0,a:0,w:c.w0??9,f:0,h:0});o.rotation.order='YXZ';const w=o.userData.c||o.position,d=H(w.x-p.x,w.z-p.z);
  if(s.h>0){s.h-=dt;s.a*=Math.exp(-dt*.3);s.w=c.w;}else if(c.stop?c.stop(d):A.lit(w.x,w.y,w.z)||d<1.4){if(s.a>.02&&!s.f)s.f=.9;s.w=c.w;if((s.f-=dt)>0)return;s.a*=Math.exp(-dt*3);}
  else{s.f=0;if((s.w-=dt)<0&&(s.a>.02||c.see||!sees(w.x,w.y,w.z,.6)))s.a+=(c.A-s.a)*Math.min(1,dt*(c.up||.5));}
  const q=s.t;s.t+=dt*c.om;o.rotation.x=s.a*Math.sin(s.t);if(s.a>c.A*.25&&Math.floor(q/PI+(c.ph||0))!==Math.floor(s.t/PI+(c.ph||0)))S.at(c.s,w,{vol:c.v*Math.min(1,s.a/c.A),rate:.92+rnd()*.14,ref:c.ref});}
 function stale(dt){let o;const t=G.ch||0;
  if(o=ob('front','hust')){const far=G.titleCam;rock(o,'hust',dt,{A:.36,om:2.12,w:7,w0:0,up:.4,see:1,s:'buja',v:.62,ref:4,ph:.5,stop:d=>!far&&d<5.2});}
  if(W.cur==='nurs'&&t>1&&!G.full&&!G.camF){
   if(o=ob('nurs','bujak'))rock(o,'bujak',dt,{A:.13,om:3.1,w:16,w0:11,s:'kolys',v:.7,ref:2.1});
   if(o=ob('nurs','konik'))rock(o,'konik',dt,{A:.17,om:3.7,w:24,w0:30,s:'kolys',v:.6,ref:2.1});
   // lalki odwracają głowy tylko wtedy, kiedy na nie nie patrzysz
   for(let i=0;i<4;i++)if(o=ob('nurs','lal'+i)){const c=o.userData.c||o.position,s=st['l'+i]||(st['l'+i]={w:6+i*2.5});if(sees(c.x,c.y,c.z,.72)){s.w=Math.min(s.w,1.2);continue;}if((s.w-=dt)>0)continue;const a=Math.atan2(p.x-c.x,p.z-c.z);if(Math.abs(wr(a-o.rotation.y))>.35){o.rotation.y=a;s.w=1.1+rnd()*1.4;if(H(c.x-p.x,c.z-p.z)<7)S.at('porcelana',c,{vol:.5,ref:1.5,rate:.9+rnd()*.2});}}}
  // portrety wychodzą z ram za Twoimi plecami
  if(W.vis.has('por')&&W.Z.por)for(let i=0;i<6;i++)if(o=obj('por','pt'+i)){const x=-39.5+3*i;if(t===4&&!D.gone[i]&&W.cur==='por'&&p.x<x-2.4&&!sees(x,4.2,3.1,.3)){D.gone[i]=1;S.at('silk',{x,y:3.2,z:3.7},{vol:1.,ref:3,rate:.8+rnd()*.2,occ:0});}o.visible=!D.gone[i];}
  if(o=ob('lib','glob')){const s=st.glob;if(s&&s.v>.03){s.v*=Math.exp(-dt*.36);o.rotation.y+=s.v*TAU*dt;}}
 }
 const krec=v=>{st.glob={v};S.at('globus',{x:-19.6,y:2.6,z:7.6},{vol:1,ref:2.4,occ:0});};
 // ---------- sceny rozdziałów ----------
 const free=()=>!hard()&&!G.mowi;
 const CH={
  2:[async()=>{ // telefon na łóżku dla lalek jeszcze raz zawibruje
    await U(()=>G.f.n_telefon&&!G.f.tel2&&free()&&!A.turon&&H(p.x-19.4,p.z-1.5)>2.8&&W.cur==='nurs');await wt(2.);const c={x:19.4,y:8.25,z:1.5},g=glow(c.x,c.y+.12,c.z,{c:[.34,.52,1],R:5,st:1});G.f.tel2=1;for(let i=0;i<3;i++){S.at('wibruje',c,{vol:1.3,ref:2.6,occ:0,wet:.3});let t=0;await U(dt=>{t+=dt;g.k=t<1.7?.55:Math.max(0,g.k-dt*3);return t>2.7;});}if(G.ghost===g)G.ghost=null;}],
  3:[krzeslo,async()=>{ // dzwonek z pokoju Helenki dzwoni sam
    await U(()=>W.cur==='kit'&&p.x>25.2&&p.y<-1.5);D.dz=1;S.at('dzwonek',{x:28.6,y:-1.12,z:-5.4},{vol:1.25,ref:2.6,occ:0});G.shock=Math.max(G.shock,.22);let t=0,s=0;await U(dt=>{t+=dt;const o=obj('kit','dz6');if(o)o.rotation.z=.6*Math.exp(-t*.85)*Math.sin(t*18);if(!s&&t>1.1){s=1;ui.tip('To dzwonek z pokoju Helenki.',4);}return t>5;});},
   async()=>{ // światełko na końcu korytarza
    await U(()=>W.cur==='kit'&&p.x>22.9&&p.y<-1.5&&p.z<-2);await swieczka([[40.6,-4.7,-2.6],[42.6,-4.7],[49.2,-4.7]],{near:14,t:5,door:'kor'});}],
  4:[pilka,async()=>{ // organy w pustej kaplicy
    await U(()=>W.cur==='cha'&&p.x<-46.5&&free());await wt(4.5);await U(free);S.at('organy',{x:-42.9,y:7.4,z:3},{vol:1.35,ref:9,occ:0,max:99});G.shake=Math.max(G.shake,.25);G.shock=Math.max(G.shock,.3);},
   async()=>{await U(()=>W.cur==='cry');D.gone.fill(1);},
   async()=>{ // globus kręci się sam, a z półki spada książka
    await U(()=>W.cur==='lib'&&p.y<3&&p.x<-10.5);await wt(9);await U(()=>free()&&W.cur==='lib'&&H(p.x+19.6,p.z-7.6)<9);krec(1.7);await wt(14);const q=[-20.94,3.05,3.4],d=()=>H(p.x-q[0],p.z-q[2]);await U(()=>free()&&W.cur==='lib'&&p.y<3&&!sees(q[0],2.4,q[2],.45)&&d()>2.4&&d()<11);const b=X.prop('ksiazka',...q,0,0,PI/2);let v=0;await U(dt=>{v+=9.8*dt;b.position.y-=v*dt;b.position.x+=dt*.95;b.rotation.z=Math.max(0,b.rotation.z-dt*3.2);return b.position.y<=1.64;});b.position.y=1.635;b.rotation.set(0,.5,0);S.at('ksiazka',b.position,{vol:1.2,ref:3.5,occ:0});G.shock=Math.max(G.shock,.2);X.look('Podnieś książkę','basn',b.position.x,1.9,b.position.z,1.7,{cos:.4,if:()=>b.parent&&W.cur==='lib'});}],
  5:[fortepian],
  6:[async()=>{await U(()=>W.cur==='tow'&&p.y<9&&p.y>7&&!G.full&&!G.dead);await wt(1.8);S.at('zegary',{x:-15,y:9.2,z:-6.4},{vol:1.2,ref:3.6,occ:0});D.zeg=1;}],
 };
 // Zosia ze świeczką: stoi w oddali, śmieje się i ucieka
 async function swieczka(R,o={}){const[a,...r]=R,z=await own(G.act('zosia',a[0],a[2],a[1],0,'look',3),v=>G.rm(v)),f=X.spark(a[0],a[2]+1,a[1],.15),g=glow(a[0],a[2]+1,a[1],{R:9});z.o.rotation.y=Math.atan2(p.x-a[0],p.z-a[1]);z.tick=()=>{const q=z.o.position,y=z.o.rotation.y;f.position.set(q.x+Math.sin(y)*.30+Math.cos(y)*.06,q.y+.86,q.z+Math.cos(y)*.30-Math.sin(y)*.06);g.x=q.x+Math.sin(y)*.75;g.y=q.y+1.3;g.z=q.z+Math.cos(y)*.75;};
  try{let t=0,s=0;await U(dt=>{t+=dt;g.k+=(.85-g.k)*Math.min(1,dt*3);const q=z.o.position;if(sees(q.x,q.y+1,q.z,.9))s+=dt;return s>(o.t||2.2)||H(p.x-q.x,p.z-q.z)<(o.near||7)||t>22;});S.at('chichot',z.o.position,{vol:1.1,ref:7,occ:0});if(o.door){const d=W.D[o.door];S.at('door',{x:d.x,y:d.y+1.2,z:d.zz},{vol:.9,ref:5,occ:0});W.open(o.door);}await wt(.35);const t0=tok;await G.go(z,r,3.7,'run',null);if(t0!==tok)throw STOP;}finally{X.unspark(f);if(G.ghost===g)G.ghost=null;G.rm(z);}}
 // 3. rozdział: Wasze miejsce przy stole. Można na nim usiąść
 async function krzeslo(){await U(()=>X.tb&&W.cur==='dining');let t=0;await U(dt=>(t+=dt)>.35&&!L.up&&L.r<.3||p.x>14.5||W.cur!=='dining');const C=()=>obj('dining','krz');if(p.x>14.5||W.cur!=='dining'||!C())return;X.krz=1;const x=12.62,ry=C().rotation.y,at={x,y:1.8,z:5.4};let cur=0;const mv=(b,s,f)=>{const a=cur;let k=0;return U(dt=>{k=Math.min(1,k+dt/s);const e=ease(k),o=C();cur=a+(b-a)*e;if(o){o.position.z=5.22+cur;o.rotation.y=ry+.35*cur;}f?.(e);return k>=1;});};X.zk.push(()=>{const o=C();if(o){o.position.z=5.22;o.rotation.y=ry;}});
  if(p.x<12.4)G.look(x,2.2,5.5,1.2);S.at('krzeslo',at,{vol:1.2,ref:3,occ:0});G.shock=Math.max(G.shock,.2);await mv(.62,1.32);let sit=0;const u=G.on('Usiądź',x,2.3,5.7,1.8,()=>{sit=1;},{cos:.35,if:()=>!A.mobs.some(m=>m.act)&&!hard()});await U(()=>sit||A.mobs.some(m=>m.act)||W.cur!=='dining');G.off(u);if(!sit)return;
  const M=A.mobs.filter(m=>!m.act&&!m.gone&&!m.u),Zd=W.Z.dining,put=(f,ps)=>M.forEach((m,i)=>{const[a,b,r]=f(i);m.c.at(a,1.6,b,r??Math.atan2(p.x-a,p.z-b),Zd);m.c.pose(ps);m.c.light();});G.lockMove=99;G.lockUse=1;G.nohand=1;L.up=false;L.lock=99;ui.play(0);const c=await own(G.act('count',20.6,1.6,4.1,-PI/2,'idle',2),v=>G.rm(v));
  try{const a={x:p.x,z:p.z};let k=0;G.sit=1.6;G.look(18.5,2.75,3.45,1.6);await U(dt=>{k=Math.min(1,k+dt/1.1);const e=ease(k);p.x=a.x+(x-a.x)*e;p.z=a.z+(5.74-a.z)*e;p.y=1.6;G.sit=1.62-.46*e;return k>=1;});S.at('krzeslo',at,{vol:.9,rate:1.18,ref:3,occ:0});await mv(.10,1.1,e=>{p.z=5.74-.42*e;});await wt(1.6);
   // stół wraca do życia, Hrabia stoi u szczytu
   put(i=>i<4?[14.7+1.42*i,2.42,0]:[15.2+1.38*(i-4),5.85,PI],'a');const g=G.gold={x:15.4,y:1.6,z:4.1,R:0,k:0};S.play('burn',{vol:.9});S.at('kieliszki',{x:16,y:2.5,z:4},{vol:.8,occ:0,ref:3});await U(dt=>{g.k=Math.min(.6,g.k+dt*.45);g.R=Math.min(10.5,g.R+dt*4.2);return g.R>=10.5;});await wt(1.);c.play('offer');await wt(2.8);
   // świece mrugnęły: wszyscy stoją tuż przy Tobie i wyciągają ręce
   G.nowaltz=1;G.crowd=0;S.play('blow',{vol:.7});await U(dt=>(g.R-=dt*52)<=0);G.gold=null;await wt(.55);c.vis=false;put(i=>[[11.82,4.42],[12.12,3.7],[11.2,4.1],[11.02,4.95],[11.6,3.4],[10.5,4.5],[10.9,3.4],[11.2,5.8]][i%8],'b');p.yaw=.76;p.pitch=.17;G.gold=g;g.R=10.5;S.cue('near');G.shock=.8;G.fear=.85;await wt(2.);S.whisper();await wt(.35);await U(dt=>(g.R-=dt*40)<=0);await wt(.3);
  }finally{G.gold=null;for(const m of M){m.c.at(m.x,m.y,m.z,m.ry,Zd);m.c.pose('a');}G.rm(c);G.sit=0;G.nohand=0;G.lockUse=0;G.lockMove=0;G.nowaltz=0;G.crowd=1;L.lock=.4;ui.play(1);}
  p.x=11.9;p.z=5.7;S.at('krzeslo',at,{vol:.9,rate:1.1,ref:3,occ:0});await mv(.62,.8);}
 // 4. rozdział: piłka schodzi po schodach, których już nie ma
 async function pilka(){await U(()=>W.cur==='hall'&&free());await wt(1.6);const b=X.prop('pilka',.25,4.72,-4.3),q=b.position,v={x:-.05,y:.4,z:1.5};go(()=>swieczka([[-.35,-4.8,4.6],[-7.9,-4.75],[-8.35,-3.7],[-8.35,3.2]],{t:1.1,near:2}));G.look(.1,5.1,-4.6,1.4);let t=0,s=0,lt=0;await U(dt=>{t+=dt;if(t<.9)return false;v.y-=9.8*dt;const z1=q.z;q.x+=v.x*dt;q.y+=v.y*dt;q.z+=v.z*dt;const g=W.ground(q.x,q.z,q.y+.25,3,.5)+.115;if(q.y<g){q.y=g;if(v.y<-.55){S.at('pilka',q,{vol:cl(-v.y/4.2,.12,1.1),rate:.94+rnd()*.1,ref:3.4,occ:0});v.y*=-.68;}else v.y=0;}const u={x:q.x,y:q.y,z:q.z};W.push(u,.12,3);if(H(u.x-q.x,u.z-q.z)>.002){q.x=u.x;q.z=u.z;v.z*=-.4;v.x*=.6;}if(g<1.73&&v.y===0){const k=Math.exp(-dt*1.1);v.x*=k;v.z*=k;}b.rotation.x+=(q.z-z1)/.115;if((lt-=dt)<0&&W.Z.hall){lt=.2;b.zone(W.Z.hall);}s=H(v.x,v.z)<.08&&v.y===0?s+dt:0;return s>.3||t>16;});X.look('Podnieś piłkę','pilka',q.x,q.y+.4,q.z,1.6,{cos:.35,ry:1.6,if:()=>b.parent&&W.cur==='hall'});}
 // 5. rozdział: fortepian w ruinie gra sam, dopóki nikt nie stoi obok
 async function fortepian(){const c={x:-8.,y:2.4,z:-13.2},gra=(m,v=1)=>{const i=cl(Math.round((m-67)/3),0,3);S.at('fort'+(i+1),c,{vol:1.15*v,rate:2**((m-67-3*i)/12),ref:4.6,occ:0,wet:1});let t=0;go(()=>U(dt=>{t+=dt;const k=obj('ball','kl'+KEY[m]);if(k){k.rotation.order='YXZ';k.rotation.x=.085*Math.max(0,Math.min(1,t*30)-Math.max(0,(t-.32)*7));}return t>.6;}));},ok=()=>!(G.lockMove>0||G.dead||G.falling||G.hid||G.wv||G.camF||G.loading||G.mowi);
  await U(()=>W.cur==='ball'&&!G.full&&p.z<-10.6);await wt(2.6);await U(ok);let t=0,i=0;await U(dt=>{if(G.full||W.cur!=='ball'||H(p.x-c.x,p.z-c.z)<2.5||A.lit(c.x,p.y,c.z))return true;if((t-=dt)<0&&!G.dead){const[m,b]=WALC[i++%WALC.length];gra(m,.8);t=b*.60*(1+.05*rnd());}return false;});if(G.full||W.cur!=='ball')return;
  gra(73,1.1);gra(70,.9);G.shock=Math.max(G.shock,.25);let n=0;const u=G.on(()=>n===1?'':n?'Weź nuty':'Zagraj',-8.11,2.4,-13.28,1.9,()=>{if(n===1)return;if(n===2){go(()=>X.note('nuty'));return;}n=1;go(async()=>{for(const[m,b]of WALC.slice(0,3)){gra(m);await wt(b*.42);}await wt(2.);for(const[m,b]of[[76,1],[74,1],[70,1],[67,1],[73,2]]){gra(m,1.1);await wt(b*.5);}G.shock=Math.max(G.shock,.45);S.whisper();await wt(.8);n=2;});},{cos:.35});await U(()=>W.cur==='gar');G.off(u);}
 // ---------- rzeczy do obejrzenia: [napis, kartka albo działanie, strefa, x, y, z, zasięg, ustawienia] ----------
 const LOOK=[
  ['Obejrzyj huśtawkę','hustawka','front',-6.7,1.1,35.6,1.9,{cos:.4}],
  ['Obejrzyj lalki','lalki','nurs',12.1,8.4,7.3,1.9,{cos:.4}],
  ['Weź dekorację','teatrzyk','nurs',20.7,8.8,3.95,1.9,{}],
  ['Pobujaj konika',()=>{const s=st.konik||(st.konik={t:0,a:0,w:20,f:0,h:0});s.a=.22;s.h=7;s.f=0;S.at('kolys',{x:18.85,y:7.8,z:5.15},{vol:.8,ref:2});},'nurs',18.85,8.1,5.15,1.5,{cos:.5,if:()=>!(st.konik?.h>4)}],
  ['Spójrz w lustro','lustro','hall',9.15,3.3,-2.9,1.8,{cos:.6,if:()=>!G.full&&L.r<1,cb:odb}],
  ['Spójrz w lustro','lustro','hall',-9.15,3.3,-2.9,1.8,{cos:.6,if:()=>!G.full&&L.r<1,cb:odb}],
  ['Obejrzyj dzwonki','dzwonki','kit',28.4,-1.2,-5.4,2.2,{cos:.45,if:()=>D.dz}],
  ['Zakręć globusem',()=>krec(1.3),'lib',-19.6,2.7,7.6,1.7,{cos:.5,if:()=>!(st.glob?.v>.4)}],
  ['Obejrzyj fresk',()=>go(()=>X.mysl(L.r>1||G.full?'fresk2':'fresk')),'cha',-42.1,3.6,1.65,3.3,{cos:.6,ry:3}],
  ['Obejrzyj zegary','zegary','tow',-13.4,8.7,-6.1,1.7,{cos:.45,if:()=>p.y<9&&D.zeg}],
 ];
 function odb(){go(async()=>{await wt(.7);for(let i=0;i<5;i++){S.at('wo',{x:-2.4-i*.8,y:4.9+i*.5,z:-4.7},{vol:1,ref:4,occ:0,rate:.86+rnd()*.1});await wt(.34);}});}
 const looks=()=>{for(const q of LOOK){if(q.u&&G.uses.includes(q.u))continue;const[t,id,z,x,y,zz,r,o]=q,c=o.if;q.u=G.on(t,x,y,zz,r,typeof id==='function'?id:()=>go(async()=>{await(id==='teatrzyk'?X.note(id):X.mysl(id));o.cb?.();}),{pre:id==='teatrzyk'?()=>X.grz(id):null,...o,if:()=>W.cur===z&&!G.titleCam&&(!c||c())});}};
 // ---------- klatka ----------
 D.tick=dt=>{stale(dt);if(run||!(G.ch>=1)||hard()||G.mowi||G.lockLook>0||G.fear>.5||ui.modal||tur(18)||A.nd<3.6)return;if((next-=dt)>0)return;
  const o=[];let w=0;for(const n in E){const e=E[n],k=cnt[n]||0;if(k>=e.max||e.z&&!e.z.includes(W.cur)||G.t-(last[n]??-999)<95||e.if&&!e.if())continue;const q=e.w/(1+k*.7);w+=q;o.push([n,q]);}if(!o.length){next=5;return;}let r=rnd()*w;for(const[n,q]of o)if((r-=q)<=0)return start(n);};
 D.reset=()=>{tok++;run=0;next=20+rnd()*8;D.step=null;D.zeg=0;G.ghost=null;G.sit=0;X.tb=null;X.krz=0;for(const k in W.D){const d=W.D[k];if(d.to===.42){d.to=1;d.slow=1;}}const o=obj('kit','dz6');if(o)o.rotation.z=0;};
 D.start=ch=>{cnt.cien=0;if(ch<4)D.gone.fill(0);if(ch>4)D.gone.fill(1);if(ch<3)D.dz=0;looks();for(const f of CH[ch]||[])go(f);};
 window.__du=D;return D;}
