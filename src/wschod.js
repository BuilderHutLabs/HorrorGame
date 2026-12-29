// Wschodnie skrzydło: z jadalni wchodzi się do galerii luster, dalej jest oranżeria, a z niej schody w dół do kuchni.
// Druga pętla do uciekania: drzwi przy kuchni są zaryglowane od strony schodów, więc najpierw trzeba dojść do nich górą.
// W lustrach zawsze trwa rok 1914. Po ciemku widać w nich też to, co stoi za plecami. Na wyspie w oranżerii wisi klucz do sali balowej,
// a mostek istnieje tylko w świetle. Flagi: lus lustra pękły, lis klucz z liściem wzięty.
import * as THREE from 'three';
import {S} from './audio.js';
import {touch} from './ui.js';
import {loadChar,mkChar} from './chars.js';
const R=Math.random,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
// kto stoi w lustrach: [kto, x, z]; w samej galerii ich nie ma
const ODBICIA=[['vol3',26.4,6.9],['stork',28.3,6.5],['dom1',30.2,7.1],['vol2',33.2,6.7],['owl',35.4,7.0],['dom2',37.4,6.6]];
// za szybami oranżerii: [kto, x, z, obrót]
const ZA_SZYBA=[['vol1',60.75,1.4,-1.57],['dom2',60.75,5.0,-1.75],['vol4',56.2,12.75,2.9],['owl',51.6,12.75,3.14],['stork',47.4,12.75,3.3],['vol2',55.0,-6.75,-.3]];
const SZKLO=[[45.9,2.75,.55],[54.7,-.75,.62],[48.9,-3.45,.5]];
export function wschod(X,o){const{G,W,A,L,p,H,PI,cl,sst,bg}=X,f=G.f,E=X.eq,q={};
 q.w=()=>W.cur==='mir'||W.cur==='ora';
 // ---------- galeria luster ----------
 X.przy('mir',Z=>{const M=G.mir={ch:[],gr:[],q:touch?.55:.8};let ok=1,CZ=null,gl=null,C=null;const mapa=new THREE.Matrix4(),v3=new THREE.Vector3();
  X.zap(()=>{ok=0;for(const m of M.ov||[])m.removeFromParent();for(const c of M.ch)G.sc.remove(c.o);for(const g of M.gr)W.kill(g);M.rt?.dispose();if(G.mir===M)G.mir=null;});
  o.kryj(Z,[['hide',34.4,1.6,8.3,PI,'zaslona']]);
  const pekniete=()=>bg(async()=>{await G.until(()=>!ok||!!M.u);if(ok){M.u.uCr.value.fill(1);M.u.uDi.value=.3;}});if(f.lus){pekniete();return;}
  // odbicie gracza: stoi tam, gdzie on, ale zawsze tyłem, w czapce z dzwonkami
  const kto=async(n,x,z)=>{const c=mkChar(await loadChar(n),3,'a');await c.m.p;if(!ok)return null;c.at(x,1.6,z,0,Z);c.vis=false;c.o.visible=false;G.sc.add(c.o);M.ch.push(c);return c;};
  bg(async()=>{const[a]=await Promise.all([kto(G.who==='t'?'vol4':'vol1',p.x,p.z),...ODBICIA.map(e=>kto(...e))]);if(!ok||!a)return;CZ=W.item('czapka');CZ.position.set(p.x,3.3,p.z);CZ.zone(Z);CZ.matrixAutoUpdate=false;CZ.visible=false;M.gr.push(CZ);C=a;const E=a.J.rig.e[0];gl=new THREE.Matrix4().makeTranslation(0,E[1]+.035,E[2]-.088);
   const reszta=M.ch.filter(c=>c!==a);let t=0,et=0,sd=0,w=0;const x0=p.x;
   const glowa=(c,x,y=0)=>{if(!c.L)return;c.L[0]=x;c.L[1]=y;c.licz();};
   await G.until(dt=>{if(!ok)return true;if(W.cur!=='mir')return false;const pr=p.z-3.1,sx=((p.x-23)%3+3)%3-1.5,wid=Math.cos(p.yaw)>.6&&pr<4.6&&Math.abs(sx)<1.05&&Math.abs(Math.tan(p.yaw))*pr<1.3;
    a.o.position.set(p.x,1.6+.012*Math.abs(Math.sin(p.bob)),p.z);if((sd+=p.sp*dt)>1.1){sd=0;a.light();if(!et)S.at('brzek',{x:p.x,y:3.1,z:2*3.1-p.z},{vol:.10+.05*R(),rate:.86+.1*R(),ref:1.6,occ:0,wet:.6});}
    a.o.updateMatrixWorld(true);CZ.matrix.copy(a.o.matrixWorld).multiply(a.m.u.uBn.value[5]).multiply(gl);CZ.matrixWorldNeedsUpdate=true;
    if(!et){t=wid&&Math.abs(p.x-x0)>2?t+dt:Math.max(0,t-dt*.5);if(t>2.6&&!(G.lockMove>0)&&!G.hid&&!G.dead&&!A.turon?.hot){et=1;t=0;S.at('brzek',{x:p.x,y:3.1,z:3.2},{vol:.6,rate:.8,ref:2,occ:0,wet:.5});bg(pekaja);}}
    return et>9;});
   // obraca głowę przez ramię. Kiedy w końcu patrzy, patrzą już wszyscy, a potem lustra pękają
   async function pekaja(){G.quiet=1;try{S.music(null,{fade:1.2});let e=0;await G.until(dt=>{e+=dt;const k=sst(.6,3.4,e),s=wr(p.yaw)>0?1:-1;glowa(a,1.42*k*s,-.05*k);if(M.u)M.u.uDi.value=.74-.42*k;if((w-=dt)<0&&e>.6){w=.34;S.at('chrup',{x:p.x,y:3.2,z:3.2},{vol:.18+.25*k,rate:.7+.3*R(),ref:2,occ:0});}return!ok||e>3.7;});if(!ok)return;
    {const N=[...reszta].sort((u,v)=>u.o.position.x-v.o.position.x),n=N.filter(c=>c.o.position.x<p.x).length;N.forEach((c,i)=>{const k=i<n?i-n:i-n+1,b=c.o.position;b.x=p.x+k*.86+(k<0?-.12:.12);b.z=p.z+.35+.28*Math.abs(k)*R();c.nie=!(b.x>22.9&&b.x<41.1);});}for(const c of reszta){const b=c.o.position;c.o.rotation.y=Math.atan2(p.x-b.x,(2*3.1-p.z)-b.z);c.light();}S.play('cue_reveal',{vol:.8,rate:.85});G.shock=Math.max(G.shock,.3);await G.wait(.75);if(!ok)return;
    const O=[0,1,2,3,4,5].sort((i,j)=>Math.abs(24.5+3*i-p.x)-Math.abs(24.5+3*j-p.x));G.shock=.6;G.shake=.4;navigator.vibrate?.([50,30,90]);if(L.up)X.snuff(.4);
    for(const i of O){S.at('lustro',{x:24.5+3*i,y:3.4,z:3.1},{vol:1.15,ref:3,occ:0});if(M.u){const K=M.u.uCr.value;bg(()=>G.until(dt=>!ok||(K[i]=Math.min(1,K[i]+dt*4))>=1));}if(i===O[0])for(const c of M.ch.splice(0))G.sc.remove(c.o);if(i===O[0])for(const g of M.gr.splice(0))W.kill(g);await G.wait(.15);}
    et=10;f.lus=1;X.zapis();G.noise(p.x,p.z,17,'lustro');await G.wait(1.4);S.music('groza',{vol:.24,fade:5});}finally{G.quiet=0;et=10;}}});});
 // ---------- oranżeria ----------
 const TARCZA=[49.4,8.95],krzak=(x,z,ry)=>{X.prop('dziura',x,1.6,z,ry);return['hide',x-Math.sin(ry)*.35,1.6,z-Math.cos(ry)*.35,ry,'zywoplot'];};
 X.przy('ora',Z=>{o.kryj(Z,[krzak(TARCZA[0],TARCZA[1],PI),krzak(44.4,-3.22,PI)]);o.szklo?.('b5',46.6,2.5,1.45);
  // potłuczone szyby: chrzęszczą tylko po ciemku, w świetle podłoga jest czysta
  const N=SZKLO.map(([x,z,r])=>['noise',x,z,r]);Z.J.extra.push(...N);X.zap(()=>{for(const e of N){const i=Z.J.extra.indexOf(e);if(i>=0)Z.J.extra.splice(i,1);}});let s=5;const r=()=>{s=(s*16807)%2147483647;return s/2147483647;};
  for(const[x,z,R_]of SZKLO)for(let i=0;i<15;i++){const a=r()*6.28,d=R_*Math.sqrt(r());X.prop('odl',x+Math.sin(a)*d,1.606,z+Math.cos(a)*d,r()*6,-PI/2,0,1.6+r()*2.6,1);}
  // nadproże nad drzwiami do kuchni: bez niego widać tam niebo
  {const c=document.createElement('canvas');c.width=192;c.height=256;const g=c.getContext('2d');g.fillStyle='#4a3a2e';g.fillRect(0,0,192,256);for(let i=0;i<1500;i++){g.globalAlpha=.04+.08*r();g.fillStyle=r()<.55?'#1c140e':'#7a6552';g.beginPath();g.arc(r()*192,r()*256,1+r()*11,0,7);g.fill();}g.globalAlpha=.5;g.strokeStyle='#17100b';g.lineWidth=1.2;for(let k=0;k<4;k++){let x=30+r()*130,y=0;g.beginPath();g.moveTo(x,y);while(y<250){x+=(r()-.5)*22;y+=10+r()*16;g.lineTo(x,y);}g.stroke();}g.globalAlpha=1;X.plansza(c,43.05,.70,-4.7,1.44,1.86,{ry:PI/2,N:[.5,.42,.35]});}
  if(!f.lis){const k=X.rzecz('klucz3',51.05,3.65,3.4,{label:'Weź klucz',r:2.1,cos:.4,blysk:{r:12,s:1.1},cb:()=>{E.daj('klis');f.lis=1;X.zapis();bg(szyby);}});q.klucz=k;}});
 // ktoś stuka w szyby od zewnątrz: najpierw jeden, potem wszyscy naraz, i nagle cisza
 async function szyby(){const n0=f.nc||0,zl=()=>G.dead||(f.nc||0)!==n0||W.cur!=='ora';await G.wait(1.1);if(zl())return;S.play('splash',{vol:.4,rate:.7});await G.wait(1.3);if(zl())return;const M=await X.guests(ZA_SZYBA.map(([n,x,z,ry])=>[n,x,z,1.6,ry,{pat:2}]));let t=0,s=0,i=0;for(const m of M)m.sh=0;
  await G.until(dt=>{if(zl())return true;t+=dt;const k=sst(0,7,t);if(Math.floor(t/1.05)>i&&i<M.length){const m=M[i++];m.sh=14;S.at('stuk',{x:m.x,y:3,z:m.z},{vol:.8,rate:1.7,ref:4,occ:0});}if((s-=dt)<0){s=1.05-.92*k+.12*R();const m=M[R()*Math.max(1,i)|0];S.at('clack',{x:m.x,y:2.6+R(),z:m.z},{vol:.35+.5*k,rate:.75+.35*R(),ref:4,occ:0,wet:.5});}X.str=1;G.fearMin=.3*k;return t>8.2;});
  X.str=0;G.fearMin=0;if(!zl()){for(let j=0;j<6;j++)S.at('szklo',{x:60,y:4,z:-2+2.6*j},{vol:.8,rate:.7+.1*j,ref:5,occ:0});G.shake=Math.max(G.shake,.22);if(f.tur){o.tr(.1);await G.until(()=>!!A.turon||zl());if(!zl())o.idz(43.2,5.7,1.6,'szyby',60);}}
  t=0;await G.until(dt=>W.cur!=='ora'||G.dead||(t+=dt)>24&&!M.some(m=>A.seen(m)));for(const m of M)A.rm(m);}
 return q;}
