// Tajne przejście w murze: strome schody między szafą w gabinecie a szafą zegarową w pracowni, a w dół niski tunel do krypty.
// Wejścia są trzy: tylna ścianka szafy (od środka, w ukryciu), zegar w pracowni (dopiero gdy ktoś odsunie haczyk od strony schodów)
// i nisza grobowa. Turoń przejścia nie zna, ale wchodzi za graczem, jeśli usłyszał, dokąd ucieka.
// Flagi: tajb gracz tu był, tajz haczyk odsunięty.
import {S} from './audio.js';
import {ui} from './ui.js';
import {pismo} from './kreda.js';
const R=Math.random,wr=a=>Math.atan2(Math.sin(a),Math.cos(a)),CR=-3.4,G0=1.6,U0=7.6;
// szafa zegarowa w pracowni: środek i strona, w którą patrzy
export const ZEG=[-21.27,-6.86],zg=(a,b,c)=>[ZEG[0]+c,U0+b,ZEG[1]-a];
// jedyna droga, od niszy w krypcie po zegar: [x,z,y]
const TR=[[-58.6,-3.4,CR],[-46,-3.4,CR],[-46,-5.2,CR],[-36,-5.2,CR],[-36,-3.4,CR],[-22.6,-3.4,CR],[-22.6,-7.22,CR],[-23.3,-7.22,CR],[-27,-7.22,-.9],[-27.55,-7.3,-.9],[-27.55,-8.3,-.9],[-27,-8.37,-.9],[-23.3,-8.37,G0],[-22.6,-8.3,G0],[-22.6,-7.3,G0],[-23.3,-7.22,G0],[-27,-7.22,4.6],[-27.55,-7.3,4.6],[-27.55,-8.3,4.6],[-27,-8.37,4.6],[-23.3,-8.37,U0],[-22.6,-8.3,U0],[-22.5,-7.2,U0]];
const DL=[0];for(let i=1;i<TR.length;i++){const a=TR[i-1],b=TR[i];DL.push(DL[i-1]+Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]));}
const punkt=s=>{s=Math.max(0,Math.min(DL[DL.length-1],s));let i=1;while(i<DL.length-1&&DL[i]<s)i++;const a=TR[i-1],b=TR[i],t=(s-DL[i-1])/((DL[i]-DL[i-1])||1);return[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t];};
// najbliższe miejsce na drodze i odległość od niej (wnęka z kryjówką jest z boku)
const rzut=(x,z,y)=>{let bs=0,bd=1e9;for(let i=1;i<TR.length;i++){const a=TR[i-1],b=TR[i],u=b[0]-a[0],v=b[1]-a[1],w=b[2]-a[2],t=Math.max(0,Math.min(1,((x-a[0])*u+(z-a[1])*v+(y-a[2])*w)/(u*u+v*v+w*w||1))),d=Math.hypot(a[0]+u*t-x,a[1]+v*t-z,(a[2]+w*t-y)*2);if(d<bd){bd=d;bs=DL[i-1]+(DL[i]-DL[i-1])*t;}}return[bs,bd];};
export function przejscie(X){const{G,W,A,L,p,H,PI,sst,bg}=X,q={},gra=()=>!!G.wol,wolne=()=>!q.b&&!G.camF&&!(G.lockMove>0)&&!G.dead;let gon=null;
 q.w=()=>p.x<-21.65&&W.cur==='taj';q.b=0;
 // przejście przez dziurę: chwila ciemności i już po drugiej stronie
 const przez=async(x,y,z,yaw,zony,po)=>{if(q.b||G.dead)return;q.b=1;const rn=G.run;G.lockMove=99;ui.veil(1,.22);try{await G.wait(.26);if(G.dead)return;G.hid=null;ui.slit(null);G.szp.off();await G.place(x,y,z,yaw,zony);if(G.run!==rn||G.dead)return;po?.();}finally{q.b=0;if(G.run===rn&&!G.dead){G.lockMove=0;ui.veil(0,.35);}}X.zapis();};
 const sciag=(v=1)=>{S.play('plyta',{vol:.5*v,rate:1.35});S.play('skrzyp',{vol:.55*v,rate:.8});};
 // ---------- pościg w murze: jedna droga w górę i w dół, a on idzie za hałasem ----------
 const koniec=dal=>{const g=gon;if(!g)return;gon=null;A.kill();q.onkoniec?.(dal);};
 const pogon=async s0=>{const lat=G.f.lat;if(!lat)return stukot();const g=gon={s:s0,cel:s0,t:0,cz:0};q.onkoniec?.(1e9);
  S.at('chrup',{x:-21.8,y:G0+1.3,z:-7.9},{vol:1.2,ref:3,occ:0,rate:.7});await G.wait([2,2,1.5][lat]);if(gon!==g||!q.w())return;const a=punkt(s0),T=await A.spawn(a[0],a[1],a[2],null,{prac:0});if(gon!==g){if(A.turon===T)A.kill();return;}
  T.calm=true;T.mode='go';T.go=[a[0],a[1],0];T.zar=1.9;T.c.hn=1;T.y=a[2];S.at('trzask',{x:-21.9,y:G0+1.2,z:-7.9},{vol:1.2,ref:4,occ:0});S.at('roar',{x:-22.2,y:G0+1.5,z:-7.9},{vol:.9,rate:.86,ref:3,occ:0});G.shake=Math.max(G.shake,.25);G.shock=Math.max(G.shock,.4);if(L.up)X.snuff(.35);
  let cisza=0,od=0;const v0=[0,1.95,2.45][lat],wyl=[0,1.1,.7][lat];
  await G.until(dt=>{if(gon!==g)return true;if(G.dead){gon=null;return true;}if(q.b||W.cur!=='taj')return false;g.t+=dt;const[ps,pd]=rzut(p.x,p.z,p.y),d=H(T.x-p.x,T.z-p.z),bl=Math.abs(T.y-p.y)<1.5;
   // słyszy kroki; kto stanie bez ruchu we wnęce, tego minie
   if(p.sp>.3&&!p.cr||p.sp>.3&&Math.abs(ps-g.s)<4||d<1.5&&bl&&pd<.9){g.cel=ps;g.cz=0;}
   if(od){g.cel=s0;}
   const e=g.cel-g.s,k=Math.sign(e),st=g.t<wyl?0:Math.min(Math.abs(e),v0*dt*(od?.8:1));g.s+=k*st;const n=punkt(g.s+k*.45);T.go=[n[0],n[1],Math.abs(e)>.15?v0+.4:0];const m=punkt(g.s);T.x+=(m[0]-T.x)*Math.min(1,dt*5);T.z+=(m[1]-T.z)*Math.min(1,dt*5);T.c.low=T.y<-2?.42:.12;
   if(Math.abs(e)<.2){g.cz+=dt;T.c.ty=Math.sin(g.cz*1.7)*1.1;T.c.tp=.2;if(g.cz>.5&&!cisza){cisza=1;S.at('wech',{x:T.x,y:T.y+1.3,z:T.z},{vol:1,ref:2,occ:0});}if(g.cz>5){if(od){koniec(14);return true;}od=1;g.cz=0;cisza=0;T.zar=.6;}}else{T.c.ty=T.c.tp=0;cisza=0;}
   if((g.o=(g.o||2)-dt)<0){g.o=2.5+3*R();S.at(R()<.5?'rzez':'drap',{x:T.x,y:T.y+1.4,z:T.z},{vol:.9,rate:.8+.2*R(),ref:2.4,occ:0});}
   G.fearMin=Math.max(.15,.8*(1-Math.abs(ps-g.s)/14));if(bl&&g.t>wyl&&d<1.12&&(pd<.9||p.sp>.3)){G.fearMin=0;gon=null;G.caught('turon',T.c);return true;}return false;});G.fearMin=0;};
 // nie wchodzi, tylko łomocze w deski
 const stukot=()=>bg(async()=>{for(let i=0;i<5;i++){await G.wait(.5+.3*R());if(!q.w())return;S.at(i%2?'drap':'stuk',{x:-21.8,y:G0+1.2,z:-7.9},{vol:1,rate:.55+.2*R(),ref:3,occ:0});}});
 // ---------- gabinet: ukryty w szafie można pchnąć jej tył ----------
 q.kryjowka=['hide',-20.85,G0,-7.9,PI/2,'szafa',undefined,()=>zSzafy()];
 const zSzafy=()=>{const T=A.turon,za=T&&!T.off&&!T.calm&&(T.mode==='rwie'||(T.mode==='goni'||T.mode==='skok')&&T.nd<6.5);if(za){T.calm=true;T.mode='go';T.go=[T.x,T.z,0];}sciag();G.f.tajb=1;return przez(-22.5,G0,-7.9,PI/2,['taj','lib'],()=>{if(za){A.kill();bg(()=>pogon(rzut(-22.4,-8.1,G0)[0]));}});};
 const doSzafy=()=>{sciag(.7);const g=gon;return przez(-19.9,G0,-7.9,-PI/2,['lib'],()=>{G.hide(q.kryjowka);
   // idzie krok w krok: za chwilę sam wyłamie tylną ściankę
   if(g){koniec(1e9);bg(async()=>{await G.wait(1.3);if(G.dead||W.cur!=='lib')return q.onkoniec?.(12);S.at('trzask',{x:-21,y:G0+1.2,z:-7.9},{vol:1.1,ref:4,occ:0});const T=await A.spawn(-19.9,-7.7,G0,null,{prac:0});T.na='s4';q.onkoniec?.(0);A.spot(T,'kryjówka',1);T.tx=p.x;T.tz=p.z;});}});};
 // zegar drży, kiedy ktoś napiera na niego od środka
 q.cz=[];q.drga=v=>{for(const[g,x,r]of q.cz){g.position.x=x+Math.abs(v);g.rotation.y=r+v*.8;}};
 // ---------- pracownia: zegar ----------
 q.zegar=()=>X.przy('tow',Z=>{const f=G.f,o=f.tajz?1.95:0;const s0=[ZEG[0]-.2,ZEG[0]+.38,ZEG[1]-.36,ZEG[1]+.36,U0,U0+2.3,3];Z.xs.push(s0);X.zap(()=>{const i=Z.xs.indexOf(s0);if(i>=0)Z.xs.splice(i,1);});
   q.cz=[];const cz=g=>{q.cz.push([g,g.position.x,g.rotation.y]);return g;};X.zap(()=>{q.cz=[];});cz(X.prop('szz',ZEG[0],U0,ZEG[1],PI/2));const pv=zg(-.265,.2,.362),wt=(a,b,c)=>{const v=zg(a,b,c),s=Math.sin(-o),k=Math.cos(-o),x=v[0]-pv[0],z=v[2]-pv[2];return[pv[0]+x*k+z*s,v[1],pv[2]-x*s+z*k];};
   cz(X.prop('szd',...pv,PI/2-o));for(const[n,a,c]of[['szg',.03,.378],['szm',.314,.383]]){const g=cz(X.prop(n,...wt(0,1.62,c),PI/2-o));g.rotation.z=a;}
   if(f.tajz){X.prop('czern',...zg(0,.24,.046),PI/2);const w=(a,b,c,ry,rx,sx,sy)=>{const g=X.prop('czern',...zg(a,b,c),ry,rx);g.scale.set(sx,sy,1);};w(.245,.21,.2,0,0,.60,1.02);w(-.245,.21,.2,PI,0,.60,1.02);w(0,.224,.352,PI/2,-PI/2,1,.185);w(0,1.93,.04,PI/2,PI/2,1,.185);}
   G.on(()=>f.tajz?'Wejdź za zegar':f.tajq?'Zamknięte od środka':'Otwórz zegar',...zg(0,1.3,.3),1.9,()=>{if(!f.tajz){f.tajq=1;S.at('locked',{x:ZEG[0],y:U0+1.1,z:ZEG[1]},{vol:.7,ref:2,occ:0});return;}sciag(.6);przez(-22.5,U0,-7.2,PI/2,['taj','tow']);},{cos:.5,if:()=>gra()&&wolne()});});
 const doPracowni=()=>{sciag(.7);const g=gon;return przez(-20.45,U0,ZEG[1],-PI/2,['tow'],()=>{if(g){koniec(18);bg(async()=>{for(let i=0;i<4;i++){await G.wait(.55);S.at(i%2?'drap':'stuk',{x:ZEG[0],y:U0+1.2,z:ZEG[1]},{vol:1,rate:.6,ref:3,occ:0});G.shake=Math.max(G.shake,.1);}});}});};
 // ---------- krypta: nisza ----------
 q.nisza=()=>X.przy('cry',()=>G.on('Przeciśnij się',-60.35,CR+.8,-3.4,1.6,()=>{S.play('silk',{vol:.8,rate:.8});przez(-58.4,CR,-3.4,-PI/2,['taj','cry']);},{cos:.6,if:()=>gra()&&wolne()}));
 const doKrypty=()=>{S.play('silk',{vol:.8,rate:.8});const g=gon;return przez(-61.5,CR,-3.4,PI/2,['cry','cha'],()=>{if(g){koniec(20);bg(async()=>{for(let i=0;i<4;i++){await G.wait(.6);S.at(i%2?'drap':'thud',{x:-59.6,y:CR+.8,z:-3.4},{vol:1.1,rate:.7,ref:3,occ:0});}});}});};
 // ---------- w środku ----------
 q.srodek=()=>{X.przy('taj',()=>{const f=G.f;f.tajb=1;
   G.on('Wejdź do szafy',-21.95,G0+1,-7.9,1.5,doSzafy,{cos:.5,if:()=>gra()&&wolne()});
   G.on(()=>f.tajz?'Wyjdź przez zegar':'Odsuń haczyk',-21.95,U0+1,-7.2,1.5,()=>{if(f.tajz)return doPracowni();f.tajz=1;S.at('rygiel',{x:-21.9,y:U0+1.1,z:-7.2},{vol:.8,rate:1.4,ref:2,occ:0});X.odnow('tow');X.zapis();},{cos:.5,if:()=>gra()&&wolne()});
   G.on('Przeciśnij się',-59.25,CR+.8,-3.4,1.6,doKrypty,{cos:.5,if:()=>gra()&&wolne()});
   // rysunek dziecka nad posłaniem i strzałki kredą
   pismo(X,'kryj',-41.15,CR+1.18,-8.285,1.15,.80,0);pismo(X,'strz',-22.6,CR+1.25,-2.765,.42,.30,PI);pismo(X,'dom',-28.185,G0-2.5+1.35,-7.8,.40,.40,PI/2);
   if(!f.rura||!f.sark){S.loop('nuciT','nuci',{vol:.55,pos:{x:-60,y:CR+1.7,z:-2.9},ref:3.2,bus:'sfx'});X.zap(()=>S.stop('nuciT',.5));}});
  // sale po drugiej stronie wczytują się, zanim gracz do nich dojdzie
  const moje=new Set();let t=0;bg(()=>G.until(dt=>{if((t-=dt)>0)return false;t=.4;const c=new Set(),w=W.cur==='taj';if(p.x<-14&&p.z<-1.4&&p.y<3&&W.cur==='lib'||W.cur==='tow'&&G.f.tajz&&p.x<-16&&p.y<9||W.cur==='cry'&&p.x>-68)c.add('taj');if(w){c.add('taj');if(p.y>-1.2&&p.y<4)c.add('lib');if(p.y>3)c.add('tow');if(p.x<-44)c.add('cry');}for(const n of moje)if(!c.has(n)){moje.delete(n);W.keep.delete(n);}for(const n of c)if(!moje.has(n)&&!W.keep.has(n)){moje.add(n);W.keep.add(n);W.need(n).catch(()=>{});}return false;}));};
 q.start=()=>{gon=null;q.b=0;q.srodek();q.nisza();};q.gon=()=>gon;q.rzut=rzut;
 return q;}
