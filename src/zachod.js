// Zachodnie skrzydło: regał w bibliotece, za nim galeria portretów, kaplica i krypta. Można tu szukać, ale przede wszystkim uciekać:
// regał da się zasunąć z obu stron, a z krypty wychodzi się niszą do tunelu.
// Flagi: reg 1 regał odsunięty, 2 zasunięty; gal ktoś zszedł z portretów; olt wzięta świeca z ołtarza; sark odsunięte wieko.
import {S} from './audio.js';
import {ui} from './ui.js';
import {pismo} from './kreda.js';
import {U} from './gl.js';
const R=Math.random,CR=-3.4,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
// ławki w kaplicy: [kto, x, z]
const LAWKI=[['vol1',-49.8,4.95],['dom1',-49.8,1.05],['vol3',-48.3,5.6],['owl',-48.3,.35],['vol2',-48.3,1.55],['dom2',-46.8,5.2],['vol4',-46.8,.7]];
// goście, którzy zeszli z ram: [kto, x, z]
const ZESZLI=[['vol2',-36.5,4.15],['dom2',-29.3,4.0],['owl',-26.2,4.35]];
export function zachod(X,o){const{G,W,A,L,p,H,PI,cl,sst,bg}=X,f=G.f,D=W.D.por,C=W.D.cry,E=X.eq,q={};let gra=0,sl=0;
 const at=(h=1)=>({x:-21.6,y:1.6+h,z:5.7}),tam=()=>['por','cha','cry'].includes(W.cur);q.tam=tam;q.otwarty=()=>D.open>.5;
 Object.assign(D,{lock:f.reg===1?0:2,open:f.reg===1?1:0,to:f.reg===1?1:0,nosol:0,slow:.42});Object.assign(C,{lock:0,open:1,to:1});X.zk.push(()=>{D.fn=null;D.open=D.to=C.open=C.to=0;D.lock=C.lock=2;D.slow=1;});
 // ---------- regał ----------
 const rusz=async(v,sila)=>{if(gra)return;gra=1;try{S.at(sila?'trzask':'locked',at(),{vol:.9,ref:3,occ:0});if(!sila)await G.wait(.4);S.at('zebatki',at(),{vol:.9,ref:3,occ:0,rate:v?1:1.2});S.at('plyta',at(.4),{vol:.9,ref:3.4,occ:0});G.shake=Math.max(G.shake,sila?.3:.16);D.slow=sila?1.3:.42;if(!sila)G.noise(-21.6,5.7,9,'drzwi',1.6);
   if(v){await W.need('por');f.reg=1;await W.open('por');}else{f.reg=2;W.shut('por',2);const T=A.turon;
    // nie da się go domknąć, kiedy ktoś już stoi w przejściu
    await G.until(()=>D.open===0||T&&A.turon===T&&!T.off&&H(T.x+21.6,T.z-5.7)<1.15&&T.y<3);if(D.open>0){f.reg=1;D.slow=1.2;await W.open('por');S.at('thud',at(),{vol:1.1,ref:3,occ:0});G.shake=Math.max(G.shake,.25);}else S.at('stuk',at(),{vol:1,rate:.5,ref:3,occ:0});}
   await G.until(()=>D.open===D.to);X.zapis();}finally{gra=0;}};
 X.przy('lib',Z=>{const g=Z.objs.regal;if(!g)return;const z0=g.userData.z0??(g.userData.z0=g.position.z);D.fn=e=>{const a=e*e*(3-2*e);g.position.z=z0+a*1.62;g.position.x=-21.3+.2-.30*Math.min(1,e*4);sol[6]=e<.35?3:0;};const sol=[-21.4,-20.92,4.86,6.54,1.6,4.7,3];Z.xs.push(sol);D.fn(D.open);X.zap(()=>{D.fn=null;const i=Z.xs.indexOf(sol);if(i>=0)Z.xs.splice(i,1);});
  // jedna książka bez kurzu
  const k=X.rzecz('ksznak',-20.99+(f.reg?0:.055),2.70,6.86,{label:()=>D.to?'Zasuń regał':f.reg?'Odsuń regał':'Pociągnij książkę',r:2.2,cos:.55,zostaje:1,blysk:f.reg?0:{r:7,s:.8},if:()=>!gra&&!(G.lockMove>0)&&!G.camF,cb:()=>{k.g.position.x=-20.99;bg(()=>rusz(!D.to));}});});
 X.przy('por',Z=>{X.prop('rygp',-22.735,2.75,7.02,-PI/2);X.prop('rygz',-22.735,2.75,7.02,-PI/2);G.on(()=>D.to?'Zasuń regał':'Odsuń regał',-22.75,2.75,7.0,1.7,()=>bg(()=>rusz(!D.to)),{cos:.5,if:()=>!gra&&!(G.lockMove>0)});
  // portrety: puste ramy i ci, którzy z nich zeszli
  for(let i=0;i<6;i++){const g=Z.objs['pt'+i];if(g)g.visible=!f.gal;}
  if(f.gal){const M=X.goscie(ZESZLI.map(([n,x,z],i)=>[n,x,z,1.6,.25*(i-1),{pat:1}]));}
  if(o.szklo)o.szklo('b4',-26.0,2.07,7.9);});
 bg(async()=>{await G.until(()=>!f.gal&&(W.cur==='cry'||W.cur==='cha'&&p.x<-53));f.gal=1;X.odnow('por');X.zapis();});
 // ---------- kaplica ----------
 X.przy('cha',Z=>{const e=Z.J.extra.find(q=>q[0]==='sink');if(e){const[,x0,w,n,z0,z1,g,c]=e;Z.xf.length=0;Z.xf.push([x0-n*w,x0,z0,z1,c,g,1,3,'stone']);for(let i=0;i<n;i++){const s=Z.objs['st'+i];if(s)s.position.y=g+(c-g)*(i+1)/n;}}
  const M=X.goscie(LAWKI.map(([n,x,z],i)=>[n,x,z,1.6,-PI/2,{sied:i,hs:.47,pat:f.olt?1:0}]));if(f.olt)return;
  // pochylone głowy
  let ok=1;X.zap(()=>{ok=0;});bg(()=>G.until(()=>{if(!ok)return true;if(M.length<LAWKI.length)return false;for(const m of M)if(m.c.L){m.c.L[1]=.50;m.c.licz();}return true;}));
  const wez=()=>{f.olt=1;if(f.lat)E.daj('swieca');else X.nf.dolej();bg(()=>dzwon(M));};
  X.prop('taca',-58.55,3.122,3.,.3,0,0,1.15,2);
  if(f.lat)X.rzecz('swiec',-58.52,3.165,3.,{rz:PI/2,ry:1.2,label:'Weź świecę',r:2.1,cos:.5,blysk:{y:.05},cb:wez});else X.rzecz('banka',-58.6,3.15,3.,{ry:-.6,label:'Weź naftę',r:2.1,cos:.5,blysk:{y:.12},cb:wez});});
 // cała kaplica podnosi głowy, a dzwon woła Turonia
 const dzwon=async M=>{X.zapis();G.lockMove=99;const gl=v=>{for(const m of M){const c=m.c;if(!c.L)continue;c.L[0]=v*cl(wr(Math.atan2(p.x-m.x,p.z-m.z)-m.ry),-1.4,1.4);c.L[1]=.50-.62*v;c.licz();}};try{await G.wait(.5);G.look(-50.5,2.7,3,.9);await G.wait(.8);S.play('zapal',{vol:.9,rate:.6});
   // światło rozlewa się po ławkach: siedzą, odwróceni do gracza plecami do drzwi, a potem wszyscy naraz podnoszą głowy
   const c=[p.x,p.y+1.1,p.z];G.wv={a:Math.max(.3,L.r),b:17,t:0,d:3,c};await G.wait(1.35);let t=0;for(let i=0;i<7;i++)S.at('chrup',{x:-48.5+R()*2,y:2.9,z:.5+5*R()},{vol:.55,rate:1.2+.6*R(),ref:4,occ:0,delay:.05*i});await G.until(dt=>{t+=dt;gl(sst(0,.32,t));return t>.32;});G.shock=Math.max(G.shock,.35);await G.wait(.85);
   S.play('blow',{vol:1});L.q=Math.min(L.q,.55);G.wv={a:U.uR.value,b:Math.max(.05,L.up?L.r:0),t:0,d:.6,c};await G.wait(.6);}finally{G.lockMove=0;for(const m of M)m.pat=1;}
  await G.wait(.5);for(let i=0;i<3;i++){S.play('cue_zegar',{vol:.95,rate:.62});G.shake=Math.max(G.shake,.3);if(i===0)bg(przyjdz);await G.wait(3.1);}};
 // przychodzi przez galerię; zasunięty regał zatrzyma go tylko na chwilę
 const przyjdz=async()=>{f.tur=1;o.tr(.1);await G.until(()=>!!A.turon&&!G.dead);const n=f.nc||0,zl=()=>(f.nc||0)!==n||G.dead;
  if(D.open<.5&&!gra){const dl=[20,15,10][f.lat];let t=0,s=1.5;await G.until(dt=>{if(zl()||D.open>.5)return true;t+=dt;if((s-=dt)<0){s=1-.5*t/dl+.3*R();S.at('stuk',at(),{vol:1.2,rate:.45+.1*R(),ref:7,max:60,occ:0});S.at('drap',at(),{vol:1,rate:.8+.3*R(),ref:6,max:60,occ:0});}return t>dl;});if(zl())return;if(D.open<.5)await rusz(1,1);const T=A.turon;if(T&&!T.hot&&T.nd>12){T.wyp(-20.4,5.7,1.6);T.na=null;}}
  if(!zl()){const g=G.gl&&G.t-G.gl.t<12&&tam()?G.gl:{x:-50.6,z:3,y:1.6};o.idz(g.x,g.z,g.y,'dzwon',80);}};
 // Turoń zamknięty w zachodnim skrzydle po chwili wyważa regał
 bg(()=>G.until(dt=>{const T=A.turon;if(!T||T.calm||T.off||gra||D.open>.05||T.x>-21.65||T.hot||X.pj.gon()){sl=0;return false;}if((sl+=dt)>[60,45,30][f.lat]){sl=0;S.at('stuk',at(),{vol:1.2,rate:.45,ref:7,max:60,occ:0});bg(()=>rusz(1,1));}return false;}));
 // ---------- krypta ----------
 X.przy('cry',Z=>{const c=document.createElement('canvas');c.width=1024;c.height=512;const g=c.getContext('2d');let s=77;const r=()=>{s=(s*16807)%2147483647;return s/2147483647;};g.fillStyle='#b9b3a4';g.fillRect(0,0,1024,512);for(let i=0;i<2600;i++){g.globalAlpha=.03+.05*r();g.fillStyle=r()<.5?'#6b6558':'#e8e2d2';g.beginPath();g.arc(r()*1024,r()*512,1+r()*9,0,7);g.fill();}g.globalAlpha=1;
  const nap=()=>{const n=(t,y,f_)=>{g.font=f_;g.textAlign='center';g.fillStyle='#e9e3d2';g.fillText(t,514,y+2);g.fillStyle='#2c271e';g.fillText(t,512,y);};n('HELENA ZAWILSKA',190,'700 88px Cinzel, serif');n('ur. 3 maja 1907',300,'italic 500 76px Corm, serif');n('zm.',402,'italic 500 76px Corm, serif');};g.strokeStyle='#5a5344';g.lineWidth=6;g.strokeRect(20,20,984,472);nap();
  X.plansza(c,-76+.053,CR+1.55,-.2,1.4,.70,{ry:PI/2,N:[.50,.50,.52]});
  const l=Z.objs.lid,poz=a=>{if(!l)return;const b=l.userData.p0||(l.userData.p0=l.position.clone());l.position.set(b.x+.10*a,b.y-.05*sst(.7,1,a),b.z+.72*a);l.rotation.y=.12*a;l.rotation.x=.10*sst(.7,1,a);};poz(f.sark?1:0);
  // strzałka kredą przy zejściu i kotek nad niszą
  pismo(X,'strz',-61.6,CR+1.35,1.18,.50,.36,0);pismo(X,'kot',-60.222,CR+1.24,-2.55,.26,.26,-PI/2);
  if(!f.sark){S.loop('nuciK','nuci',{vol:.8,pos:{x:-74.3,y:CR+.7,z:-.2},ref:2.2,bus:'sfx'});X.zap(()=>S.stop('nuciK',.4));
   const u=G.on('Odsuń wieko',-73.9,CR+.9,-.2,2,()=>{G.off(u);bg(async()=>{G.lockMove=99;let t=0;S.at('plyta',{x:-74.3,y:CR+.9,z:-.2},{vol:1.1,ref:2.6,occ:0,rate:.9});G.look(-74.4,CR+.7,-.2,1.2);G.noise(-74.3,-.2,12,'drzwi',CR);S.stop('nuciK',.25);
     try{await G.until(dt=>{t+=dt;poz(sst(0,2.1,t));G.shake=Math.max(G.shake,.05);return t>2.1;});}finally{G.lockMove=0;}S.at('thud',{x:-74.3,y:CR+.6,z:.5},{vol:1,ref:2.4,occ:0});f.sark=1;X.zapis();await G.wait(1.6);if(W.cur==='cry')await G.line('he15',{pos:{x:-75.1,y:CR+.42,z:-.2},fx:'tuba',ref:2.4});});},{cos:.5});}});
 return q;}
