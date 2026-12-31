// Wnętrze zegara: wieża nad strychem. Klucz pasuje do mechanizmu, zegar robi cztery tyknięcia, a w każdym na mgnienie wraca rok 1914.
// Przy czwartym widać, kto go zatrzymał. Na tabliczce zostaje podpis tą samą ręką, co w księdze najmu.
// Potem jedynymi drzwiami wchodzi Hrabia. Idzie do światła lampy, do biegu i do tego, kto jest o krok; kto idzie po ciemku, może go obejść dookoła kół.
// Flagi: mech zegar był nakręcony, pdp napis przeczytany, uch gracz wrócił do pracowni.
import {S} from './audio.js';
import {ui} from './ui.js';
import {ply,fo,reka,zakretas} from './rzeczy.js';
import {poza} from './imie.js';
const R=Math.random,PI=Math.PI,PF=21.4,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
const KOLA={g0:1,g1:-.78/.30,g2:-.78/.36,g3:-.78/.52,g4:.78/.42},OS=[-.1,PF+1.7,5.85],TAB=[-.1,PF+1.20,5.685];
// którędy chodzi Hrabia: dookoła kół, schodami w dół i przez strych aż do kręconych schodów
const WZ={r0:[1.2,4.35,PF],r1:[-.3,4.3,PF],r2:[-1.9,4.35,PF],r3:[-1.95,6.2,PF],r4:[-1.9,8.0,PF],r5:[-.3,8.05,PF],r6:[1.2,8.0,PF],r7:[1.2,6.2,PF],s0:[2.35,4.25,PF],s1:[2.35,6.2,20.2],s2:[2.35,8.5,19],s3:[0,8.55,17.8],s4:[-2.35,8.5,16.6],s5:[-2.35,6.2,15.4],s6:[-2.35,4.1,14.2],s7:[-2.3,2.0,14.2],t0:[-4.6,.3,14.2],t1:[-10.6,.35,14.2],t2:[-16.8,.4,14.2],t3:[-17.2,-1.8,14.2],t4:[-17.8,-3.2,14.2]};
const LACZ={};{const E=[['r0','r1'],['r1','r2'],['r2','r3'],['r3','r4'],['r4','r5'],['r5','r6'],['r6','r7'],['r7','r0'],['r0','s0']],C=['s0','s1','s2','s3','s4','s5','s6','s7','t0','t1','t2','t3','t4'];for(let i=1;i<C.length;i++)E.push([C[i-1],C[i]]);for(const[a,b]of E){(LACZ[a]=LACZ[a]||[]).push(b);(LACZ[b]=LACZ[b]||[]).push(a);}}
const odl=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);
const trasa=(a,b)=>{const D={[a]:0},P={},O=new Set([a]);while(O.size){let n=null;for(const q of O)if(n===null||D[q]<D[n])n=q;O.delete(n);if(n===b)break;for(const m of LACZ[n]){const d=D[n]+odl(WZ[n],WZ[m]);if(d<(D[m]??1e9)){D[m]=d;P[m]=n;O.add(m);}}}const L=[];for(let n=b;n;n=P[n])L.unshift(n);return L;};
const blisko=(x,z,y)=>{let b=null,bd=1e9;for(const n in WZ){const q=WZ[n],d=Math.hypot(q[0]-x,q[1]-z,(q[2]-y)*1.8);if(d<bd){bd=d;b=n;}}return b;};
// mosiężna tabliczka na ramie; st: czy jest już na niej podpis
const tabliczka=async st=>{await fo('90px Caveat');const W=1024,H=420,[c,x]=ply(W,H),g=x.createLinearGradient(0,0,W,H);g.addColorStop(0,'#9c7a3c');g.addColorStop(.45,'#c39c54');g.addColorStop(.6,'#a9843f');g.addColorStop(1,'#7c5e2b');x.fillStyle=g;x.fillRect(0,0,W,H);x.globalAlpha=.10;for(let i=0;i<260;i++){x.fillStyle=i%2?'#fff2c8':'#2a1c08';x.fillRect(R()*W,R()*H,30+R()*240,1);}x.globalAlpha=1;
 x.strokeStyle='#4a3512';x.lineWidth=5;x.strokeRect(22,22,W-44,H-44);x.strokeStyle='rgba(255,236,180,.45)';x.lineWidth=2;x.strokeRect(27,27,W-54,H-54);for(const[a,b]of[[52,52],[W-52,52],[52,H-52],[W-52,H-52]]){x.fillStyle='#3a2a10';x.beginPath();x.arc(a,b,13,0,7);x.fill();x.strokeStyle='#d8b56a';x.lineWidth=3;x.beginPath();x.moveTo(a-8,b-6);x.lineTo(a+8,b+6);x.stroke();}
 // wydrapane: ciemny rowek i jasna krawędź
 if(st)for(const[d,k,al]of[[0,'#1d1204',1],[2.5,'#ffe7ac',.8]]){reka(x,'Zatrzymane 24 II 1914, 23:57.',88+d,176+d,76,{l:1,k,a:-.012,s:5,al});const w=reka(x,'Fredro',470+d,316+d,128,{l:1,k,a:-.03,s:3,al});zakretas(x,470+d,316+d,w,k,al);}return c;};
