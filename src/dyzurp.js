// Dyżur poniedziałkowy i ranek. Wejścia są trzy, a dźwignia zamyka jedno. Trzecie to przejście za zegarem: haczyk trzeba zaczepiać ręcznie, a po każdym ataku puszcza.
// W domku dla lalek chodzą dwie figurki, ale cień rzuca tylko ta prawdziwa. Rura też kłamie: zdanie, które już kiedyś padło, jest stare i wskazuje złe wejście.
// Niedźwiedź, któremu nikt nie oddał imienia, wchodzi do pracowni. Uwolniony koniuszy raz przytrzyma drzwi.
// Flagi: hak haczyk zaczepiony, lsk laska przy zegarze (1 podpiera, 2 pękła), hwu zdania, które już padły, szm pierwszy atak odparty, pom koniuszy pomógł, kla klucz oddany.
import {U} from './gl.js';
import {S} from './audio.js';
import {ui,store} from './ui.js';
import {mis} from './mis.js';
import {LOZKO,RURA,rura} from './izba.js';
import {ZEG,zg} from './przejscie.js';
const R=Math.random,PI=Math.PI,GODZ=['Północ','Pierwsza w nocy','Druga w nocy','Trzecia w nocy','Czwarta w nocy'];
// miejsca figurek w domku: [x,y,z, obrót cienia, ściany sali]; stoją tam, gdzie widać podłogę przed nimi
const POK={sien:{p:[-5.6,1.6,-2.2,-.2,[-9.4,9.4,-6,8.8]],d:'dy0',s:['jad','hel','bib','drzwi']},jad:{p:[14.6,2.63,.6,.3,[10,21.3,-.6,8.8]],d:'dy1',s:['sien']},hel:{p:[14.4,7.6,1.6,.3],d:'dy6',s:['sien','drzwi']},bib:{p:[-12.9,1.6,-.2,-.06,[-21.3,-10,-1.2,8.8]],d:'dy2',s:['sien','strych','mur']},strych:{p:[-13.6,14.2,-5.2,.3],d:'dy7',s:['schody','bib']}},PRZY={drzwi:[-8.0,7.6,-4.8,-.3],schody:[-18.6,12.4,-3.9,.3],mur:[-24.2,7.6,-6.6,.3]},WEJ=['drzwi','schody','mur'];
const MOW={drzwi:['hw1','hw2','hw3'],schody:['hw4','hw5','hw6'],mur:['hw7','hw8','hw9']},HAK=zg(.325,1.285,.385),gdzieP=q=>(POK[q]||{p:PRZY[q]}).p;
export function dyzurp(X){const{G,W,A,L,p,H,cl,sst,bg}=X,iz=X.iz;
 const trasa=(a,b)=>{const O={[a]:null},q=[a];for(let i=0;i<q.length;i++){if(q[i]===b)break;for(const s of POK[q[i]]?.s||[])if(!(s in O)){O[s]=q[i];q.push(s);}}const P=[];for(let n=b;n&&n!==a;n=O[n])P.unshift(n);return P;},los=l=>l[R()*l.length|0];
 async function straz(fresh){const f=G.f,lat=f.lat,E=X.eq;X.doors([]);W.D.tow.lock=1;W.D.tow.cicho=1;X.zk.push(()=>{W.D.tow.cicho=0;});if(fresh||!iz.wPrac()){ui.veil(1,0);await G.place(...LOZKO,['tow','hall']);ui.veil(0,1.4);}else await W.need('tow');W.shut('tow',1,fresh);L.have=true;L.q=1;G.setFull(false);ui.play(1);iz.dyz=1;X.zk.push(()=>{iz.dyz=0;iz.zajD=null;});delete f.tajz;const I=iz.otworz(f.dzw||0);iz.zycie();G.quiet=1;iz.obraz(2);f.godz=f.godz||0;f.hak=f.hak||0;f.hwu=f.hwu||[];S.music('groza',{vol:.18,fade:4});L.sec=[15,10,8][lat];X.zk.push(()=>X.ust());X.gotowe=1;G.save(G.ch);
  const mn=[1.4,1,.84][lat],ciemno=()=>(f.godz||0)>=(lat?1:2);
  X.cel=()=>({t:nd.jest()?'Niedźwiedź idzie do światła. Odciągnij go, opuść lampę i omiń go z daleka.':'Są trzy wejścia: drzwi, schody i zegar. Dźwignia zamyka jedno z dwóch, a haczyk przy zegarze zaczepia się ręcznie.',p:null});
  // ---------- zegar, haczyk i laska ----------
  let hk=null,hr=f.hak?PI:PI+1.42,blok='';const zeg={x:-21.3,y:8.7,z:-6.86},sHak=(n,o={})=>S.at(n,{x:HAK[0],y:HAK[1],z:HAK[2]},{ref:2.4,occ:0,...o});
  X.przy('tow',()=>{hk=X.prop('hacz',...HAK,PI/2,0,hr,1.5);X.prop('skob',...zg(.325-.150*1.5,1.285,.364),PI/2,0,0,1.5);X.zap(()=>{hk=null;});if(f.lsk===1)X.prop('laska',ZEG[0]+.47,8.58,ZEG[1]+.05,0,0,.50);else if(f.lsk===2)X.prop('laska',ZEG[0]+.95,7.625,ZEG[1]+.7,.9,PI/2,0);
   G.on(()=>!f.hak?'Zaczep haczyk':'Podeprzyj laską',...zg(0,1.25,.30),1.95,()=>{if(!f.hak){f.hak=1;sHak('rygiel',{vol:.9,rate:1.5});return;}E.zabierz('laska');f.lsk=1;S.at('stuk',zeg,{vol:.9,rate:.8,ref:2.4,occ:0});X.odnow('tow');},{cos:.4,w:1.1,if:()=>(!f.hak||E.ma('laska')&&!f.lsk)&&f.lsk!==1&&blok!=='mur'&&!G.camF});});
  bg(()=>G.until(dt=>{if(!I.on)return true;const c=f.hak?PI:PI+1.42;hr+=(c-hr)*Math.min(1,dt*(f.hak?14:9));if(hk)hk.rotation.z=hr;return false;}));
  const pusc=()=>{if(!f.hak)return;f.hak=0;sHak('zatrzask',{vol:1.2,rate:.7});};
  iz.zajD=()=>blok==='dzw';
  // ---------- trzy wejścia ----------
  const WE={drzwi:{at:e=>({x:-3-5.6*e,y:8.2,z:-4.8}),o:{x:-9.8,y:8.8,z:-4.8},ok:()=>I.s===1&&I.a>.7,rusz:w=>{W.D.tow.open=.012*Math.abs(Math.sin(w*31));},stop(){W.D.tow.open=W.D.tow.open>.5?0:W.D.tow.open;},po:'sien'},
   schody:{at:e=>({x:-13-6.4*e,y:14.6-4.6*e,z:-4.2+.6*e}),o:{x:-18.4,y:8.9,z:-3.5},ok:()=>I.s===0&&I.a<.3&&H(p.x+19.6,p.z+3.5)>1.2,rusz:w=>{I.tk=.05*Math.sin(w*34);},stop(){I.tk=0;},po:'strych'},
   mur:{at:e=>({x:-22.3,y:2+6.4*e,z:-7.8+.7*e}),o:{x:-21.6,y:8.7,z:-6.86},ok:()=>!!f.hak||f.lsk===1,rusz:w=>X.pj.drga(.016*Math.sin(w*39)),stop(){X.pj.drga(0);},po:'bib'}};
  // ---------- domek: prawdziwy i ten drugi ----------
  const nowa=r=>({r,mp:gdzieP(r),sk:1,plan:[],cz:4}),A1=nowa('jad'),A2=nowa('hel'),poz=(a,v)=>{for(let i=0;i<5;i++)v[i]=a.mp[i];if(a.sk){a.sk=0;return'skok';}return true;};
  iz.domek(v=>poz(A1,v),{ciemno,drugi:v=>poz(A2,v)});
  X.dyT=(a,b)=>{if(a){idz(A1,a,1);A1.cz=1e9;A1.sk=1;}if(b){idz(A2,b,1);A2.cz=1e9;A2.sk=1;}return{A1,A2,blok,mis:nd.jest()};};
  const DZ={},dzwon=(n,v=1)=>{DZ[n]=0;S.at('dzwonek',{x:-10.3,y:11,z:-4.8},{vol:.85*v,ref:3.4,occ:0,rate:{dy0:.86,dy1:.94,dy2:.8,dy5:.74,dy6:1.12,dy7:1.26}[n]||1});};
  bg(()=>G.until(dt=>{for(const n in DZ){const o=iz.obj(n);DZ[n]+=dt;if(o)o.rotation.z=.6*Math.exp(-DZ[n]*.85)*Math.sin(DZ[n]*18);if(DZ[n]>6)delete DZ[n];}return!I.on;}));
  const idz=(a,q,cicho)=>{a.r=q;a.mp=gdzieP(q);if(POK[q]&&!cicho&&R()<.62)dzwon(POK[q].d);};
  let T=null;f.rura=1;X.rura([30,45,55][lat],()=>T?.wab());
  // ---------- rura: nowe zdanie jest prawdziwe, a powtórzone kłamie ----------
  const zapowiedz=(c,g)=>{const nowe=MOW[c].filter(i=>!f.hwu.includes(i)),stare=f.hwu.filter(i=>!MOW[c].includes(i)),kl=g>0&&stare.length&&(!nowe.length||R()<[0,.42,.5,.5,.55][g]*(lat?1:.6));if(G.mowi||!kl&&!nowe.length)return;const id=los(kl?stare:nowe);if(!kl)f.hwu.push(id);bg(()=>G.line(id,{...rura,ref:3}));};
  const nd=mis(X,{gdzie:()=>'tow',miejsce:(a,b,ok)=>{const L_=[['dzw',-13.25,-4.65],['mur',-20.35,-6.35]].filter(([,x,z])=>H(x-p.x,z-p.z)>2.6&&!A.seen({x,y:7.6,z}));const s=los(L_.length?L_:[]);if(!s)return null;nd.st=s[0];return[s[1],s[2],7.6];},zajety:()=>true,blok(){},cd:1e9,stop:()=>true,dl:[8,10,12][lat]});
  bg(()=>G.until(()=>{blok=nd.jest()&&H(nd.jest().x-(nd.st==='dzw'?-13.25:-20.35),nd.jest().z-(nd.st==='dzw'?-4.65:-6.35))<1.15?nd.st:'';return!I.on;}));
  const stoi=q=>!!nd.jest()&&nd.st===(q==='mur'?'mur':'dzw')&&!WE[q].ok();
  let ost='',pow=0;
  const wybierz=g=>{const w=WEJ.map(q=>(WE[q].ok()?.8:1.5)*(q===ost&&pow>0?.05:q===ost?.7:1)*(q==='mur'&&f.lsk===1&&g<3?.5:1)),s=w.reduce((a,b)=>a+b,0);let r=R()*s,i=0;while(i<2&&(r-=w[i])>0)i++;const c=WEJ[i];pow=c===ost?pow+1:0;ost=c;return c;};
  const godzina=async g=>{const n=f.nc||0,zl=()=>(f.nc||0)!==n;let t=0,koniec=0,atak=null,sam=0,hrT=g===2?8:1e9,ndT=!f.imb&&g>0?6+9*R():1e9,lz=[1e9,24,20,16,14][g]*(.8+.5*R())/Math.min(1,mn);const DL=[24,34,36,36,34][g]*[.85,1,1.1][lat],ruch=[6.2,5.4,4.6,3.9,3.3][g]*mn;A1.cz=4*mn;A2.cz=2.4*mn;A1.plan=[];A2.plan=[];for(const a of[A1,A2])if(!POK[a.r])idz(a,a===A1?'sien':'bib',1);
   T={wab(){if(atak&&atak.t>atak.d-1)return;if(atak){WE[atak.q].stop();atak=null;G.fearMin=0;}A1.plan=[];idz(A1,'hel',1);dzwon('dy6');A1.cz=8*mn;S.at('snort',{x:3,y:9,z:0},{vol:.8,ref:6,rate:.8});}};
   if(!f.szm){atak={q:'mur',t:0,d:[23,18,15][lat]+(f.nc?2:0),k:4,cichy:0};idz(A1,'mur',1);A1.sk=1;idz(A2,'drzwi',1);A2.sk=1;A2.cz=1e9;bg(async()=>{await G.wait(1);if(zl())return;S.at('drap',WE.mur.at(.2),{vol:1.1,rate:.7,ref:4,occ:0});await G.wait(1);await G.line('hd3',rura);if(!zl()&&!G.dead&&!f.hak)G.look(zeg.x,8.8,zeg.z,1);});}
   else{ui.card(GODZ[g]);S.play('cue_zegar',{vol:.35,rate:.8});}
   if(g===1||g===0&&f.szm)bg(async()=>{await G.wait(3);if(!zl())await G.line(g?'hd2':'hd1',rura);});
   if(g===(lat?1:2))S.at('blow',{x:-16.7,y:8.4,z:-3.9},{vol:.8,ref:2.4,occ:0});
   await G.until(dt=>{I.at=atak;if(zl())return!G.dead;if(G.dead||koniec===2)return false;t+=dt;
    if(p.y>9.2){koniec=2;bg(zeStrychu);return false;}
    if(t>hrT&&!atak){hrT=1e9;sam=1;A1.plan=[];idz(A1,'bib',1);bg(async()=>{await zaDrzwiami(zl);sam=0;A1.cz=3;});}if(sam)return false;
    if(t>ndT&&!nd.jest()&&(!atak||atak.t<1)){ndT=1e9;bg(async()=>{for(let i=0;i<20&&!zl()&&!koniec;i++){if((!atak||atak.t<1.5)&&await nd.stan(2.6,20))return;await G.wait(.7);}});}
    // haczyk sam puszcza: ktoś obluzowuje go od środka
    if(f.hak&&f.lsk!==1&&atak?.q!=='mur'&&(lz-=dt)<0){lz=[1e9,24,20,16,14][g]*(.8+.5*R());bg(async()=>{for(let i=0;i<4;i++){sHak('chrup',{vol:.5,rate:1.5+.2*R()});await G.wait(.22);}if(!zl()&&atak?.q!=='mur')pusc();});}
    // ten bez cienia chodzi, gdzie chce, i staje przy wejściach
    if((A2.cz-=dt)<0){if(!A2.plan.length)A2.plan=trasa(A2.r in POK?A2.r:A2.r==='mur'?'bib':A2.r==='schody'?'strych':'sien',R()<.6?los(WEJ.filter(q=>q!==atak?.q)):los(Object.keys(POK)));const q=A2.plan.shift();A2.cz=ruch*(.7+.5*R());if(q&&q!==atak?.q)idz(A2,q);}
    if(!atak){if(t>DL)return true;if((A1.cz-=dt)<0){if(!A1.plan.length){const c=wybierz(g);A1.plan=trasa(A1.r,c);if(R()<[.9,.85,.75,.7,.65][g])zapowiedz(c,g);}const q=A1.plan.shift();A1.cz=ruch*(.8+.4*R());idz(A1,q);if(PRZY[q])atak={q,t:0,d:[9.4,8.2,7.4,6.6,6][g]*mn,k:0,w:0,cichy:g?.36:.1,zw:R()<[0,0,.2,.3,.4][g]*(lat?1:.5)};}return false;}
    // niedźwiedź stoi przy tym, co trzeba zamknąć: jest chwila, żeby odciągnąć go światłem
    const a=atak,V=WE[a.q],b=a.t;if(!a.dod&&stoi(a.q)){a.dod=1;a.d+=[5.5,4.5,3.5][lat];}a.t+=dt;const e=cl(a.t/a.d,0,1),at=V.at(e);G.fearMin=.15+.5*Math.max(0,e-a.cichy);
    if((a.k-=dt)<0&&e<1&&e>a.cichy){a.k=.62;ui.heard(Math.atan2(at.x-p.x,-(at.z-p.z))+p.yaw);S.at('hoof',at,{vol:.75+.5*e,rate:(a.q==='mur'?.66:.8)+R()*.12,ref:2.8,occ:0});if(a.q==='mur'&&R()<.35)S.at('drap',at,{vol:.6,rate:.6,ref:2.6,occ:0});else if(R()<.4)S.at('bell',at,{vol:.3,rate:.8,ref:2.6,occ:0});}
    if(a.zw&&e>.62){const q2=los(WEJ.filter(q=>q!==a.q));atak=null;G.fearMin=0;V.stop();idz(A1,V.po,1);A1.plan=trasa(A1.r,q2);A1.cz=ruch*.55;ost=q2;bg(async()=>{for(let i=0;i<5&&!zl();i++){S.at('hoof',V.at(.6-.1*i),{vol:.8-.13*i,rate:.8,ref:2.8,occ:0});await G.wait(.42);}});return false;}
    if(b<a.d*.55&&a.t>=a.d*.55)S.at(a.q==='schody'?'snort':'rzez',at,{vol:1,rate:.9,ref:3,occ:0});
    if(e>=1){if(!a.w0){a.w0=1;S.at('locked',V.o,{vol:1.4,rate:.75,ref:2.6,occ:0});if(a.q==='schody')bg(()=>zaKrata(zl));}const w=a.t-a.d;let ok=V.ok();V.rusz(w);if((a.s=(a.s||0)-dt)<0){a.s=.36;S.at('stuk',V.o,{vol:.9,rate:.6+.1*R(),ref:3,occ:0});S.at('drap',V.o,{vol:1,rate:.85+.2*R(),ref:2.4,occ:0});}
     if(w>1.7){V.stop();atak=null;G.fearMin=0;if(!ok&&f.imb&&!f.pom&&!G.god){f.pom=ok=1;bg(()=>pomoc(V));}
      if(ok){S.at('thud',V.o,{vol:1.4,ref:3.4,occ:0});S.at('roar',V.at(1),{vol:.8,ref:3.6,rate:.85});G.shake=Math.max(G.shake,.4);G.shock=Math.max(G.shock,.3);
       if(a.q==='mur'){if(f.lsk===1){if(g>2){f.lsk=2;S.at('trzask',V.o,{vol:1.3,rate:1.3,ref:3,occ:0});f.hak=0;X.odnow('tow');}}else pusc();}
       idz(A1,V.po,1);A1.cz=ruch*[1.1,1,.9,.75,.65][g]*(.9+.3*R());if(!f.szm){f.szm=1;A2.cz=2;ost='mur';ui.card(GODZ[0]);S.play('cue_zegar',{vol:.35,rate:.8});t=0;G.save(G.ch);bg(async()=>{await G.wait(2.6);if(!zl())await G.line('hd1',rura);});}}
      else{koniec=2;bg(async()=>{await wchodzi(a.q,zl);if(!G.dead&&!zl()){A.kill();koniec=0;}});}}}
    return false;});
   G.fearMin=0;T=null;for(const q of WEJ)WE[q].stop();if(zl()){A.kill();if(nd.jest())A.rm(nd.jest());delete f.tajz;f.hak=1;W.shut('tow',1,true);W.D.tow.lock=1;X.odnow('tow');await G.wait(1.5);return false;}return true;};
  const zaKrata=async zl=>{const x=-19.0,z=-3.5;if(A.turon||I.s)return;const Q=await A.spawn(x,z,7.62,[[x,z]],{calm:true,mute:1,sp:0});Q.mode='go';Q.go=[x,z,0];Q.y=7.62;Q.ry=PI/2;const c=Q.c;c.low=.18;let t=0;S.at('snort',{x,y:9.3,z},{vol:1.2,ref:2.6,occ:0});await G.until(dt=>{t+=dt;Q.x=x;Q.z=z;Q.y=7.62;Q.ry=PI/2;const a=Math.atan2(p.x-x,p.z-z)-Q.ry;c.ty=cl(Math.atan2(Math.sin(a),Math.cos(a)),-1.1,1.1);c.rl=.18*Math.sin(t*1.3);c.jh=t>.7&&t<1.5?.8:0;return t>2.5||zl()||I.s===1&&t>1.7;});if(A.turon===Q)A.kill();};
  // koniuszy raz przytrzyma to, czego nikt nie zamknął, i odejdzie, utykając
  const pomoc=async V=>{const o=V.o;S.at('trzask',o,{vol:1.1,rate:.8,ref:3,occ:0});S.at('kaszel',o,{vol:.9,rate:.85,ref:3,occ:0});await G.wait(1.7);for(let i=0;i<9;i++){const u={x:o.x+(V===WE.mur?0:.45*i),y:o.y-1,z:o.z+(V===WE.mur?-.3*i:0)};S.at('st'+(1+i%6),u,{vol:.75-.07*i,rate:.8,ref:3,occ:0});await G.wait(i%2?.62:.34);if(i%2)S.at('stuk',u,{vol:.5-.05*i,rate:1.7,ref:3,occ:0});}};
  const zeStrychu=async()=>{A.kill();G.camF=null;G.lockMove=99;S.play('cue_spot',{vol:1});const a=Math.atan2(-(p.z+3.5),p.x+19.6),b=p.y>13?a:a-1.15,r=p.y>13?0:.75,x=r?-19.6+r*Math.cos(b):p.x+1.5,z=r?-3.5-r*Math.sin(b):p.z+.2,y=p.y+(r?.75:0);G.look(x,y+1.5,z,.7);for(let i=0;i<4;i++){S.at('hoof',{x:x+.9-.3*i,y:y+1.8-.5*i,z},{vol:1+.1*i,rate:.75,ref:3,occ:0});await G.wait(.24);}
   const Q=await A.spawn(x,z,y,[[x,z]],{calm:true,mute:1,sp:0});Q.y=y;Q.ry=Math.atan2(p.x-x,p.z-z);A.grace=0;G.lockMove=0;G.caught('turon',Q.c);};
  const wchodzi=async(we,zl)=>{A.kill();const q={drzwi:[-8.5,-4.8],schody:[-18.2,-3.5],mur:[-20.4,-6.86]}[we];S.play('cue_spot',{vol:1});if(we==='drzwi'){W.D.tow.lock=0;W.D.tow.slam=1;W.open('tow');}if(we==='mur'){f.tajz=1;S.at('trzask',zeg,{vol:1.4,ref:3,occ:0});X.odnow('tow');}G.camF=null;G.lockMove=0;const Q=await A.spawn(q[0],q[1],7.6,[q,[-13,-4.8]]);A.grace=0;A.spot(Q,'blisko',1);let t=0;await G.until(dt=>{t+=dt;if(!Q.hot&&t>1.5&&Q.mode!=='bite'&&Q.mode!=='rwie')A.spot(Q,'blisko',1);if(t>9&&!G.dead){A.grace=0;G.caught('turon',Q.c);return true;}return G.dead||zl();});};
  // Hrabia pod drzwiami szuka klucza. Komu lampa świeci, temu przestawia dźwignię i zdejmuje haczyk
  const zaDrzwiami=async zl=>{S.music('walc',{vol:.16,fade:2});for(const d of['dy0','dy1','dy2','dy5','dy6','dy7']){dzwon(d,.35);await G.wait(.22);}const g={x:-10.35,y:7.66,z:-4.8,R:7,k:0,c:[1,.62,.27],st:1},u=U.uHr.value;let e=0,cz=1;bg(()=>G.until(dt=>{e+=((cz?1:0)-e)*Math.min(1,dt*1.3);g.k=2.6*e*(1+.05*Math.sin(G.t*5));if(e>.02)G.ghost=g;u.set(-10.2,8.6,-4.8,e);if(!cz&&e<.03){if(G.ghost===g)G.ghost=null;u.w=0;return true;}return false;}));
   G.look(-10,8.2,-4.8,1.1);G.fearMin=.4;let t=0,s=0;await G.until(dt=>{t+=dt;if(L.up&&t>1.8)s+=dt;return t>5.4||s>.9||zl();});
   if(s>.9){U.uShake.value=1;if(L.up){L.up=false;S.play('blow',{vol:1});}L.q=.08;L.lock=3;S.play('cue_reveal',{vol:.7});await G.wait(.5);iz.dzwignia(I.s?0:1);if(f.lsk!==1)pusc();}
   cz=0;G.fearMin=0;S.music('groza',{vol:.18,fade:3});await G.wait(1.2);};
  for(;;){if(await godzina(f.godz)){f.godz++;if(f.godz>=5)break;G.save(G.ch);await G.wait(1.6);}}}
 // ---------- rano ----------
 async function rano(fresh){const f=G.f,E=X.eq;X.doors([]);if(fresh){ui.veil(1,0);await G.place(...LOZKO,['tow']);ui.veil(0,1.4);}else await W.need('tow');delete f.tajz;G.quiet=1;G.nowaltz=1;G.crowd=0;L.up=false;L.have=false;ui.play(1);iz.otworz(0);iz.obraz(2);S.music(null,{fade:3});await G.wait(1.4);S.play('kur',{vol:.6,wet:.7});await G.wait(1);
  X.zk.push(()=>{G.day=0;S.stop('ptaki');G.ghost=null;});let d=0;await G.until(dt=>{d=Math.min(1,d+dt/5);G.day=d;return d>=1;});S.loop('ptaki','ptaki',{vol:.32,bus:'amb'});await G.wait(3.6);S.stop('ptaki',.25);await G.wait(1.5);
  // puka trzy razy, uchyla drzwi i wsuwa tacę
  const D=W.D.tow,dr={x:-9.9,y:8.8,z:-4.8},Y=7.602;for(let i=0;i<3;i++){S.at('stuk',dr,{vol:.9,rate:.75,ref:3,occ:0});await G.wait(.62);}G.look(-10.6,7.75,-4.7,1.1);await G.wait(.7);
  let ta=null,kl=null,tx=f.kla===undefined?-9.35:-10.95,go=0;const gh={x:-9.2,y:8.5,z:-4.8,R:6,k:0,c:[1,.66,.30],st:1};
  X.przy('tow',()=>{ta=X.prop('taca',tx,Y,-4.62,0,0,0,1.15);if(kl)kl=X.prop('knak',tx,Y+.03,-4.62,1.2,PI/2,0,1);X.zap(()=>{ta=null;});});
  const uchyl=async v=>{D.lock=0;let a=D.open;const b=a;let t=0;if(v)S.at('skrzyp',dr,{vol:1,rate:.7,ref:3,occ:0});await G.until(dt=>{t+=dt;a=b+(v*.24-b)*sst(0,1.1,t);D.open=a;gh.k=2.2*a/.24*(v?1:1);G.ghost=gh;return t>1.15;});if(!v){D.open=0;D.lock=1;G.ghost=null;S.at('locked',dr,{vol:.7,rate:.8,ref:2.6,occ:0});}};
  const sun=async(b,s=1.5)=>{const a=tx;let t=0;S.at('silk',{x:-10.3,y:7.7,z:-4.6},{vol:.8,rate:.8,ref:2.4,occ:0});await G.until(dt=>{t+=dt;tx=a+(b-a)*sst(0,s,t);if(ta)ta.position.x=tx;if(kl)kl.position.x=tx;return t>s;});};
  await uchyl(1);await G.wait(.4);await sun(-10.95);await G.wait(.4);await uchyl(0);
  let czyt=0;X.cel=()=>({t:'Pod drzwiami stoi taca.',p:[-10.95,7.6,-4.62]});X.przy('tow',()=>X.kartka('taca',-10.95,Y+.022,-4.62,{w:.19,h:.105,rx:-PI/2,rz:PI/2-.2,l:'Obejrzyj kartę',r:2.2,cos:.3,blysk:{},if:()=>!czyt,cb:()=>{czyt=1;}}));
  await G.until(()=>czyt);await G.wait(.8);await G.line('hr1',rura);
  // decyzja: jedyna rzecz, o którą Hrabia prosi
  let wyb=-1;X.cel=()=>({t:'Klucz jest w kieszeni. Hrabia czeka za drzwiami.',p:[-10.95,7.6,-4.62]});
  for(;;){await G.use('Klucz',-10.95,7.75,-4.62,2.3,{cos:.3});wyb=await ui.choice('Klucz do zegara','Połóż na tacy','Zatrzymaj');if(wyb===0||wyb===1)break;}
  f.kla=wyb?0:1;X.cel=null;
  if(f.kla){E.zabierz('knak');kl=X.prop('knak',tx,Y+.035,-4.62,1.2,PI/2,0,1);S.at('brzdek',{x:tx,y:Y,z:-4.62},{vol:.9,ref:2.4,occ:0});await G.wait(1.3);await uchyl(1);await sun(-9.2,1.7);if(ta)X.drop(ta);if(kl)X.drop(kl);ta=kl=null;await uchyl(0);await G.wait(1.1);S.at('oddech',{x:-9.2,y:9,z:-4.8},{vol:.9,rate:.6,ref:3,occ:0});}
  else{await G.wait(1.2);let t=0;S.at('locked',dr,{vol:1,rate:.6,ref:3,occ:0});await G.until(dt=>{t+=dt;gh.k=1.6*sst(0,.5,t)*sst(3.2,2.4,t);gh.x=-10.3;gh.y=7.66;G.ghost=gh;return t>3.3;});G.ghost=null;await G.wait(.8);S.at('zabek',{x:-16,y:20,z:4},{vol:1.2,rate:.5,ref:9,occ:0,wet:1});}
  // w kieszeni są numerki z szatni
  X.grz('numerki');await G.wait(2.2);S.play('brzdek',{vol:.6,rate:1.2});await G.wait(1);await X.note('numerki');await G.wait(1.2);ui.veil(1,2.4);S.music(null,{fade:3});await G.wait(2.6);
  store.set('noc2',{lat:f.lat,who:G.who,kla:f.kla,pyt:f.pyt||0,imb:f.imb||0,rek:f.rek||0,zyc:f.zyc,naf:f.naf,eq:(f.eq||[]).slice()});store.set('maska',0);store.del?.('save');
  await ui.end('Poniedziałek minął',f.kla?'Zegar stoi. Klucz ma Hrabia. Została jedna noc.':'Zegar stoi. Klucz jest w kieszeni. Została jedna noc.',f.lat===2?`Świece, które jeszcze się palą: ${f.zyc} z 3.`:'','Do bramy');return'title';}
 return[straz,rano];}
