// Rozdziały 3 (wskazówka) i 4 (serce)
import * as THREE from 'three';
import {S} from './audio.js';
import {ui,touch} from './ui.js';
import {U} from './gl.js';
import {galeria} from './luneta.js';
import {loadChar,Turon} from './chars.js';
const V3=THREE.Vector3;
export async function east(X){const {G,W,A,L,p,H,PI,bg}=X;X.doors(['nurs','nb','din'],['pan','mir']);await W.need('nurs');if(X.fresh){await G.place(10.9,7.6,4,PI/2,['nurs','hall']);}
 S.waltz();G.setFull(false);L.have=true;ui.veil(0,1);ui.play(1);ui.card('Wskazówka');X.cp(10.9,7.6,4,PI/2);S.music('groza',{vol:.3,fade:4});
 X.look('Weź kartkę z dziennika','hrabina',15.8,8.45,-1.6,1.7,{cos:.4});
 X.guests([['vol1',-3.1,4.6],['dom1',3.4,4.9],['vol4',-4.6,1.2],['vol3',4.3,-.6]],{act:true,stop:1.9,range:0});
 X.sheet('swiatlo',9.375,3.05,5.42,-PI/2);
 G.guide('Wskazówka jest w oranżerii. Idź przez jadalnię',[[8.4,3.6,7.6],[8.3,-4.7,7.6],[0,-4.6,4.6],[0,3.3,1.6],[9.4,4,1.6],[11,3.6,1.6]]);
 await G.until(()=>p.y<3&&p.x>10.4);
 // ---------- jadalnia ----------
 A.clear();X.cp(10.7,1.6,3.6,-PI/2);const tb=await X.guests([['vol1',12.4,1.95,1.6,0],['dom2',14.6,1.95,1.6,0],['vol3',16.8,1.95,1.6,0],['vol2',18.7,2.0,1.6,0],['vol4',12.9,6.2,1.6,PI],['dom1',15.0,6.2,1.6,PI],['vol2',17.1,6.2,1.6,PI],['vol3',19.3,6.2,1.6,PI]],{range:0,sp:.9});
 X.tb=tb;X.look('Weź karteczkę','wizytowki',15.6,2.6,4.9,2.3,{lit:1,cos:.45,a:[G.who]});
 G.guide('Znajdź przejście do kuchni',[[19.6,.4],[19.6,-1.6]]);
 G.on('Otwórz drzwi',21.75,2.6,5.72,1.8,()=>{S.at('locked',{x:21.9,y:2.6,z:5.72},{vol:.8});ui.tip('Zamknięte od drugiej strony. Ktoś tam chodzi.',4);S.at('kroki',{x:24.5,y:1.7,z:5.4},{vol:.5,ref:3,muf:.5});},{if:()=>W.D.mir.to===0&&G.ch===3&&p.x<22});
 const pd=G.on(()=>L.r>1||G.full?'Otwórz drzwi':'Zaryglowane',19.6,2.6,-.7,1.9,()=>{if(L.r>1||G.full){G.off(pd);W.D.pan.lock=0;S.at('door',{x:19.6,y:2.8,z:-.9},{vol:.9});W.open('pan');}else{S.at('locked',{x:19.6,y:2.6,z:-.9},{vol:.9});ui.tip('Dziś są zaryglowane. W świetle latarni wciąż otwarte.',5);}},{if:()=>W.D.pan.to===0});
 await G.until(()=>X.krz||p.x>11.9||L.up);await G.wait(X.krz?1.5:.8);bg(()=>G.line('h6',{pos:[20.6,3.2,4.1],ref:5}));await G.until(()=>p.x>13.4||W.D.pan.to===1);X.snuff(.55);G.shock=.35;S.play('cue_reveal',{vol:.7});for(const m of tb)m.act=true;ui.tip('Po ciemku goście łapią. W świetle latarni zastygają.',7);
 await G.until(()=>p.z<-1.4);W.shut('pan',2);A.clear();W.D.pan.slam=1;S.at('trzask',{x:19.6,y:2.8,z:-.9},{vol:.55,rate:1.3});X.cp(18.7,1.6,-3.1,PI/2,1);X.zegar(null);X.rz.auto=1;bg(async()=>{await W.need('kit');if(p.y>.2)X.zegar([10.7,-2.6,-2.9,PI]);});await G.wait(.8);W.D.pan.slam=0;
 // ---------- kuchnia ----------
 G.guide('Zejdź do kuchni',[[16.8,-3.05,1.6],[11.3,-3.05,-2.6]]);W.need('kit');X.sheet('kuchnia',10.035,-1.15,-3.05,PI/2);
 await G.until(()=>p.x<14.8&&p.y<.4);const T=await A.spawn(18.9,-6.6,-2.6,[[18.9,-6.6,1.6],[18.5,-.7,.4],[19.0,2.6,1.3],[15.4,2.6,.5],[11.5,2.6,1.6],[11.5,6.0,.6],[15.2,5.7,1.],[18.7,5.4,.6],[18.9,-.4,.3]],{see:11,run:2.95});X.rz.put(13.62,-1.74,3.72,1.12);X.rz.put(30.17,-2.10,-2.86,1.12);
 await G.until(()=>p.y<-1.9);bg(()=>G.line('hel12',{fx:'tuba',pos:[10.6,-.6,-1.2],ref:2.2}));X.cp(10.7,-2.6,-2.9,PI,G.zeg&&G.zeg.y<-2);bg(async()=>{await G.wait(6.5);ui.tip('Ucho obok latarni pokazuje, jak daleko niosą się kroki.',7);});
 G.guide('Korytarz jest za kuchnią',[[10.7,-1.4],[13.6,-.6],[18.6,-1.2],[18.4,-4.6],[22.6,-4.7]]);let cr=0;G.oncrunch=()=>{if(!cr++)ui.tip(touch?'Strzałka w dół: kucnij i idź cicho.':'C: kucnij i idź cicho.',5);};
 await G.until(()=>p.x>22.3&&p.y<-1);G.oncrunch=null;X.cp(23.2,-2.6,-4.7,-PI/2);X.look('Obejrzyj metkę','kurtki',36.2,-.9,-8.2,2.6,{cos:.35,a:()=>[G.who]});W.D.kor.lock=0;G.guide('Idź korytarzem do końca',[[30,-4.7],[42.4,-4.7],[49.6,-4.7,1.6]]);
 // idzie za graczem korytarzem; po złapaniu wraca dopiero, kiedy gracz znowu ruszy dalej
 const wejdz=async()=>{await G.until(()=>p.x>26.5&&!G.dead&&A.grace<=0);if(A.turon!==T)return;T.off=false;S.at('skrzyp',{x:21.6,y:-1,z:-4.7},{vol:1,ref:3});Object.assign(T,{x:20.2,z:-4.7,y:-2.6,i:0,mode:'walk',t:0,F:null});};
 await wejdz();Object.assign(T,{sx:20.2,sz:-4.7,sy:-2.6,path:[[23,-4.7,.1],[31,-4.7,1.2],[41.6,-4.7,2.4],[24,-4.7,2]],sp:1.5});T.onreset=()=>{T.off=true;bg(wejdz);};
 await G.until(()=>p.y>.6&&p.x>43);X.rz.auto=0;A.kill();W.shut('kor',1);W.D.kor.slam=1;S.at('trzask',{x:43,y:-1.4,z:-4.7},{vol:.7,ref:4});G.ontspot=null;
 // ---------- oranżeria ----------
 await G.until(()=>p.y>1.4);X.cp(49.9,1.6,-4.7,PI);ui.card('Oranżeria');const og=await X.guests([['vol2',56.4,.9,1.6,-1.2],['dom1',55.2,6.9,1.6,-2.3],['vol1',51.2,8.4,1.6,PI],['vol3',46.3,6.6,1.6,1.9],['dom2',46.3,-.9,1.6,.9],['vol4',51.0,-2.3,1.6,0]],{range:0,sp:.92,foot:'silk'});
 const hd=X.prop('hand1',51.05,3.2,3.4,.5,.2,-.25,.62),gl=X.spark(51.05,3.55,3.4,.16);G.guide('Wskazówka leży na wyspie',[[55.9,-.4],[56.4,3],[51.6,3]]);
 bg(async()=>{await G.until(()=>H(p.x-54,p.z-3)<3.2);if(!L.up)ui.tip('Mostek był tu dawniej.',4);});
 await G.use('Weź wskazówkę',51.05,3.1,3.4,1.7,{cos:.15,ry:2.2});X.drop(hd);X.unspark(gl);S.play('bell',{vol:.9,rate:.5});S.play('cue_odkryc',{vol:.8});G.goal('');await G.wait(.6);await G.line('h7',{pos:[44,3.4,-3],ref:6});X.snuff(.6);G.shock=.4;S.play('cue_reveal',{vol:.8});for(const m of og)m.act=true;W.D.ora.lock=0;W.need('mir');X.cp(51.6,2.22,3.,-PI/2);
 G.guide('Wyjdź przez Galerię Luster',[[56.3,3],[54.4,7.6],[50.8,8.2],[46.6,7.4],[43.4,5.7],[41.2,5.7]]);
 await G.until(()=>W.cur==='mir'&&p.x<41.);
 // ---------- galeria luster ----------
 W.D.ora.slam=1;W.shut('ora',1);S.at('trzask',{x:41.7,y:3,z:5.7},{vol:.8,ref:4});A.clear();X.cp(40.4,1.6,5.7,PI/2);ui.card('Galeria Luster');G.goal('');S.music(null,{fade:2});G.quiet=1;
 const z=await G.act('zosia',p.x,1.6,p.z-.55,-PI/2,'walk',2),J=await loadChar('turon'),t=new Turon(J);await t.m.p;t.at(44,1.6,5.6,-PI/2,W.Z.mir);G.sc.add(t.o);G.actors.push(t);t.vis=false;z.vis=false;const M=G.mir={only:[z]};let bk=0,br=0,q=0;
 z.tick=dt=>{const o=z.o.position;const g=p.sp>.35;z.play(g?'walk':'look',.25,g?Math.max(.8,p.sp/1.15):1);o.x+=(p.x-.12-o.x)*Math.min(1,dt*9);o.z+=(Math.max(3.55,p.z-.52)-o.z)*Math.min(1,dt*9);let e=(g?p.yaw+PI:PI)-z.o.rotation.y;e=Math.atan2(Math.sin(e),Math.cos(e));z.o.rotation.y+=e*Math.min(1,dt*6);
  const tx=p.x+q;t.spd=Math.abs(tx-t.o.position.x)*2.5;t.o.position.x+=(tx-t.o.position.x)*Math.min(1,dt*1.6);t.o.position.z+=(p.z+.35-t.o.position.z)*Math.min(1,dt*2);t.o.rotation.y=-PI/2;t.ty=.5*Math.sin(G.t*.6);t.tp=.18;
  const a=Math.abs(Math.atan2(Math.sin(p.yaw-PI/2),Math.cos(p.yaw-PI/2)));bk=a>2.05&&!br?bk+dt:0;if(bk>.35&&M.rt){br=1;bg(shatter);}};q=7;
 async function shatter(){S.at('clack',{x:p.x+2.4,y:3.4,z:p.z},{vol:1.2});G.shock=.6;G.shake=.4;M.only=[];const O=[0,1,2,3,4,5].sort((a,b)=>Math.abs(24.5+3*a-p.x)-Math.abs(24.5+3*b-p.x));for(const i of O){S.at('lustro',{x:24.5+3*i,y:3.4,z:3.1},{vol:1.1,ref:3});const C=M.u.uCr.value;bg(()=>G.until(dt=>(C[i]=Math.min(1,C[i]+dt*4))>=1));await G.wait(.16);}S.whisper();}
 G.guide('Idź przed siebie',[[23,5.7]]);bg(async()=>{await G.until(()=>p.x<39.4);S.play('cue_odkryc',{vol:.8});G.look(p.x-1.6,3.0,3.1,.9);await G.line('z2',{pos:[p.x-1,2.9,3.2],ref:3});await G.wait(1.6);if(!br)await G.line('z3',{pos:[p.x-.6,2.9,3.4],ref:3});await G.until(()=>p.x<33);if(br)return;M.only=[z,t];q=2.3;S.cue('near');S.at('oddech',{x:p.x+2,y:3.4,z:p.z},{vol:.6});await G.wait(2.);if(!br)await G.line('z4',{pos:[p.x-.6,2.9,3.4],ref:3});});
 await G.until(()=>p.x<25.2);W.D.mir.lock=0;if(!br){q=1.5;await G.wait(.3);S.at('clack',{x:p.x+1.6,y:3.4,z:p.z},{vol:1.2});br=1;await shatter();}
 G.guide('Zanieś wskazówkę do zegara w sieni',[[21.9,5.7],[19.9,7.4],[11,6.4],[9.4,4],[2,4.6]]);G.quiet=0;S.music('groza',{vol:.3,fade:4});
 W.need('dining');W.need('hall');const dg=await X.guests([['vol4',14.6,7.6,1.6,PI/2],['vol1',12.4,2.0,1.6,PI/2],['dom2',17.6,1.8,1.6,PI/2],['vol3',18.2,7.4,1.6,PI/2]],{act:true,range:0,sp:.85});
 await G.until(()=>W.cur==='hall'&&p.x<8.8);A.clear();W.shut('din',0);X.cp(7.2,1.6,4,PI/2,1);G.mir=null;await G.until(()=>p.x<6.4);G.goal('');
 const c=await G.act('count',0,4.6,-4.5,0,'idle',2);const sg=await X.guests([['vol1',-2.4,3.4],['stork',2.6,4.4],['vol3',-3.4,1.2],['dom1',3.6,1.6],['vol2',-1.2,5.2],['swan',1.4,2.9]].filter(g=>!G.masks.includes(g[0])),{face:1});for(const m of sg){m.ry=Math.atan2(p.x-m.x,p.z-m.z);m.c.o.rotation.y=m.ry;}
 await X.fit('hand1',{a:.314,stay:1,s:1.05,then:async()=>{bg(()=>G.line('hel13',{fx:'tuba',pos:[8,8.9,4],ref:5}));G.look(0,5.9,-4.5,.8);await G.wait(2.4);c.play('hush');await G.line('h8',{o:c.o,ref:6});}});G.f.hand=1;L.sec=22;G.rm(c);A.clear();ui.tip('Latarnia świeci teraz dłużej.',4);await G.wait(.6);await G.line('hel14',{fx:'tuba',pos:[8,8.9,4],ref:5});}