export function wieza(X,D_,I){const{G,W,A,L,p,H,cl,sst,bg,iz}=X,f=G.f,lat=f.lat,E=X.eq,q={};let tr=0,trg=0,wh=0,kl=null,fi=0,kat=0,gra=0,h=null,goni=0,wlozony=0,obr=0;
 const ob=n=>W.Z.tow?.objs?.[n],mechS=(n,o={})=>S.at(n,{x:OS[0],y:OS[1],z:OS[2]},{ref:3.4,occ:0,...o});
 // koła i wahadło: kat to obrót największego koła, wh wychylenie wahadła
 bg(()=>G.until(dt=>{if(!W.Z.tow)return false;kat+=(trg-kat)*Math.min(1,dt*(tr||9));for(const n in KOLA){const o=ob(n);if(o)o.rotation.z=kat*KOLA[n]+(n==='g1'?.11:n==='g2'?.09:0);}const w=ob('pend');if(w)w.rotation.z=wh*Math.sin(G.t*PI);if(kl){kl.rotation.set(-PI/2,fi,0,'XYZ');}return false;}));
 X.przy('tow',()=>{let ok=1;X.zap(()=>{ok=0;kl=null;});
  bg(async()=>{const c=await tabliczka(f.mech);if(ok)X.plansza(c,...TAB,.52,.213,{ry:PI,N:[.22,.212,.196],T:[1,1,1],pN:[1,.42,.35,0],pT:[1,.25,.5,0]});});
  if(f.mech){if(!f.pdp)G.on('Obejrzyj napis',...TAB,2.2,()=>bg(napis),{cos:.5,lit:1,if:()=>!gra&&!G.camF&&!(G.lockMove>0)});return;}
  if(wlozony)kl=X.prop('knak',OS[0],OS[1],5.55,0,0,0,1.25);
  G.on(()=>wlozony?'Przekręć klucz':'Włóż klucz',OS[0],OS[1],5.6,2.1,()=>bg(klucz),{cos:.5,w:1.3,if:()=>!gra&&(wlozony||E.ma('knak'))&&!G.camF&&!(G.lockMove>0)&&!G.scena&&!A.turon?.hot});});
 const klucz=async()=>{gra=1;try{if(!wlozony){wlozony=1;fi=0;mechS('klucz',{vol:1});kl=X.prop('knak',OS[0],OS[1],5.30,0,0,0,1.25);let t=0;await G.until(dt=>{t+=dt;if(kl)kl.position.z=5.30+.25*sst(0,.5,t);return t>.6;});return;}
   // sprężyna napina się coraz ciężej
   const a=fi,b=a-2*PI/3*2,d=.9+.25*obr;let t=0,k=0;await G.until(dt=>{t+=dt;const e=sst(0,d,t);fi=a+(b-a)*e;if(e*6>k){k++;mechS('zabek',{vol:.8,rate:1.15-.08*obr+.06*R()});trg-=.012;}return t>d;});obr++;if(obr===2)mechS('skrzyp',{vol:.8,rate:.6});if(obr>=3){G.scena=1;await rusza();}}finally{gra=0;}};
 // ---------- cztery tyknięcia ----------
 const rusza=async()=>{G.lockMove=99;A.kill();G.quiet=1;S.music(null,{fade:1});let ja=null;const n=G.who==='t'?'vol4':'vol1';
  const s_=p.x<-.3?1:-1,W4=s_>0?[1.22,5.10]:[-1.44,5.10],W3=s_>0?[1.24,6.95]:[-1.62,6.95],wczesniej=I.dodaj(n,2,-1.9,PF,8.05,2.4).then(a=>{ja=a;a.vis=false;return a;});
  await G.wait(.5);G.look(-.1,PF+1.62,5.85,.8);mechS('zebatki',{vol:1,rate:.55});wh=.02;await wczesniej;await G.wait(.9);
  const st=(x,z,ry,L_,kosc)=>{ja.at(x,PF,z,ry,W.Z.tow);if(L_)ja.L=L_;if(kosc)poza(ja,kosc);ja.licz?.();ja.vis=true;ja.light?.();};
  // błysk: na chwilę wraca tamta noc
  const blysk=async(s,fn)=>{mechS('zabek',{vol:1.9,rate:.5,wet:1});S.at('zabek',{x:0,y:16,z:6.2},{vol:1.4,rate:.42,ref:6,occ:0,wet:1});trg-=.21;tr=14;wh=Math.min(.16,wh+.05);fn?.();G.setFull(true);G.shake=Math.max(G.shake,.12);await G.wait(s);if(!G.dead)G.setFull(false);ja.vis=false;};
  try{await blysk(.22);await G.wait(.78);
   await blysk(.26,()=>st(.62*s_-.1,7.85,PI,[0,.05,0]));G.look(W3[0],PF+1.5,W3[1],.55);await G.wait(.72);
   await blysk(.28,()=>st(...W3,Math.atan2(-.1-W3[0],4.2-W3[1]),[0,.12,0]));G.look(W4[0],PF+1.56,W4[1],.5);await G.wait(.66);
   const u={x:W4[0],z:W4[1]},pr=Math.atan2(p.x-u.x,p.z-u.z),bo=Math.atan2(-.1+.72*s_-u.x,6.0-u.z);mechS('zabek',{vol:1.9,rate:.5,wet:1});trg-=.10;st(u.x,u.z,bo,[cl(wr(pr-bo),-1.2,1.2),.05,.12],[[6,-.10,-.30,.95],[7,.10,.02,1],[8,.05,.0,1]]);G.setFull(true);await G.wait(.42);
   tr=60;wh=0;mechS('trzask',{vol:1.5,rate:.62});mechS('chrup',{vol:1.3,rate:.6});G.shock=1;G.shake=.55;navigator.vibrate?.([90,40,200]);await G.wait(.5);
   G.setFull(false);S.at('cue_zegar',{x:0,y:24.5,z:6.2},{vol:1,rate:.5,ref:8,occ:0,wet:1});L.lock=1.4;
   // klucz odskakuje i zostaje w dłoni
   if(kl){X.drop(kl);kl=null;}S.play('brzdek',{vol:.8,rate:.9});}
  finally{if(ja)G.rm(ja);tr=0;wh=0;if(!G.dead){f.mech=1;X.zapis();}}
  await G.wait(1.5);if(G.dead)return;X.odnow('tow');G.look(...TAB,1.1);G.lockMove=0;G.quiet=0;
  // przychodzi, kiedy gracz przeczyta napis, odejdzie albo za długo stoi
  let t=0;bg(async()=>{await G.until(dt=>(t+=dt)>16&&!gra||f.pdp&&!gra||H(p.x-TAB[0],p.z-TAB[2])>3.3||p.y<PF-.5||G.dead);if(!G.dead)bg(przychodzi);});};
 // napis czyta się z bliska: lampa stoi tuż przy tabliczce
 const napis=async()=>{gra=1;G.lockMove=99;f.pdp=1;const c0=G.cam.position.clone(),y0=p.yaw,p0=p.pitch,dy=wr(PI-y0),far=G.port?.82:.46;let a=0,z=0;S.play('oddech',{vol:.5,rate:.9});
  const F=G.camF=c=>{const e=a*a*(3-2*a);c.position.set(c0.x+(TAB[0]-c0.x)*e,c0.y+(TAB[1]+.02-c0.y)*e,c0.z+(TAB[2]-far-c0.z)*e);c.rotation.set(p0*(1-e),y0+dy*e,.012*Math.sin(G.t*.9)*e,'YXZ');};
  try{await G.until(dt=>{z+=dt;a=z<3.6?Math.min(1,a+dt*1.7):Math.max(0,a-dt*2.2);return z>3.6&&a<=0||G.dead;});}finally{if(G.camF===F)G.camF=null;G.lockMove=0;gra=0;p.yaw=y0+dy;p.pitch=-.12;}
  ui.keep('Wnętrze zegara','<p>„Zatrzymane 24 II 1914, 23:57. Fredro.”</p>','');X.odnow('tow');X.zapis();};
 // ---------- Hrabia w jedynych drzwiach ----------
 const VG=[[1.25,.75],[1.5,.95],[1.7,1.05]][lat];
 const przychodzi=async()=>{if(goni||f.uch)return;goni=1;G.scena=1;h=D_.jestHr();if(!h){await G.until(()=>D_.jestHr()||f.uch||G.dead);h=D_.jestHr();if(!h||G.dead){goni=0;G.scena=0;return;}}D_.hz();
  const at={x:-2.3,y:15.6,z:3.15};S.at('skrzyp',at,{vol:1.6,rate:.7,ref:6,occ:0});W.open('att',false,{x:-2.3,z:2});await G.wait(1.1);S.at('door',at,{vol:1.2,rate:.7,ref:6,occ:0});S.music('walc',{vol:.22,fade:3});if(p.y>PF-1)G.look(2.35,PF-.55,6.4,1.);
  const o=h.o.position;o.set(-2.3,14.2,2.6);h.a.o.rotation.y=0;h.a.at?.(o.x,o.y,o.z,0,W.Z.tow);h.a.vis=true;h.v=1.1;h.k=0;h.do=34;G.hr=h;let n='s6',L_=['s6'],cel=null,wie=0,szu=0,sd=0,kier=1,zk=0,hs=0,sk=2,zwl=0;const wez=()=>blisko(p.x,p.z,p.y);
  // co wie o graczu: światło lampy, bieg, krok od niego
  const czuje=d=>L.up&&L.r>1&&d<16||d<(p.cr?1.7:2.4)&&Math.abs(o.y-p.y)<1.6||p.sp>3.3&&d<9.5;
  await G.until(dt=>{if(G.dead||f.uch||goni!==1)return true;const dx=p.x-o.x,dz=p.z-o.z,d=H(dx,dz),dy=Math.abs(p.y-o.y);h.do=o.y>PF-1.5?12:o.y>14.8?16:20;
   if(czuje(d+dy*1.2)){wie=4.5;cel=wez();szu=0;}else wie=Math.max(0,wie-dt);
   // na dole zawsze idzie za graczem: ze strychu jest tylko jedna droga
   if(p.y<PF-.9&&o.y>p.y-1){cel=wez();wie=Math.max(wie,.5);}
   // kiedy nikt na niego nie patrzy, jest nagle bliżej: światło nie zostaje w tyle
   if(p.y<PF-3&&wie>0&&(sk-=dt)<0&&!A.seen({x:o.x,y:o.y,z:o.z})){const Q=trasa(n,wez()),m=[8,6.6,5.8][lat];let i=0;while(i<Q.length-2&&dl(Q.slice(i+1))>m)i++;if(i>0&&H(WZ[Q[i]][0]-p.x,WZ[Q[i]][1]-p.z)+Math.abs(WZ[Q[i]][2]-p.y)>m*.62&&!A.seen({x:WZ[Q[i]][0],y:WZ[Q[i]][2],z:WZ[Q[i]][1]})){sk=1.6;n=Q[i];L_=Q.slice(i+1);o.set(WZ[n][0],WZ[n][2],WZ[n][1]);S.at('silk',{x:o.x,y:o.y+1,z:o.z},{vol:1.3,ref:4,occ:0,rate:.6});return false;}sk=.3;}
   const v=wie>0?VG[0]*(o.y<PF-.6||p.y<PF-.9?1.25:1):o.y<PF-.4?VG[0]:VG[1];
   let tx,tz;if(d<1.9&&dy<1.1&&wie>0&&W.los(o.x,o.z,p.x,p.z,o.y+1.4,2)){tx=p.x;tz=p.z;n=blisko(o.x,o.z,o.y);L_=[];}
   else{if(!L_.length){if(szu>0){szu-=dt;h.zwroc(o.x+Math.sin(G.t*.9),o.z+Math.cos(G.t*.9),Math.min(1,dt*1.4));return kont(dt,d,dy);}
      const g=cel&&cel!==n?cel:null;if(g){L_=trasa(n,g).slice(1);if(wie<=0)cel=null;}else{cel=null;if(o.y<PF-.4)L_=trasa(n,'r1').slice(1);else{if(R()<.2)szu=.9+R();if(R()<.07)kier=-kier;const K=['r0','r1','r2','r3','r4','r5','r6','r7'],i=K.indexOf(n);L_=[i<0?'r0':K[(i+kier+8)%8]];}}
     }else if(wie>0&&cel&&L_[L_.length-1]!==cel){const m=L_[0],q1=trasa(m,cel),q2=trasa(n,cel);L_=q2.length>1&&q2[1]!==m&&dl(q2)+.9<dl(q1)+odl(WZ[m],[o.x,o.z,o.y])?q2:q1;}
     if(!L_.length)return kont(dt,d,dy);[tx,tz]=WZ[L_[0]];}
   // zamknięte drzwi zatrzymują go na chwilę
   if(n==='s6'&&L_[0]==='s7'&&W.D.att.to===0){if(!zwl)S.at('locked',{x:-2.3,y:15.4,z:3.15},{vol:1.1,rate:.7,ref:4,occ:0});if((zwl+=dt)<2.4)return kont(dt,d,dy);zwl=0;W.D.att.slam=1;W.open('att',false,{x:-2.3,z:4});}
   const ax=tx-o.x,az=tz-o.z,e=H(ax,az),s=Math.min(e,v*dt);if(e<.08){if(L_.length)n=L_.shift();}else{o.x+=ax/e*s;o.z+=az/e*s;h.a.o.rotation.y+=wr(Math.atan2(ax,az)-h.a.o.rotation.y)*Math.min(1,dt*(wie>0?4:2.6));}
   const g=W.ground(o.x,o.z,o.y+.25,2,.9,1);if(g>-50)o.y+=(g-o.y)*Math.min(1,dt*7);if((sd+=s)>1.5){sd=0;S.at('silk',{x:o.x,y:o.y+.5,z:o.z},{vol:.9,ref:3.2,rate:.72+.12*R(),occ:0});}
   return kont(dt,d,dy);});
  function dl(L){let s=0;for(let i=1;i<L.length;i++)s+=odl(WZ[L[i-1]],WZ[L[i]]);return s;}
  // koła ruszają wstecz, a ich cienie chodzą po ścianach
  function kont(dt,d,dy){trg+=dt*.34;wh=.05;if((zk-=dt)<0){zk=2.6;mechS('zebatki',{vol:.5,rate:.5,ref:4});}G.fearMin=cl(.85-(d+dy)*.075,.12,.85);if(L.up)L.q=Math.max(0,L.q-dt*.03);if((hs-=dt)<0){hs=cl((d+dy)*.16,.45,1.5);S.play('thud',{vol:cl(.5-(d+dy)*.05,.05,.4),rate:.55});}
   if(d<1.02&&dy<1.2&&!G.dead&&!(A.grace>0)){G.fearMin=0;G.caught('count',h.a);if(G.dead)return true;}return false;}
  G.fearMin=0;wh=0;h.v=1.4;h.do=0;await G.wait(f.uch?1.2:.4);D_.hz();G.scena=0;goni=0;if(!G.dead)S.music('groza',{vol:.24,fade:4});};
 // powrót do pracowni kończy ucieczkę: także po złapaniu i po wczytaniu gry
 bg(()=>G.until(()=>{if(!f.mech||!iz.wPrac()||G.dead||G.loading||gra)return false;f.uch=1;X.zapis();return true;}));
 q.stan=()=>({gra,goni,obr,wlozony,kat:+kat.toFixed(2),h:h&&goni?[h.o.position.x,h.o.position.y,h.o.position.z].map(v=>+v.toFixed(2)):null});q.przychodzi=()=>bg(przychodzi);return X.wz=q;}
