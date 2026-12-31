// cały poniedziałek jednym ciągiem, bez flag: od tyknięcia o zmierzchu do ranka (bot, G.god)
// OD=od którego etapu: 0 zmierzch, 1 stół, 2 wrona, 3 wieża, 4 dyżur
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const T0=Date.now();globalThis.ZL=0;globalThis.STOP_=0;const OD=+(process.env.OD||0),DO=+(process.env.DO||9),BEAR=+(process.env.BEAR??1),ZDJ=+(process.env.ZDJ||0);
await ev(async()=>{window.IMO=await import('./src/imiona.js');window.NB=()=>G.f.nr?.b||7;window.NW=()=>G.f.nr?.w||12;window.IMN=n=>IMO.IM[n][0];G.god=true;{const c0=G.caught.bind(G);window.__zla=[];G.caught=(k,m)=>{if(!G.god)return c0(k,m);if(G.dead||G.ai.grace>0)return;window.__zla.push(k+(m?.n||m?.c?.n?':'+(m.n||m.c.n):'')+' '+G.W.cur+' t='+G.t.toFixed(0)+' '+[G.p.x,G.p.z].map(v=>v.toFixed(1))+(G.lamp.up?' lampa':'')+' rozdz '+G.ch);G.ai.grace=8;};}window.__bl=[];{const s0=G.step.bind(G);G.step=dt=>{s0(dt);const p=G.p,c=G.cam;if(G.camF)G.camF(c,G.t);else{c.position.set(p.x,p.y+p.h,p.z);c.rotation.set(p.pitch,p.yaw,0);}c.updateMatrixWorld(true);};}window.addEventListener('unhandledrejection',e=>__bl.push(String(e.reason?.stack||e.reason).slice(0,400)));window.addEventListener('error',e=>__bl.push(String(e.message).slice(0,300)));
 window.lab=()=>G.cur?(typeof G.cur.label==='function'?G.cur.label():G.cur.label):null;
 window.K=async(n,L,o={})=>{const r=[];for(const q of L){if(q[5]!=null){await LA(!!q[5]);}const w=await B.go(q[0],q[1],{y:q[2],r:q[3]||.4,max:o.max||24,run:o.run?1:0,...(q[4]?{line:1}:{})});if(w!=='ok')r.push(w+'@'+q.join(','));}const T=G.X.A.turon,h=G.X.hrS&&G.X.hrS();return n+' '+(r.length?'!! '+r.join(' '):'ok')+' t='+B.t.toFixed(0)+' p='+[G.p.x,G.p.y,G.p.z].map(v=>v.toFixed(1))+(T&&!T.off?' T:'+T.mode+' '+Math.hypot(T.x-G.p.x,T.z-G.p.z).toFixed(0):'')+(h?' H'+h.ak:'')+' '+G.W.cur+(G.X.wr?.jest()?' WRONA':'')+(G.X.ms?.jest()?' NIEDZWIEDZ':'');};
 window.U=async(l,x,z,n,pt)=>{if(x!=null)B.face(x,z);G.p.pitch=pt||0;await B.tick(4);const r=await B.use(l,{n:n||40});await B.tick(20);G.p.pitch=0;return'['+l+' '+r+']';};
 window.LA=async v=>{if(v)G.lamp.q=1;await B.lamp(v);await B.tick(10);};
 window.CZ=async(f,s=30)=>{let i=0;for(;i<s*30&&!f();i++)await B.tick(1);return+(i/30).toFixed(1);};
 // imię z listy
 window.WYB=async t=>{for(let i=0;i<90;i++){const b=[...document.querySelectorAll('#liL button')].filter(b=>b.offsetParent!==null);if(b.length){const q=b.find(b=>b.textContent.includes(t));const l=b.map(b=>b.textContent).join(' / ');if(q){q.click();await B.tick(3);return'lista: '+l+' → '+t;}return'!! brak „'+t+'” na liście: '+l;}await B.tick(1);}return'!! lista się nie pokazała ('+t+')';};
 window.IMIE=async(m,t)=>{await CZ(()=>{const p=G.p,k=m();if(!k)return true;p.yaw=Math.atan2(-(k.x-p.x),-(k.z-p.z));p.pitch=0;if(!G.lamp.up&&!(G.lamp.lock>0))window.__ui.inp.lamp=true;G.lamp.q=Math.max(.6,G.lamp.q);const d=Math.hypot(k.x-p.x,k.z-p.z);{const I=window.__ui.inp;I.tick=null;I.keys={};I.mx=0;I.my=d>4.2?-1:0;}return G.drugi?.if();},26);window.__ui.inp.my=0;if(!m())return'!! straszydło odeszło';if(!G.drugi?.if())return'!! nie da się powiedzieć imienia '+JSON.stringify({im:G.f.im,sc:G.scena,lit:m().lit,up:G.lamp.up,mowi:!!G.mowi});window.__ui.inp.toss=true;await B.tick(3);return await WYB(t);};
 window.FL=()=>{const f=G.f;return JSON.stringify({ch:G.ch,zm:f.zm,l2:f.list2,sz:f.sz1,ks:f.ks,fh:f.fh,fh2:f.fh2,wab:f.wab,kar:f.kar,im:f.im,cmb:f.cmb,cmw:f.cmw,imb:f.imb,imw:f.imw,kn:f.kn,mech:f.mech,pdp:f.pdp,uch:f.uch,tur:f.tur,zyc:f.zyc,nc:f.nc,bzo:f.bzo,pyt:f.pyt,eq:f.eq,naf:f.naf&&+f.naf.toFixed(2)});};});
