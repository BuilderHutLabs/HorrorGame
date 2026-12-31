// Turoń: ślepy. Krąży po całym domu, przystaje i nasłuchuje, a do hałasu idzie. Nie mówi i nie liczy.
// Oczy ma zawiązane, jak w ciuciubabce; żar prześwituje przez płótno dopiero, kiedy coś usłyszy. Światło mu nie przeszkadza i nie pomaga.
// Tryby: chodzi, slucha, nas (zamarł, usłyszał), idzie (do hałasu), weszy, szuka, goni, skok, pudlo, drap (drzwi),
// rwie (szafę), zaglada, bite (złapał), go (prowadzi go opowieść).
import {S} from './audio.js';
import {ui,opt} from './ui.js';
import {loadChar,Turon} from './chars.js';
import {zoneAt} from './world.js';
import {pokoj,LACZY} from './drzwi.js';
import {PKT,ODC,sasiedzi,droga} from './drogi.js';
const H=Math.hypot,R=Math.random,PI=Math.PI,cl=(x,a,b)=>x<a?a:x>b?b:x,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
const GONI=new Set(['goni','skok','pudlo','rwie']),PO={};for(const n in PKT){const q=PKT[n],r=pokoj(q[0],q[2],q[1]);(PO[r]=PO[r]||[]).push(n);}
// sień i galeria oraz kuchnia i korytarz to dla niego osobne miejsca
const sala=(x,y,z)=>{const r=pokoj(x,y,z);return r==='hall'?y>5?'galeria':'sien':r==='kit'?x>21.6?'korytarz':r:r;};
// ile słyszy i jak szybko chodzi: opowieść, trzy świece, szalone dni
const POZ=[{ucho:.72,krok:1.15,do:1.55,bieg:2.55,co:[11,18],rez:1e9},{ucho:1,krok:1.3,do:1.95,bieg:3.05,co:[8,14],rez:46},{ucho:1.18,krok:1.45,do:2.3,bieg:3.4,co:[7,11],rez:32}];
export function turonAI(G,A){const W=G.W,D=()=>G.dz;
 const glos=(T,n,v,r=1,h=1.8,o={})=>S.at(n,{x:T.x,y:T.y+h,z:T.z},{vol:v,rate:r,ref:2,...o});
 const poza=(T,rr=0,jh=0,hn=0)=>{const c=T.c;c.rr=rr;c.jh=jh;c.hn=hn;c.low=0;c.rl=0;};
 const P0=()=>POZ[opt.calm?0:A.lat??1];
 // zderzenia i podłoga liczą się we wszystkich wczytanych salach, także w tych, których gracz nie widzi
 const swiat=fn=>{const v=W.vis,g=W.ghost;W.vis=new Set(Object.keys(W.Z));W.ghost=2;try{return fn();}finally{W.vis=v;W.ghost=g;}};
 A.spawn=async(x,z,y,path,q={})=>{if(A.turon)A.kill();const J=await loadChar('turon'),c=new Turon(J,q.era||2);await c.m.p;c.nm='turon';G.sc.add(c.o);G.actors.push(c);
  const T=A.turon={c,x,y,z,ry:0,mode:'chodzi',t:0,L:[],cel:null,vx:0,vz:0,v:0,near:99,nd:99,ndt:0,sluch:6,rez:18,ear:1,sha:1,eye:0,bt:3,sd:0,zab:{},hot:false,los:false,lu:0,fl:0,wyl:0,sx:x,sz:z,sy:y,calm:false,mute:0,nofl:0,ost:null,...q};
  T.reset=()=>{poza(T);T.c.low=T.c.tp=0;T.ost=null;T.dz=null;T.F=null;T.vx=T.vz=T.v=0;if(T.calm)return;const b=daleko(T);if(b){[T.x,T.z,T.y]=PKT[b];T.na=b;}T.L=[];T.mode='chodzi';T.sluch=7;T.rez=Math.max(T.rez,25);T.why='';};
  T.uderzony=()=>{if(GONI.has(T.mode)||T.calm)return;zaalarm(T,G.p.x,G.p.z,G.p.y,1,'drzwi');};
  T.wyp=(x_,z_,y_)=>{T.x=x_;T.z=z_;T.y=y_;T.L=[];T.na=null;};
  c.tick=dt=>turon(T,dt);c.at(x,y,z,0,W.Z[zoneAt(x,y+.4,z)]||W.Z[W.cur]);return T;};
 A.kill=()=>{if(A.turon){G.rm(A.turon.c);A.turon=null;}};
 // ---------- drogi ----------
 // przejdzie przez drzwi otwarte i zwykłe zamknięte; przez zamek i rygiel nie. Do pracowni wchodzi tylko, gdy ktoś zostawił drzwi otwarte
 const wolno=(T,e)=>{if(!e.d)return true;const d=W.D[e.d];if(!d)return false;if(e.d==='tow')return d.open>.5&&T.prac!==0;return d.open>.5||!d.lock&&!d.bolt&&!((T.zab[e.d]||0)>G.t);};
 const koszt=T=>e=>wolno(T,e)?e.l+(e.d&&W.D[e.d].open<.3?2.5:0):Infinity;
 const starty=T=>{const q=[],r=pokoj(T.x,T.y,T.z);let L=PO[r]||[];if(!L.length)L=Object.keys(PKT);for(const n of L){const a=PKT[n],d=H(a[0]-T.x,(a[2]-T.y)*3,a[1]-T.z);q.push([n,d]);}q.sort((a,b)=>a[1]-b[1]);return q.slice(0,1);};
 const daleko=T=>{const D_=droga([[blisko(G.p.x,G.p.z,G.p.y),0]],null,koszt(T));let b=null,m=0;for(const n in D_)if(D_[n]<9e8&&D_[n]>m&&!'tu'.includes(n[0])){m=D_[n];b=n;}return m>14?b:null;};
 const blisko=(x,z,y)=>{const r=pokoj(x,y,z);let b=null,bd=1e9;for(const n of PO[r]||Object.keys(PKT)){const a=PKT[n],d=H(a[0]-x,(a[2]-y)*3,a[1]-z);if(d<bd){bd=d;b=n;}}return b;};A.blisko=blisko;
 // idź do punktu: lista kolejnych [x,z,y,drzwi]
 const idz=(T,cel)=>{const s=T.na&&H(PKT[T.na][0]-T.x,PKT[T.na][1]-T.z)<1.2?[[T.na,0]]:T.L.length&&T.na&&T.L[0].n?[[T.na,H(PKT[T.na][0]-T.x,PKT[T.na][1]-T.z)],[T.L[0].n,H(PKT[T.L[0].n][0]-T.x,PKT[T.L[0].n][1]-T.z)]]:starty(T);let q=droga(s,cel,koszt(T));if(!q&&T.why)q=droga(s,cel,e=>e.d&&(!W.D[e.d]||W.D[e.d].lock===2||(T.zab[e.d]||0)>G.t)?Infinity:e.l);if(!q)return false;T.L=q.L.map((n,i)=>({n,x:PKT[n][0],z:PKT[n][1],y:PKT[n][2],d:i?sasiedzi(q.L[i-1]).find(a=>a[0]===n)[1].d:null}));if(T.L.length>1&&T.L[0].n===T.na&&H(T.L[0].x-T.x,T.L[0].z-T.z)<1.2)T.L.shift();T.cel=cel;return true;};
 // dokąd teraz: najchętniej tam, gdzie dawno nie był, a co jakiś czas tam, gdzie jest gracz (im wyższy poziom, tym częściej)
 const nowy=T=>{const p=G.p,rg=sala(p.x,p.y,p.z),D_=droga(starty(T),null,koszt(T)),K={};for(const n in D_)if(D_[n]<9e8&&n[0]!=='t'){const a=PKT[n],r=sala(a[0],a[2],a[1]);(K[r]=K[r]||[]).push(n);}
  const od=T.odw=T.odw||{},rt=sala(T.x,T.y,T.z);let r=null;if(T.rez<=0&&!G.hid&&!A.spokoj){if(K[rg]&&rg!==rt&&!((T.omija?.[rg]||0)>G.t)){T.rez=P0().rez*(.85+.4*R());r=rg;}else T.rez=8;}
  if(!r){const L=Object.keys(K).filter(k=>k!==rt),w=L.map(k=>cl((G.t-(od[k]??-50))/70,.05,1.4)*(k===rg?(A.lat?.3:0):1)*((T.omija?.[k]||0)>G.t?.01:1)*(k==='cry'?.25:k==='por'||k==='cha'||k==='mir'||k==='ora'?.55:k==='ball'?.2:k==='szat'?.5:1)/(1+Math.min(...K[k].map(n=>D_[n]))/45));let s=0;for(const q of w)s+=q;let k=R()*s;for(let i=0;i<L.length;i++)if((k-=w[i])<=0){r=L[i];break;}}
  if(!r)return;const M=K[r].filter(n=>D_[n]>3);if(M.length)idz(T,M[R()*M.length|0]);};
 // ---------- słuch ----------
 // r: jak daleko niesie się dźwięk; zamknięte drzwi go tłumią (drzwi.js), a kiedy Turoń nasłuchuje, słyszy dwa razy dalej
 A.hear=(x,z,r,k,y=G.p.y)=>{const T=A.turon;if(!T||T.calm||T.off||G.dead||A.grace>0||T.mode==='go'||T.mode==='bite'||T.mode==='rwie')return false;const o=T.mode==='slucha'?2:GONI.has(T.mode)?1.35:1,Q=r*P0().ucho*T.ear*o;if(H(T.x-x,(T.y-y)*1.4,T.z-z)>=Q)return false;const d=k==='drzwi'?Math.min(...[[.6,0],[-.6,0],[0,.6],[0,-.6]].map(q=>D().droga(T.x,T.y,T.z,x+q[0],y,z+q[1]))):D().droga(T.x,T.y,T.z,x,y,z);if(d>=Q)return false;const p=G.p;if(k==='drzwi'&&H(p.x-x,p.z-z)<2.6&&Math.abs(p.y-y)<1.5&&!G.hid){x=p.x;z=p.z;y=p.y;}zaalarm(T,x,z,y,1-d/Q,k,d);return true;};
 const oczy=T=>GONI.has(T.mode)?1.9:T.mode==='nas'?1.3:T.mode==='idzie'||T.mode==='szuka'||T.mode==='weszy'&&T.why?.8:0;
 function zaalarm(T,x,z,y,q,k,d=H(T.x-x,T.z-z)){const e=k==='rzut'?.2:(1-q)*2.2;T.lx=x;T.lz=z;T.ly=y;T.ls=G.t;
  if(T.mode==='goni'){if(k!=='rzut'){T.tx=x;T.tz=z;T.ty=y;T.lost=0;}return;}if(T.mode==='skok'||T.mode==='pudlo')return;
  const drugi=T.ost&&G.t-T.ost.t<7&&k!=='rzut';T.ost={t:G.t,x,z};T.tx=x+(R()-.5)*e;T.tz=z+(R()-.5)*e;T.ty=y;T.why=k||'kroki';T.srch=2;T.pk=0;
  // z bliska albo po raz drugi: goni
  if(k!=='rzut'&&!T.lagodny&&(d<3.4||drugi&&d<7.5&&T.mode!=='nas')){start(T);return;}
  if(T.mode==='nas')return;if(T.mode==='idzie'){T.F=null;return;}
  T.mode='nas';T.t=0;T.dz=null;poza(T);T.c.jerk(wr(Math.atan2(x-T.x,z-T.z)-T.ry));glos(T,'wech',1,.8+.1*R(),1.7,{occ:d<14&&pokoj(T.x,T.y,T.z)===pokoj(G.p.x,G.p.y,G.p.z)?0:undefined});if(T.nd<16)ui.heard(Math.atan2(T.x-G.p.x,-(T.z-G.p.z))+G.p.yaw);G.onheard?.(T,d,k);}
 // rusza w pogoń
 function start(T){const nowa=!GONI.has(T.mode);T.mode='goni';T.t=0;T.lost=0;T.dz=null;T.F=null;T.L=[];poza(T,0,0,1);if(nowa){T.ryk=.0;S.cue('spot');glos(T,'roar',1.05,.82+.08*R(),1.9);G.shock=Math.max(G.shock,.4);G.shake=Math.max(G.shake,.16);ui.heard(Math.atan2(T.x-G.p.x,-(T.z-G.p.z))+G.p.yaw);G.ontspot?.(T.why);T.stoi=.42*(A.lat===2?.6:1);}}
 A.spot=(T,why,fast)=>{T.why=why;T.tx=G.p.x;T.tz=G.p.z;T.ty=G.p.y;start(T);if(fast)T.stoi=.2;};
 const lap=T=>{T.bi=0;T.bm='chodzi';G.caught('turon',T.c);if(!G.dead){T.mode='pudlo';T.t=0;poza(T);}};
 // rygiel w drzwiach pracowni albo zamek: drapie, a potem odchodzi
 const blokada=(T,k)=>{T.zab[k]=G.t+55+30*R();T.L=[];T.dz=null;T.na=null;poza(T);if(T.mode!=='chodzi'){T.mode='weszy';T.t=0;T.sn=2.2;T.srch=0;}};
 // ---------- ruch ----------
 // jeden krok w stronę punktu; zwraca odległość, jaka została
 const krok=(T,x,z,sp,dt,r=.36,szt=0)=>{const dx=x-T.x,dz=z-T.z,e=H(dx,dz)||1e-6;const k=Math.min(1,dt*(szt||6));T.vx+=(dx/e-T.vx)*k;T.vz+=(dz/e-T.vz)*k;const n=H(T.vx,T.vz)||1,s=Math.min(e,sp*dt),v={x:T.x+T.vx/n*s,y:T.y,z:T.z+T.vz/n*s};swiat(()=>W.push(v,r,2));T.x=v.x;T.z=v.z;T.ry+=wr(Math.atan2(T.vx,T.vz)-T.ry)*Math.min(1,dt*5);return e;};
 const podloga=(T,dt)=>{const g=swiat(()=>W.ground(T.x,T.z,T.y,2,.75));if(g>-50&&g>T.y-1){T.y+=(g-T.y)*Math.min(1,dt*9);return;}
  // sala zwolniona z pamięci: wysokość z punktów trasy
  const a=T.na&&PKT[T.na],b=T.L[0];if(a&&b){const L=H(b.x-a[0],b.z-a[1])||1,t=cl(H(T.x-a[0],T.z-a[1])/L,0,1);T.y=a[2]+(b.y-a[2])*t;}};
 // drzwi na drodze: drapie w deski, a potem wpada z hukiem. Zwraca true, dopóki stoi
 const drzwi=(T,k,dt,sp)=>{const d=W.D[k];if(!d||d.open>.55||!d.g&&k==='stair')return false;const e=H(d.x-T.x,d.zz-T.z);if(e>1.05)return false;if(d.to===1||d.otwT>G.t)return d.open<.45;if(!T.dz||T.dz.k!==k){T.dz={k,t:0,n:0,m:d.lock||d.bolt||k==='tow'?4.6:GONI.has(T.mode)?.75:1.2+.6*R()};}
  const q=T.dz,at={x:d.x,y:d.y+1.1,z:d.zz};q.t+=dt;T.ry+=wr(Math.atan2(d.ax==='x'?d.x-T.x:0,d.ax==='z'?d.zz-T.z:0)-T.ry)*Math.min(1,dt*7);T.c.tp=.16;const nn=Math.floor(q.t/.62);if(nn>=q.n){q.n=nn+1;S.at('drap',at,{vol:.95,rate:.85+.2*R(),ref:2.2,occ:0});if(q.m>3&&nn>1){S.at('stuk',at,{vol:1,rate:.5+.1*R(),ref:3,occ:0});if(T.nd<9)G.shake=Math.max(G.shake,.18);}}
  if(q.t<q.m)return true;T.dz=null;T.c.tp=0;if(d.lock||d.bolt||k==='tow'){G.onobronil?.(k);blokada(T,k);return true;}
  S.at('trzask',at,{vol:.8,rate:1.1,ref:3.6,occ:0});S.at('door',at,{vol:1.1,rate:.72,ref:3,occ:0});if(T.nd<10)G.shock=Math.max(G.shock,.2);otworz(T,k);return true;};
 const otworz=(T,k)=>{const d=W.D[k];d.otwT=G.t+2.5;d.slow=2.4;d.slam=0;if(d.z.includes(W.cur)||d.z.every(n=>W.Z[n]))W.open(k,0,{x:T.x,z:T.z});else{d.sd=(d.ax==='x'?Math.sign(T.x-d.x):Math.sign(T.z-d.zz))||1;d.to=1;d.open=1;}};
 // pamięta kryjówki, w których gracz siedział już dwa razy: za trzecim nie odchodzi, tylko wyciąga
 const klucz=h=>Math.round(h.e[1]*2)+'_'+Math.round(h.e[3]*2),pam=h=>G.f?.kry?.[klucz(h)]||0;A.pam=e=>G.f?.kry?.[klucz({e})]||0;
 // zagląda albo podchodzi do kryjówki
 const przed=(h,r)=>[h.x+Math.sin(h.ry)*r,h.z+Math.cos(h.ry)*r];
 // droga do dowolnego miejsca w tej samej sali: pole kierunków; do innej sali: punktami
 const doCelu=(T,x,z,y,sp,dt)=>{const rt=pokoj(T.x,T.y,T.z),rc=pokoj(x,y,z),n0=T.L.length&&PKT[T.na],sch=n0&&Math.abs(n0[2]-T.L[0].y)>1;T.nf=(T.nf||0)-dt;
  // w tym samym pokoju idzie wprost, omijając meble; na schodach i tam, gdzie takiej drogi nie ma, trzyma się punktów
  if(!sch&&T.nf<=0&&rt===rc&&Math.abs(T.y-y)<2.2&&W.Z[zoneAt(T.x,T.y+.4,T.z)]){T.fp=(T.fp||0)-dt;if(!T.F||T.fp<0&&H(T.F.tx-x,T.F.tz-z)>.5){T.fp=.45;T.F=swiat(()=>{const g=W.ground(x,z,y+.2,2,1);return W.flow(x,g>-50?g:y,z,2,17,.36,.42,5200);});}const o={x:0,z:0},k=swiat(()=>W.dir(T.F,T.x,T.z,o));if(k>=0||H(x-T.x,z-T.z)<1.3){T.L=[];if(k<0)return krok(T,x,z,sp,dt);krok(T,T.x+o.x,T.z+o.z,sp,dt);return H(x-T.x,z-T.z);}T.nf=1.2;}
  T.F=null;const c=blisko(x,z,y);if(T.cel!==c||!T.L.length){if(!idz(T,c)){T.utk=1;return 0;}}return poPunktach(T,sp,dt)?0:H(x-T.x,z-T.z)+3;};
 // zwraca true, kiedy doszedł
 const poPunktach=(T,sp,dt)=>{const q=T.L[0];if(!q)return true;if(q.d&&drzwi(T,q.d,dt,sp)){T.stoiD=1;return false;}T.stoiD=0;const e=krok(T,q.x,q.z,sp,dt,q.d||/^r[14]|c0|cA/.test(q.n)?.26:.36);if(e<.42){T.na=q.n;T.L.shift();return!T.L.length;}return false;};
 function turon(T,dt){const c=T.c,p=G.p,u=c.m.u.uSha.value;if(T.off){c.vis=false;u.x=0;return;}const h=G.hid,zt=zoneAt(T.x,T.y+.4,T.z);c.vis=W.vis.has(zt)||T.calm;const d=H(T.x-p.x,T.z-p.z),dy=Math.abs(T.y-p.y),same=dy<2.2;let sp=0;
  if((T.ndt-=dt)<0){T.ndt=.22;const rr=pokoj(T.x,T.y,T.z)===pokoj(p.x,p.y,p.z);T.nd=rr?H(d,dy*1.5):Math.min(99,D().droga(T.x,T.y,T.z,p.x,p.y,p.z));T.near=T.nd;T.los=same&&d<14&&(swiat(()=>W.los(T.x,T.z,p.x,p.z,Math.max(T.y,p.y)+1.2,1)));}
  T.hot=GONI.has(T.mode);T.lu=9;
  // żar w oczodołach
  if((T.bt-=dt)<0)T.bt=T.bt<-.1?1.5+R()*3:T.bt;{const e=T.bt<0&&!T.hot?.35:1,cel=(T.zar??oczy(T))*e;u.x+=((T.sha>=1?1.04:T.sha)-u.x)*Math.min(1,dt*4);u.z+=(cel-u.z)*Math.min(1,dt*(cel>u.z?9:3));u.y=T.y;T.eye=u.z;}
  // potrącenie: kto stoi mu na drodze, tego znajdzie
  if(!T.calm&&!G.dead&&!h&&A.grace<=0&&same&&T.mode!=='go'&&T.mode!=='bite'&&!T.hot&&d<(p.sp>.25?1.15:.72)&&T.los){T.tx=p.x;T.tz=p.z;T.ty=p.y;T.why='blisko';start(T);T.stoi=.12;}
  if(!T.calm&&!T.hot&&T.mode!=='go'){T.rez-=dt;(T.odw=T.odw||{})[sala(T.x,T.y,T.z)]=G.t;}const Z=P0();T.t+=dt;T.stoiD=0;
  switch(T.mode){
  case'go':{const q=T.go,e=H(q[0]-T.x,q[1]-T.z);T.arr=e<.18;sp=T.arr?0:q[2]||T.sp||1.3;if(!T.arr){T.vx=(q[0]-T.x)/e;T.vz=(q[1]-T.z)/e;const s=Math.min(e,sp*dt);T.x+=T.vx*s;T.z+=T.vz*s;T.ry+=wr(Math.atan2(T.vx,T.vz)-T.ry)*Math.min(1,dt*6);}break;}
  case'chodzi':{c.tp*=.95;c.ty=Math.sin(G.t*.7)*.5;if(T.wyl>0){T.wyl-=dt;break;}if(!T.L.length){nowy(T);if(!T.L.length){T.wyl=2;break;}}T.sluch-=dt;if(T.sluch<0&&!T.dz){T.sluch=Z.co[0]+R()*(Z.co[1]-Z.co[0]);T.mode='slucha';T.t=0;T.sg=0;break;}sp=T.sp||Z.krok;if(poPunktach(T,sp,dt)){T.wyl=.8+1.6*R();T.na=T.cel;}if(T.stoiD)sp=0;break;}
  // przystaje, unosi łeb i rzęzi: teraz każdy krok niesie się dwa razy dalej
  case'slucha':{c.tp=-.34;c.ty=Math.sin(T.t*1.1)*.95;c.rl=.16*Math.sin(T.t*.8);if(!T.sg&&T.t>.35){T.sg=1;glos(T,'rzez',.9,.9+.15*R(),1.8,{ref:2.4});}if(T.t>2.7){c.rl=0;c.tp=0;T.mode='chodzi';}break;}
  case'nas':{c.ty=cl(wr(Math.atan2(T.tx-T.x,T.tz-T.z)-T.ry),-1.2,1.2);c.tp=-.12;c.rl=.36;if(T.t>.85){c.rl=0;T.mode='idzie';T.t=0;T.F=null;}break;}
  case'idzie':{sp=Z.do;const e=doCelu(T,T.tx,T.tz,T.ty??T.y,sp,dt);if(T.stoiD)sp=0;if(e<.9||T.t>(T.dl||16)||T.utk){T.utk=T.dl=0;T.lx=T.x;T.lz=T.z;T.mode='weszy';T.t=0;T.sn=2.6;poza(T);}break;}
  case'szuka':{sp=Z.do*.85;const e=doCelu(T,T.tx,T.tz,T.y,sp,dt);if(e<.7||T.t>6){T.mode='weszy';T.t=0;T.sn=1.9;}break;}
  case'weszy':{const q=T.t-dt;c.ty=Math.sin(T.t*1.7)*1.1;c.tp=.24+.10*Math.sin(T.t*3.1);if(q<.3&&T.t>=.3)glos(T,'wech',.85,1+.1*R(),1.2);if(T.t>T.sn){c.tp=0;const zh=h&&!h.lock&&!T.pk&&T.srch>0?H(h.x-T.x,h.z-T.z):99,a=T.srch>0&&zh>3.4?obok(T):null;if(zh<14&&pam(h)>2){T.pk=1;T.mode='zaglada';T.t=T.pt=T.ps=0;T.F=null;}else if(a){T.srch--;T.mode='szuka';T.t=0;T.F=null;[T.tx,T.tz]=a;}else if(zh<6){T.pk=1;T.mode='zaglada';T.t=T.pt=T.ps=0;T.F=null;}else cisza(T);}break;}
  // zagląda przez szparę: tylko patrzy pustym oczodołem
  case'zaglada':{if(!h){c.low=0;T.mode='weszy';T.t=0;T.sn=1.2;break;}const[x,z]=przed(h,1.58);if(H(T.x-x,T.z-z)<.45||T.pt){T.pt=(T.pt||0)+dt;T.ry+=wr(h.ry+PI-T.ry)*Math.min(1,dt*5);const k=Math.min(1,dt*2.4);T.x+=(x-T.x)*k;T.z+=(z-T.z)*k;c.low=(h.h<1?.80:.52)+.05*Math.sin(T.pt*1.7);c.tp=-.04;c.ty=.2*Math.sin(T.pt*1.1);if(T.pt>.7&&!T.ps){T.ps=1;glos(T,'wech',1.1,.8,1.4);}if(T.pt>1.9&&pam(h)>2){c.low=0;c.tp=0;T.pt=T.ps=0;T.mode='rwie';T.t=T.rp=0;T.F=null;T.L=[];T.why='kryjówka';poza(T,0,0,1);break;}if(T.pt>4.2){c.low=0;c.tp=0;T.pt=T.ps=0;cisza(T);}}else{sp=Z.krok;doCelu(T,x,z,T.y,sp,dt);if(T.t>9){T.pt=0;cisza(T);}}break;}
  case'goni':{c.hn=1;if((T.stoi=(T.stoi||0)-dt)>0){T.ry+=wr(Math.atan2(T.tx-T.x,T.tz-T.z)-T.ry)*Math.min(1,dt*9);c.jh=.8;c.tp=-.1;break;}c.jh=0;sp=Z.bieg*(A.ease?1-.05*Math.min(4,A.ease):1);T.lost+=dt;
   if(same&&!h&&d<1.95&&A.grace<=0&&T.los&&(p.sp>.2||d<1.35||T.lost<.8)){T.mode='skok';T.t=0;poza(T,-.22,1.05,1);T.vx=(p.x-T.x)/(d||1);T.vz=(p.z-T.z)/(d||1);glos(T,'snort',1.4,.72);G.shock=Math.max(G.shock,.5);break;}
   const e=doCelu(T,T.tx,T.tz,T.ty??T.y,sp,dt);if(T.stoiD)sp=0;if(e<.85&&!T.stoiD||T.lost>10||T.utk){T.utk=0;T.lx=T.x;T.lz=T.z;T.mode='weszy';T.t=0;T.sn=2.4;T.srch=A.lat===2?3:2;poza(T);}break;}
  case'skok':{const q=Math.min(1,dt*3.2);T.vx+=((p.x-T.x)/(d||1)-T.vx)*q;T.vz+=((p.z-T.z)/(d||1)-T.vz)*q;if(d>1.36&&T.t>.08){const v={x:T.x+T.vx*4.7*dt,y:T.y,z:T.z+T.vz*4.7*dt};swiat(()=>W.push(v,.36,2));T.x=v.x;T.z=v.z;}T.v=4.2;sp=4.2;T.ry+=wr(Math.atan2(T.vx,T.vz)-T.ry)*Math.min(1,dt*9);if(T.t>.44){if(same&&!h&&d<1.48&&T.los)lap(T);else{T.mode='pudlo';T.t=0;poza(T);c.snap();glos(T,'kosc',1.1,.9);}}break;}
  case'pudlo':{c.ty=.7*Math.sin(T.t*17)*Math.exp(-T.t*2.4);c.tp=.3;if(T.t>.95){T.lost=0;poza(T,0,0,1);if(same&&!h&&d<2.6&&p.sp>.2){T.mode='goni';T.stoi=0;T.tx=p.x;T.tz=p.z;T.ty=p.y;}else{T.lx=T.x;T.lz=T.z;T.mode='weszy';T.t=0;T.sn=1.8;T.srch=2;poza(T);}}break;}
  // słyszał, gdzie się chowasz
  case'rwie':{if(!h){T.mode='goni';T.stoi=0;T.tx=p.x;T.tz=p.z;T.lost=0;break;}const[x,z]=przed(h,1.56);sp=Z.bieg;c.hn=1;if(T.rp||H(T.x-x,T.z-z)<.5||T.t>4){if(!T.rp){T.rs=0;c.ty=0;}T.rp=(T.rp||0)+dt;sp=0;const k=Math.min(1,dt*6);T.x+=(x-T.x)*k;T.z+=(z-T.z)*k;T.ry+=wr(h.ry+PI-T.ry)*Math.min(1,dt*10);c.hn=0;c.low=h.h<1?.84:.54;c.tp=-.05;c.jh=T.rp>.62?.7:.12;if(T.rp>.28&&T.rs<1||T.rp>.62&&T.rs<2){T.rs++;S.play(h.drz?'szafa':'thud',{vol:1.25,rate:.7+.14*T.rs});S.at(h.drz?'chrup':'silk',{x:h.x,y:h.y+1.3,z:h.z},{vol:.9,occ:0});G.shake=.45;c.jerk(T.rs>1?-.8:.8);}G.szp.op=T.rp<.28?0:T.rp<.62?.12:.34;if(T.rp>1.05){T.rp=T.rs=T.bi=0;G.caught('turon',c);if(!G.dead){G.szp.op=0;c.low=0;spokoj(T);}}}else doCelu(T,x,z,T.y,sp,dt);break;}
  case'bite':{if(h)G.szp.op=Math.min(1,G.szp.op+dt*2.4);const e=d||1,cel=1.42-.17*cl((T.bi=(T.bi||0)+dt)/.5,0,1),k=d>cel?Math.min(d-cel,3.2*dt):d<cel-.1?-Math.min(cel-.1-d,2.6*dt):0;T.x+=(p.x-T.x)/e*k;T.z+=(p.z-T.z)/e*k;T.ry+=wr(Math.atan2(p.x-T.x,p.z-T.z)-T.ry)*Math.min(1,dt*12);c.ty=0;c.low=cl(1.72-p.h,0,.7);break;}}
  if(!T.stoiD)T.dz=null;
  // zaklinował się: najpierw próbuje jeszcze raz, a niewidziany wraca na swój punkt
  if(sp>0&&!T.calm&&T.mode!=='go'){T.zt=(T.zt||0)+dt;if(T.zt>1.4){if(H(T.x-(T.zx??99),T.z-(T.zz??99))<.16){T.F=null;T.L=[];T.na=null;if((T.zk=(T.zk||0)+1)>2&&(!c.vis||!A.seen(T))){const b=blisko(T.x,T.z,T.y);[T.x,T.z,T.y]=PKT[b];T.na=b;T.zk=0;}}else T.zk=0;T.zt=0;T.zx=T.x;T.zz=T.z;}}
  podloga(T,dt);T.v+=(sp-T.v)*Math.min(1,dt*4);c.spd=T.v;c.o.position.set(T.x,T.y,T.z);c.o.rotation.y=T.ry;if(T.mode==='goni')c.ty=cl(wr(Math.atan2(T.tx-T.x,T.tz-T.z)-T.ry),-1,1);
  T.sd+=T.v*dt;if(T.sd>.74){T.sd=0;if(c.vis)A.print(T.x,T.y,T.z,T.ry);if(T.mute<2){S.at('hoof',{x:T.x,y:T.y+.1,z:T.z},{vol:T.hot?.95:.62,rate:.72+R()*.16,ref:2.4,max:30});if(R()<.34)S.at('bell',{x:T.x,y:T.y+1.7,z:T.z},{vol:.22,rate:.6+R()*.2,ref:2,max:18});}}
  if(T.fl>0)T.fl-=dt;}
 const spokoj=T=>{T.mode='chodzi';T.t=0;T.why='';T.L=[];T.F=null;T.na=null;T.sluch=4+3*R();T.wyl=.6;poza(T);T.c.tp=0;T.ost=null;};
 // przeszukał i nic: odchodzi i przez jakiś czas tu nie wraca, chyba że znowu coś usłyszy
 const cisza=T=>{const s=[75,50,28][A.lat??1],o=T.omija=T.omija||{};o[sala(T.x,T.y,T.z)]=G.t+s;T.rez=Math.max(T.rez,s);spokoj(T);};
 // miejsce do sprawdzenia w pobliżu ostatniego śladu
 const obok=T=>{for(let i=0;i<18;i++){const a=R()*PI*2,r=2+R()*3,x=T.lx+Math.sin(a)*r,z=T.lz+Math.cos(a)*r;if(pokoj(x,T.y,z)!==pokoj(T.x,T.y,T.z))continue;if(A.lat!==2&&!G.hid&&G.p.sp<.3&&H(x-G.p.x,z-G.p.z)<(A.lat?1.1:1.7))continue;const ok=swiat(()=>{const g=W.ground(x,z,T.y+.1,2,.6);return Math.abs(g-T.y)<.8&&!W.blocked(x,z,g,.4,2)&&W.los(T.x,T.z,x,z,T.y+1.2,2);});if(ok)return[x,z];}return null;};
 // schowanie się, kiedy goni i jest blisko: słyszy, które drzwi skrzypnęły
 A.hidden=h=>{const T=A.turon;if(!T||T.off||T.calm||A.grace>0)return;if(G.f?.lat&&T.nd<20){const K=G.f.kry=G.f.kry||{},k=klucz(h);K[k]=(K[k]||0)+1;}if((T.mode==='goni'||T.mode==='skok')&&T.nd<6.5){T.mode='rwie';T.t=T.rp=0;T.F=null;T.L=[];T.why='kryjówka';poza(T,0,0,1);}else A.hear(h.x,h.z,4,'szafa',h.y);};
 A.trasy={PO,droga,koszt,idz,nowy,daleko};}
