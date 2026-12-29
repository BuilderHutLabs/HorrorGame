// Goście: w świetle stoją jak na balu, po ciemku – zbutwiali, pokrzywieni, ruszają się urywanie
import * as THREE from 'three';
import {loadChar,mkChar} from './chars.js';
import {turonAI} from './turon.js';
import {pxH} from './fx.js';
import {zoneAt} from './world.js';
import {S} from './audio.js';
import {opt} from './ui.js';
const H=Math.hypot,rnd=Math.random,cl=(x,a,b)=>x<a?a:x>b?b:x,sst=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);},TAU=Math.PI*2,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
// z jakiej odległości wyłaniają się z ciemności; oczy widać dwa razy dalej
const CIEN=7.6,SCIEZKA=9.5;
export function makeAI(G){const W=G.W,A={mobs:[],turon:null,F:null,ft:0,prints:null,grace:0,ease:0,sf:false,gb:0};const o={x:0,z:0};
 const ez=k=>(1-k*Math.min(5,A.ease))*(A.lat===2?1.12:1);A.lat??=1;A.ag=()=>opt.calm||A.lat===0;
 // przy tykającym zegarze czas płynie: ani goście, ani Turoń tam nie wejdą
 const inS=A.inS=(x,z,y,k=0)=>{const s=G.safe;return!!s&&H(x-s.x,z-s.z)<s.r+k&&Math.abs(y-s.y)<1.7;};
 // ---------- goście ----------
 A.guest=async(n,x,y,z,ry,q={})=>{const J=await loadChar(n),c=mkChar(J,q.era||2,'a');await c.m.p;c.at(x,y,z,ry,W.Z[zoneAt(x,y,z)]||W.Z[W.cur]);G.sc.add(c.o);const m={n,c,x,y,z,ry,hx:x,hy:y,hz:z,hr:ry,act:false,sp:.95,lit:false,t:rnd()*3,pi:0,gb:0,w:0,...q};if(m.sied!==undefined)c.siad?.(m.sied,m.hs);A.mobs.push(m);return m;};
 A.rm=m=>{G.sc.remove(m.c.o);const i=A.mobs.indexOf(m);if(i>=0)A.mobs.splice(i,1);};A.clear=all=>{for(const m of[...A.mobs])if(all||!m.keep)A.rm(m);};
 // wolne miejsce co najmniej r0 od punktu c, najbliższe temu, w którym gość stał na początku
 const dalej=(m,c,r0)=>{let b=null,bd=1e9;const z0=zoneAt(m.hx,m.hy+.4,m.hz);for(const r of[r0,r0+.9,r0+1.9,r0+3.1])for(let i=0;i<20;i++){const x=c[0]+Math.sin(i*TAU/20)*r,z=c[2]+Math.cos(i*TAU/20)*r,d=H(x-m.hx,z-m.hz);if(d>=bd||inS(x,z,c[1],.6)||zoneAt(x,m.hy+.4,z)!==z0)continue;const g=W.ground(x,z,m.hy+.1,2,.5,1);if(Math.abs(g-m.hy)>.4||W.blocked(x,z,g,.34,2)||A.mobs.some(q=>q!==m&&!q.gone&&H(q.x-x,q.z-z)<.9))continue;bd=d;b=[x,g,z];}return b;};
 // powrót na swoje miejsca; ci, którzy stali za blisko punktu powrotu, zaczynają dalej, a przez chwilę nikt się nie rusza
 A.home=(gr=4.5)=>{A.grace=gr;A.gb=0;const c=G.cp;let i=0;for(const m of A.mobs)if(!m.gone){m.pi=0;m.gb=0;m.w=0;m.gh=null;m.rest=!!m.act&&A.ease>1&&i++%2===1;let q=null;if(m.act&&c&&Math.abs(m.hy-c[1])<1.6&&H(m.hx-c[0],m.hz-c[2])<4.2)q=m.gh=dalej(m,c,4.4);[m.x,m.y,m.z]=q||[m.hx,m.hy,m.hz];m.ry=m.hr;m.c.pose('a');m.c.at(m.x,m.y,m.z,m.ry);}A.turon?.reset();};
 const lit=(x,y,z)=>G.full||G.lamp.r>1&&H(x-G.p.x,z-G.p.z)<G.lamp.r-.05&&Math.abs(y-G.p.y)<3;
 A.lit=lit;
 const seen=m=>{const c=G.cam,e=c.matrixWorld.elements,dx=m.x-c.position.x,dy=m.y+1-c.position.y,dz=m.z-c.position.z,d=H(dx,dy,dz)||1;return-(dx*e[8]+dy*e[9]+dz*e[10])/d>(G.port?.68:.62);};A.seen=seen;
 // chwyt: ułamek sekundy na światło albo krok w tył
 const chwyt=()=>(1.+.2*Math.min(4,A.ease))*(A.ag()?1.5:1);
 function grab(m){if(G.t-(A.gt||-9)<.7)return;A.gt=G.t;const q={x:m.x,y:m.y+1.5,z:m.z};S.at('wydech',q,{vol:1.3,ref:1.4,occ:0,wet:.3});S.at('silk',q,{vol:1.1,ref:2,occ:0,rate:1.25});G.shock=Math.max(G.shock,.42);navigator.vibrate?.(60);}
 // po ciemku przesuwają się skokami, w tych samych chwilach, w których zmienia się poza
 function klatka(m,s){const c=m.c;m.sm=(m.sm||0)+s;if(c.up&&c.kl===0&&m.w>0&&!m.gb)return;c.o.position.set(m.x,m.y,m.z);c.o.rotation.y=m.ry;}
 function guest(m,dt){const p=G.p,c=m.c,u=c.m.u.uSha.value,d=H(m.x-p.x,m.z-p.z),dy=Math.abs(m.y-p.y),l=lit(m.x,m.y,m.z),act=m.act&&!m.rest;
  {const v=m.sh||(m.path&&!m.act?SCIEZKA:CIEN),on=!m.gone&&dy<2.6&&!!(act||m.path||m.sh);m.on=on&&d<v+(m.on?1.3:0);m.w=cl(m.w+(m.on?dt*1.5:-dt*2.2),0,1);u.x=m.w;u.y=m.y;if(c.oczy){m.ok=(m.ok||0)+((on&&!l&&!G.full?sst(v*2.1,v*1.5,d)*(m.gb?1.5:1):0)-(m.ok||0))*Math.min(1,dt*(l?30:3));c.oczy(m.ok,pxH);}}
  if(m.gone)return;
  // siedzi przy stole albo tylko stoi: w świetle nieruchomy, po ciemku go nie ma, a głowa obraca się wtedy, gdy nikt nie patrzy
  if(m.sied!==undefined||m.pat!==undefined){if(l){if(!m.lit&&m.sied===undefined)c.pose('a');m.lt=(m.lt||0)-dt;if(!m.lit||m.lt<0){m.lt=.7;c.light();}}m.lit=l;if(m.pat&&c.L&&(!l||!seen(m))){const a=cl(wr(Math.atan2(p.x-m.x,p.z-m.z)-m.ry),-1.4,1.4);if(Math.abs(a-c.L[0])>.02||m.pat===2){m.pat=1;c.L[0]=a;c.L[1]=cl(Math.atan2(m.y+(m.sied===undefined?1.6:1.2)-(p.y+1.6),Math.max(.6,d)),-.5,.5);c.licz();}}return;}
  if(c.up&&!l&&(m.w>0||m.ok>.01)){const o=c.o.position,a=wr(Math.atan2(p.x-o.x,p.z-o.z)-c.o.rotation.y),zd=c.up(dt,m.hl??(G.hid?0:a),G.hid?.3:Math.atan2(o.y+1.62-(p.y+1.6),Math.max(.5,d)),m.gb?1:act&&!G.hid?1-sst(2.2,3.6,d):0,m.sm||0,A.ag());m.sm=0;if(zd&&d<7.5&&!A.still)S.at('chrup',{x:m.x,y:m.y+1.5,z:m.z},{vol:.30,rate:1.5+rnd()*.5,ref:2,wet:.3});}
  // patrzą na Ciebie, ale nikt nie widzi, kiedy się odwrócili
  if(m.face&&!seen(m)){m.ry=Math.atan2(p.x-m.x,p.z-m.z)+(m.fo||0);c.o.rotation.y=m.ry;}
  if(m.path&&!m.act){if(l||A.still||G.hid){m.lit=l;return;}const q=m.path[m.pi];if(!q)return;const ex=q[0]-m.x,ez_=q[1]-m.z,e=H(ex,ez_),s=Math.min(e,m.sp*dt);if(e<.12){m.pi++;if(m.pi>=m.path.length)m.onend?.(m);return;}m.x+=ex/e*s;m.z+=ez_/e*s;const g=W.ground(m.x,m.z,m.y,2,.6,1);if(g>-50)m.y+=(g-m.y)*Math.min(1,dt*8);m.ry+=wr(Math.atan2(ex,ez_)-m.ry)*Math.min(1,dt*6);klatka(m,s);m.sd=(m.sd||0)+s;if(m.sd>.55){m.sd=0;S.at(m.foot||'silk',{x:m.x,y:m.y+.2,z:m.z},{vol:.8,rate:1.1,ref:3});}m.lt=(m.lt||0)-dt;if(m.lt<0){m.lt=.6;c.light();}return;}
  if(l&&m.zly){m.gb=0;m.ls=G.t;m.zly(m,dt,d);m.lit=true;return;}
  if(l&&!m.lit){m.pose=d<2.3&&m.act?'b':'a';c.pose(m.pose);if(m.act&&d<3.4&&G.t-(A.st||-9)>5){A.st=G.t;S.cue(d<1.9?'near':'reveal');G.shock=Math.max(G.shock,d<1.9?.55:.2);}c.light();}m.lit=l;
  if(l){m.ls=G.t;m.gb=0;return;}
  // gracz przy zegarze albo poza zasięgiem: wracają na swoje miejsca; zaraz po powrocie stoją
  const back=A.sf||m.range&&H(p.x-m.hx,p.z-m.hz)>m.range;if(!act||A.still||G.dead||G.hid||!back&&(A.grace>0||m.stop&&d<m.stop)){m.gb=0;return;}
  let s=m.sp*(A.ag()?.6:1)*ez(.09),vx,vz,fx,fz;
  if(back){m.gb=0;if(!m.gk&&inS(m.gh?m.gh[0]:m.hx,m.gh?m.gh[2]:m.hz,m.y,.5)){m.gk=1;const q=G.safe;m.gh=dalej(m,[q.x,q.y,q.z],q.r+.8)||m.gh;}const q=m.gh||[m.hx,m.hy,m.hz],ex=q[0]-m.x,ez_=q[2]-m.z,e=H(ex,ez_);fx=p.x-m.x;fz=p.z-m.z;if(e<.22){m.ry+=wr(Math.atan2(fx,fz)-m.ry)*Math.min(1,dt*2);c.o.rotation.y=m.ry;return;}vx=ex/e;vz=ez_/e;if(inS(m.x,m.z,m.y,.1)){const a=m.x-G.safe.x,b=m.z-G.safe.z,f=H(a,b)||1;vx+=a/f*1.4;vz+=b/f*1.4;const n=H(vx,vz)||1;vx/=n;vz/=n;}s*=Math.min(1,.35+e);}
  else{s*=d>7?1.25:1;m.t-=dt;if(m.t<0){m.t=.18;if(A.F){const k=W.dir(A.F,m.x,m.z,o);m.dx=k<0?(p.x-m.x)/(d||1):o.x;m.dz=k<0?(p.z-m.z)/(d||1):o.z;}else{m.dx=(p.x-m.x)/(d||1);m.dz=(p.z-m.z)/(d||1);}}vx=m.dx||0;vz=m.dz||0;fx=p.x-m.x;fz=p.z-m.z;if(d<.74)s=0;}
  for(const q of A.mobs)if(q!==m&&!q.gone){const a=m.x-q.x,b=m.z-q.z,e=H(a,b);if(e<.95&&e>.01){vx+=a/e*(1-e)*1.4;vz+=b/e*(1-e)*1.4;}}
  const v={x:m.x+vx*s*dt,y:m.y,z:m.z+vz*s*dt};if(!back&&inS(v.x,v.z,m.y)){const a=v.x-G.safe.x,b=v.z-G.safe.z,f=H(a,b)||1,k=Math.min(G.safe.r-f,s*dt*2.2);v.x+=a/f*k;v.z+=b/f*k;}
  W.push(v,.30,2);const mv=H(v.x-m.x,v.z-m.z);m.x=v.x;m.z=v.z;const g=W.ground(m.x,m.z,m.y,2,.6,1);if(g>-50)m.y+=(g-m.y)*Math.min(1,dt*8);m.ry+=wr(Math.atan2(fx,fz)-m.ry)*Math.min(1,dt*6);klatka(m,mv);m.sd=(m.sd||0)+mv;if(m.sd>.62){m.sd=0;if(d<9)S.at(m.foot||'silk',{x:m.x,y:m.y+.2,z:m.z},{vol:.42,rate:.9+rnd()*.25});}
  m.lt=(m.lt||0)-dt;if(m.lt<0){m.lt=.6;c.light();}
  if(!back&&!m.stop&&dy<1.3&&d<(m.gb?1.34:1.02)){if(!m.gb)grab(m);m.gb+=dt;if(m.gb>chwyt()){G.caught('guest',m);if(!G.dead)m.gb=0;}}else m.gb=0;}
 // ---------- Turoń: osobny plik, turon.js ----------
 turonAI(G,A);
 // stoisz na świeżym śladzie: lód trzyma nawet tam, gdzie TERAZ nic nie ma
 A.onprint=(x,z,y)=>{const P=A.prints;if(!P)return null;let b=null;const L=P.m.material.uniforms.life.value;for(let i=0;i<P.max;i++){const t=G.t-P.a[i*2+1];if(t<0||t>L*.92)continue;const e=P.p[i*3+1];if(Math.abs(e-y)>.95||H(P.p[i*3]-x,P.p[i*3+2]-z)>.92)continue;if(b==null||e>b)b=e;}return b==null?null:b-.012;};A.life=v=>{(A.prints||(A.prints=mkPrints())).m.material.uniforms.life.value=v;};A.wipe=()=>{if(A.prints){A.prints.a.fill(-99);A.prints.p.fill(-99);A.prints.g.attributes.position.needsUpdate=A.prints.g.attributes.a.needsUpdate=true;}};
 // ślady szronu
 A.print=(x,y,z,ry)=>{const P=A.prints||(A.prints=mkPrints());const i=P.n++%P.max;const s=(P.n&1?1:-1)*.2;P.p.set([x+Math.cos(ry)*s,y+.012,z-Math.sin(ry)*s],i*3);P.a.set([ry,G.t],i*2);P.g.attributes.position.needsUpdate=P.g.attributes.a.needsUpdate=true;};
 function mkPrints(){const max=140,g=new THREE.InstancedBufferGeometry(),q=new THREE.PlaneGeometry(1,1);q.rotateX(-Math.PI/2);g.index=q.index;g.setAttribute('v',q.attributes.position);g.setAttribute('uv',q.attributes.uv);const p=new Float32Array(max*3).fill(-99),a=new Float32Array(max*2).fill(-99);g.setAttribute('position',new THREE.InstancedBufferAttribute(p,3));g.setAttribute('a',new THREE.InstancedBufferAttribute(a,2));g.instanceCount=max;const m=new THREE.Mesh(g,new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,polygonOffset:true,polygonOffsetFactor:-2,uniforms:{uT:{value:0},life:{value:9}},vertexShader:'in vec3 v;in vec2 a;out vec2 vU;out float vK;uniform float uT,life;void main(){float t=uT-a.y;vK=smoothstep(0.,.25,t)*(1.-smoothstep(life*.4,life,t));float c=cos(a.x),s=sin(a.x);vec3 q=vec3(v.x*c+v.z*s,0.,-v.x*s+v.z*c)*.40;vU=uv*2.-1.;gl_Position=projectionMatrix*viewMatrix*vec4(position+q,1.);}',fragmentShader:'precision highp float;in vec2 vU;in float vK;out vec4 o;void main(){vec2 p=vU;float r=length(p*vec2(1.25,1.));float h=smoothstep(.62,.52,r)*smoothstep(.0,.10,abs(p.x)-.03+.10*step(p.y,-.1));float g=exp(-r*3.2)*.5;float f=fract(sin(dot(floor(p*22.),vec2(12.9,78.2)))*43758.5);o=vec4(vec3(.35,.62,1.)*(h*(.55+.6*f)+g)*vK*.55,1.);}'}));m.frustumCulled=false;m.renderOrder=6;G.sc.add(m);G.fxs.push(m);return{max,n:0,p,a,g,m};}
 A.tick=dt=>{const p=G.p;if(A.prints)A.prints.m.material.uniforms.uT.value=G.t;if(!G.dead&&!G.loading)A.grace=Math.max(0,A.grace-dt);A.sf=inS(p.x,p.z,p.y);let act=false,nd=99,gb=0;for(const m of A.mobs){if(m.act&&!m.gone&&!m.rest){act=true;nd=Math.min(nd,H(m.x-p.x,m.z-p.z)+(m.lit?3:0)+(A.sf?2.5:0));}}if(act){A.ft-=dt;if(A.ft<0){A.ft=.55;A.F=W.flow(p.x,p.y,p.z,2,22);}}for(const m of A.mobs){guest(m,dt);if(m.gb>gb)gb=m.gb;}A.gb=gb/chwyt();const T=A.turon;let f=0;if(nd<6)f=(1-nd/6)*.75;if(gb)f=Math.max(f,.55+.45*A.gb);if(T&&!T.off&&!T.calm){f=Math.max(f,(1-cl(T.near/12,0,1))*(T.hot?1:.6)*(A.sf?.6:1));}G.fearT=Math.max(f,G.fearMin||0);A.nd=nd;};
 return A;}
