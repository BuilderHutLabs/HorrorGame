// Dyżur do świtu i ranek. Jedna dźwignia, dwa wejścia: rygluje drzwi albo zamyka klatkę na strych, nigdy obu naraz.
// Gdzie jest Turoń, widać w domku dla lalek i słychać: dzwonki służby, kopyta, drapanie.
import {U} from './gl.js';
import {S} from './audio.js';
import {ui,store} from './ui.js';
import {hrabia} from './hrabia.js';
import {LOZKO,RURA,rura} from './izba.js';
const R=Math.random,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
const GODZ=['Północ','Pierwsza w nocy','Druga w nocy','Trzecia w nocy','Czwarta w nocy'];
// pokoje, po których krąży: punkt w domu, dzwonek, sąsiedzi
const POK={sien:{p:[0,1.6,2.4],d:'dy0',s:['jad','hel','bib','drzwi']},jad:{p:[13.4,1.6,6.4],d:'dy1',s:['sien']},hel:{p:[13.6,7.6,2.6],d:'dy6',s:['sien','drzwi']},bib:{p:[-14,1.6,3.4],d:'dy2',s:['sien','strych']},strych:{p:[-14.6,14.2,-4.2],d:'dy7',s:['schody','bib']}},PRZY={drzwi:[-8.2,7.6,-4.8],schody:[-18.4,12.4,-3.5]};
export function dyzur(X){const{G,W,A,L,p,H,PI,cl,sst,bg}=X,iz=X.iz;
 // rozmowa przez rurę: zawołana Helenka odzywa się u siebie, a on idzie do jej głosu
 X.rura=(cd,wab)=>{let wol=0;X.przy('tow',()=>G.on(()=>G.t<wol?'Rura milczy':'Zawołaj Helenkę',RURA[0],8.96,-8.4,2.1,()=>{if(G.t<wol||G.mowi)return;wol=G.t+cd;bg(async()=>{S.play('szept',{vol:.5});await G.wait(.5);wab();await G.line('he12',{...rura,ref:3.2});});},{cos:.35,if:()=>!!G.f.rura&&!G.camF}));};
 async function straz(fresh){const f=G.f,lat=f.lat;X.doors([]);W.D.tow.lock=1;W.D.tow.cicho=1;X.zk.push(()=>{W.D.tow.cicho=0;});if(fresh||!iz.wPrac()){ui.veil(1,0);await G.place(...LOZKO,['tow','hall']);ui.veil(0,1.4);}else await W.need('tow');W.shut('tow',1,fresh);L.have=true;L.q=1;G.setFull(false);ui.play(1);iz.dyz=1;X.zk.push(()=>{iz.dyz=0;});const I=iz.otworz(f.dzw||0);iz.zycie();G.quiet=1;iz.obraz();f.godz=f.godz||0;S.music('groza',{vol:.18,fade:4});L.sec=[15,10,8][lat];X.zk.push(()=>X.ust());X.gotowe=1;G.save(3);
  // od pierwszej w nocy domek przestaje pokazywać wszystko: Turonia widać w nim tylko w świetle lampy
  const ciemno=()=>(f.godz||0)>=(lat?1:2);let plec=0;
  X.cel=()=>({t:ciemno()?'Pilnuj obu wejść do rana. Figurkę w domku widać już tylko w świetle lampy, ale słychać go zawsze.':'Pilnuj obu wejść do rana.',p:null});
  const mn=[1.4,1,.82][lat];
  // figurka w domku: gdzie jest i dokąd idzie
  const mp=[...POK.jad.p];let sk=0;iz.domek(v=>{if(plec>0){v[0]=p.x+(p.x>-15.2?-1.75:1.75);v[1]=7.6;v[2]=p.z+.45;sk=1;return'skok';}v[0]=mp[0];v[1]=mp[1];v[2]=mp[2];if(sk){sk=0;return'skok';}return true;},{ciemno:()=>ciemno()&&!(plec>0),ja:()=>plec>0});
  // dzwonek: drży i dzwoni
  const DZ={},dzwon=(n,v=1)=>{DZ[n]=0;S.at('dzwonek',{x:-10.3,y:11,z:-4.8},{vol:.85*v,ref:3.4,occ:0,rate:{dy0:.86,dy1:.94,dy2:.8,dy5:.74,dy6:1.12,dy7:1.26}[n]||1});};
  bg(()=>G.until(dt=>{for(const n in DZ){const o=iz.obj(n);DZ[n]+=dt;if(o)o.rotation.z=.6*Math.exp(-DZ[n]*.85)*Math.sin(DZ[n]*18);if(DZ[n]>6)delete DZ[n];}return!I.on;}));
  let T=null;f.rura=1;X.rura([30,45,55][lat],()=>T?.wab());
  // plan Turonia: wybiera wejście (chętniej to otwarte), czasem najpierw kluczy. Trasę widać w domku i słychać w dzwonkach
  let gdzie='jad',plan=[],ost2='';
  const droga=(a,b)=>{const O={[a]:null},q=[a];for(let i=0;i<q.length;i++){if(q[i]===b)break;for(const s of POK[q[i]]?.s||[])if(!(s in O)){O[s]=q[i];q.push(s);}}const P=[];for(let n=b;n&&n!==a;n=O[n])P.unshift(n);return P;};
  const planuj=(r,g)=>{let c;const otw=I.s?'schody':'drzwi',zam=I.s?'drzwi':'schody';c=R()<[.7,.64,.66,.7,.74][g]?otw:zam;if(!f.szl){f.szl=1;c='schody';}if(ost2===c+c)c=c==='drzwi'?'schody':'drzwi';ost2=(ost2.slice(-6)===c.slice(-6)?ost2:'')+c;
   let q=r;const P=[];if(R()<[0,.3,.35,.4,.35][g]){const s=(POK[r]?.s||['sien']).filter(n=>!PRZY[n]);q=s[R()*s.length|0];P.push(q);}return P.concat(droga(q,c));};
  // jedna godzina; zwraca false, gdy gracz został złapany
  const godzina=async g=>{const n=f.nc||0,zl=()=>(f.nc||0)!==n;let r=gdzie,t=0,cz=4.5*mn,koniec=0,dom=0,hrT=g===2?7:1e9,sam=0,glo=g===3?9:1e9;const DL=[24,30,32,32,30][g]*[.85,1,1.1][lat],ruch=[6.4,5.8,5.2,4.5,4][g]*mn;mp.splice(0,3,...POK[r].p);sk=1;
   const idz=(q,cicho)=>{r=q;if(POK[q])gdzie=q;mp.splice(0,3,...(POK[q]||{p:PRZY[q]}).p);if(POK[q]&&!cicho&&!(g>2&&R()<.35))dzwon(POK[q].d);};
   if(g===(lat?1:2)&&f.szt)S.at('blow',{x:-16.7,y:8.4,z:-3.9},{vol:.8,ref:2.4,occ:0});
   let atak=null;T={wab(){if(atak&&atak.t>atak.d-1)return;if(atak){atak=null;G.fearMin=0;}plan=[];idz('hel');cz=8*mn;S.at('snort',{x:3,y:9,z:0},{vol:.8,ref:6,rate:.8});}};
   // z sieni prosto pod drzwi: goni go to, co gracz przyniósł
   if(!f.szt){atak={q:'drzwi',t:0,d:[17,13.5,11][lat]+(f.nc?2:0),k:0,w:0};r='drzwi';mp.splice(0,3,...PRZY.drzwi);bg(async()=>{await G.wait(.6);G.look(...RURA,.9);await G.line('he9',rura);if(!zl()&&!I.s&&!G.dead)G.look(-13.6,8.3,-3.7,1.1);});}
   else{ui.card(GODZ[g]);S.play('cue_zegar',{vol:.35,rate:.8});}
   if(g===1)bg(async()=>{await G.wait(3);if(zl())return;await G.line('he13',rura);await G.wait(9);for(let i=0;i<7&&!zl()&&!G.dead;i++){iz.brzek(-9.1,8.9,1.4-1.*i,{vol:.42+.05*Math.min(i,4),ref:3,wet:.7});await G.wait(i===5?1.6:.47);}});
   await G.until(dt=>{I.at=atak;if(zl())return!G.dead;if(G.dead||koniec===2)return false;t+=dt;
    // na strychu jest on: kto wchodzi po schodach podczas dyżuru, idzie mu naprzeciw
    if(p.y>9.2){koniec=2;bg(zeStrychu);return false;}
    if(t>hrT&&!atak){hrT=1e9;sam=1;plan=[];idz('bib',1);bg(async()=>{await zaDrzwiami(n);sam=0;cz=3.5;});}if(sam)return false;
    // w domku staje za figurką gracza; w pokoju nikogo nie ma
    if(plec>0){plec-=dt;if(plec<=0||!G.zdomku){plec=0;S.play('blow',{vol:.5});}}else if(g===3&&!f.plc&&!atak&&G.zdomku&&G.camF&&t>4&&(dom+=dt)>1.3){f.plc=1;plec=1.7;const a=p.yaw;S.at('oddech',{x:p.x+Math.sin(a)*.5,y:p.y+1.7,z:p.z+Math.cos(a)*.5},{vol:1.3,ref:1.6,occ:0,rate:.8});G.shock=Math.max(G.shock,.45);}
    if(t>glo&&!atak){glo=1e9;bg(()=>G.line('zo1',{pos:{x:-9.2,y:8.7,z:-4.8},ref:3}));}
    if(!atak){if(t>DL)return true;if((cz-=dt)<0){if(!plan.length)plan=planuj(r,g);const q=plan.shift();cz=ruch*(.8+.4*R());idz(q);if(PRZY[q]){atak={q,t:0,d:[7.4,6.6,6,5.4,5][g]*mn,k:0,w:0,zw:R()<[0,0,0,.35,.45][g]*(lat?1:.5)};}}return false;}
    // idzie pod drzwi albo po schodach ze strychu: kroki są coraz bliżej
    const a=atak,b=a.t;a.t+=dt;const e=cl(a.t/a.d,0,1),dr=a.q==='drzwi',at=dr?{x:-3+(-5.6)*e,y:8.2,z:-4.8}:{x:-13-6.4*e,y:14.6-4.6*e,z:-4.2+.6*e};G.fearMin=.15+.5*e;if((a.k-=dt)<0&&e<1){a.k=.62;ui.heard(Math.atan2(at.x-p.x,-(at.z-p.z))+p.yaw);S.at('hoof',at,{vol:.75+.5*e,rate:.8+R()*.12,ref:2.8,occ:0});if(R()<.4)S.at('bell',at,{vol:.3,rate:.8,ref:2.6,occ:0});}
    // zwód: w pół drogi zawraca i idzie do drugiego wejścia. Kroki cichną
    if(a.zw&&e>.62){const q2=dr?'schody':'drzwi';atak=null;G.fearMin=0;idz(dr?'sien':'strych',1);plan=droga(r,q2);cz=ruch*.55;bg(async()=>{for(let i=0;i<5&&!zl();i++){S.at('hoof',dr?{x:at.x+1.3*i,y:8.2,z:-4.8}:{x:at.x+1.2*i,y:at.y+.6*i,z:at.z},{vol:.8-.13*i,rate:.8,ref:2.8,occ:0});await G.wait(.42);}});return false;}
    if(b<a.d*.55&&a.t>=a.d*.55)S.at(dr?'rzez':'snort',at,{vol:1,rate:.9,ref:3,occ:0});
    if(e>=1){if(!a.w){a.w=1;S.at('locked',dr?{x:-9.8,y:8.8,z:-4.8}:{x:-18.4,y:8.8,z:-3.5},{vol:1.4,rate:.75,ref:2.6,occ:0});if(!dr)bg(()=>zaKrata(n));}const w=a.t-a.d,ok=dr?I.s===1&&I.a>.7:I.s===0&&I.a<.3&&H(p.x+19.6,p.z+3.5)>1.2;if(dr)W.D.tow.open=.012*Math.abs(Math.sin(w*31));else I.tk=.05*Math.sin(w*34)*(w<1.7?1:0);if((a.s=(a.s||0)-dt)<0){a.s=.36;const o=dr?{x:-9.8,y:8.8,z:-4.8}:{x:-18.4,y:8.9,z:-3.5};S.at('stuk',o,{vol:.9,rate:.6+.1*R(),ref:3,occ:0});S.at('drap',o,{vol:1,rate:.85+.2*R(),ref:2.4,occ:0});}
     if(w>1.7){W.D.tow.open=0;I.tk=0;atak=null;G.fearMin=0;if(ok){S.at('thud',at,{vol:1.4,ref:3.4,occ:0});S.at('roar',at,{vol:.8,ref:3.6,rate:.85});G.shake=Math.max(G.shake,.4);G.shock=Math.max(G.shock,.3);idz(dr?'sien':'bib',1);cz=ruch*[1.1,1,.9,.7,.6][g]*(.9+.3*R());if(!f.szt){f.szt=1;ui.card(GODZ[0]);S.play('cue_zegar',{vol:.35,rate:.8});t=0;G.save(3);}}else{koniec=2;bg(()=>wchodzi(dr));}}}
    return false;});
   G.fearMin=0;T=null;W.D.tow.open=W.D.tow.open>.5?0:W.D.tow.open;I.tk=0;if(zl()){A.kill();W.shut('tow',1,true);W.D.tow.lock=1;await G.wait(1.5);return false;}return true;};
  // staje za kratą i nasłuchuje przez pręty
  const zaKrata=async n=>{const x=-19.0,z=-3.5;if(A.turon||I.s)return;const Q=await A.spawn(x,z,7.62,[[x,z]],{calm:true,mute:1,sp:0});Q.mode='go';Q.go=[x,z,0];Q.y=7.62;Q.ry=PI/2;const c=Q.c;c.low=.18;let t=0;S.at('snort',{x,y:9.3,z},{vol:1.2,ref:2.6,occ:0});await G.until(dt=>{t+=dt;Q.x=x;Q.z=z;Q.y=7.62;Q.ry=PI/2;c.ty=cl(wr(Math.atan2(p.x-x,p.z-z)-Q.ry),-1.1,1.1);c.rl=.18*Math.sin(t*1.3);c.jh=t>.7&&t<1.5?.8:0;return t>2.5||(f.nc||0)!==n||I.s===1&&t>1.7;});if(A.turon===Q)A.kill();};
  const zeStrychu=async()=>{A.kill();G.camF=null;G.lockMove=99;S.play('cue_spot',{vol:1});const a=Math.atan2(-(p.z+3.5),p.x+19.6),b=p.y>13?a:a-1.15,r=p.y>13?0:.75,x=r?-19.6+r*Math.cos(b):p.x+1.5,z=r?-3.5-r*Math.sin(b):p.z+.2,y=p.y+(r?.75:0);G.look(x,y+1.5,z,.7);for(let i=0;i<4;i++){S.at('hoof',{x:x+.9-.3*i,y:y+1.8-.5*i,z},{vol:1+.1*i,rate:.75,ref:3,occ:0});await G.wait(.24);}
   const Q=await A.spawn(x,z,y,[[x,z]],{calm:true,mute:1,sp:0});Q.y=y;Q.ry=Math.atan2(p.x-x,p.z-z);A.grace=0;G.lockMove=0;G.caught('turon',Q.c);};
  // nikt go nie zatrzymał
  const wchodzi=async dr=>{A.kill();const q=dr?[-8.5,-4.8]:[-18.2,-3.5];S.play('cue_spot',{vol:1});if(dr){W.D.tow.lock=0;W.D.tow.slam=1;W.open('tow');}G.camF=null;G.lockMove=0;const Q=await A.spawn(q[0],q[1],7.6,[q,[-13,-4.8]]);A.grace=0;A.spot(Q,'blisko',1);let t=0;const n=f.nc||0;await G.until(dt=>{t+=dt;if(!Q.hot&&t>1.5&&Q.mode!=='bite'&&Q.mode!=='rwie')A.spot(Q,'blisko',1);if(t>9&&!G.dead){A.grace=0;G.caught('turon',Q.c);return true;}return G.dead||(f.nc||0)!==n;});};
  // Hrabia pod drzwiami: patrzy przez płomień lampy. Nic nie mówi; komu lampa świeci, temu sam przestawia dźwignię
  const zaDrzwiami=async n=>{S.music('walc',{vol:.16,fade:2});for(const d of['dy0','dy1','dy2','dy5','dy6','dy7']){dzwon(d,.35);await G.wait(.22);}const g={x:-10.35,y:7.66,z:-4.8,R:7,k:0,c:[1,.62,.27],st:1},hr=U.uHr.value;let e=0,cz=1;bg(()=>G.until(dt=>{e+=((cz?1:0)-e)*Math.min(1,dt*1.3);g.k=2.6*e*(1+.05*Math.sin(G.t*5));if(e>.02)G.ghost=g;hr.set(-10.2,8.6,-4.8,e);if(!cz&&e<.03){if(G.ghost===g)G.ghost=null;hr.w=0;return true;}return false;}));
   G.look(-10,8.2,-4.8,1.1);G.fearMin=.4;let t=0,s=0;await G.until(dt=>{t+=dt;if(L.up&&t>1.8)s+=dt;return t>5.2||s>.9;});
   if(s>.9){U.uShake.value=1;if(L.up){L.up=false;S.play('blow',{vol:1});}L.q=.08;L.lock=3;S.play('cue_reveal',{vol:.7});await G.wait(.5);iz.dzwignia(I.s?0:1);}else L.q=1;
   cz=0;G.fearMin=0;S.music('groza',{vol:.18,fade:3});await G.wait(1.2);};
  for(;;){if(await godzina(f.godz)){f.godz++;if(f.godz>=5)break;G.save(3);await G.wait(1.6);}}}
 // ---------- Rano ----------
 async function rano(fresh){const f=G.f;X.doors([]);if(fresh){ui.veil(1,0);await G.place(...LOZKO,['tow']);ui.veil(0,1.4);}else await W.need('tow');G.quiet=1;G.nowaltz=1;G.crowd=0;L.up=false;L.have=false;ui.play(1);iz.otworz(0);S.music(null,{fade:3});await G.wait(1.4);S.play('kur',{vol:.6,wet:.7});await G.wait(1.);bg(()=>G.line('he14',rura));
  X.zk.push(()=>{G.day=0;S.stop('ptaki');});let d=0;await G.until(dt=>{d=Math.min(1,d+dt/5);G.day=d;return d>=1;});S.loop('ptaki','ptaki',{vol:.32,bus:'amb'});await G.wait(4.5);
  // ptaki milkną w pół taktu i ktoś wsuwa gazetę przez szparę pod drzwiami. Bez muzyki
  S.stop('ptaki',.25);await G.wait(1.6);
  S.at('stuk',{x:-9.9,y:8.8,z:-4.8},{vol:.7,ref:3,occ:0});await G.wait(.7);S.at('kartka',{x:-10.4,y:7.7,z:-4.8},{vol:1,ref:3,occ:0});X.grz('gazeta33');G.look(-10.6,7.7,-4.8,1.1);
  let ok=0;const s=X.kartka('gazeta33',-10.75,7.612,-4.75,{w:.34,h:.47,rx:-PI/2,ry:0,rz:PI/2-.35,l:'Weź gazetę',r:2.2,cos:.3,bierz:1,blysk:{},cb:()=>{ok=1;}});X.cel=()=>({t:'Pod drzwiami leży gazeta.',p:[-10.75,7.6,-4.75]});await G.until(()=>ok);X.cel=null;X.grz('dzwoneczek');await G.wait(1.2);S.play('brzek',{vol:.55});await G.wait(1);await X.note('dzwoneczek');await G.wait(1);ui.veil(1,2.4);S.music(null,{fade:3});await G.wait(2.6);
  store.set('noc1',Math.max(store.get('noc1',0),1+f.lat));store.del('save');store.set('maska',0);
  await ui.end('Niedziela minęła','Zegar stoi. Do wtorku zostały dwie noce.',f.lat?`Świece, które jeszcze się palą: ${f.zyc} z 3. Poniedziałek i wtorek dopiero powstają.`:'Poniedziałek i wtorek dopiero powstają.');return'title';}
 return[straz,rano];}