export async function west(X){const {G,W,A,L,p,H,PI,bg,cl,sst}=X;X.doors(['lib','stu','nurs','nb','din','mir','ora','kor','pan'],['por']);
 const sink=X.sinkInit=Z=>{const e=Z.J.extra.find(q=>q[0]==='sink'),[,x0,w,n,z0,z1,g,c]=e;Z.xf.length=0;const o=W.D.cry.open>.5;if(o)Z.xf.push([x0-n*w,x0,z0,z1,c,g,1,3,'stone']);else Z.xf.push([x0-n*w,x0,z0,z1,g,g,0,3,'stone']);for(let i=0;i<n;i++){const s=Z.objs['st'+i];if(s)s.position.y=o?g+(c-g)*(i+1)/n:g;}};if(W.Z.cha)sink(W.Z.cha);X.zk.push(()=>{W.D.cry.open=W.D.cry.to=0;W.D.por.open=W.D.por.to=0;X.sinkInit=null;});W.D.cry.open=W.D.cry.to=0;W.D.por.open=W.D.por.to=0;
 if(X.fresh){await G.place(1.5,1.6,5.9,PI/2,['hall','lib']);}S.waltz();G.setFull(false);L.have=true;ui.veil(0,1);ui.play(1);ui.card('Serce');X.cp(1.5,1.6,5.9,PI/2);S.music('groza',{vol:.3,fade:4});
 X.sheet('sowa',-9.375,3.05,5.42,PI/2);X.guests([['vol2',-4.2,1.6],['dom2',-3.4,6.2]],{act:true,range:7});bg(async()=>{await G.wait(2.5);if(p.x>-1)ui.tip('Po ciemku goście łapią. W świetle latarni zastygają.',7);});
 G.guide('Serce od dzwonu jest w krypcie. Idź przez bibliotekę',[[-9.4,4],[-11,4]]);
 await G.until(()=>p.x<-10.3);A.clear();X.cp(-10.6,1.6,4,PI/2);ui.card('Biblioteka');
 // ---------- biblioteka: sowa zna drogę ----------
 const kat=galeria(X);X.look('Weź gazetę','gazeta',-15.7,2.5,-5.3,1.9,{cos:.35});const kg0=X.look('Otwórz księgę','ksiega',-15.7,2.75,7.3,1.7,{cos:.45});
 let ok=G.f.owl;const ow=G.masks.includes('owl')?null:await A.guest('owl',-12.3,1.6,6.6,-PI/2,{path:[[-14.5,6.72],[-16.6,6.66],[-18.8,6.5],[-20.15,5.5],[-20.15,4.6]],sp:.82,keep:1});if(ow)ow.onend=m=>{ok=1;m.ry=-PI/2-.5;m.c.pose('b');m.c.o.rotation.y=m.ry;S.at('sowa',m.c.o.position,{vol:.6,ref:3});};else ok=1;
 X.guests([['vol3',-19.2,3.0],['dom2',-13.9,2.7],['vol4',-13.4,-4.6]],{act:true,range:9.5,sp:.88});
 G.guide('Znajdź przejście za regałem',[[-20,5.7]]);bg(async()=>{await G.wait(16);await G.until(()=>!G.camF);if(!ok)ui.tip('Sowa rusza dopiero po ciemku.',5);});
 const bk=G.on(()=>ok?'Pociągnij książkę':'Przejrzyj książki',-21.,3.,6.3,2.,()=>{if(!ok){S.play('kartka',{vol:.6});ui.tip('Za dużo książek. Sowa wie, która to.',4);return;}G.off(bk);bg(async()=>{S.at('locked',{x:-21,y:3,z:6.3},{vol:.8});await G.wait(.4);W.D.por.slow=.42;S.at('zebatki',{x:-21.2,y:2.4,z:5.7},{vol:1,ref:3});S.at('plyta',{x:-21.2,y:2,z:5.7},{vol:.8,ref:3});G.shake=.2;await W.need('por');W.D.por.nosol=0;await W.open('por');});},{cos:.35});
 if(ow){const u=G.on('Zdejmij maskę',0,0,0,1.6,()=>{},{if:()=>false});G.off(u);bg(async()=>{await G.until(()=>ok);A.rm(ow);X.mk.owl=1;const m=await X.mask('owl',-20.15,1.6,4.6,-PI/2-.5,{keep:1,face:0});if(m){m.c.pose('b');X.mk.owl=m;}});}
 await G.until(()=>W.cur==='por'&&p.x<-22.6);
 // ---------- galeria portretów ----------
 A.clear();X.cp(-23.3,1.6,5.7,PI/2);ui.card('Portrety');X.sheet('obrazy',-22.735,3.0,7.1,-PI/2);W.D.cha.lock=0;G.guide('Idź do kaplicy',[[-29.8,5.7],[-34.2,5.7],[-41,5.7]]);
 X.guests([['vol1',-26.0,3.9],['dom1',-28.9,3.9],['vol2',-35.0,3.9],['vol4',-37.9,3.9]],{act:true,range:7.5,sp:.9});
 bg(async()=>{await G.until(()=>p.x<-28.6);if(!L.up)ui.tip('Tu brakuje podłogi. Wtedy była cała.',4);});
 G.on('Przyjrzyj się',-41.1,4.0,3.85,2.2,()=>bg(async()=>{G.lockMove=99;L.hold=(L.hold||0)+1;A.still=true;G.look(-41.2,4.15,3.85,3.4);G.fearMin=.4;await G.wait(2.);S.at('silk',{x:p.x+1.2,y:3,z:p.z+.3},{vol:1.2,ref:3});await G.wait(1.3);S.whisper();G.fearMin=0;if(!G.masks.includes('moon')&&X.mk.moon?.c){const m=X.mk.moon;m.x=p.x+1.25;m.z=p.z+.35;m.ry=Math.atan2(p.x-m.x,p.z-m.z);m.c.o.position.set(m.x,m.y,m.z);m.c.o.rotation.y=m.ry;m.c.light();G.look(m.x,3.1,m.z,.35);await G.wait(.3);S.cue('near');G.shock=.7;}A.still=false;L.hold--;G.lockMove=0;}),{lit:1,cos:.6,ry:3});
 G.save(4);await X.masksIn2?.();bg(()=>{const g=G.ch;G.ch=5;return X.masksIn('por').finally(()=>G.ch=g);});
 await G.until(()=>W.cur==='cha'&&p.x<-42.4);
 // ---------- kaplica: te same świece ----------
 A.clear();X.cp(-43.2,1.6,5.7,PI/2);ui.card('Kaplica');W.need('cry');const cs=[-.9,.25,1.4,4.6,5.75,6.9].map((z,i)=>({x:Math.abs(z-3)>1.7?-56.5:-57.15,z,on:0,f:null}));const want=[1,0,1,1,0,1];G.guide('Zapal te same świece, które paliły się wtedy',[[-50.6,8.4],[-55.6,3]]);let done=0;
 cs.forEach((c,i)=>{G.on(()=>c.on?'Zgaś świece':'Zapal świece',c.x,3.1,c.z,1.55,()=>{if(done)return;c.on^=1;if(c.on){c.f=[-.17,0,.17].map((d,k)=>X.spark(c.x,3.37+(k===1?.09:0),c.z+d,.24));S.at('zapal',{x:c.x,y:3.3,z:c.z},{vol:.9});}else{c.f.forEach(X.unspark);S.at('lampdn',{x:c.x,y:3.3,z:c.z},{vol:.6});}if(cs.every((q,k)=>q.on===want[k]))done=1;},{cos:.6,if:()=>!done});});
 bg(async()=>{await G.wait(45);if(!done)ui.tip('Podnieś latarnię i zobacz, które świece się paliły.',6);});
 await G.until(()=>done);await G.wait(.8);X.snuff(.8);G.goal('');G.look(-53.5,1.2,3,1.4);S.at('plyta',{x:-53.5,y:1,z:3},{vol:1.2,ref:5});G.shake=.5;const Zc=W.Z.cha,e=Zc.J.extra.find(q=>q[0]==='sink'),[,x0,w,n,z0,z1,g0,c0]=e;let tt=0;await G.until(dt=>{tt+=dt;let a=1;G.shake=Math.max(G.shake,.18);for(let i=0;i<n;i++){const k=sst(0,1,(tt-i*.10)/1.6);if(k<1)a=0;Zc.objs['st'+i].position.y=g0+(c0-g0)*(i+1)/n*k;}return a;});W.D.cry.open=W.D.cry.to=1;sink(Zc);
 G.guide('Zejdź do krypty',[[-50.4,3,1.6],[-57.5,3,-3.4]]);
 // ---------- krypta: idź, gdy nuci ----------
 await G.until(()=>p.y<-2.6);X.cp(-57.3,-3.4,3,PI/2,1);S.stop('tyka');ui.card('Krypta');S.music(null,{fade:2});L.up=false;L.ban=1;L.out=true;G.cold=.42;G.quiet=1;S.play('blow',{vol:.7});G.onban=()=>ui.tip('Tu się nie pali.',3);await G.wait(1.2);const cx=i=>-74.4+3.2*i,cz=j=>-3.4+3.2*j,PT=[[4,2],[3,2],[3,1],[4,1],[4,0],[3,0],[2,0],[2,1],[2,2],[2,3],[1,3],[1,4],[0,4],[0,3],[0,2],[1,2],[1,1],[0,1]].map(q=>[cx(q[0]),cz(q[1])]);
 const V={fx:'tuba',pos:[-61,-2,2],ref:3};await G.line('hel15',V);await G.line('hel16',V);
 const T=await A.spawn(-68,-3.4,-3.4,null,{calm:true,mute:true,sha:0});T.mode='go';T.go=[-68,-3.4];T.arr=true;T.c.vis=true;let k=0,hum=0,ht=1.5,bad=0,over=0,said=0;const idx=()=>{let b=k,bd=1e9;for(let i=Math.max(0,k-1);i<Math.min(PT.length,k+4);i++){const d=H(PT[i][0]-p.x,PT[i][1]-p.z);if(d<bd&&(i<=k+1||d<1.7)){bd=d;b=i;}}return b;};G.goal('Idź za nuceniem',[...PT[1]]);S.loop('nuci','nuci',{vol:0,pos:{x:PT[1][0],y:-2,z:PT[1][1]},ref:2.2,bus:'vox'});
 X.hum=()=>hum&&ht>.35;const step=dt=>{if(over)return true;if(G.dead)return false;k=Math.max(k,idx());const nx=PT[Math.min(PT.length-1,k+1)],h=S.loops.nuci;if(h){S.pos(h.pn,{x:nx[0],y:-2,z:nx[1]});}G.gp=[nx[0],null,nx[1]];ht-=dt;
  if(ht<0){hum^=1;if(hum){ht=5.5+Math.random()*3.5;S.vol('nuci',1.,.12);T.away=1;T.sha=0;}else{ht=3.+Math.random()*.9;S.vol('nuci',0,.05);T.sha=1;bad=0;X.gr=.75;const b=PT[Math.max(0,k-1)],f=PT[Math.min(PT.length-1,k+1)],q=Math.random()<.45?f:b,d=H(q[0]-p.x,q[1]-p.z)||1,r=Math.min(d,2.5);T.x=p.x+(q[0]-p.x)/d*r;T.z=p.z+(q[1]-p.z)/d*r;T.go=[T.x,T.z];T.arr=true;T.ry=Math.atan2(p.x-T.x,p.z-T.z);T.st=.6;A.print(T.x,-3.4,T.z,T.ry);A.print(T.x-.3,-3.4,T.z+.2,T.ry);}}
  if(!hum){X.gr-=dt;if(T.st>0&&(T.st-=dt)<=0){T.c.snap();T.fl=.34;S.at('clack',{x:T.x,y:-1.5,z:T.z},{vol:1.1});S.at('oddech',{x:T.x,y:-1.5,z:T.z},{vol:.8});G.fear=Math.max(G.fear,.55);}
   if(X.gr<0&&p.sp>.35){if(!bad){bad=1;X.gr=.8;ht=Math.max(ht,2.6);T.x+=(p.x-T.x)*.55;T.z+=(p.z-T.z)*.55;T.go=[T.x,T.z];T.fl=.34;T.c.snap();S.at('clack',{x:T.x,y:-1.5,z:T.z},{vol:1.4});G.shock=.6;G.fear=.9;if(!said++)bg(()=>G.line('hel17',V));}else{G.caught('turon',T.c);}}}
  return false;};G.oncaught=()=>{k=0;hum=0;ht=1.2;bad=0;};bg(()=>G.until(step));
 const lidU=await G.use('Odsuń wieko',-74.34,-2.4,-.2,2.2,{cos:.35});over=1;S.stop('nuci',.6);A.kill();G.goal('');G.lockMove=99;const lid=W.Z.cry.objs.lid,l0=lid.position.clone();G.look(-74.34,-2.7,-.2,1.2);S.at('plyta',{x:-74.3,y:-2.4,z:-.2},{vol:1.1,ref:3});let lt=0;await G.until(dt=>{lt=Math.min(1,lt+dt/2.6);const e=sst(0,1,lt);lid.position.z=l0.z+e*.72;lid.rotation.y=e*.12;return lt>=1;});X.zk.push(()=>{lid.position.copy(l0);lid.rotation.y=0;});G.lockMove=0;const ht_=X.prop('heart',-74.34,-2.78,-.35,.3,0,.4,.8),hs=X.spark(-74.34,-2.62,-.35,.12);
 await G.line('hel18',V);await G.use('Weź serce dzwonu',-74.34,-2.4,-.2,2.2,{cos:.3});X.drop(ht_);X.unspark(hs);S.play('bell',{vol:1,rate:.4});await G.line('hel19',V);await G.wait(.8);
 G.goal('Jest tu jeszcze jedna tabliczka',[-75.9,-2,-.2]);G.look(-75.95,-1.95,-.2,1.2);await G.use('Przeczytaj',-75.8,-1.9,-.2,3.6,{cos:.3});G.goal('');S.music(null,{fade:.5});await X.note('tabliczka');G.lockMove=99;await G.wait(1.6);S.play('serce',{vol:1});await G.wait(1.1);S.play('serce',{vol:1});await G.line('hel20',V);await G.wait(.6);bg(()=>G.line('h9',{pos:[-60,-1,3],ref:8}));
 // Turoń stoi obok i zabiera Cię stąd
 const T2=await A.spawn(p.x+1.7,p.z+.5,-3.4,null,{calm:true,mute:true,sha:0});T2.mode='go';T2.go=[T2.x,T2.z];T2.arr=true;T2.ry=Math.atan2(p.x-T2.x,p.z-T2.z);await G.wait(1.2);T2.sha=1;await G.wait(1.2);G.look(T2.x,-1.45,T2.z,1.2);G.gold={x:T2.x,y:-3.4,z:T2.z,R:0,k:.12};S.at('oddech',{x:T2.x,y:-1.5,z:T2.z},{vol:.9});T2.c.tp=.35;await G.until(dt=>(G.gold.R+=dt*1.1)>=2.1);await G.wait(1.4);T2.c.snap();S.at('clack',{x:T2.x,y:-1.5,z:T2.z},{vol:.8,rate:.8});ui.veil(1,.5);await G.wait(.7);G.gold=null;ui.play(0);
 for(let i=0;i<9;i++){S.play('hoof',{vol:.5,rate:.8,wet:.5});if(i%2)S.play('bell',{vol:.35,rate:.8});await G.wait(.55);}S.play('snort',{vol:.4});await G.wait(1.);A.kill();
 // ---------- droga powrotna ----------
 W.D.cry.open=W.D.cry.to=0;L.ban=0;L.out=false;L.q=1;G.cold=0;G.quiet=0;await G.place(-46.4,1.6,3,-PI/2-.32,['cha','por','lib']);sink(W.Z.cha);G.lockMove=0;ui.play(1);ui.veil(0,2.2);S.music('groza',{vol:.25,fade:5});X.cp(-46.4,1.6,3,-PI/2-.32);A.life(26);{const R=[[-45.6,3],[-43.6,3.3],[-42.7,5.2],[-41.2,5.7],[-39.2,5.7]];for(let i=0;i+1<R.length;i++){const[a,b]=R[i],[c,d]=R[i+1],l=H(c-a,d-b),n=Math.round(l/.44);for(let k=0;k<n;k++)A.print(a+(c-a)*k/n,1.6,b+(d-b)*k/n,Math.atan2(c-a,d-b));}}G.f.prints=0;
 W.D.por.open=W.D.por.to=1;W.D.por.nosol=1;G.guide('Zanieś serce do zegara',[[-41.6,5.7],[-34.2,5.7],[-22,5.7],[-19.8,6.5],[-15.9,6.4]]);X.guests([['vol3',-37.4,4.1],['dom2',-26.6,7.4],['vol1',-24.6,4.0]],{act:true,range:7,sp:.95});
 await G.until(()=>W.cur==='lib'&&p.x>-21.2);kat.z=1;A.life(9);A.clear();X.cp(-20.4,1.6,5.7,-PI/2);S.at('kartka',{x:-15.7,y:2.8,z:7.3},{vol:1.4,ref:4});await G.wait(.5);S.at('kartka',{x:-15.7,y:2.8,z:7.3},{vol:1.4,ref:4});G.goal('Ktoś przewraca strony w księdze',[-15.7,2.7,7.3]);const lb=X.spark(-15.7,3.05,7.3,.2);
 G.off(kg0);let rd=0;const kg=G.on('Otwórz księgę',-15.7,2.75,7.3,1.8,()=>{rd=1;},{cos:.3});await G.until(()=>rd||W.cur==='hall');G.off(kg);G.goal('');X.unspark(lb);if(rd){await X.note('ksiega2',G.who);G.lockMove=99;const c=await G.act('count',-15.7,7.0,-.5,0,'idle',2);G.look(-15.7,8.5,-.5,1.1);S.play('cue_reveal',{vol:.8});G.gold={x:-15.7,y:7,z:-.5,R:0,k:.8};await G.until(dt=>(G.gold.R+=dt*4)>=3.6);c.play('open');await G.line('h10',{o:c.o,ref:6});await G.until(dt=>(G.gold.R-=dt*6)<=0);G.gold=null;G.rm(c);G.lockMove=0;}
 X.guests([['vol4',-13.0,2.7],['dom1',-11.4,6.6]],{act:true,range:7,sp:.95});G.guide('Zanieś serce do zegara',[[-10,4],[-6,4.6]]);
 await G.until(()=>W.cur==='hall'&&p.x>-8.4);A.clear();X.cp(-7,1.6,4,-PI/2,1);await G.until(()=>p.x>-6.9);G.goal('');await X.fit('heart',{s:.9,snd:'bije',then:async()=>{G.shake=.8;await G.wait(1.);}});G.f.heart=1;L.sec=28;await G.line('hel21',{fx:'tuba',pos:[8,8.9,4],ref:5});ui.tip('Latarnia świeci jeszcze dłużej.',4);}
