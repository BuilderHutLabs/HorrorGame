// Wrona: opiekunka dzieci, panna Aniela. Naśladuje głosy i kroki, ale powtarza tylko to, co już kiedyś padło.
// Po ciemku stoi w głębi sali, chodzi krokami gracza (zawsze o jeden za dużo) i odzywa się cudzym głosem. Światła się nie boi:
// przekrzywia głowę, a po kilku sekundach kracze, i wtedy Turoń wie, gdzie szukać. Kto na nią wpadnie po ciemku, usłyszy ją przy uchu.
// Flagi: wab chodzi po domu, slo co mogła już słyszeć, wron ile razy stała, imw uwolniona, kkn klucz leży tam, gdzie zniknęła.
import {S} from './audio.js';
import {ui} from './ui.js';
import {zoneAt} from './world.js';
import {T as TX,tx} from './text.js';
import {poza} from './imie.js';
const R=Math.random,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
export function wrona(X,D_,I){const{G,W,A,L,p,H,PI,cl,sst,bg}=X,f=G.f,lat=f.lat,E=X.eq,q={};let m=null,cd=9,zaj=0,sala='',ts=0;
 // co mogła już usłyszeć; każda nowa rozmowa trafia na listę
 f.slo=f.slo||['he12','hel1','he3','zo1'];q.slysz=id=>{if(!f.slo.includes(id))f.slo.push(id);};let og=0;
 const glos=q.glos=async(v,id=f.slo[(og++)%f.slo.length])=>{const d=S.voice(id,{pos:v,ref:3.6,w:G.who,vol:1});ui.sub('',tx(TX[id][1],G.who));await G.wait(Math.max(1.4,d||0)+.15);if(!G.mowi)ui.sub('','');};
 // ---------- kroki gracza wracają z opóźnieniem ----------
 const K=[];let ost=0,dod=0;G.onkrok=run=>{if(m&&!m.lit&&!m.trzym){K.push(G.t+.86);ost=G.t;dod=1;}};
 const krok=v=>S.at('st'+(1+(R()*6|0)),{x:m.x,y:m.y+.1,z:m.z},{vol:v,rate:.94+.08*R(),ref:4,occ:0});
 // w świetle: ptasie ruchy, krok w bok, ręce jak skrzydła, a na końcu krakanie
 const wSwietle=m=>{let B=null,gl=0,tz=0,bok=R()<.5?-1:1;const C=[0,0,0],D=[0,0,0];m.wl=0;const CZ=[6.5,4.6,3.7][lat];return(m,dt,d)=>{const c=m.c;if(!m.lit||!B){c.pose('a');B=[...c.X];m.lt=0;}
   if(m.slucha)m.wl=Math.min(m.wl,CZ*.55);else m.wl+=dt;
   // głowa: przeskakuje i zastyga
   if((gl-=dt)<0){gl=m.slucha?.9+R():.16+.7*R()*R();const a=wr(Math.atan2(p.x-m.x,p.z-m.z)-m.ry);C[0]=cl(a+(m.slucha?0:(R()-.5)*1.3),-1.3,1.3);C[1]=m.slucha?-.05:(R()-.5)*.5;C[2]=m.slucha?.42*bok:(R()-.5)*.95;if(R()<.5)S.at('chrup',{x:m.x,y:m.y+1.7,z:m.z},{vol:.35,rate:1.5+.4*R(),ref:2.2,occ:0});}
   for(let i=0;i<3;i++)D[i]+=(C[i]-D[i])*Math.min(1,dt*26);
   if(!m.slucha){const k=Math.min(1,dt*2.2);m.ry+=wr(Math.atan2(p.x-m.x,p.z-m.z)-m.ry)*k;if((tz-=dt)<0){tz=.5+.6*R();if(R()<.3)bok=-bok;}const cel=3.5,vx=(p.x-m.x)/(d||1),vz=(p.z-m.z)/(d||1),v=cl((d-cel)*1.2,-2,1),b=.55*bok*(tz>.3?1:0),w={x:m.x+(vx*v+vz*b)*dt,y:m.y,z:m.z+(vz*v-vx*b)*dt};if(!A.inS(w.x,w.z,m.y,.4)){W.push(w,.30,2);const g=W.ground(w.x,w.z,m.y,2,.6,1);if(g>-50&&Math.abs(g-m.y)<.5){m.x=w.x;m.z=w.z;m.y+=(g-m.y)*Math.min(1,dt*8);}}}
   const e=sst(CZ-1.5,CZ-.15,m.wl);c.X.set(B);c.X[0]=.10-.26*e;c.X[6]=.05-.3*e;const u=Math.min(1,.25+m.wl*.2);c.X[0]+=.03*Math.sin(G.t*9)*u;
   for(const[o,s]of[[0,1],[5,-1]]){const n=12+(o+1)*4,j=(i,x,y,z,w)=>{const a=12+(o+i)*4,l=H(x,y,z);c.X[a]=x/l;c.X[a+1]=y/l;c.X[a+2]=z/l;c.X[a+3]=w;};j(1,s*(.28+1.1*e),-.9+.85*e+.05*Math.sin(G.t*8+o),-.10-.2*e,1);j(2,s*(.10+.95*e),-.95+.75*e,.12-.35*e,1);}
   c.L[0]=D[0];c.L[1]=D[1]-.3*e;c.L[2]=D[2];c.licz();c.o.position.set(m.x,m.y,m.z);c.o.rotation.y=m.ry;G.fearMin=.35+.35*e;if((m.lt=(m.lt||0)-dt)<0){m.lt=.5;c.light();}
   if(m.wl>CZ&&!m.kr)kracz(m);};};
 // krakanie: lampa gaśnie od skrzydeł, jej już nie ma, a Turoń słyszał
 const kracz=q.kracz=(m,ucho)=>{if(m.kr)return;m.kr=1;const v={x:m.x,y:m.y+1.7,z:m.z};S.at('kracze',v,{vol:ucho?1.7:1.4,rate:ucho?.94:1,ref:7,occ:0});S.at('skrzydla',v,{vol:1.2,ref:4,occ:0,delay:.35});G.shock=Math.max(G.shock,ucho?.8:.45);G.shake=Math.max(G.shake,.3);navigator.vibrate?.([40,30,120]);D_.wolaj(m.x,m.z,m.y,'krakanie',m.skad);bg(async()=>{await G.wait(ucho?.25:.75);X.snuff(.35);m.koniec=1;});};
 const luz=a=>{let n=0;for(let i=0;i<8;i++){const x=a[0]+Math.sin(i*PI/4)*.8,z=a[1]+Math.cos(i*PI/4)*.8,g=W.ground(x,z,a[2],1,.5,1);if(Math.abs(g-a[2])<.3&&!W.blocked(x,z,g,.26,3))n++;}return n>5;};
 // jedno spotkanie w punkcie [x,z,y]
 const stan=q.stan=async(s,o={})=>{D_.blok(1);const s0=D_.gdzie(),n0=f.nc||0;m=(await X.guests([['crow',s[0],s[1],s[2],o.ry??Math.atan2(p.x-s[0],p.z-s[1])]]))[0];m.act=false;m.sh=o.sh||8.5;m.zly=wSwietle(m);K.length=0;let t=0,out=0,gt=o.cicho?1e9:2.2+2*R(),po=0;const M=m;
  try{await G.until(dt=>{if(M.trzym)return!!M.koniec||G.dead;t+=dt;const dx=p.x-m.x,dz=p.z-m.z,d=H(dx,dz)||1,bl=Math.abs(p.y-m.y)<1.4;out=D_.gdzie()!==s0?out+dt:0;
    if(m.lit){po=0;K.length=0;dod=0;}else{po+=dt;M.wl=Math.max(0,(M.wl||0)-dt*.6);G.fearMin=.24*sst(6,1.5,d);const widz=A.seen(m);
     // krok za krokiem; gracz stanął, a ona stawia jeszcze jeden
     while(K.length&&K[0]<=G.t){K.shift();krok(.95);if(!widz&&d>2.4&&!o.stoi){const v={x:m.x+dx/d*.62,y:m.y,z:m.z+dz/d*.62};W.push(v,.3,2);const g=W.ground(v.x,v.z,m.y,2,.6,1);if(g>-50&&Math.abs(g-m.y)<.5&&!W.blocked(v.x,v.z,g,.28,2)){m.x=v.x;m.z=v.z;m.y=g;m.ry=Math.atan2(dx,dz);m.c.o.position.set(m.x,m.y,m.z);m.c.o.rotation.y=m.ry;}}}
     if(dod&&!K.length&&G.t-ost>1.5){dod=0;krok(1.1);}
     if(!widz&&!o.tylem&&po>.3){m.ry=Math.atan2(dx,dz);m.c.o.rotation.y=m.ry;}
     if((gt-=dt)<0&&!G.mowi){gt=8+5*R();if(d>2.6)bg(()=>glos({x:m?.x??s[0],y:M.y+1.6,z:m?.z??s[1]}));}
     if(bl&&d<.72&&t>1&&!M.kr)kracz(M,1);}
    o.tick?.(dt,M,d,t);const T=A.turon;return!!M.koniec||G.dead||(f.nc||0)!==n0||out>1.1||d>20||t>(o.dl||55)&&!A.seen(M)&&!M.lit||T&&!T.off&&!M.kr&&(T.hot||T.nd<6)||G.wv;});}
  finally{G.fearMin=0;m=null;A.rm(M);D_.blok(0);}f.wron=(f.wron||0)+1;// kto tylko wyszedł do innej sali, spotka ją zaraz znowu, a kto zna jej nazwisko, jeszcze szybciej
  cd=[34,26,18][lat]*(out>1.1&&!M.kr?f.im[f.nr.w]?.25:.6:1);return M;};
 const mozna=()=>G.wol&&f.wab&&!f.imw&&!G.scena&&!G.wv&&!G.dead&&!G.hid&&!G.camF&&!(G.lockMove>0)&&!G.quiet&&!D_.hr()&&!X.ms.jest()&&!['tow','taj','front','gar'].includes(W.cur)&&!X.pj.gon()&&!A.tz&&!(A.turon&&!A.turon.off&&(A.turon.hot||A.turon.nd<9));
 bg(()=>G.until(dt=>{if(m||zaj)return false;const r=D_.gdzie();if(r!==sala){sala=r;ts=0;}ts+=dt;cd-=dt*(f.im[f.nr.w]?1.8:1);if(!r||cd>0||ts<.6||ts>9||!mozna())return false;const s=!f.cmw&&D_.miejsce(5,12,a=>{const w=D_.sciana(...a);return w>1.5&&w<4.8&&luz(a);})||D_.miejsce(5,12,luz);if(!s){cd=1.5;return false;}zaj=1;bg(async()=>{try{await stan(s);}finally{zaj=0;}});return false;}));
 // pierwszy raz stoi w świetle: Hrabia pokazuje, kim jest jej cień
 let cz=0;bg(()=>G.until(()=>{if(cz||f.cmw||f.imw||!m||m.trzym||!m.lit||m.wl<1||!f.fh2)return false;const M=m;cz=1;bg(async()=>{try{if(!await I.cien(M,'w'))await G.wait(3);}finally{cz=0;}});return false;}));
 // ---------- wrona słyszy swoje imię ----------
 // pod strojem ma zwykłą, ciemną sukienkę, a nie balową: zieleń i złoto z atlasu gasną, skóra i włosy zostają
 const opiekunka=a=>{for(const k of a.m.mats)if(k){k.fragmentShader=k.fragmentShader.replace('float ro=clamp(','{float mx=max(alb.r,max(alb.g,alb.b)),mn=min(alb.r,min(alb.g,alb.b)),zi=max(smoothstep(.0,.015,alb.g-alb.r*.95),smoothstep(.45,.6,(mx-mn)/max(mx,.001)));alb=mix(alb,vec3(.30,.31,.38)*(.02+.55*dot(alb,vec3(.3,.6,.1))),zi);nr.b=mix(nr.b,.92,zi);}float ro=clamp(');k.needsUpdate=true;}};
 const klucz=()=>{const k=f.kkn;if(!k||E.ma('knak')||f.kn)return;X.przy(zoneAt(k[0],k[1]+.4,k[2]),()=>X.rzecz('knak',k[0],k[1]+.022,k[2],{rx:-PI/2,ry:k[3]||0,label:'Weź klucz',r:2.1,cos:.4,blysk:{y:.08},cb:()=>{E.daj('knak');f.kn=1;X.zapis();}}));};
 q.uwolnij=async m=>{f.imw=1;m.trzym=1;m.pat=0;m.zly=null;G.scena=1;G.lockMove=99;L.hold=1;L.up=true;L.q=Math.max(L.q,.35);G.quiet=1;D_.hz();if(A.turon)A.kill();D_.tr=Math.max(D_.tr,30);G.fearMin=0;S.music(null,{fade:1.2});const c=m.c;let a=null;
  try{G.look(m.x,m.y+1.65,m.z,1);c.pose('a');c.L[0]=0;c.L[1]=.1;c.licz();c.light();await G.wait(1.5);
   // rozgląda się za kimś małym: po jednej stronie, po drugiej
   let t=0,kr=0;const r0=m.ry;await G.until(dt=>{t+=dt;const w=sst(.1,.5,t)-2*sst(1.2,1.6,t)+sst(2.3,2.7,t);c.L[0]=.95*w;c.L[1]=.42*sst(.1,.5,t);m.ry=r0+PI*sst(1.9,4,t);c.o.rotation.y=m.ry;if(t>2.2+.5*kr&&kr<4){kr++;S.at('silk',{x:m.x,y:m.y+.4,z:m.z},{vol:.5,ref:3,occ:0});}c.licz();return t>4.2;});
   a=await I.dodaj('vol3',2,m.x,m.y,m.z,m.ry);a.vis=false;opiekunka(a);poza(a,[[1,.42,-.90,.02],[2,.34,-.94,.06],[6,-.14,-.98,.06],[7,-.06,-.98,.16]]);a.L[1]=.36;a.L[0]=.50;a.licz();
   S.at('burn',{x:m.x,y:m.y+1.2,z:m.z},{vol:1,ref:3,occ:0});S.at('skrzydla',{x:m.x,y:m.y+2.4,z:m.z},{vol:.8,ref:4,occ:0,delay:.5});t=0;await G.until(dt=>{t+=dt;c.m.u.uDis.value=Math.min(.995,t/2.7);a.vis=t>.25;return t>2.8;});c.vis=false;c.o.visible=false;m.gone=1;
   await G.wait(.8);await G.line('nw1',{pos:{x:m.x,y:m.y+1.6,z:m.z},ref:3.4});await G.wait(.8);t=0;let br=0;const s=Math.sin(m.ry),o=Math.cos(m.ry),[kx,kz]=I.wolne(m.x-s*.55,m.z-o*.55,m.y);
   await G.until(dt=>{t+=dt;a.m.u.uDis.value=cl(t/2.3,0,1);if(!br&&t>1.1){br=1;f.kkn=[+kx.toFixed(2),+m.y.toFixed(2),+kz.toFixed(2),+(m.ry+.8).toFixed(2)];klucz();S.at('klucz',{x:kx,y:m.y+.1,z:kz},{vol:1.2,ref:3,occ:0});}return t>2.5;});}
  finally{if(a)G.rm(a);m.koniec=1;L.hold=0;G.lockMove=0;G.scena=0;G.quiet=0;S.music('groza',{vol:.24,fade:5});X.zapis();}};
 klucz();q.jest=()=>m;q.cd=v=>{cd=v;};return q;}
