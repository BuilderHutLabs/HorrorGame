// Imiona. Wizytówka ze stołu ma z przodu numer, a z tyłu nazwisko; w świetle Hrabiego te same litery układają się inaczej i złocą.
// Cienie mówią prawdę: niedźwiedź rzuca cień kulejącego mężczyzny z laską, wrona cień kobiety, która trzyma za rękę jedno dziecko.
// Straszydłu, które stoi w świetle, można powiedzieć imię. Dobre uwalnia, złe rozjusza je i ściąga Turonia.
// Flagi: kar zabrane wizytówki, im {nr: {z: 0 prawdziwe, 1 fałszywe; tak przeczytano ją ostatnio}}, hrk Hrabia był przy pierwszej ważnej,
// cmb i cmw pokazane cienie, imb i imw uwolnieni, mbp maska niedźwiedzia na podłodze.
import * as THREE from 'three';
import {S} from './audio.js';
import {ui,touch} from './ui.js';
import {zoneAt} from './world.js';
import {loadChar,mkChar} from './chars.js';
import {IM,miejsce} from './imiona.js';
const V3=THREE.Vector3,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
// kość: 0 bark, 1 ramię, 2 przedramię, 3 dłoń (lewa); 5–8 prawa; 10 udo, 11 łydka (lewa); 13, 14 prawa
export const poza=(c,L)=>{for(const[i,x,y,z]of L){const q=12+i*4,l=Math.hypot(x,y,z);c.X[q]=x/l;c.X[q+1]=y/l;c.X[q+2]=z/l;c.X[q+3]=1;}c.licz();};
// numer miejsca na wizytówce, widoczny z krzesła
const NUM=new Map();
const numer=n=>{if(NUM.has(n))return NUM.get(n);const c=document.createElement('canvas');c.width=320;c.height=200;const x=c.getContext('2d');x.fillStyle='#d9cfb4';x.fillRect(0,0,320,200);let z=n*131+7;const r=()=>{z=(z*16807)%2147483647;return z/2147483647;};for(let i=0;i<160;i++){x.globalAlpha=.04;x.fillStyle=r()<.7?'#6b5230':'#fff';x.fillRect(r()*320,r()*200,2+r()*40,1);}x.globalAlpha=1;x.strokeStyle='#a97e34';x.lineWidth=5;x.strokeRect(12,12,296,176);x.lineWidth=1.5;x.strokeRect(20,20,280,160);x.fillStyle='#2a1a12';x.textAlign='center';x.font='600 132px Corm, serif';if(n)x.fillText(String(n),160,143);NUM.set(n,c);return c;};
export function imie(X,D_){const{G,W,A,L,p,H,PI,cl,sst,bg}=X,f=G.f,lat=f.lat,E=X.eq,q={};f.kar=f.kar||[];f.im=f.im||{};let cd=0;
 // postać dodana do sceny na chwilę
 const dodaj=q.dodaj=async(n,era,x,y,z,ry,s=1)=>{const a=mkChar(await loadChar(n),era,'a');await a.m.p;a.o.scale.setScalar(s);a.at(x,y,z,ry,W.Z[zoneAt(x,y+.4,z)]||W.Z[W.cur]);G.sc.add(a.o);G.actors.push(a);return a;};
 // wolne miejsce na podłodze jak najbliżej punktu, nie pod meblem i nie pod ścianą
 const wolne=q.wolne=(x,z,y,r=.34)=>{for(let d=0;d<2.4;d+=.2)for(let i=0;i<(d?12:1);i++){const a=x+Math.sin(i*PI/6)*d,b=z+Math.cos(i*PI/6)*d,g=W.ground(a,b,y+.2,1,.5,1);if(Math.abs(g-y)<.25&&!W.blocked(a,b,g,r,3)&&W.los(p.x,p.z,a,b,p.y+1.2,3))return[a,b];}return[x,z];};
 // ---------- światło, które kłamie ----------
 const zlote=q.zlote=()=>{const h=G.hr;if(!h||h.k<.5)return false;const o=h.o.position;return Math.abs(o.y-p.y)<2.4&&H(o.x-p.x,o.z-p.z)<14;};
 const czytaj=q.czytaj=async nr=>{const s=f.im[nr],d=zlote()?1:0,od=s?s.z:d;f.im[nr]={z:d};if(!await G.rece.wez('karta',nr,od,d))return;ui.keep(`Miejsce ${nr}`,`<h3>${IM[nr][d]}</h3><p>miejsce ${nr}</p>`,'print');X.zapis();};
 X.karty=async()=>{const K=f.kar;if(!K.length)return;let i=0;if(K.length>1){i=await ui.lista('Wizytówki',K.map(n=>({t:f.im[n]?`${n}. ${IM[n][f.im[n].z]}`:`Miejsce ${n}`,c:f.im[n]?.z?'zl':''})),{x:'Odłóż',stop:()=>G.dead||!!A.turon?.hot});if(i<0||G.dead)return;}await czytaj(K[i]);};
 // ---------- stół: przy każdym nakryciu numer; zabrać można tylko te, przy których nikt nie siedzi ----------
 const PUSTE=[3,5,7,9,11,12,15];
 X.przy('dining',()=>{for(let nr=1;nr<17;nr++){if(f.kar.includes(nr))continue;const[x,y,z,ry]=miejsce(nr).k,o={ry,rx:-.62,N:[.42,.40,.35],pN:[1,.9,0,0],pT:[1,.9,0,0]},g=X.plansza(numer(nr),x,y,z,.19,.119,{...o,era:2}),g0=X.plansza(numer(0),x,y,z,.19,.119,{...o,era:1});if(!PUSTE.includes(nr))continue;
  const b=X.blysk.add(x,y+.06,z,{s:.5});X.zap(()=>X.blysk.rm(b));const j=E.jasno(g,x,y,z,.3);X.zap(()=>E.ciemno(j));
  const u=G.on('Weź wizytówkę',x,y,z,1.9,()=>{G.off(u);X.blysk.rm(b);X.drop(g);X.drop(g0);f.kar.push(nr);if(E.ma('karty'))S.play('kartka',{vol:.7});else E.daj('karty');X.zapis();bg(()=>pierwsza(nr));},{lit:1,cos:.72,w:.85,if:()=>!G.camF&&!(G.lockMove>0)});}});
 // przy pierwszej ważnej wizytówce Hrabia staje obok, zanim gracz zdąży ją odwrócić
 const pierwsza=async nr=>{if((nr===f.nr.b||nr===f.nr.w)&&!f.hrk&&L.up&&!D_.hr()){const h=D_.jestHr(),m=h&&(D_.miejsce(2.6,9,a=>{const x=a[0]-p.x,z=a[1]-p.z;return(-Math.sin(p.yaw)*x-Math.cos(p.yaw)*z)/H(x,z)>.93;})||D_.miejsce(3.2,9));if(m){f.hrk=1;D_.stanHr(m);h.k=9;await G.wait(.75);}}await czytaj(nr);};
 // ---------- kogo widać w świetle i czy da się do niego mówić ----------
 const blisko=m=>!!m&&!m.trzym&&!m.koniec&&m.lit&&Math.abs(m.y-p.y)<1.6&&H(m.x-p.x,m.z-p.z)<5&&A.seen(m);
 let mo=0;const kto=()=>{const b=X.ms?.jest();if(blisko(b))return['b',b];const w=X.wr?.jest();if(blisko(w))return['w',w];return null;};
 G.drugi={label:'Powiedz imię',if:()=>!mo&&G.t>cd&&!G.scena&&!G.mowi&&!ui.modal&&L.up&&Object.keys(f.im).length>0&&!!kto(),cb:()=>bg(powiedz)};
 const powiedz=async()=>{const k=kto();if(!k||mo)return;mo=1;try{await pytaj(k);}finally{mo=0;}};
 const pytaj=async k=>{const[c,m]=k,N=Object.keys(f.im).map(Number).filter(n=>!(f.imb&&n===f.nr.b)&&!(f.imw&&n===f.nr.w));m.slucha=1;let i=-1;try{i=await ui.lista('Powiedz imię',N.map(n=>({t:IM[n][f.im[n].z],c:f.im[n].z?'zl':''})),{x:'Milcz',stop:()=>G.dead||!!m.koniec||!!A.turon?.hot});}finally{m.slucha=0;}if(i<0||G.dead||m.koniec)return;
  const nr=N[i],d=f.im[nr].z;m.slucha=1;S.play('szept',{vol:.3});ui.sub('',IM[nr][d]);await G.wait(1.5);ui.sub('','');m.slucha=0;if(G.dead||m.koniec)return;
  if(!d&&nr===f.nr[c])return c==='b'?uwolnij(m):X.wr.uwolnij(m);return zle(c,m);};
 // złe imię: wrzask, lampa gaśnie, Turoń już wie, gdzie szukać. Świeca zostaje
 const zle=(c,m)=>{cd=G.t+[14,20,26][lat];f.zle=(f.zle||0)+1;G.shock=.7;G.shake=.55;S.at(c==='b'?'roar':'kracze',{x:m.x,y:m.y+1.8,z:m.z},{vol:1.6,rate:c==='b'?.60:.92,ref:6,occ:0});S.play('cue_spot',{vol:.7});navigator.vibrate?.([60,30,160]);X.snuff(.3);L.lock=2.4;m.koniec=1;D_.wolaj(p.x,p.z,p.y,'wrzask');X.zapis();};
 // ---------- prawdziwe cienie: Hrabia staje dokładnie za straszydłem ----------
 const F={};
 // kulejący mężczyzna z laską i kobieta, która jedną ręką trzyma dziecko, a druga jest pusta; wer=1 odbija postać, żeby to, co ważne, nie chowało się za straszydłem
 const KUL=[[1,.30,-.88,.10],[2,.12,-.95,.24],[6,-.30,-.80,.46],[7,.02,-.62,.70],[8,0,-.85,.5],[10,.30,-1,.02],[11,.26,-1,.10],[13,-.04,-1,.20],[14,-.06,-1,-.20]],KULP={0:.24,2:-.15,6:.16,8:.10},PAN=[[1,.52,-.84,.06],[2,.40,-.90,.16],[3,.3,-.95,.05],[6,-.86,-.50,.08],[7,-.93,-.34,.12],[8,-.97,-.20,.10]],PANP={2:.05,8:.14};
 const stanie=(c,L_,P,wer)=>{c.X0=c.X0||[...c.X];c.X.set(c.X0);poza(c,wer?L_.map(([i,x,y,z])=>[i<4?i+5:i<9?i-5:i<12?i+3:i-3,-x,y,z]):L_);for(const i in P)c.X[i]=wer&&i%3===2?-P[i]:P[i];c.licz();};
 const figury=async k=>{if(F[k])return F[k];const h=D_.jestHr();if(!h)return null;const L_=F[k]=[];if(k==='b'){const c=await h.cien('vol2');stanie(c,KUL,KULP,0);L_.push({q:c,x:0,z:0,s:1.04,P:[KUL,KULP]});
    const l=W.item('laska'),b=c.m.u.uBn.value[14],d=new V3(...c.J.rig.h[14]).applyMatrix4(b);l.visible=false;G.sc.add(l);const e={o:l,on:0,gr:1};h.fig.push(e);L_.push({q:e,x:d.x*1.04,z:d.z*1.04,y:.905,ry:PI/2,s:1});}
  else{const c=await h.cien('vol3');stanie(c,PAN,PANP,0);const d=await h.cien('helena');L_.push({q:c,x:0,z:0,s:1,P:[PAN,PANP]},{q:d,x:.66,z:.04,s:.92});}
  return L_;};
 // okna [x, z, podłoga]: na szybie cienia nie widać
 const OKNA=[[-5.2,8.8,1.6],[5.2,8.8,1.6],[-5.2,8.8,7.6],[0,8.8,7.6],[5.2,8.8,7.6],[13,8.8,1.6],[18.2,8.8,1.6],[21.3,1.6,1.6],[21.3,-5.2,1.6],[13.4,-8.8,1.6],[18,-8.8,1.6],[-13.1,8.8,1.6],[-18.2,8.8,1.6],[-13.4,-8.8,1.6],[-18,-8.8,1.6],[-21.3,-5.3,1.6],[13,8.8,7.6],[18.2,8.8,7.6],[21.3,1.4,7.6],[21.3,6.4,7.6],[13.4,-8.8,7.6],[18.4,-8.8,7.6],[21.3,-5,7.6]],szyba=(x,z,y)=>OKNA.some(o=>Math.abs(o[2]-y)<1.5&&H(o[0]-x,o[1]-z)<1.55);
 // światło staje obok gracza, nisko, żeby cień padł na ścianę za straszydłem i był od niego większy
 let pr=0;const zBoku=m=>{const a0=Math.atan2(m.x-p.x,m.z-p.z),z0=zoneAt(m.x,m.y+.4,m.z),sz=touch?.15:.25;let b=null,bs=99;for(const e of[1.25,1.6,1.95,2.3,2.7])for(const s of[1,-1])for(const r of[1.6,2.2,2.9]){const x=p.x+Math.sin(a0+s*e)*r,z=p.z+Math.cos(a0+s*e)*r;if(zoneAt(x,m.y+.4,z)!==z0)continue;const g=W.ground(x,z,m.y+.2,2,.6,1);if(Math.abs(g-m.y)>.4||W.blocked(x,z,g,.45,2)||!W.los(p.x,p.z,x,z,p.y+1.4,2)||!W.los(x,z,m.x,m.z,m.y+.55,2)||!W.los(x,z,m.x,m.z,m.y+1.5,2))continue;
   const D=H(m.x-x,m.z-z);if(D<2.1)continue;const ux=(m.x-x)/D,uz=(m.z-z)/D;let w=.6;while(w<12&&W.los(m.x+ux*(w-.4),m.z+uz*(w-.4),m.x+ux*w,m.z+uz*w,m.y+1.7,2))w+=.4;const sx=m.x+ux*w,s_=m.z+uz*w,kt=wr(Math.atan2(sx-p.x,s_-p.z)-a0),kat=Math.abs(kt),k=(kt<0?G.port?1.6:.6:0)+Math.abs(w-3.4)*(w<3.4?.7:.28)+Math.abs(kat-sz)*7+Math.abs(D-3.4)*.25+(szyba(sx,s_,m.y)?8:0)+(Math.abs(H(sx-p.x,s_-p.z)-L.r)<.9?2.5:0);if(w<6.6&&D+w<11.5&&kat<sz*1.75&&k<bs){bs=k;b=[x,z,g,kt,D+w];}}if(bs>7&&++pr<4)return null;return b;};
 q.zBoku=zBoku;
 q.cien=async(m,k)=>{const h=D_.jestHr();if(!h||D_.hr()||G.scena)return false;const L_=await figury(k),b=zBoku(m);if(!L_||!b||!m.lit||!L.up||m.koniec)return false;for(const e of L_)if(e.P)stanie(e.q,...e.P,(k==='b')===(b[3]<0)?1:0);const od=(k==='b')===(b[3]<0)?-1:1;D_.stanHr(b,1);h.do=34*cl((b[4]*b[4])/42,1,1.7);L.nis=.66;h.k=2;h.v=2.6;h.gl=1;h.mig=.3;h.cel=m;h.dal=36;h.niz=1.2;m.slucha=1;let t=0;const zd=A.mobs.map(q=>q.c.o);
  for(const e of L_){e.q.on=1;if(!e.q.gr)e.q.za=zd;}
  try{await G.until(dt=>{t+=dt;const s=Math.sin(m.ry),c=Math.cos(m.ry),w=Math.sin(G.t*1.55);for(const e of L_){const x=e.x*od+(k==='b'&&!e.y?.05*w:0),o=e.q.o;o.position.set(m.x+x*c+e.z*s,m.y+(e.y||0),m.z-x*s+e.z*c);o.rotation.set(0,m.ry+(e.ry||0),k==='b'&&!e.y?.045*w:0,'YXZ');if(!e.q.gr)o.scale.setScalar(e.s);}
    // kto się obejrzy, zobaczy go tuż obok; wtedy światło wraca tam, gdzie jest jego twarz
    const o=h.o.position,wid=A.seen({x:o.x,y:o.y,z:o.z});h.niz+=((wid?0:1.2)-h.niz)*Math.min(1,dt*3);if(t>1.8)f['cm'+k]=1;return t>7.5||!L.up||G.dead||!!m.koniec||D_.hr()!==h;});}
  finally{L.nis=0;for(const e of L_)e.q.on=0;h.gl=0;h.v=1.4;h.cel=null;h.dal=0;h.niz=0;m.slucha=0;if(m.wl)m.wl=0;if(D_.hr()===h&&L.up){h.mig=.3;D_.hz();S.play('blow',{vol:.35,rate:.7});S.music('groza',{vol:.24,fade:4});}}X.zapis();return true;};
 // niedźwiedź: kiedy stoi w świetle drugi raz tej nocy, albo dłużej niż kilka sekund
 let wid=0,cz=0;bg(()=>G.until(dt=>{if(cz||G.scena)return false;const b=X.ms?.jest();if(!b||f.cmb||f.imb){wid=0;return false;}if(b.lit&&!F.b&&D_.jestHr())bg(()=>figury('b'));wid=blisko(b)?wid+dt:Math.max(0,wid-dt);if(wid>2.2){cz=1;wid=0;bg(async()=>{try{if(!await q.cien(b,'b'))await G.wait(2);}finally{cz=0;}});}return false;}));
 // ---------- maska niedźwiedzia, która została na podłodze ----------
 const samaMaska=c=>{for(const k of c.m.mats)if(k){k.fragmentShader=k.fragmentShader.replace('void main(){','void main(){if(vUv.y<1.)discard;');k.needsUpdate=true;}if(c.sh)c.sh.scale.set(0,0,0);};
 const SK=1.17,SR=new V3(0,1.735,.06),Q=new THREE.Quaternion(),EU=new THREE.Euler(),V=new V3();
 // środek maski w punkcie (x,y,z), obrót e
 const maskaW=(c,x,y,z,rx,ry,rz)=>{EU.set(rx,ry,rz,'YXZ');Q.setFromEuler(EU);V.copy(SR).multiplyScalar(SK).applyQuaternion(Q);c.o.quaternion.copy(Q);c.o.position.set(x-V.x,y-V.y,z-V.z);};
 const LEZY=[-1.15,.16];
 q.maska=()=>{const m=f.mbp;if(!m)return;const zn=zoneAt(m[0],m[1]+.4,m[2]);X.przy(zn,()=>{let c=null,ok=1;X.zap(()=>{ok=0;if(c)G.rm(c);});bg(async()=>{const a=await dodaj('bear',3,m[0],m[1],m[2],0,SK);if(!ok)return G.rm(a);c=a;samaMaska(a);maskaW(a,m[0],m[1]+LEZY[1],m[2],LEZY[0],m[3],.3);});G.on('Obejrzyj maskę',m[0],m[1]+.2,m[2],1.9,()=>X.note('mbear',IM[f.nr.b][0]),{cos:.6,w:.9,pre:()=>X.grz('mbear',IM[f.nr.b][0])});});};
 // ---------- niedźwiedź słyszy swoje imię ----------
 const uwolnij=async m=>{f.imb=1;m.trzym=1;m.pat=0;m.zly=null;G.scena=1;G.lockMove=99;L.hold=1;L.up=true;L.q=Math.max(L.q,.35);G.quiet=1;D_.hz();if(A.turon)A.kill();D_.tr=Math.max(D_.tr,30);G.fearMin=0;S.music(null,{fade:1.4});S.stop('nuci');const c=m.c,T=[];
  try{G.look(m.x,m.y+1.7,m.z,1.2);c.pose('a');c.L[1]=.30;c.licz();c.light();await G.wait(1.7);
   // odwraca się, żeby nikt nie widział twarzy
   let t=0;const r0=m.ry;for(let i=0;i<3;i++)bg(async()=>{await G.wait(.3+.7*i);S.at('st'+(1+i),{x:m.x,y:m.y+.1,z:m.z},{vol:.7,rate:.62,ref:3.5,occ:0});});await G.until(dt=>{t+=dt;m.ry=r0+PI*sst(0,2.3,t);c.o.rotation.y=m.ry;c.L[1]=.30;c.licz();return t>2.4;});
   const a=await dodaj('vol2',2,m.x,m.y,m.z,m.ry),k=await dodaj('bear',3,m.x,m.y,m.z,m.ry,SK);T.push(a,k);samaMaska(k);a.vis=false;k.vis=false;poza(a,[[1,.16,-.97,.06],[2,.08,-.98,.14],[6,-.16,-.97,.06],[7,-.08,-.98,.14],[10,.12,-1,.02],[11,.10,-1,.05]]);a.L[1]=.34;a.X[0]=.10;a.licz();
   S.at('burn',{x:m.x,y:m.y+1.2,z:m.z},{vol:1,ref:3,occ:0});t=0;let sp=0;const u=c.m.u.uDis,s=Math.sin(m.ry),o=Math.cos(m.ry),y0=m.y+SR.y*SK,[mx,mz]=wolne(m.x+s*.62,m.z+o*.62,m.y);
   await G.until(dt=>{t+=dt;u.value=Math.min(.995,t/2.8);a.vis=t>.25;k.vis=true;const e=cl((t-1.5)/.62,0,1),w=t<2.12?y0+(m.y+LEZY[1]-y0)*e*e:m.y+LEZY[1]+.16*Math.abs(Math.sin((t-2.12)*7))*Math.exp(-(t-2.12)*5),g=sst(1.5,2.6,t);maskaW(k,m.x+(s*SR.z*SK)*(1-g)+(mx-m.x)*g,w,m.z+(o*SR.z*SK)*(1-g)+(mz-m.z)*g,LEZY[0]*g,m.ry,.3*g);if(!sp&&t>2.1){sp=1;S.at('stuk',{x:mx,y:m.y+.1,z:mz},{vol:1,rate:.7,ref:3,occ:0});}return t>3.1;});
   c.vis=false;c.o.visible=false;m.gone=1;m.koniec=0;await G.wait(1.1);await G.line('nb1',{pos:{x:m.x,y:m.y+1.6,z:m.z},ref:3.4});await G.wait(.7);
   // odchodzi, utykając na lewą nogę
   t=0;let x=m.x,z=m.z,fz=0,kr=0;const N=[...a.X];await G.until(dt=>{t+=dt;const v=.62*(.55+.45*Math.sin(fz*2+.6));const w={x:x+s*v*dt,y:m.y,z:z+o*v*dt};W.push(w,.28,2);x=w.x;z=w.z;fz+=dt*3.1;if(Math.floor(fz/PI)>kr){kr++;S.at('st'+(1+kr%5),{x,y:m.y+.1,z},{vol:kr%2?.75:.4,rate:kr%2?.8:.95,ref:3.5,occ:0});}
     a.X.set(N);const g=Math.sin(fz),b=Math.max(0,Math.cos(fz));a.X[2]=.13*g;a.X[8]=-.08*g;a.X[10]=-.02-.03*Math.max(0,g);const j=(i,q1,q2,q3)=>{const n=12+i*4;a.X[n]=q1;a.X[n+1]=q2;a.X[n+2]=q3;a.X[n+3]=1;};j(10,.17,-1,.16*g);j(11,.14,-1,.16*g-.02);j(13,-.05,-1,-.34*g);j(14,-.03,-1,-.34*g-.5*b*(g<.3?1:0));a.licz();
     a.o.position.set(x,m.y,z);a.m.u.uDis.value=cl((t-1.9)/2.1,0,1);return t>4.1;});
   f.mbp=[+mx.toFixed(2),+m.y.toFixed(2),+mz.toFixed(2),+m.ry.toFixed(2)];q.maska();await G.wait(.4);}
  finally{for(const a of T)G.rm(a);m.koniec=1;L.hold=0;G.lockMove=0;G.scena=0;G.quiet=0;S.music('groza',{vol:.24,fade:5});X.zapis();}};
 q.maska();q.uwolnij=uwolnij;X.im=q;
 return q;}
