// Goście (w świetle stoją jak na balu, po ciemku idą – zbutwiali, pokrzywieni, urywanym ruchem) i Turoń (idzie do światła i do hałasu)
import * as THREE from 'three';
import {loadChar,mkChar,Turon} from './chars.js';
import {pxH} from './fx.js';
import {zoneAt} from './world.js';
import {S} from './audio.js';
import {ui,opt,touch} from './ui.js';
const H=Math.hypot,rnd=Math.random,cl=(x,a,b)=>x<a?a:x>b?b:x,sst=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);},TAU=Math.PI*2,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
// z jakiej odległości wyłaniają się z ciemności; oczy widać dwa razy dalej
const CIEN=7.6,SCIEZKA=9.5,GORACE=new Set(['spot','chase','lunge','miss','rip']);
export function makeAI(G){const W=G.W,A={mobs:[],turon:null,F:null,ft:0,prints:null,grace:0,ease:0,sf:false,gb:0,said:{}};const o={x:0,z:0};
 const raz=A.raz=(k,t,s=6,cz)=>{if(A.said[k]||cz&&performance.now()<(ui.te||0)-900)return false;A.said[k]=1;ui.tip(t,s);return true;},ez=k=>1-k*Math.min(5,A.ease);
 // przy tykającym zegarze czas płynie: ani goście, ani Turoń tam nie wejdą
 const inS=A.inS=(x,z,y,k=0)=>{const s=G.safe;return!!s&&H(x-s.x,z-s.z)<s.r+k&&Math.abs(y-s.y)<1.7;};
 // ---------- goście ----------
 A.guest=async(n,x,y,z,ry,q={})=>{const J=await loadChar(n),c=mkChar(J,q.era||2,'a');await c.m.p;c.at(x,y,z,ry,W.Z[zoneAt(x,y,z)]||W.Z[W.cur]);G.sc.add(c.o);const m={n,c,x,y,z,ry,hx:x,hy:y,hz:z,hr:ry,act:false,sp:.95,lit:false,t:rnd()*3,pi:0,gb:0,w:0,...q};A.mobs.push(m);return m;};
 A.rm=m=>{G.sc.remove(m.c.o);const i=A.mobs.indexOf(m);if(i>=0)A.mobs.splice(i,1);};A.clear=all=>{for(const m of[...A.mobs])if(all||!m.keep)A.rm(m);};
 // wolne miejsce co najmniej r0 od punktu c, najbliższe temu, w którym gość stał na początku
 const dalej=(m,c,r0)=>{let b=null,bd=1e9;const z0=zoneAt(m.hx,m.hy+.4,m.hz);for(const r of[r0,r0+.9,r0+1.9,r0+3.1])for(let i=0;i<20;i++){const x=c[0]+Math.sin(i*TAU/20)*r,z=c[2]+Math.cos(i*TAU/20)*r,d=H(x-m.hx,z-m.hz);if(d>=bd||inS(x,z,c[1],.6)||zoneAt(x,m.hy+.4,z)!==z0)continue;const g=W.ground(x,z,m.hy+.1,2,.5,1);if(Math.abs(g-m.hy)>.4||W.blocked(x,z,g,.34,2)||A.mobs.some(q=>q!==m&&!q.gone&&H(q.x-x,q.z-z)<.9))continue;bd=d;b=[x,g,z];}return b;};
 // powrót na swoje miejsca; ci, którzy stali za blisko punktu powrotu, zaczynają dalej, a przez chwilę nikt się nie rusza
 A.home=(gr=4.5)=>{A.grace=gr;A.gb=0;const c=G.cp;let i=0;for(const m of A.mobs)if(!m.gone){m.pi=0;m.gb=0;m.w=0;m.gh=null;m.rest=!!m.act&&A.ease>1&&i++%2===1;let q=null;if(m.act&&c&&Math.abs(m.hy-c[1])<1.6&&H(m.hx-c[0],m.hz-c[2])<4.2)q=m.gh=dalej(m,c,4.4);[m.x,m.y,m.z]=q||[m.hx,m.hy,m.hz];m.ry=m.hr;m.c.pose('a');m.c.at(m.x,m.y,m.z,m.ry);}A.turon?.reset();};
 const lit=(x,y,z)=>G.full||G.lamp.r>1&&H(x-G.p.x,z-G.p.z)<G.lamp.r-.05&&Math.abs(y-G.p.y)<3;
 A.lit=lit;
 const seen=m=>{const c=G.cam,e=c.matrixWorld.elements,dx=m.x-c.position.x,dy=m.y+1-c.position.y,dz=m.z-c.position.z,d=H(dx,dy,dz)||1;return-(dx*e[8]+dy*e[9]+dz*e[10])/d>(G.port?.68:.62);};A.seen=seen;
 // chwyt: ułamek sekundy na światło albo krok w tył
 const chwyt=()=>(1.+.2*Math.min(4,A.ease))*(opt.calm?1.5:1);
 function grab(m){if(G.t-(A.gt||-9)<.7)return;A.gt=G.t;const q={x:m.x,y:m.y+1.5,z:m.z};S.at('wydech',q,{vol:1.3,ref:1.4,occ:0,wet:.3});S.at('silk',q,{vol:1.1,ref:2,occ:0,rate:1.25});G.shock=Math.max(G.shock,.42);navigator.vibrate?.(60);const L=G.lamp;if((A.gn=(A.gn||0)+1)<4&&!L.ban)ui.tip(L.q>.12&&L.lock<=0?(touch?'Dotknij płomienia! Światło ich zatrzymuje.':'Naciśnij F! Światło ich zatrzymuje.'):'Odejdź! Latarnia jeszcze nabiera sił.',3);}
 // po ciemku przesuwają się skokami, w tych samych chwilach, w których zmienia się poza
 function klatka(m,s){const c=m.c;m.sm=(m.sm||0)+s;if(c.up&&c.kl===0&&m.w>0&&!m.gb)return;c.o.position.set(m.x,m.y,m.z);c.o.rotation.y=m.ry;}
 function guest(m,dt){const p=G.p,c=m.c,u=c.m.u.uSha.value,d=H(m.x-p.x,m.z-p.z),dy=Math.abs(m.y-p.y),l=lit(m.x,m.y,m.z),act=m.act&&!m.rest;
  {const v=m.sh||(m.path&&!m.act?SCIEZKA:CIEN),on=!m.gone&&dy<2.6&&!!(act||m.path||m.sh);m.on=on&&d<v+(m.on?1.3:0);m.w=cl(m.w+(m.on?dt*1.5:-dt*2.2),0,1);u.x=m.w;u.y=m.y;if(c.oczy){m.ok=(m.ok||0)+((on&&!l&&!G.full?sst(v*2.1,v*1.5,d)*(m.gb?1.5:1):0)-(m.ok||0))*Math.min(1,dt*(l?30:3));c.oczy(m.ok,pxH);}}
  if(m.gone)return;
  if(c.up&&!l&&(m.w>0||m.ok>.01)){const o=c.o.position,a=wr(Math.atan2(p.x-o.x,p.z-o.z)-c.o.rotation.y),zd=c.up(dt,G.hid?0:a,G.hid?.3:Math.atan2(o.y+1.62-(p.y+1.6),Math.max(.5,d)),m.gb?1:act&&!G.hid?1-sst(2.2,3.6,d):0,m.sm||0,opt.calm);m.sm=0;if(zd&&d<7.5&&!A.still)S.at('chrup',{x:m.x,y:m.y+1.5,z:m.z},{vol:.30,rate:1.5+rnd()*.5,ref:2,wet:.3});}
  // patrzą na Ciebie, ale nikt nie widzi, kiedy się odwrócili
  if(m.face&&!seen(m)){m.ry=Math.atan2(p.x-m.x,p.z-m.z)+(m.fo||0);c.o.rotation.y=m.ry;}
  if(m.path&&!m.act){if(l||A.still||G.hid){m.lit=l;return;}const q=m.path[m.pi];if(!q)return;const ex=q[0]-m.x,ez_=q[1]-m.z,e=H(ex,ez_),s=Math.min(e,m.sp*dt);if(e<.12){m.pi++;if(m.pi>=m.path.length)m.onend?.(m);return;}m.x+=ex/e*s;m.z+=ez_/e*s;const g=W.ground(m.x,m.z,m.y,2,.6,1);if(g>-50)m.y+=(g-m.y)*Math.min(1,dt*8);m.ry+=wr(Math.atan2(ex,ez_)-m.ry)*Math.min(1,dt*6);klatka(m,s);m.sd=(m.sd||0)+s;if(m.sd>.55){m.sd=0;S.at(m.foot||'silk',{x:m.x,y:m.y+.2,z:m.z},{vol:.8,rate:1.1,ref:3});}m.lt=(m.lt||0)-dt;if(m.lt<0){m.lt=.6;c.light();}return;}
  if(l&&!m.lit){m.pose=d<2.3&&m.act?'b':'a';c.pose(m.pose);if(m.act&&d<3.4&&G.t-(A.st||-9)>5){A.st=G.t;S.cue(d<1.9?'near':'reveal');G.shock=Math.max(G.shock,d<1.9?.55:.2);}c.light();}m.lit=l;
  if(l){m.ls=G.t;m.gb=0;return;}
  // gracz przy zegarze albo poza zasięgiem: wracają na swoje miejsca; zaraz po powrocie stoją
  const back=A.sf||m.range&&H(p.x-m.hx,p.z-m.hz)>m.range;if(!act||A.still||G.dead||G.hid||!back&&(A.grace>0||m.stop&&d<m.stop)){m.gb=0;return;}
  let s=m.sp*(opt.calm?.6:1)*ez(.09),vx,vz,fx,fz;
  if(back){m.gb=0;if(!m.gk&&inS(m.gh?m.gh[0]:m.hx,m.gh?m.gh[2]:m.hz,m.y,.5)){m.gk=1;const q=G.safe;m.gh=dalej(m,[q.x,q.y,q.z],q.r+.8)||m.gh;}const q=m.gh||[m.hx,m.hy,m.hz],ex=q[0]-m.x,ez_=q[2]-m.z,e=H(ex,ez_);fx=p.x-m.x;fz=p.z-m.z;if(e<.22){m.ry+=wr(Math.atan2(fx,fz)-m.ry)*Math.min(1,dt*2);c.o.rotation.y=m.ry;return;}vx=ex/e;vz=ez_/e;if(inS(m.x,m.z,m.y,.1)){const a=m.x-G.safe.x,b=m.z-G.safe.z,f=H(a,b)||1;vx+=a/f*1.4;vz+=b/f*1.4;const n=H(vx,vz)||1;vx/=n;vz/=n;}s*=Math.min(1,.35+e);}
  else{s*=d>7?1.25:1;m.t-=dt;if(m.t<0){m.t=.18;if(A.F){const k=W.dir(A.F,m.x,m.z,o);m.dx=k<0?(p.x-m.x)/(d||1):o.x;m.dz=k<0?(p.z-m.z)/(d||1):o.z;}else{m.dx=(p.x-m.x)/(d||1);m.dz=(p.z-m.z)/(d||1);}}vx=m.dx||0;vz=m.dz||0;fx=p.x-m.x;fz=p.z-m.z;if(d<.74)s=0;}
  for(const q of A.mobs)if(q!==m&&!q.gone){const a=m.x-q.x,b=m.z-q.z,e=H(a,b);if(e<.95&&e>.01){vx+=a/e*(1-e)*1.4;vz+=b/e*(1-e)*1.4;}}
  const v={x:m.x+vx*s*dt,y:m.y,z:m.z+vz*s*dt};if(!back&&inS(v.x,v.z,m.y)){const a=v.x-G.safe.x,b=v.z-G.safe.z,f=H(a,b)||1,k=Math.min(G.safe.r-f,s*dt*2.2);v.x+=a/f*k;v.z+=b/f*k;}
  W.push(v,.30,2);const mv=H(v.x-m.x,v.z-m.z);m.x=v.x;m.z=v.z;const g=W.ground(m.x,m.z,m.y,2,.6,1);if(g>-50)m.y+=(g-m.y)*Math.min(1,dt*8);m.ry+=wr(Math.atan2(fx,fz)-m.ry)*Math.min(1,dt*6);klatka(m,mv);m.sd=(m.sd||0)+mv;if(m.sd>.62){m.sd=0;if(d<9)S.at(m.foot||'silk',{x:m.x,y:m.y+.2,z:m.z},{vol:.42,rate:.9+rnd()*.25});}
  m.lt=(m.lt||0)-dt;if(m.lt<0){m.lt=.6;c.light();}
  if(!back&&!m.stop&&dy<1.3&&d<(m.gb?1.34:1.02)){if(!m.gb)grab(m);m.gb+=dt;if(m.gb>chwyt()){G.caught('guest',m);if(!G.dead)m.gb=0;}}else m.gb=0;}
 // ---------- Turoń ----------
 A.spawn=async(x,z,y,path,q={})=>{if(A.turon)A.kill();const J=await loadChar('turon'),c=new Turon(J,q.era||2);await c.m.p;c.nm='turon';G.sc.add(c.o);G.actors.push(c);const T=A.turon={c,x,y,z,ry:0,path:path||[[x,z]],i:0,mode:'walk',t:0,ct:1.5,sp:1.25,run:3.05,see:13,F:null,ft:0,pd:0,sx:x,sz:z,sy:y,calm:false,sha:1,bt:3,tx:x,tz:z,vx:0,vz:0,v:0,lost:0,srch:0,...q};
  // prowadzony krok po kroku (calm) zostaje tam, gdzie postawiła go opowieść
  T.reset=()=>{T.lost=T.srch=T.pk=0;poza(T);T.c.low=0;T.c.tp=0;if(T.mode==='bite')T.mode=T.bm||'walk';if(T.calm)return;T.why='';Object.assign(T,{x:T.sx,z:T.sz,y:T.sy,i:0,mode:'walk',t:0,al:0,F:null,vx:0,vz:0,v:0});T.onreset?.();};c.tick=dt=>turon(T,dt);c.at(x,y,z,0,W.Z[zoneAt(x,y+.4,z)]||W.Z[W.cur]);return T;};
 A.kill=()=>{if(A.turon){G.rm(A.turon.c);A.turon=null;}};
 const poza=(T,rr=0,jh=0,hn=0)=>{const c=T.c;c.rr=rr;c.jh=jh;c.hn=hn;c.low=0;c.rl=0;},glos=(T,n,v,r=1,h=1.9)=>S.at(n,{x:T.x,y:T.y+h,z:T.z},{vol:v,rate:r});
 // zobaczył: zastyga, staje dęba, ryczy i dopiero wtedy rusza
 const CO={'światło':'Zobaczył światło. Zgaś je i uciekaj!','blisko':'Wyczuł Cię z bliska. Uciekaj!','kroki':'Usłyszał kroki. Uciekaj!'};
 const spot=A.spot=(T,why,fast)=>{raz('w_'+why,CO[why]||'Uciekaj!',4);T.mode='spot';T.t=0;T.why=why;T.ro=0;T.wu=((fast?.95:1.05)+.12*Math.min(4,A.ease))*(opt.calm?1.5:1);T.tx=G.p.x;T.tz=G.p.z;T.lost=0;T.srch=2;T.pk=0;S.cue('spot');G.shock=Math.max(G.shock,.38);G.ontspot?.(why);};
 const lap=T=>{T.bi=0;G.caught('turon',T.c);if(!G.dead){T.mode='miss';T.t=0;poza(T);}};
 const weszy=(T,s)=>{T.mode='sniff';T.t=0;T.sn=s||T.sniff||3.4;poza(T);};
 // hałas: słyszy go w promieniu r; zwraca, czy usłyszał
 A.hear=(x,z,r,k)=>{const T=A.turon;if(!T||T.calm||T.off||G.dead||A.grace>0||T.mode==='go'||A.sf&&k!=='rzut')return false;const d=H(T.x-x,T.z-z),R=r*(opt.calm?.65:1)*(T.ear||1)*ez(.09);if(d>=R||Math.abs(T.y-G.p.y)>3.4)return false;
  if(T.mode==='chase'){if(k==='rzut')return false;T.tx=x;T.tz=z;T.lost=Math.min(T.lost,.8);return true;}if(GORACE.has(T.mode))return false;
  const e=d/R*1.7;T.tx=x+(rnd()-.5)*e;T.tz=z+(rnd()-.5)*e;T.F=null;T.srch=2;T.pk=0;T.why=k||'kroki';if(T.mode==='seek'||T.mode==='hark')T.t=Math.min(T.t,.4);else{T.mode='hark';T.t=0;poza(T);T.c.jerk(wr(Math.atan2(x-T.x,z-T.z)-T.ry));glos(T,'snort',.95);T.ct=Math.max(T.ct,1.1);}
  ui.heard(Math.atan2(T.x-G.p.x,-(T.z-G.p.z))+G.p.yaw);if(k==='rzut')raz('rzut','Poszedł sprawdzić, co się stłukło.',5);else raz('slyszy','Usłyszał Cię. Odejdź po cichu albo się schowaj.',6);G.onheard?.(T,d,k);return true;};
 // miejsce do sprawdzenia w pobliżu ostatniego śladu
 const obok=T=>{for(let i=0;i<16;i++){const a=rnd()*TAU,r=2.4+rnd()*3.2,x=T.lx+Math.sin(a)*r,z=T.lz+Math.cos(a)*r,g=W.ground(x,z,T.y+.1,T.nav||2,.6);if(Math.abs(g-T.y)>.8||W.blocked(x,z,g,.42,T.nav||2)||!W.los(T.x,T.z,x,z,T.y+1.2,T.nav||2)||inS(x,z,T.y,.4))continue;return[x,z];}return null;};
 const trasa=T=>{T.mode='walk';T.w=0;let b=0,bd=1e9;T.path.forEach((q,i)=>{const e=H(q[0]-T.x,q[1]-T.z);if(e<bd){bd=e;b=i;}});T.i=b;};
 // dokąd podchodzi do kryjówki
 const przed=(h,r)=>[h.x+Math.sin(h.ry)*r,h.z+Math.cos(h.ry)*r];
 function turon(T,dt){const c=T.c,p=G.p,u=c.m.u.uSha.value;if(T.off){c.vis=false;u.x=0;return;}c.vis=true;const d=H(T.x-p.x,T.z-p.z),same=Math.abs(T.y-p.y)<2.4,h=G.hid,nav=T.nav||2;let sp=0,tx,tz;const up=G.lamp.up&&G.lamp.r>1&&!h,sf=A.sf&&!T.calm;T.lu=up?0:(T.lu??9)+dt;T.hot=GORACE.has(T.mode);
  if(!T.calm&&!G.dead&&!up&&!h&&!sf&&same&&T.los&&d<4.4&&d>1.1&&(T.mode==='sniff'||T.mode==='seek'||T.mode==='search'||T.mode==='hark'))raz('bezruch','Nie ruszaj się. Po ciemku wyczuwa tylko ruch.',5,1);
  // oczy: żarzą się w mroku, mrugają, a w pogoni płoną
  if((T.bt-=dt)<0){T.bt=T.bt<-.13?(T.hot?6:2.2)+rnd()*4:T.bt;}{const e=T.bt<0?0:T.hot?1.9:T.mode==='hark'?1.4:1;u.x+=(T.sha-u.x)*Math.min(1,dt*4);u.z+=(e*(T.eye??1)-u.z)*Math.min(1,dt*(T.bt<0?40:12));u.y=T.y;}
  if(T.mode==='go'){const q=T.go;tx=q[0];tz=q[1];const e=H(tx-T.x,tz-T.z);T.arr=e<.18;sp=T.arr?0:q[2]||T.sp;if(!T.arr){T.vx=(tx-T.x)/e;T.vz=(tz-T.z)/e;const s=Math.min(e,sp*dt);T.x+=T.vx*s;T.z+=T.vz*s;T.ry+=wr(Math.atan2(T.vx,T.vz)-T.ry)*Math.min(1,dt*6);}}else{
  T.vt=(T.vt||0)-dt;if(T.vt<0){T.vt=.2;T.los=same&&d<T.see*ez(.05)&&W.los(T.x,T.z,p.x,p.z,Math.max(T.y,p.y)+1.3,1);}
  // ---- zmysły: światło widzi przed sobą, po ciemku czuje tylko z bliska
  if(!T.calm&&!G.dead&&!sf&&A.grace<=0&&T.mode!=='rip'&&T.mode!=='lunge'&&T.mode!=='miss'){const a=Math.abs(wr(Math.atan2(p.x-T.x,p.z-T.z)-T.ry)),sw=up&&T.los&&(a<2.05||d<4.2),bl=!h&&same&&d<(p.cr?1.05:1.8)&&(p.sp>.25||d<.95)&&T.los!==false;
   if(T.hot){if(up&&T.los||bl){T.tx=p.x;T.tz=p.z;T.lost=0;}}else if(sw)spot(T,'światło');else if(bl)spot(T,T.why==='kroki'&&T.mode!=='walk'?'kroki':'blisko',1);}
  if(sf&&(T.hot&&T.mode!=='rip'||T.mode==='seek'||T.mode==='hark'||T.mode==='search')){if(T.mode!=='edge'){T.mode='edge';T.t=0;poza(T);glos(T,'snort',1.1,.8);}}
  if(T.mode==='spot'){T.t+=dt;c.rr=T.t>.16?.85:0;c.jh=T.t>.24?.85:0;T.ry+=wr(Math.atan2(p.x-T.x,p.z-T.z)-T.ry)*Math.min(1,dt*9);c.ty=0;c.tp=-.1;if(!T.ro&&T.t>.2){T.ro=1;glos(T,'roar',1.15,.94,2);G.shake=Math.max(G.shake,.22);}if(T.t>T.wu){T.mode='chase';poza(T,0,0,1);T.ct=0;}}
  else if(T.mode==='chase'){T.lost+=dt*(up?1:2);c.hn=1;tx=T.tx;tz=T.tz;sp=T.run*(opt.calm?.72:1)*ez(.05);if(h)T.lost+=dt;
   if(same&&!h&&d<1.95&&A.grace<=0&&W.los(T.x,T.z,p.x,p.z,T.y+1.1,nav)){T.mode='lunge';T.t=0;poza(T,-.22,1.05,1);T.vx=(p.x-T.x)/(d||1);T.vz=(p.z-T.z)/(d||1);glos(T,'snort',1.4,.72);G.shock=Math.max(G.shock,.5);}
   else if(H(T.x-tx,T.z-tz)<.8&&!(up&&T.los)||T.lost>9){T.lx=T.x;T.lz=T.z;weszy(T);}}
  // skok z rozwartą paszczą: kto biegnie, zdąży uciec
  else if(T.mode==='lunge'){T.t+=dt;const q=Math.min(1,dt*3.4);T.vx+=((p.x-T.x)/(d||1)-T.vx)*q;T.vz+=((p.z-T.z)/(d||1)-T.vz)*q;if(d>1.36&&T.t>.08){const v={x:T.x+T.vx*4.7*dt,y:T.y,z:T.z+T.vz*4.7*dt};W.push(v,.38,nav);T.x=v.x;T.z=v.z;}T.v=4.2;T.ry+=wr(Math.atan2(T.vx,T.vz)-T.ry)*Math.min(1,dt*9);if(T.t>.44){if(same&&!h&&d<1.48&&!sf)lap(T);else{T.mode='miss';T.t=0;poza(T);c.snap();T.fl=T.fd=.34;glos(T,'clack',1.3,.86);}}}
  else if(T.mode==='miss'){T.t+=dt;c.ty=.7*Math.sin(T.t*17)*Math.exp(-T.t*2.4);c.tp=.3;if(T.t>.95){T.mode='chase';T.lost=0;poza(T,0,0,1);T.tx=p.x;T.tz=p.z;if(h||!T.los&&d>3.2){T.lx=T.x;T.lz=T.z;weszy(T);}}}
  // widział, gdzie się chowasz
  else if(T.mode==='rip'){T.t+=dt;if(!h){T.mode='chase';T.tx=p.x;T.tz=p.z;T.lost=0;}else{[tx,tz]=przed(h,1.56);sp=T.run;c.hn=1;if(T.rp||H(T.x-tx,T.z-tz)<.45||T.t>3.4){if(!T.rp){T.rs=0;c.ty=0;}T.rp=(T.rp||0)+dt;sp=0;const k=Math.min(1,dt*6);T.x+=(tx-T.x)*k;T.z+=(tz-T.z)*k;T.ry+=wr(h.ry+Math.PI-T.ry)*Math.min(1,dt*10);c.hn=0;c.rr=0;c.low=.54;c.tp=-.05;c.jh=T.rp>.62?.7:.12;if(T.rp>.28&&T.rs<1||T.rp>.62&&T.rs<2){T.rs++;S.play('szafa',{vol:1.25,rate:.7+.14*T.rs});S.at('chrup',{x:h.x,y:h.y+1.3,z:h.z},{vol:.9,occ:0});G.shake=.45;c.jerk(T.rs>1?-.8:.8);}G.szp.op=T.rp<.28?0:T.rp<.62?.12:.34;if(T.rp>1.05){T.rp=T.rs=T.bi=0;G.caught('turon',c);if(!G.dead){G.szp.op=0;c.low=0;trasa(T);}}}}}
  else if(T.mode==='bite'){if(h)G.szp.op=Math.min(1,G.szp.op+dt*2.4);const e=d||1,cel=1.42-.17*cl((T.bi=(T.bi||0)+dt)/.5,0,1),k=d>cel?Math.min(d-cel,3.2*dt):d<cel-.1?-Math.min(cel-.1-d,2.6*dt):0;T.x+=(p.x-T.x)/e*k;T.z+=(p.z-T.z)/e*k;T.ry+=wr(Math.atan2(p.x-T.x,p.z-T.z)-T.ry)*Math.min(1,dt*12);c.ty=0;c.low=cl(1.72-p.h,0,.7);}
  else if(T.mode==='hark'){T.t+=dt;c.ty=cl(wr(Math.atan2(T.tx-T.x,T.tz-T.z)-T.ry),-1.2,1.2);c.tp=-.06;c.rl=.34;if(T.t>.85){c.rl=0;T.mode='seek';T.t=0;}}
  else if(T.mode==='seek'){tx=T.tx;tz=T.tz;sp=T.sp*1.55;T.t+=dt;if(H(T.x-tx,T.z-tz)<1.||T.t>9){T.lx=tx;T.lz=tz;weszy(T,2.8);}}
  else if(T.mode==='search'){tx=T.tx;tz=T.tz;sp=T.sp*1.2;T.t+=dt;if(H(T.x-tx,T.z-tz)<.7||T.t>6)weszy(T,1.9);}
  // zagląda do kryjówki: tylko patrzy
  else if(T.mode==='peek'){T.t+=dt;if(!h){c.low=0;weszy(T,1.2);}else{[tx,tz]=przed(h,1.58);if(H(T.x-tx,T.z-tz)<.4||T.pt){T.pt=(T.pt||0)+dt;T.ry+=wr(h.ry+Math.PI-T.ry)*Math.min(1,dt*5);{const k=Math.min(1,dt*2.4);T.x+=(tx-T.x)*k;T.z+=(tz-T.z)*k;}c.low=.52+.05*Math.sin(T.pt*1.7);c.tp=-.04;c.ty=.20*Math.sin(T.pt*1.1);T.ct=Math.max(T.ct,.5);if(T.pt>.7&&!T.ps){T.ps=1;glos(T,'snort',1.2,.85,1.4);}if(T.pt>3.6){c.low=0;c.tp=0;T.pt=T.ps=0;trasa(T);}}else{sp=T.sp;if(T.t>9){T.pt=0;trasa(T);}}}}
  else if(T.mode==='edge'){T.t+=dt;c.tp=.12;c.ty=cl(wr(Math.atan2(p.x-T.x,p.z-T.z)-T.ry),-1.1,1.1);if(!sf&&d<5){trasa(T);}else if(T.t>3.2){raz('zegar','Boi się tykania. Przy zegarze nikt Cię nie dosięgnie.',6);trasa(T);T.i=(T.i+1)%T.path.length;}}
  else if(T.mode==='sniff'){const q=T.t;T.t+=dt;c.ty=Math.sin(T.t*1.4)*1.1;c.tp=.22;if(q<.5&&T.t>=.5)glos(T,'snort',.6,1.1,1.5);if(T.t>T.sn){c.tp=0;const zh=h&&!h.lock&&!T.pk?H(h.x-T.x,h.z-T.z):99,a=T.srch>0&&!sf&&zh>3.6?obok(T):null;if(a){T.srch--;T.mode='search';T.t=0;T.F=null;[T.tx,T.tz]=a;}else if(zh<9){T.pk=1;T.mode='peek';T.t=T.pt=T.ps=0;}else trasa(T);}}
  else{const q=T.path[T.i%T.path.length];tx=q[0];tz=q[1];sp=T.sp;if(H(T.x-tx,T.z-tz)<.6){T.w=(T.w||0)+dt;sp=0;c.ty=Math.sin(G.t*.9)*.8;if(T.w>(q[2]||.6)){T.w=0;T.i=(T.i+1)%T.path.length;}}else c.ty*=.96;}
  if(sp>0){T.ft-=dt;if(T.ft<0||!T.F||H(T.F.tx-tx,T.F.tz-tz)>.9){T.ft=.5;const g=W.ground(tx,tz,T.ty??(T.mode==='chase'?p.y:T.y),2,1.2);T.F=W.flow(tx,g>-50?g:T.y,tz,nav,30,.42);}const k=W.dir(T.F,T.x,T.z,o);const e=H(tx-T.x,tz-T.z)||1;let vx=k<0?(tx-T.x)/e:o.x,vz=k<0?(tz-T.z)/e:o.z;T.vx+=(vx-T.vx)*Math.min(1,dt*7);T.vz+=(vz-T.vz)*Math.min(1,dt*7);const v={x:T.x+T.vx*sp*dt,y:T.y,z:T.z+T.vz*sp*dt};
   if(sf&&inS(v.x,v.z,T.y,.25)&&T.mode!=='rip'){const s=G.safe,a=v.x-s.x,b=v.z-s.z,f=H(a,b)||1,k=Math.min(s.r+.25-f,sp*dt*2);v.x+=a/f*k;v.z+=b/f*k;if((T.sb=(T.sb||0)+dt)>1.6){T.sb=0;if(T.mode==='walk')T.i=(T.i+1)%T.path.length;else trasa(T);}}
   W.push(v,.38,nav);T.x=v.x;T.z=v.z;T.ry+=wr(Math.atan2(T.vx,T.vz)-T.ry)*Math.min(1,dt*5);c.tp*=.95;}}
  const g=W.ground(T.x,T.z,T.y,nav,.7,1);if(g>-50)T.y+=(g-T.y)*Math.min(1,dt*8);T.v=(T.v||0)+(sp-(T.v||0))*Math.min(1,dt*4);c.spd=T.v;c.o.position.set(T.x,T.y,T.z);c.o.rotation.y=T.ry;if(T.mode==='chase')c.ty=cl(wr(Math.atan2(p.x-T.x,p.z-T.z)-T.ry),-1,1);
  T.sd=(T.sd||0)+T.v*dt;if(T.sd>.72){T.sd=0;A.print(T.x,T.y,T.z,T.ry);S.at('hoof',{x:T.x,y:T.y+.1,z:T.z},{vol:T.hot?.85:.6,rate:.8+rnd()*.2,ref:2.2});if(rnd()<.5)S.at('bell',{x:T.x,y:T.y+1.7,z:T.z},{vol:.30,rate:.7+rnd()*.25});}
  T.ct-=dt;if(T.ct<0&&!T.mute){T.ct=T.mode==='chase'?.42+rnd()*.2:T.mode==='walk'||T.calm?2.2+rnd()*2.2:.9+rnd()*.8;if(T.mode!=='spot'&&T.mode!=='lunge'&&T.mode!=='peek'){c.snap();if(T.near<13)T.fl=T.fd=.30;S.at('clack',{x:T.x,y:T.y+1.9,z:T.z},{vol:.95,rate:.86+rnd()*.2});}}
  T.near=d;if(T.fl>0)T.fl-=dt;}
 // stoisz na świeżym śladzie: lód trzyma nawet tam, gdzie TERAZ nic nie ma
 A.onprint=(x,z,y)=>{const P=A.prints;if(!P)return null;let b=null;const L=P.m.material.uniforms.life.value;for(let i=0;i<P.max;i++){const t=G.t-P.a[i*2+1];if(t<0||t>L*.92)continue;const e=P.p[i*3+1];if(Math.abs(e-y)>.95||H(P.p[i*3]-x,P.p[i*3+2]-z)>.92)continue;if(b==null||e>b)b=e;}return b==null?null:b-.012;};A.life=v=>{(A.prints||(A.prints=mkPrints())).m.material.uniforms.life.value=v;};A.wipe=()=>{if(A.prints){A.prints.a.fill(-99);A.prints.p.fill(-99);A.prints.g.attributes.position.needsUpdate=A.prints.g.attributes.a.needsUpdate=true;}};
 // ślady szronu
 A.print=(x,y,z,ry)=>{const P=A.prints||(A.prints=mkPrints());const i=P.n++%P.max;const s=(P.n&1?1:-1)*.2;P.p.set([x+Math.cos(ry)*s,y+.012,z-Math.sin(ry)*s],i*3);P.a.set([ry,G.t],i*2);P.g.attributes.position.needsUpdate=P.g.attributes.a.needsUpdate=true;};
 function mkPrints(){const max=140,g=new THREE.InstancedBufferGeometry(),q=new THREE.PlaneGeometry(1,1);q.rotateX(-Math.PI/2);g.index=q.index;g.setAttribute('v',q.attributes.position);g.setAttribute('uv',q.attributes.uv);const p=new Float32Array(max*3).fill(-99),a=new Float32Array(max*2).fill(-99);g.setAttribute('position',new THREE.InstancedBufferAttribute(p,3));g.setAttribute('a',new THREE.InstancedBufferAttribute(a,2));g.instanceCount=max;const m=new THREE.Mesh(g,new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,polygonOffset:true,polygonOffsetFactor:-2,uniforms:{uT:{value:0},life:{value:9}},vertexShader:'in vec3 v;in vec2 a;out vec2 vU;out float vK;uniform float uT,life;void main(){float t=uT-a.y;vK=smoothstep(0.,.25,t)*(1.-smoothstep(life*.4,life,t));float c=cos(a.x),s=sin(a.x);vec3 q=vec3(v.x*c+v.z*s,0.,-v.x*s+v.z*c)*.40;vU=uv*2.-1.;gl_Position=projectionMatrix*viewMatrix*vec4(position+q,1.);}',fragmentShader:'precision highp float;in vec2 vU;in float vK;out vec4 o;void main(){vec2 p=vU;float r=length(p*vec2(1.25,1.));float h=smoothstep(.62,.52,r)*smoothstep(.0,.10,abs(p.x)-.03+.10*step(p.y,-.1));float g=exp(-r*3.2)*.5;float f=fract(sin(dot(floor(p*22.),vec2(12.9,78.2)))*43758.5);o=vec4(vec3(.35,.62,1.)*(h*(.55+.6*f)+g)*vK*.55,1.);}'}));m.frustumCulled=false;m.renderOrder=6;G.sc.add(m);G.fxs.push(m);return{max,n:0,p,a,g,m};}
 // schowanie się na jego oczach nic nie da; po ciemku widzi tylko z bliska
 A.hidden=h=>{const T=A.turon;if(!T||T.off||T.calm||A.grace>0)return;if((T.mode==='chase'||T.mode==='lunge'||T.mode==='spot')&&T.near<(T.lu<.8?7.5:3.6)&&(T.los||T.near<2.8)){T.mode='rip';T.t=T.rp=0;T.F=null;T.why='kryjówka';poza(T,0,0,1);}};
 A.tick=dt=>{const p=G.p;if(A.prints)A.prints.m.material.uniforms.uT.value=G.t;if(!G.dead&&!G.loading)A.grace=Math.max(0,A.grace-dt);A.sf=inS(p.x,p.z,p.y);let act=false,nd=99,gb=0;for(const m of A.mobs){if(m.act&&!m.gone&&!m.rest){act=true;nd=Math.min(nd,H(m.x-p.x,m.z-p.z)+(m.lit?3:0)+(A.sf?2.5:0));}}if(act){A.ft-=dt;if(A.ft<0){A.ft=.55;A.F=W.flow(p.x,p.y,p.z,2,22);}}for(const m of A.mobs){guest(m,dt);if(m.gb>gb)gb=m.gb;}A.gb=gb/chwyt();const T=A.turon;let f=0;if(nd<6)f=(1-nd/6)*.75;if(gb)f=Math.max(f,.55+.45*A.gb);if(T&&!T.off&&!T.calm){f=Math.max(f,(1-cl(T.near/12,0,1))*(T.hot?1:.6)*(A.sf?.6:1));}G.fearT=Math.max(f,G.fearMin||0);A.nd=nd;};
 return A;}
