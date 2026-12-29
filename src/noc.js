// Niedziela, od północy do dyżuru: jeden swobodny rozdział. Co już się stało, mówią flagi w G.f, a pokoje urządzają się same, kiedy się wczytują.
// Łańcuch: tablica w kuchni (zębatka) → pracownia → stół w jadalni (gwiazda) → lalka i konik (księżyc) → zegar w gabinecie (wskazówka) → ucieczka.
// Flagi: bal1 pierwszy raz w świetle, tab klucz z tablicy, tur Turoń krąży, prac pracownia, rura rozmowa, kol klucz ze stołu, lal lalka wzięta,
// lal2 posadzona, kbk konik oddał klucz, kb klucz do biblioteki, zeg szafa zegara otwarta, wsk wskazówka, ucz ucieczka, nies niedźwiedź.
import * as THREE from 'three';
import {S} from './audio.js';
import {ui,touch,inp} from './ui.js';
import {PKT,droga} from './drogi.js';
import {pokoj} from './drzwi.js';
import {hrabia} from './hrabia.js';
import {strachy} from './strachy.js';
import {LOZKO,RURA,rura,STOL} from './izba.js';
import {strych} from './strych.js';
import {zachod} from './zachod.js';
import {wschod} from './wschod.js';
import {ogrod} from './ogrod.js';
import {mis as mis_} from './mis.js';
import {nafta} from './nafta.js';
import {podlogi} from './podlogi.js';
const R=Math.random,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
const TY=-1.22;   // środek tablicy z kluczami
// kto siedzi przy stole: [kto, x, z, obrót]; jedno miejsce, u szczytu, jest wolne
const STOLOWNICY=[['vol1',13.57,2.93,0],['dom1',15.51,2.93,0],['cat',16.48,2.93,0],['vol3',18.42,2.93,0],['fox',12.6,5.27,Math.PI],['dom2',14.54,5.27,Math.PI],['stork',17.45,5.27,Math.PI],['vol4',19.39,5.27,Math.PI]];
// gdzie śpi lalka: u Mamy w łóżku; na szalonych dniach także gdzie indziej
const LALA=[[18.55,8.12,-2.75,Math.PI],[15.8,8.06,-2.4,Math.PI],[18.9,8.13,-2.5,Math.PI]];
const SWG=[-11.6,8.02,4.6],SZAFA=[-21.28,-3.93],sw=(a,b,c)=>[SZAFA[0]+c,1.6+b,SZAFA[1]-a];
export const noc=X=>{const{G,W,A,L,p,H,PI,cl,sst,bg}=X,iz=X.iz,st=strachy(X);
 return async fresh=>{const f=G.f,lat=f.lat,E=X.eq,kiedy=(c,fn)=>bg(async()=>{await G.until(c);await fn();}),gdzie=()=>pokoj(p.x,p.y,p.z);
  X.doors(['din','bed','cha','mir','ora','gar','ves'],{key:{tow:'kprac',nurs:'khel',lib:'kbib',ball:'klis'},bolt:{nb:1,up:-1,kor:1},kl:['att']});Object.assign(W.D.front,{lock:2,kl:1,gra:1,open:0,to:0,nosol:0});
  E.znak('tow',0,1);E.znak('nurs',1,-1);E.znak('lib',2,1);E.znak('ball',3,1);
  L.have=true;G.setFull(false);
  if(fresh){ui.veil(1,0);const q=f.gp||[STOL[0]+.55,1.6,STOL[1]+1,.5];await G.place(...q,['hall']);ui.veil(0,1.4);}else await W.need('hall');
  ui.play(1);G.quiet=0;X.stolik();iz.otworz(f.dzw||0);iz.rygiel();iz.obraz();iz.zycie();strych(X);S.music('groza',{vol:.24,fade:6});X.gotowe=1;
  // ---------- pierwszy raz w świetle: cały bal stoi bez ruchu i patrzy ----------
  const KTO=[['vol2',-3.3,1.1],['dom1',3.6,1.4],['vol3',-2.5,-.7],['stork',2.7,-.8],['vol4',5.2,4.6],['dom2',-5.1,4.2],['owl',-3.4,7.3],['fox',3.1,6.9],['vol1',-6.6,1.2],['moon',6.6,.4]];
  const pierwszyRaz=async()=>{ui.tip(touch?'Dotknij płomienia, żeby podnieść lampę.':'F albo spacja podnosi lampę.',7);G.pulsL=1;const M=await X.guests(KTO.map(([n,x,z])=>[n,x,z,1.6,Math.atan2(STOL[0]-x,STOL[1]-z)]),{pat:0});for(const m of M)m.c.o.visible=true;const h=await hrabia(G,X,{x:0,y:4.6,z:-4.5,ry:0,pek:.3});h.a.play('idle');
   await G.until(()=>L.up&&L.r>2.6&&gdzie()==='hall'&&p.y<3);G.pulsL=0;ui.tip('');G.lockMove=99;G.quiet=1;L.ban=0;
   // stoją wokół gracza, gdziekolwiek podniósł lampę: najbliższy tuż za plecami
   const KR=[[PI,2.1],[.42,3.6],[-.46,3.3],[.95,4.6],[-1.0,4.4],[1.55,3.4],[-1.62,3.9],[2.35,3.2],[-2.45,3.6],[.12,5.4]],Zh=W.Z.hall;M.forEach((m,i)=>{const[a,r]=KR[i];for(const[da,dr]of[[0,0],[.2,.3],[-.2,.3],[.3,-.6],[-.3,-.6],[.45,.8],[-.45,.8]]){const u=p.yaw+a+da,q={x:p.x-Math.sin(u)*(r+dr),y:1.6,z:p.z-Math.cos(u)*(r+dr)},x0=q.x,z0=q.z;W.push(q,.42,2);if(H(q.x-x0,q.z-z0)>.28||H(q.x-p.x,q.z-p.z)<1.7||Math.abs(q.x)>8.8||q.z>8.3||q.z<-1||Math.abs(W.ground(q.x,q.z,1.6,2,.4)-1.6)>.05||!W.los(p.x,p.z,q.x,q.z,3,2)||M.some((o,j)=>j<i&&H(o.x-q.x,o.z-q.z)<.95))continue;m.x=q.x;m.z=q.z;break;}m.ry=Math.atan2(p.x-m.x,p.z-m.z);m.c.at(m.x,m.y,m.z,m.ry,Zh);m.c.light();});
   try{S.music(null,{fade:.6});S.play('burn',{vol:.7});h.do=60;G.look(0,5.6,-4.5,1.5);await G.wave(1,1.5,[p.x,p.y+1,p.z]);await G.wait(3.1);
    // wszystkie świece gasną naraz, zostają same oczy
    S.play('blow',{vol:1.3});S.play('gust1',{vol:.8});h.do=0;L.up=false;L.lock=3.2;L.q=1;const oc=[];for(const m of M){const a=m.ry,x=m.x+Math.sin(a)*.12,z=m.z+Math.cos(a)*.12;for(const s of[-1,1])oc.push(X.spark(x+Math.cos(a)*.034*s,m.y+1.66,z-Math.sin(a)*.034*s,.035));}await G.wave(0,.45,[p.x,p.y+1,p.z]);G.setFull(false);h.koniec();G.shock=.45;S.play('cue_reveal',{vol:.9});await G.wait(1.3);for(const o of oc)X.unspark(o);for(const m of M)A.rm(m);S.whisper();
   }finally{G.lockMove=0;G.quiet=0;}
   f.bal1=1;X.zapis();S.music('groza',{vol:.24,fade:5});await G.wait(5);
   // ktoś chodzi piętro wyżej
   if(!f.tab)for(let i=0;i<7;i++){S.at('hoof',{x:-6+i*1.4,y:8,z:6.8},{vol:.55,rate:.78,ref:5,occ:0});if(i%3===1)S.at('bell',{x:-6+i*1.4,y:9,z:6.8},{vol:.18,rate:.7,ref:5,occ:0});await G.wait(.74);}};
  if(!f.bal1)bg(pierwszyRaz);else{G.quiet=0;}
  // ---------- Turoń ----------
  const daleko=()=>{const D=droga([[A.blisko(p.x,p.z,p.y),0]],null,e=>e.l);let b='r2',m=0;for(const n in D)if(D[n]<9e8&&D[n]>m&&!'tuls'.includes(n[0])&&(W.D.por.open>.5||!'oae'.includes(n[0]))&&(n[0]!=='q'||!W.D.ball.lock)){m=D[n];b=n;}return b;};
  const tur=async n=>{const a=PKT[n],T=await A.spawn(a[0],a[1],a[2],null,{prac:0});T.na=n;return T;};
  const idz=(x,z,y,why,dl)=>{const T=A.turon;if(!T||T.hot||T.mode==='bite'||T.mode==='rwie')return;T.why=why;T.tx=x;T.tz=z;T.ty=y;T.srch=2;T.pk=0;T.F=null;T.L=[];T.mode='idzie';T.t=0;T.dl=dl;};
  let tr=0;iz.poSmierci=()=>{tr=[24,16,12][lat];hz();X.nf.wstan();};X.pj.onkoniec=v=>{tr=v;};X.pj.start();bg(()=>G.until(dt=>{if(!f.tur||A.turon||W.cur==='gar'||X.pj.gon()||G.dead||G.falling||G.loading||G.wv)return false;if((tr-=dt)>0)return false;tr=6;bg(()=>tur(daleko()));return false;}));
  // ---------- Hrabia: przychodzi do światła. Rusza się, kiedy nikt na niego nie patrzy; zgaszonej lampy nie widzi ----------
  let h=null,lt=0,cd=10,ak=0,nw=0,wy=0,mis=0;const T0=[16,9.5,7.5][lat],hz=()=>{ak=0;lt=0;cd=10;if(h){h.do=0;h.k=0;h.a.vis=false;if(G.hr===h)G.hr=null;}};
  const wolnoHr=()=>f.bal1&&L.up&&L.r>2&&!G.full&&!G.wv&&!G.dead&&!G.hid&&!G.camF&&G.lockMove<=0&&!iz.wPrac()&&!f.ucz&&!mis&&!(A.turon&&(A.turon.hot||A.turon.nd<9));
  const miejsce=(d0=4.8,d1=14,ok)=>{const r=gdzie();let b=null,bs=-1e9;for(const n of A.trasy.PO[r]||[]){if('tu'.includes(n[0]))continue;const a=PKT[n];if(Math.abs(a[2]-p.y)>1.2)continue;const x=a[0]-p.x,z=a[1]-p.z,d=H(x,z);if(d<d0||d>d1||!W.los(p.x,p.z,a[0],a[1],p.y+1.3,2)||ok&&!ok(a))continue;const s=Math.min(d,8)+4*(-Math.sin(p.yaw)*x-Math.cos(p.yaw)*z)/d+R();if(s>bs){bs=s;b=a;}}return b;};
  X.hrS=()=>({ak,lt,cd,w:wolnoHr(),m:miejsce(),h:!!h});
  bg(async()=>{await G.until(()=>f.bal1&&f.tab&&gdzie());h=await hrabia(G,X,{x:0,y:-30,z:0,ry:0,pek:.42,era:3});h.a.vis=false;h.a.play('idle');G.hr=null;
   await G.until(dt=>{cd-=dt;const o=h.o.position;
    if(!ak){lt=wolnoHr()?lt+dt:Math.max(0,lt-dt*1.5);if(lt>T0&&cd<0){const m=miejsce();if(!m){lt-=1.5;return false;}ak=1;wy=0;nw=.6;o.set(m[0],m[2],m[1]);h.a.o.rotation.y=Math.atan2(p.x-o.x,p.z-o.z);const Z=W.Z[W.cur];if(Z)h.a.at?.(o.x,o.y,o.z,h.a.o.rotation.y,Z);h.a.vis=true;h.do=34;h.k=8;G.hr=h;S.music('walc',{vol:.20,fade:1.2});S.at('silk',{x:o.x,y:o.y+1,z:o.z},{vol:1,ref:5,occ:0,rate:.7});}return false;}
    const d=H(o.x-p.x,o.z-p.z),wid=A.seen({x:o.x,y:o.y,z:o.z});
    if(!L.up||L.r<1||G.dead||G.hid||d>17||Math.abs(o.y-p.y)>2.6){h.do=0;wy+=dt;if(wy>.75||G.dead){hz();cd=[9,6,4.5][lat];if(!G.dead){S.music('groza',{vol:.24,fade:4});S.at('blow',{x:o.x,y:o.y+1.6,z:o.z},{vol:.5,ref:4,occ:0});}}return false;}
    wy=0;h.do=34;h.zwroc(p.x,p.z,wid?0:1);L.q=Math.max(0,L.q-dt*[.02,.035,.05][lat]);G.fearMin=Math.max(.2,.75*(1-d/8));
    // krok w stronę światła, dopóki nikt nie patrzy
    if(!wid){nw-=dt;if(nw<0){nw=[1.5,1.05,.85][lat];const s=Math.min(d-.9,1.7),v={x:o.x+(p.x-o.x)/d*s,y:o.y,z:o.z+(p.z-o.z)/d*s};W.push(v,.3,2);const g=W.ground(v.x,v.z,o.y,2,.6,1);if(g>-50)o.set(v.x,g,v.z);S.at('silk',{x:o.x,y:o.y+.6,z:o.z},{vol:.8,ref:3,occ:0,rate:.75+.1*R()});}}else nw=Math.max(nw,.45);
    if(d<1.25){G.fearMin=0;G.caught('count',h.a);if(!G.dead)hz();}return false;});});
  bg(()=>G.until(()=>{if(!ak&&!f.ucz&&G.fearMin>0&&!G.wv&&!bs&&!X.str)G.fearMin=0;return false;}));let bs=0;
  // ---------- ciche zdarzenia: każde raz ----------
  // niesiona lalka: ktoś odtacza za graczem piłkę
  if(!f.pil)kiedy(()=>f.lal&&!f.lal2&&W.cur==='hall'&&p.y>7&&p.x>7&&!G.wv&&!G.dead&&!ak&&!A.turon?.hot,async()=>{f.pil=1;const s=p.z<1?1:-1,z=cl(p.z+s*6.2,-4.6,8.2);S.at('kroki1',{x:8.4,y:8,z},{vol:.5,ref:3,occ:0});await G.wait(.5);await st.pilka(8.35,7.6,z);});
  // po kluczu z konika w sieni stoi ktoś, kogo światło nie zatrzymuje, i zostaje na całą noc
  X.ms=mis_(X,{gdzie:()=>{const r=gdzie();return r==='ball'?'':r;},miejsce,zajety:()=>ak>0,blok:v=>{mis=v;},cd:0});X.nf=nafta(X);
  // ---------- kuchnia: tablica z kluczami ----------
  const pierwszy=async()=>{const dz=()=>W.Z.kit?.objs.dz5;let t=0;for(let i=0;i<3;i++)bg(async()=>{await G.wait(i*.55);S.at('dzwonek',{x:28.2,y:-1,z:-5.4},{vol:1,ref:5,occ:0,rate:.92});});bg(()=>G.until(dt=>{t+=dt;const o=dz();if(o)o.rotation.z=.6*Math.exp(-t*.5)*Math.sin(t*17);return t>6;}));
   await G.wait(2.8);G.shock=Math.max(G.shock,.2);for(let i=0;i<5;i++){S.at('hoof',{x:p.x-9+i*1.3,y:p.y+4.6,z:p.z+2},{vol:.9,rate:.72,ref:6,occ:0});await G.wait(.62);}
   tr=40;f.tur=1;X.zapis();await tur('p1');idz(24.2,-4.7,-2.6,'dzwonek',70);};
  X.przy('kit',()=>{X.prop('tabl',24.4,TY,-5.585);const sl={w:.125,h:.082,l:'Obejrzyj karteczkę',r:1.7,cos:.94,N:[.42,.40,.36],jas:.15};X.kartka('hakb',24.4,TY-.235,-5.555,{...sl,cos:f.tab?.9:.96});X.kartka('hakh',24.85,TY-.235,-5.555,{...sl,cos:f.tab?.9:.96});
   if(!f.tab)X.rzecz('klucz0',24.625,TY+.19,-5.53,{label:'Weź klucz',r:2,cos:.5,blysk:{y:0},cb:()=>{E.daj('kprac');f.tab=1;bg(pierwszy);}});});
  // ---------- pracownia ----------
  iz.domek(v=>{const T=A.turon;if(!T||T.off||T.y<0)return false;v[0]=T.x;v[1]=T.y;v[2]=T.z;return true;});
  X.rura([35,55,70][lat],()=>{S.voice('he12',{fx:'tuba',pos:{x:10.3,y:9.04,z:6.9},vol:.9});idz(10.9,4.2,7.6,'głos',60);});
  const rozmowa=async()=>{S.stop('nuci',.5);G.lockMove=99;try{G.look(...RURA,.8);await G.wait(.6);await G.talk(rura,'hel1',.5,'hel2',.7,'he2',.6,'he3');}finally{G.lockMove=0;}f.rura=1;X.odnow('tow');X.zapis();};
  X.przy('tow',()=>{X.prop('futeral',-14.75,8.42,-6.32);X.kartka('futeral',-14.32,8.486,-6.30,{w:.13,h:.10,rx:-PI/2,rz:.2,l:'Obejrzyj kwit',r:1.9,cos:.86,cb:()=>{f.kwit=1;}});
   if(!E.ma('plan'))X.kartka('plan',-11.36,8.98,-8.735,{w:.36,h:.27,rz:.04,l:'Weź plan',r:1.9,cos:.75,bierz:1,cb:()=>{E.daj('plan');f.plan=1;}});
   if(!f.rura){if(f.prac)S.loop('nuci','nuci',{vol:.75,pos:rura.pos,ref:1.6,bus:'sfx'});G.on('Przyłóż ucho do rury',RURA[0],8.96,-8.4,2.1,()=>bg(rozmowa),{cos:.35,if:()=>!(G.lockMove>0)});}});
  if(!f.prac)kiedy(()=>iz.wPrac(),async()=>{f.prac=1;G.check(...LOZKO);X.odnow('hall');X.odnow('tow');X.zapis();S.play('cue_odkryc',{vol:.35});});
  // kryjówki, które należą do sali, i kieliszki: brzęk szkła odciąga Turonia
  const kryj=(Z,L)=>{Z.J.extra.push(...L);X.zap(()=>{for(const e of L){const i=Z.J.extra.indexOf(e);if(i>=0)Z.J.extra.splice(i,1);}});},szklo=(id,x,y,z)=>{if(f.kie?.[id])return;const u=X.rz.put(x,y,z);u.cb0=()=>{(f.kie=f.kie||{})[id]=1;X.zapis();};};
  zachod(X,{szklo,idz,tr:v=>{if(!A.turon)tr=Math.min(tr,v);}});X.ws=wschod(X,{szklo,kryj,idz,tr:v=>{if(!A.turon)tr=Math.min(tr,v);}});X.og=ogrod(X,{szklo,idz,hz,tr:v=>{if(!A.turon)tr=v;}});
  // ---------- jadalnia: miejsce dziewiętnaste ----------
  X.przy('dining',Z=>{X.kartka('wizytowka',19.62,2.408,3.66,{a:[G.who],w:.15,h:.10,rx:-.35,ry:1.35,l:'Obejrzyj karteczkę',r:1.6,cos:.93,wg:1.8,blysk:{s:.8}});
   // pod obrusem można się schować: widać same nogi
   kryj(Z,[['hide',14.05,1.6,3.75,0,'obrus',.62]]);
   const M=X.goscie(STOLOWNICY.map(([n,x,z,r],i)=>[n,x,z,1.6,r,{sied:i,pat:f.kol?1:0}]));if(f.kol)return;
   X.prop('taca',19.60,2.36,4.16,0,0,0,1,2);const k=X.prop('klosz',19.60,2.37,4.16,0,0,0,1,2);let kl=null;const klucz=()=>{kl=X.rzecz('klucz1',19.60,2.386,4.16,{label:'Weź klucz',era:2,r:2,cos:.45,rx:-PI/2,ry:PI/2,blysk:{y:.05},cb:()=>{E.daj('khel');f.kol=1;X.zapis();}});};
   if(f.pok){k.position.set(19.42,2.375,4.72);klucz();return;}
   const u=G.on('Podnieś pokrywę',19.60,2.5,4.16,2,()=>{G.off(u);f.pok=1;let t=0;S.at('klosz',{x:19.6,y:2.5,z:4.16},{vol:1,ref:2.4,occ:0});G.look(19.6,2.42,4.16,.9);bg(async()=>{await G.until(dt=>{t+=dt;const a=sst(0,.7,t),c=sst(.6,1.5,t);k.position.set(19.60-.18*c,2.37+.26*a-.255*sst(1.2,1.7,t),4.16+.56*c);return t>1.75||!W.Z.dining;});if(!W.Z.dining)return;S.at('klosz',{x:19.4,y:2.4,z:4.7},{vol:.5,ref:2,occ:0,rate:1.2});
     // kiedy pokrywa stuka o talerz, wszystkie głowy patrzą już na gracza
     for(const m of M){m.pat=1;m.lt=0;if(m.c.L){m.c.L[0]=cl(wr(Math.atan2(p.x-m.x,p.z-m.z)-m.ry),-1.4,1.4);m.c.L[1]=-.12;m.c.licz();}}for(let i=0;i<4;i++)S.at('chrup',{x:13+R()*6,y:2.9,z:3+2.2*R()},{vol:.4,rate:1.3+.5*R(),ref:3,delay:.06*i});G.shock=Math.max(G.shock,.22);klucz();});},{lit:1,cos:.4,w:.7});});
  // ---------- pokój Helenki i sypialnia Hrabiny ----------
  const glowy=(x,z)=>{const N=W.Z.nurs;if(!N)return;for(let i=0;i<4;i++){const o=N.objs['lal'+i];if(o)o.rotation.y=Math.atan2(x-o.position.x,z-o.position.z);}};
  const kluczB=()=>X.rzecz('klucz2',18.28,7.625,4.62,{label:'Weź klucz',rx:-PI/2,ry:.7,r:2,cos:.4,blysk:{y:.06},cb:()=>{E.daj('kbib');f.kb=1;X.zapis();}});
  const posadz=async()=>{E.zabierz('lalka');f.lal2=1;G.quiet=1;S.play('silk',{vol:.8});X.odnow('nurs');A.spokoj=1;try{await G.wait(1.5);
    // głos za plecami
    X.snuff(.25);L.lock=5;const a=p.yaw+PI*.86,q={x:p.x-Math.sin(a)*2.4,y:p.y+.8,z:p.z-Math.cos(a)*2.4};G.fearMin=bs=.3;await G.wait(1.3);await G.line('zo1',{pos:q,ref:3});G.shock=Math.max(G.shock,.2);await G.wait(1.5);
    glowy(18.85,5.15);for(let i=0;i<4;i++)S.at('chrup',{x:12,y:8.3,z:7.3},{vol:.55,rate:1.5+.3*i,ref:2.4,occ:0,delay:.09*i});await G.wait(1.1);
    // konik kołysze się sam; w środku coś grzechocze, a za trzecim razem wypada
    X.du.konik(.26,9);for(let i=0;i<3;i++){await G.wait(1.15);S.at('brzdek',{x:18.8,y:8.2,z:5.1},{vol:.45+.15*i,rate:.9+.1*i,ref:2.6,occ:0});}
    f.kbk=1;if(W.Z.nurs){kluczB();S.at('klucz',{x:18.3,y:7.7,z:4.6},{vol:1.1,ref:3,occ:0});}X.zapis();await G.wait(1);
   }finally{G.quiet=0;A.spokoj=0;G.fearMin=bs=0;L.lock=Math.min(L.lock,.3);}};
  X.przy('nurs',()=>{X.kartka('zosia',11.86,7.985,8.05,{w:.12,h:.08,rx:-.22,ry:3.04+PI,l:'Obejrzyj karteczkę',r:2.9,cos:.93,if:()=>!E.ma('lalka')&&!G.quiet,blysk:f.lal2?0:{s:.7}});
   if(!f.lal){const q=LALA[lat===2?(f.lm??(f.lm=R()*3|0)):0];X.rzecz('lalz',q[0],q[1],q[2],{ry:q[3],label:'Weź lalkę',r:2.2,cos:.35,blysk:{y:.25},cb:()=>{E.daj('lalka');f.lal=1;X.zapis();}});}
   // ktoś stoi przy łóżku twarzą do ściany; bez lalki odwraca się do gracza
   X.goscie([['moon',16.95,-2.05,7.6,.12,{pat:0,mama:1}]]);
   if(f.lal2){X.prop('lalz',11.86,7.92,8.2,3.04);glowy(18.85,5.15);}else G.on('Posadź lalkę',11.86,8.15,8.05,3.1,()=>bg(posadz),{cos:.86,w:.6,if:()=>E.ma('lalka')&&!G.lockMove});
   if(f.lal2&&!f.kb){f.kbk=1;kluczB();}});
  bg(()=>G.until(()=>{if(f.lal)for(const m of A.mobs)if(m.mama&&!m.zw&&!A.seen(m)){m.zw=1;m.face=1;m.ry=Math.atan2(p.x-m.x,p.z-m.z);m.c.o.rotation.y=m.ry;m.pat=1;}return false;}));
  // ---------- gabinet: szafa, która zamiast zamka ma tarczę ----------
  // świeca na balustradzie przy górnych drzwiach: zapala się sama, kiedy Turoń dobija się do dolnych
  X.przy('lib',Z=>{kryj(Z,[X.pj.kryjowka,['hide',-15.6,1.6,-5.72,0,'blat',.60],['hide',-15.7,1.6,3.72,0,'blat',.58]]);szklo('b1',-14.62,2.38,3.62);szklo('b2',-15.05,2.40,-5.05);szklo('b3',-14.72,2.40,-5.22);
   let gs=null;X.swG=n=>{const[x,y,z]=SWG;X.prop('swiec',x,y,z);X.spark(x,y+.19,z,.62);if(n)S.at('zapal',{x,y,z},{vol:1.2,ref:5,occ:0});if(gs)return;gs={x:x+.10,y:y+.42,z,R:8,k:0,c:[1,.60,.27]};const g=gs;let on=1;X.zap(()=>{on=0;});bg(()=>G.until(dt=>{const v=on&&W.cur==='lib'&&!iz.wPrac();g.k+=((v?2.1:0)-g.k)*Math.min(1,dt*2.5);if(v&&!G.ghost)G.ghost=g;else if((!v&&g.k<.05||!on)&&G.ghost===g)G.ghost=null;if(!on)gs=null;return!on;}));};if(f.ucz)X.swG(0);X.zap(()=>{X.swG=null;});});
  X.przy('lib',()=>{X.prop('szz',SZAFA[0],1.6,SZAFA[1],PI/2);const dr=X.prop('szd',...sw(-.265,.2,.362),PI/2),hg=X.prop('szg',...sw(0,1.62,.378),PI/2),hm=X.prop('szm',...sw(0,1.62,.383),PI/2),T=f.zt||(f.zt=[7.6,21]);
   // tabliczka pod tarczą
   const c=document.createElement('canvas');c.width=768;c.height=256;const g=c.getContext('2d');g.fillStyle='#8a6a30';g.fillRect(0,0,768,256);for(let i=0;i<900;i++){g.globalAlpha=.05+.08*R();g.fillStyle=R()<.5?'#2a1c08':'#dcb869';g.fillRect(R()*768,R()*256,20+R()*90,1);}g.globalAlpha=1;g.strokeStyle='#2a1a06';g.lineWidth=5;g.strokeRect(14,14,740,228);g.fillStyle='#1c1104';g.textAlign='center';g.font='italic 700 76px Corm, serif';g.fillText('Godzina, o której',384,112);g.fillText('przestaliśmy się starzeć.',384,196);const tb=X.plansza(c,...sw(0,1.2025,.3735),.335,.112,{ry:PI/2,N:[.62,.60,.55]});
   const gr=new THREE.Group();gr.position.copy(dr.position);gr.rotation.y=PI/2;W.sc.add(gr);X.zap(()=>W.sc.remove(gr));gr.updateMatrixWorld(true);for(const o of[dr,hg,hm,tb])gr.attach(o);
   const rys=()=>{hg.rotation.z=-T[0]/12*2*PI;hm.rotation.z=-T[1]/60*2*PI;};rys();X.zegS={T,rys,gr};
   if(!f.wsk){X.prop('hand1',...sw(0,.95,.09),PI/2);if(f.zeg)X.odslon();}if(f.zeg){gr.rotation.y=PI/2-1.95;X.kartka('ksiega',...sw(0,.325,.18),{w:.43,h:.298,ry:PI/2,rx:-.72,l:'Obejrzyj księgę',r:2.1,cos:.6,v:1,wg:.8,N:[.36,.34,.30],jas:.15});}
   else G.on('Obejrzyj zegar',...sw(0,1.62,.40),3,()=>bg(tarcza),{cos:.5,if:()=>!G.camF&&!(G.lockMove>0)});});
  X.odslon=()=>{const q=sw(0,.95,.16);const u=G.on('Weź wskazówkę',...q,2,()=>{G.off(u);if(k)X.blysk.rm(k);f.wsk=1;E.daj('wsk');X.odnow('lib');bg(ucieczka);},{v:1,cos:.6,w:.85}),k=X.blysk.add(q[0],q[1]+.3,q[2],{});X.zap(()=>X.blysk.rm(k));};
  // zbliżenie na tarczę: obie wskazówki przesuwa się osobno
  async function tarcza(){const q=X.zegS;if(!q)return;const T=q.T,C=sw(0,1.62,.38);G.lockMove=99;let a=0;const c0=G.cam.position.clone(),y0=p.yaw,p0=p.pitch,dy=wr(PI/2-y0),far=G.port?1.02:.80;G.camF=c=>{a=Math.min(1,a+.05);const e=a*a*(3-2*a);c.position.set(c0.x+(C[0]+far-c0.x)*e,c0.y+(C[1]-.185-c0.y)*e,c0.z+(C[2]-c0.z)*e);c.rotation.set(p0*(1-e),y0+dy*e,0,'YXZ');};
   const ok=await ui.tarcza({cam:G.cam,c:C,r:.198,T,rys(){q.rys();},klik(){S.play('zabek',{vol:.5,rate:.9+.2*R()});},ok:()=>{const g=T[0]%12,m=T[1]%60;return m>55.4&&m<58.6&&(g>11.55||g<.12);},stop:()=>G.dead||A.turon?.hot});
   if(ok){f.zeg=1;S.play('klucz',{vol:1});S.play('zebatki',{vol:.6});await G.wait(.7);S.at('szafa',{x:C[0],y:2.6,z:C[2]},{vol:.9,ref:2.4,occ:0,rate:.85});let t=0;await G.until(dt=>{t+=dt;q.gr.rotation.y=PI/2-1.95*sst(0,1.6,t);return t>1.6;});}
   let b=0;const c1=G.cam.position.clone(),e1=wr(PI/2);G.camF=c=>{b=Math.min(1,b+.07);const e=b*b*(3-2*b);c.position.set(c1.x+(c0.x-c1.x)*e,c1.y+(c0.y-c1.y)*e,c1.z+(c0.z-c1.z)*e);c.rotation.set((ok?-.62:0)*e,e1,0,'YXZ');};await G.wait(.5);p.yaw=PI/2;p.pitch=ok?-.62:0;G.camF=null;G.lockMove=0;if(ok){X.odnow('lib');X.zapis();}}
  // ---------- dom się budzi: Turoń dobija się do biblioteki, zostaje droga górą ----------
  const glosny=T=>S.at('rzez',{x:T.x,y:T.y+1.8,z:T.z},{vol:1.1,rate:.8,ref:3,occ:0});
  async function ucieczka(){f.ucz=1;f.tur=1;tr=1e9;const wBib=()=>['lib','gabinet'].includes(gdzie());X.zapis();G.quiet=1;bs=1;const n=f.nc||0,zl=()=>(f.nc||0)!==n||G.dead;const D=W.D.lib;if(h)hz();
   if(wBib()){if(D.open>.05){D.slam=1;W.shut('lib',1);S.at('trzask',{x:D.x,y:3,z:D.zz},{vol:1,ref:7,occ:0});}
    await G.wait(1.4);S.play('zegary',{vol:1});G.shake=.3;G.fearMin=.35;S.music('groza',{vol:.4,fade:1});await G.wait(2.2);X.swG?.(1);
    if(A.turon)A.kill();const T=await tur('h6');T.calm=true;T.mode='go';T.go=[-8.75,4,1.4];S.at('roar',{x:-6,y:3,z:3},{vol:1.1,ref:7,rate:.82,occ:0});let t=0,s=0;const dl=[19,15,11][lat];
    await G.until(dt=>{if(zl())return true;t+=dt;const u=Math.min(1,t/dl);if((s-=dt)<0){s=.85-.40*u+.25*R();const at={x:-9.5,y:2.8,z:4};S.at('stuk',at,{vol:.9+.4*u,rate:.5+.12*R(),ref:4,occ:0});S.at('drap',at,{vol:1,rate:.8+.3*R(),ref:3,occ:0});G.shake=Math.max(G.shake,.05+.08*u);}G.fearMin=.25+.25*u;D.open=(.006+.018*u)*Math.abs(Math.sin(t*23));return t>dl;});
    D.open=0;if(!zl()){T.calm=false;D.lock=0;D.slam=1;D.slow=1;W.open('lib',0,{x:-8.75,z:4});S.at('trzask',{x:-9.7,y:2.8,z:4},{vol:1.2,ref:7,occ:0});G.shock=Math.max(G.shock,.4);T.x=-9.2;T.na='l1';
     // nie wie, gdzie jest gracz: biegnie tylko za świeżym hałasem, a inaczej idzie tam, skąd ostatnio coś słyszał
     const g=G.gl&&G.t-G.gl.t<60?G.gl:null,sw=g&&G.t-g.t<2.2&&!G.hid&&wBib();if(sw){T.tx=g.x;T.tz=g.z;A.spot(T,'hałas',1);}else{glosny(T);const c=g&&'lu'.includes(A.blisko(g.x,g.z,g.y)[0])||g&&pokoj(g.x,g.y,g.z)==='gabinet'?g:{x:-15.2,y:1.6,z:6.4};idz(c.x,c.z,c.y,'kroki',22);T.srch=[1,2,3][lat];}}}
   G.fearMin=0;bs=0;await G.until(()=>{if(zl())return true;if(tr>1e8)tr=2;return iz.wPrac()&&W.D.tow.to===0;});
   G.fearMin=0;bs=0;G.quiet=0;}
  if(f.wsk&&!iz.wPrac())bg(ucieczka);
  podlogi(X);
  // ---------- pomoc na żądanie ----------
  X.cel=()=>!f.tab?{t:'Klucz do pracowni wisi w kuchni.',w:'r0',p:[24.6,-2.45,-5]}:!f.prac?{t:'Pracownia: piętro, lewa strona. Schody są całe tylko w świetle.',w:'g1',p:[-9.4,7.7,-4.8]}:!f.rura?{t:'Ktoś nuci w rurze na ścianie.',w:'t2',p:[-12,7.7,-7.6]}
   :f.wsk?['lib','gabinet'].includes(gdzie())&&W.D.up.bolt?{t:'Z biblioteki wychodzi się także górą, z galerii. Można też przeczekać w ukryciu.',w:'u4',p:[-10.6,7.1,3.9]}:{t:'Zanieś wskazówkę do pracowni i zamknij za sobą drzwi.',w:'g1',p:[-10.6,7.7,-4.8]}:f.kb?f.zeg?{t:'Weź wskazówkę.',w:'s3',p:[-20.6,1.7,-3.93]}:{t:'Biblioteka, za nią gabinet. Wszystkie zegary w domu stoją na tej samej godzinie.',w:'s3',p:[-20.4,1.7,-3.93]}
   :f.lal2?{t:'Klucz leży przy koniku.',w:'n4',p:[18.3,7.7,4.6]}:!f.kol?{t:'Kolację podano. Miejsce dziewiętnaste.',w:'d4',p:[20.4,1.7,3]}:!f.lal?{t:'Jedno krzesło przy stoliku lalek jest puste. Zosia śpi u Mamy.',w:'b3',p:[17,7.7,-3.6]}:{t:'Jedno krzesło przy stoliku lalek jest puste.',w:'n2',p:[12,7.7,7]};
  // koniec rozdziału: wskazówka jest w pracowni, a drzwi są zamknięte
  await G.until(()=>f.wsk&&iz.wPrac()&&W.D.tow.to===0&&W.D.tow.open<.05&&!G.dead&&!G.loading&&G.lockMove<=0);};};