const e=async(f,a)=>{if(globalThis.STOP_)return'';const r=await ev(f,a);if(/!!|false\]/.test(r)&&++globalThis.ZL>4)globalThis.STOP_=1;console.log(((Date.now()-T0)/1000).toFixed(0)+'s',(typeof r==='string'?r:JSON.stringify(r)).slice(0,420));const b=await ev(()=>window.__bl.splice(0).join(' ## '));if(b)console.log('  BŁĄD',b.slice(0,500));return r;};
const zd=async n=>{if(ZDJ)await sh('pn'+n);};
if(OD<1){
await e(async()=>{const t=await CZ(()=>G.f.zm&&!(G.lockMove>0)&&!G.camF,40);await B.tick(40);return'pobudka '+t+' s, leży list, '+lab();});
await e(async()=>await K('do listu',[[-11.6,-4.4,7.6,.3]])+await U('Weź list',-10.75,-4.75,60,-.9)+FL());await zd('a');
await e(async()=>await K('',[[-11.0,-4.8,7.6,.3]])+await U('Otwórz',-9.7,-4.8,60)+await K('w dół',[[-8.3,-4.75,7.6],[-3.2,-4.7,4.9,.4,0,1],[0,-4.2,4.6],[0,3.4,1.6,.4,0,1]]));
await e(()=>K('do szatni',[[2.55,-3.9,1.6,.4,0,0],[2.5,-5.25,1.6,.3],[5.6,-5.25,-.2,.5],[8.5,-5.25,-1.87,.35]],{max:20}));
await e(async()=>{let r='';if(!(G.W.D.szat.open>.5))r+=await U('Otwórz',8.7,-4.5,60);return r+await K('szatnia',[[8.7,-3.5,-1.87],[5.6,-3.5,-1.87]])+FL();});await zd('b');
for(const nr of await ev(()=>[...new Set([5,NB(),NW(),3])]))await e(async nr=>{const M=G.W.Z.szat.J.marks['ok'+{7:0,12:1,3:2,9:3,15:4,5:5,11:6,19:7}[nr]];await LA(true);const r=await K('płaszcz '+nr,[[M[0],M[2]+Math.cos(M[3])*.98,-1.87,.22]],{max:40});return r+await U('Sięgnij',M[0],M[2],60,-.25)+JSON.stringify(G.f.ks);},nr);
await e(async()=>{let r=await K('',[[5.275,4.9,-1.87]],{max:30});const t=await CZ(()=>G.f.fh,60);return'głos z rury po '+t+' s '+r;});
await e(async()=>{await LA(true);const t0=B.t;let r=await K('za głosem',[[-3.4,6.5,-1.87,.5],[-4.6,6.45,-1.87,.4]],{max:40});B.face(-8.36,6.46);const t=await CZ(()=>G.f.fh2,26);await B.tick(30);return'wrona przy płaszczyku, fh2 po '+t+' s '+r+' '+FL();});
await e(async()=>{if(G.X.A.turon)G.X.A.kill();await LA(true);return await K('z szatni',[[5.275,3.6,-1.87],[5.275,-3.5,-1.87],[8.7,-3.6,-1.87]],{max:40})+(G.W.D.szat.open>.5?'':await U('Otwórz',8.7,-4.5,60))+await K('schody',[[8.6,-5.25,-1.87,.35],[5.6,-5.25,-.2,.5],[2.6,-5.25,1.6,.35],[2.55,-3.9,1.6]]);});await zd('c');
}
if(OD<2&&DO>=1){
if(OD>=1)await ev(async()=>{for(let i=0;i<14;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}});
await e(async()=>{await LA(false);return await K('do jadalni',[[0,3.4,1.6],[8.4,4,1.6]])+await U('Otwórz',9.7,4)+await K('jadalnia',[[11,4,1.6],[12.4,6.8,1.6]]);});
await ev(()=>{window.DOK=async nr=>{const k=IMO.miejsce(nr).k,pn=k[2]<4.1;let L=[];const s=G.p.z<3?1:0;if(pn&&!s)L=[[20.4,6.5,1.6],[20.6,1.7,1.6]];if(!pn&&s)L=[[20.6,1.7,1.6],[20.4,6.5,1.6]];L.push([k[0],pn?2.2:6.3,1.6,.3]);const r=await K('miejsce '+nr,L);await LA(true);const u=await U('Weź wizytówkę',k[0],k[2],60,-.62);await CZ(()=>G.f.im[nr],8);await B.tick(40);return r+u;};});
await e(async()=>await DOK(NW())+FL());await zd('d');
await e(async()=>{const h=G.X.hrS&&G.X.hrS();await LA(false);const t=await CZ(()=>!G.hr,20);await B.tick(20);G.X.karty();const w=G.f.kar.length>1?await WYB(String(NW())):'';await B.tick(30);return'Hrabia '+!!h+' odszedł po '+t+' s, czytam jeszcze raz '+w+JSON.stringify(G.f.im);});
await e(async()=>await DOK(NB())+FL());
await e(async()=>{await LA(false);const t=await CZ(()=>!G.hr,20);let w='';if(G.f.im[NB()]?.z||G.f.im[NW()]?.z){for(const n of [NB(),NW()])if(G.f.im[n]?.z){G.X.karty();w+=await WYB(String(n));await B.tick(30);}}return'karty: '+w+JSON.stringify(G.f.im)+' po '+t;});
}
if(OD<3&&DO>=2){
if(OD>=2)await ev(async()=>{for(let i=0;i<14;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}});
// chodzi po domu, aż spotka wronę (i niedźwiedzia); obojgu mówi imię
await e(async BEAR=>{const O=[],Tr=[[11,4,1.6],[8.4,4,1.6],[0,3.4,1.6],[-8.4,4,1.6],[-11,4,1.6],[-8.4,4,1.6],[0,3.4,1.6]];const t0=B.t;let i=0;window.__sp=[];
 if(G.p.x>12){if(G.p.z<3)await K('',[[20.6,1.7,1.6],[20.4,6.5,1.6]]);await K('',[[12.4,6.8,1.6]]);}
 for(let n=0;n<60&&!(G.f.imw&&(G.f.imb||!BEAR))&&B.t-t0<520;n++){const q=Tr[i%Tr.length];const W_=()=>G.X.wr.jest(),M_=()=>G.X.ms.jest();
  if(!W_()&&!M_()){await LA(false);const d=G.W.D.lib;const w=await B.go(q[0],q[1],{y:q[2],r:.5,max:18,until:()=>W_()||M_()});if(w==='ok')i++;else if(w!=='until'){const l=lab();if(l&&/Otwórz/.test(l)){window.__ui.inp.use=true;await B.tick(20);}else i++;}await B.tick(12);continue;}
  const kto=W_()?'w':'b';if(kto==='b'&&!BEAR){await LA(true);await B.tick(60);continue;}const m=kto==='w'?W_:M_;O.push((B.t-t0).toFixed(0)+'s '+(kto==='w'?'wrona':'niedźwiedź')+' w '+G.W.cur+' '+Math.hypot(m().x-G.p.x,m().z-G.p.z).toFixed(1)+' m');
  // najpierw cień prawdy, jeśli jeszcze go nie było
  if(!G.f['cm'+kto]){await LA(true);await CZ(()=>{const k=m();if(!k)return true;G.p.yaw=Math.atan2(-(k.x-G.p.x),-(k.z-G.p.z));G.lamp.q=1;return G.f['cm'+kto];},9);O.push('  cień '+(G.f['cm'+kto]||0));}
  if(m()){const r=await IMIE(m,IMN(kto==='w'?NW():NB()));O.push('  '+r);await CZ(()=>G.f[kto==='w'?'imw':'imb']&&!G.scena||!m(),30);O.push('  uwolnieni b='+(G.f.imb||0)+' w='+(G.f.imw||0));}await B.tick(30);}
 return O.join('\n   ')+'\n   razem '+(B.t-t0).toFixed(0)+' s '+FL();},BEAR);await zd('e');
await e(async()=>{const k=G.f.kkn;if(!k)return'!! brak klucza';await CZ(()=>!G.scena,20);const r=await K('do klucza',[[k[0]+.5,k[2]+.5,k[1],.9]],{max:30});return r+await U('Weź klucz',k[0],k[2],60,-1)+FL();});
}
if(OD<4&&DO>=3){
if(OD>=3)await ev(async()=>{for(let i=0;i<14;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}});
await e(async()=>{if(G.X.A.turon)G.X.A.kill();G.X.wr?.cd(999);await LA(false);const r=G.p.y>5?'':await K('do pracowni',[[0,3.4,1.6],[0,-4.2,4.6,.4,0,1],[-3.2,-4.7,4.9],[-8.3,-4.75,7.6]],{max:40});await LA(false);const d=G.W.D.tow;return r+(d.open>.5?'':await U('Otwórz',-9.7,-4.8,60))+await K('',[[-11.2,-4.8,7.6],[-13.3,-4.6,7.6,.3]]);});
await e(async()=>await U('Zarygluj',-13.6,-3.72,60,-.2)+' s='+G.X.iz.I.s+' drzwi '+G.W.D.tow.to);
await ev(async()=>{window.inpM=v=>{const u=window.__ui;u.inp.tick=null;u.inp.keys={};u.inp.my=-v;u.inp.mx=0;};});
const krok=(kx,kz,n)=>ev(async([kx,kz,n])=>{const p=G.p;for(let i=0;i<n;i++){p.yaw=Math.atan2(-(kx-p.x),-(kz-p.z));if(Math.hypot(kx-p.x,kz-p.z)<.12)break;inpM(1);await B.tick(1);}inpM(0);await B.tick(2);},[kx,kz,n]);
const kreci=(kier,n)=>ev(async([kier,n])=>{const p=G.p;let m=0;for(let i=0;i<n;i++){const a=Math.atan2(-(p.z+3.5),p.x+19.6),b=a-kier*.55;const tx=-19.6+.68*Math.cos(b),tz=-3.5-.68*Math.sin(b);p.yaw=Math.atan2(-(tx-p.x),-(tz-p.z));inpM(1);await B.tick(1);if(kier>0&&p.y>14.12||kier<0&&p.y<7.63||G.dead)break;m=i;}inpM(0);await B.tick(3);return m;},[kier,n]);
const gdzie=()=>ev(()=>[G.p.x,G.p.y,G.p.z].map(v=>+v.toFixed(2)).join(',')+' '+G.W.cur);
if(!globalThis.STOP_){await ev(()=>LA(true));await krok(-17.4,-4.6,200);await krok(-18.2,-3.6,120);await krok(-18.85,-3.5,60);console.log('pod schodami',await gdzie());console.log('kroków',await kreci(1,600),await gdzie());if(!/,14\./.test(await gdzie())){console.log('drugi kierunek',await kreci(1,300),await gdzie());}}
await e(async()=>{if(G.p.y<13)return'!! nie ma na strychu';await LA(true);return await K('strych',[[-18.0,.4,14.2,.5],[-14.6,.35,14.2],[-4.6,.3,14.2],[-2.3,1.8,14.2,.35]],{max:40})+await U('Otwórz',-2.3,3.15,60)+' '+G.W.D.att.to;});
await e(async()=>{const r=await K('schody na wieżę',[[-2.3,4.4,14.2,.35]],{max:20});const L=[[-2.35,8.5],[2.35,8.4],[2.35,4.3],[-2.35,4.2],[-2.35,8.5],[2.35,8.4],[2.35,4.3],[1.2,4.35],[-.1,4.7]];let s='';for(const[x,z]of L){const w=await B.go(x,z,{r:.35,max:9,line:1});s+=(w==='ok'?'':'!'+w)+G.p.y.toFixed(1)+' ';if(G.p.y>21.2&&x===-.1)break;}return r+' '+s;});await zd('f');
await e(async()=>{let r='';G.lamp.q=1;await LA(true);B.face(-.1,5.6);G.p.pitch=0;r+=await U('Włóż',-.1,5.6,60);for(let i=0;i<3;i++){await CZ(()=>/Przekręć/.test(lab()||''),5);r+=await U('Przekręć',-.1,5.6,60);}const t=await CZ(()=>G.f.mech&&!(G.lockMove>0),40);return r+' mechanizm '+G.f.mech+' po '+t+' s, eq='+G.f.eq;});
await e(async()=>{await LA(true);const r=await U('Obejrzyj napis',-.1,5.6,80,-.25);await CZ(()=>!(G.lockMove>0)&&!G.camF,12);await LA(false);const t=await CZ(()=>G.scena,20);return r+' pdp='+G.f.pdp+' Hrabia rusza po '+t;});
// ucieczka: naokoło kół, kiedy Hrabia wejdzie na górę
await e(async()=>{const p=G.p,H=Math.hypot,K_=[[1.2,4.35],[-.3,4.3],[-1.9,4.35],[-1.95,6.2],[-1.9,8],[-.3,8.05],[1.2,8],[1.2,6.2]],naj=(x,z)=>K_.reduce((b,q,i)=>H(q[0]-x,q[1]-z)<H(K_[b][0]-x,K_[b][1]-z)?i:b,0);for(let i=0;i<2200;i++){const w=G.X.wz.stan();if(!w.h){await B.tick(1);continue;}const[hx,hy,hz]=w.h,gora=hy>21&&hx<1.75,a=naj(p.x,p.z),b=gora?naj(hx,hz):0,d=(a-b+8)%8;if(gora&&b!==0&&b!==1&&b!==7&&H(p.x-hx,p.z-hz)>2.2){const kr=a<=4?-1:1;let ok=1;for(let j=a;j!==0;j=(j+kr+8)%8)if(j===b)ok=0;if(ok)return'droga wolna, gracz '+a+' Hrabia '+b;}if(d===4||!gora&&a===4){await B.tick(1);continue;}const c=(a+(d>4||d===0&&a<4?-1:1)+8)%8,cel=gora?c:(a<4?a+1:a-1);await B.go(K_[cel][0],K_[cel][1],{r:.35,max:2,line:1});}return'!! czas';});
await e(async()=>{const I=[[1.2,4.35],[2.35,4.3],[2.35,8.4],[-2.35,8.5],[-2.35,4.2],[-2.3,2.2]],a=(Math.hypot(G.p.x+1.9,0)<.6||G.p.z<5.4)?[[-.3,4.3]]:G.p.x>.9?[[1.2,6.2]]:[[1.2,8],[1.2,6.2]];let s='';for(const[x,z]of[...a,...I]){const w=await B.go(x,z,{r:.35,max:9,line:1});s+=(w==='ok'?'':'!'+w)+G.p.y.toFixed(1)+(G.X.wz.stan().h?'/'+Math.hypot(G.X.wz.stan().h[0]-G.p.x,G.X.wz.stan().h[1]-G.p.y,G.X.wz.stan().h[2]-G.p.z).toFixed(0):'')+' ';}for(const[x,z]of[[-4.6,.3],[-10.6,.35],[-16.8,.4],[-17.6,-3.4]]){await B.go(x,z,{r:.5,max:9,line:1,run:1});}return'na dół i przez strych '+s+' '+[G.p.x,G.p.y,G.p.z].map(v=>v.toFixed(1));});await zd('g');
if(!globalThis.STOP_){await krok(-18.0,-3.2,120);await krok(-18.75,-3.45,60);console.log('schody w dół',await kreci(-1,600),await gdzie());}
await e(async()=>{await krokI(-17.4,-4.7);await krokI(-13.6,-4.7);return'pracownia uch='+G.f.uch+' drzwi '+G.W.D.tow.to+' s='+G.X.iz.I?.s+FL();async function krokI(x,z){await B.go(x,z,{r:.35,max:8,line:1});}});
await e(async()=>{let r='';if(G.W.D.tow.to)r+=await K('',[[-11,-4.8,7.6,.35]])+await U('Zamknij',-9.7,-4.8,60);const t=await CZ(()=>G.ch===6,20);return r+' rozdział '+G.ch+' po '+t+' s';});
}
// dyżur i ranek: te same boty, co w próbach dz3 i dz6
if(OD<5&&DO>=4&&!globalThis.STOP_){const fs=require('fs');const cz=n=>eval('(async()=>{'+fs.readFileSync('/home/user/w/n/'+n+'.js','utf8')+'\n})()');console.log('--- dyżur');if(!process.env.GOD)await ev(()=>{G.god=false;});await cz('dz3');console.log(((Date.now()-T0)/1000).toFixed(0)+'s','stan',await ev(()=>FL()));if(await ev(()=>G.ch)===7){console.log('--- ranek');await cz('dz6');}}
console.log('stan',await ev(()=>FL()));console.log(await ev(()=>B.out().slice(-1500)+' czas gry '+(B.t/60).toFixed(1)+' min'));

console.log('ZŁAPAŁBY',JSON.stringify(await ev(()=>window.__zla)));
