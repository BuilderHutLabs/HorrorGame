// Poniedziałek, od zmierzchu do dyżuru. W niedzielę szukało się rzeczy, w poniedziałek szuka się imion.
// Łańcuch: list pod drzwiami → szatnia (spis, kieszenie) → głos z rury i wrona → wizytówki na stole → imię wrony → klucz → wieża nad strychem → ucieczka.
// Obok: niedźwiedź, który też ma imię (imie.js), i błazen w pustej sali balowej (blazen.js).
// Flagi: zm przebudzenie, list2 list, sz1 był w szatni, ks {nr: przeszukana kieszeń}, nr {b, w} kto jest kim, las laska, rek rękawiczka przywiązana,
// fh głos z rury, fh2 po spotkaniu z wroną, wab wrona krąży, kn klucz, mech mechanizm, uch ucieczka, pok2 pokrywa na stole.
import {S} from './audio.js';
import {ui} from './ui.js';
import {pokoj} from './drzwi.js';
import {zoneAt} from './world.js';
import {LOZKO,rura} from './izba.js';
import {dom} from './dom.js';
import {FS,HAK} from './szatnia.js';
import {OKR,losuj,kieszen,miejsce} from './imiona.js';
import {imie} from './imie.js';
import {wrona} from './wrona.js';
import {blazen} from './blazen.js';
import {wieza} from './wieza.js';
const R=Math.random;
// kto siedzi przy stole: [miejsce, kto]
const STOL=[[1,'dom1'],[2,'cat'],[4,'vol3'],[6,'fox'],[8,'owl'],[10,'dom2'],[13,'swan'],[14,'vol2'],[16,'peacock']];
// goście w sieni: najpierw stoją inaczej niż wczoraj, a po krzyku wrony wszyscy zaglądają w dół schodów do szatni
const SIEN=[[['owl',-4.7,4.6,2.0],['stork',5.7,1.3,-1.9],['moon',-7.0,-2.2,2.2],['fox',3.9,7.2,-2.7]],[['owl',.6,-2.9,2.45],['stork',2.0,-2.3,2.95],['moon',-.7,-4.6,1.75],['fox',3.6,-2.6,-2.9]]];
export const pon=X=>{const{G,W,A,L,p,H,PI,cl,sst,bg}=X,iz=X.iz;
 return async fresh=>{const f=G.f,lat=f.lat,E=X.eq,kiedy=(c,fn)=>bg(async()=>{await G.until(c);await fn();}),gdzie=()=>pokoj(p.x,p.y,p.z);
  X.doors(['din','bed','cha','mir','ora','ves','tow','nurs','lib','ball','nb','up','kor','szat'],{key:{att:'knak'},kl:['gar']});Object.assign(W.D.front,{lock:2,kl:1,gra:1,open:0,to:0,nosol:0});
  E.znak('tow',0,1);E.znak('nurs',1,-1);E.znak('lib',2,1);E.znak('ball',3,1);
  f.nr=f.nr||losuj(lat);f.ks=f.ks||{};f.zl0=f.zl0??(f.zl||0);L.have=true;G.setFull(false);X.zk.push(()=>{G.day=0;});
  ui.veil(1,0);await G.place(...(f.zm&&fresh&&f.gp||LOZKO),['hall','tow']);
  ui.play(1);G.quiet=0;X.stolik();iz.otworz(f.dzw||0);iz.rygiel();iz.obraz(2);iz.zycie();
  const D_=dom(X,{zajete:()=>!!G.scena,mis:{cd:20,scn:(a,b,ok)=>!f.cmb&&D_.miejsce(a,b,q=>{const w=D_.sciana(...q);return w>1.5&&w<4.8&&ok(q);}),stop:()=>!f.sz1||!f.fh2||!!X.wr?.jest()||!!G.scena}}),{idz,kryj}=D_,I=imie(X,D_);X.wr=wrona(X,D_,I);X.zk.push(()=>{X.wr=null;G.scena=0;});
  // ---------- 1. zmierzch: budzi jedno tyknięcie zegara, który ma stać ----------
  const zmierzch=async()=>{G.lockMove=99;G.quiet=1;L.have=false;G.day=.42;bg(()=>G.until(dt=>{G.day=Math.max(0,G.day-dt*.0052);return G.day<=0;}));await G.wait(1.6);
   S.at('zabek',{x:0,y:10,z:-5.6},{vol:1.7,rate:.5,ref:9,occ:0,wet:1});await G.wait(1.7);S.play('silk',{vol:.7,rate:.7});const t0=G.t;G.camF=c=>{const k=G.t-t0,o=sst(3.4,4.9,k);c.position.set(-11.32-.42*o,8.44+.72*o+.010*Math.sin(k*1.7),-2.34-.35*o);c.rotation.set(-.20+.02*Math.sin(k*.6)+.02*o,PI/2-.04-.72*o,.42*(1-o),'YXZ');};
   ui.veil(0,2.2);await G.wait(2);ui.card('Poniedziałek');await G.wait(3.4);G.camF=null;G.lockMove=0;L.have=true;await G.wait(1.3);
   S.at('kartka',{x:-10.4,y:7.7,z:-4.8},{vol:1,ref:3,occ:0});f.zm=1;X.odnow('tow');G.look(-10.7,7.7,-4.75,1.1);S.music('groza',{vol:.24,fade:6});G.quiet=0;X.zapis();};
  if(f.zm){ui.veil(0,1.4);S.music('groza',{vol:.24,fade:6});}else bg(zmierzch);X.gotowe=1;
  X.przy('tow',()=>{X.prop('futeral',-14.75,8.42,-6.32);if(f.zm&&!f.list2)X.kartka('list2',-10.75,7.612,-4.75,{w:.34,h:.45,rx:-PI/2,rz:PI/2-.35,l:'Weź list',r:2.2,cos:.3,bierz:1,blysk:{},N:[.36,.345,.315],cb:()=>{f.list2=1;X.zapis();}});});
  // ---------- 2. sień ----------
  X.przy('hall',()=>{if(f.imw)return;X.goscie(SIEN[f.fh2?1:0].map(([n,x,z,ry])=>[n,x,z,1.6,ry,{pat:1,sh:f.fh2?6:9}]));});
  // ktoś w ubraniu gracza stoi tam, gdzie gracza ostatnio złapano, i ma taką samą lampę
  {const z=f.zl0,zn=z&&zoneAt(z.x,z.y+.4,z.z),ok=z&&!['gar','front','taj','tow','por','cha','cry','ora','mir'].includes(zn)&&Math.abs(W.ground(z.x,z.z,z.y+.2,2,.6,1)-z.y)<.4,[x,y,q,ry]=ok?[z.x,z.y,z.z,R()*6]:[-7.9,7.6,-2.2,2.75];if(!f.bli)X.przy(ok?zn:'hall',()=>{const M=X.goscie([[G.who==='t'?'vol4':'vol1',x,q,y,ry,{pat:0,sh:7,bli:1}]]),od=G.who==='t'?.46:1.04,ka=[.7,-.7,1.5,-1.5,2.4,-2.4].find(a=>!W.blocked(x+Math.sin(ry+a)*od,q+Math.cos(ry+a)*od,y,.16,3))??.7,l=X.prop('lan',x+Math.sin(ry+ka)*od,y+.283,q+Math.cos(ry+ka)*od,ry,0,0,1);X.zap(()=>{M.length=0;});void l;});
   // znika, kiedy gracz się odwróci
   bg(()=>G.until(()=>{if(f.bli)return true;const m=A.mobs.find(m=>m.bli);if(!m)return false;if(m.lit)m.wi=1;if(m.wi&&!A.seen(m)&&H(m.x-p.x,m.z-p.z)>3){f.bli=1;X.odnow(zoneAt(m.x,m.y+.4,m.z));return true;}return false;}));}
  // ---------- 3. szatnia: spis na ladzie, numery, kieszenie ----------
  const ile=()=>Object.keys(f.ks).length;
  const siegnij=async nr=>{f.ks[nr]=1;S.play('silk',{vol:.9,rate:.8});const k=kieszen(nr,f.nr);await G.wait(.45);if(k==='swieca'){if(lat)E.daj('swieca');else X.nf.dolej(.4);}else{await X.note(k);if(k==='rekp'&&!f.rek)E.daj('rekaw');}X.odnow('szat');X.zapis();};
  X.przy('szat',Z=>{const M=Z.J.marks;if(!f.sz1){f.sz1=1;X.zapis();}
   X.kartka('wykaz',5.95,FS+1.066,.15,{w:.33,h:.44,rx:-PI/2,ry:PI/2,l:'Obejrzyj spis',r:1.9,cos:.5,blysk:{y:.05}});
   for(const s in OKR){const nr=+s,[x,,z,ry]=M['ok'+OKR[s][0]],a=Math.sin(ry),b=Math.cos(ry);if(!f.ks[nr])G.on('Sięgnij do kieszeni',x+a*.14,FS+.98,z+b*.14,1.55,()=>bg(()=>siegnij(nr)),{lit:1,cos:.62,if:()=>!G.camF&&!(G.lockMove>0)});
    // laska wisi obok płaszcza, w którym była recepta na kolano
    if(nr===f.nr.b&&!f.las)X.rzecz('laska',x+.33,HAK+.016,z,{ry:PI/2,label:'Weź laskę',r:1.8,cos:.6,zas:2.4,blysk:{y:-.35,s:.6},cb:()=>{f.las=1;E.daj('laska');}});}
   const m=M.maly;if(!f.rek)G.on('Przywiąż rękawiczkę',m[0]+.1,FS+.95,m[2],1.9,()=>bg(przywiaz),{cos:.4,if:()=>E.ma('rekaw')&&!(G.lockMove>0)&&!G.scena});else X.prop('rekm',m[0]+.17,FS+.62,m[2]-.17,PI/2,0,.1);});
  // druga rękawiczka wróciła na sznurek: ktoś mały zbiega między płaszczami i dzwoni przy ladzie
  const przywiaz=async()=>{E.zabierz('rekaw');f.rek=1;S.play('silk',{vol:.8});X.odnow('szat');X.zapis();await G.wait(2.2);const k={x:-8.4,z:6.44,vx:0,vz:0,r:.36};X.sz.kto.push(k);const P=[[-2.35,6.44],[-2.35,3.56],[4.9,3.56],[5.1,2.1]];let i=0,s=0;S.at('chichot',{x:-8.4,y:FS+1,z:6.44},{vol:.5,ref:2.6,occ:0});
   await G.until(dt=>{const[a,b]=P[i],dx=a-k.x,dz=b-k.z,d=H(dx,dz),v=3.1;if(d<.12)return++i>=P.length;k.vx=dx/d*v;k.vz=dz/d*v;k.x+=k.vx*dt;k.z+=k.vz*dt;if((s-=dt)<0){s=.23;S.at('st'+(1+(R()*6|0)),{x:k.x,y:FS+.1,z:k.z},{vol:.42,rate:1.5,ref:3,occ:0});}return false;});X.sz.kto=X.sz.kto.filter(q=>q!==k);await G.wait(.5);S.at('dzwonek',{x:6.05,y:FS+1.15,z:1.95},{vol:.9,ref:3.4,occ:0,rate:1.5});};
  // ---------- 4. fałszywa Helenka: to samo zdanie, co wczoraj, tylko teraz nie z rury ----------
  const falszywa=async()=>{f.fh=1;await G.line('he12',{pos:{x:-8.9,y:-.55,z:4.9},fx:'tuba',ref:4.5});await G.wait(1.6);
   const k={x:-2.35,z:6.44,vx:0,vz:0,r:.52};X.sz.kto.push(k);bg(()=>G.until(dt=>{k.vx=-1.25;k.x+=k.vx*dt;if(k.x>-8.3&&p.y<FS+1.2)return false;X.sz.kto=X.sz.kto.filter(q=>q!==k);return true;}));
   let faza=0,ft=0;const M=await X.wr.stan([-8.36,6.46,FS],{ry:-PI/2,sh:9.5,cicho:1,stoi:1,tylem:1,dl:1e9,tick:(dt,m,d)=>{m.zly=m.zly2||(m.zly2=()=>{});m.skad='h8';m.c.o.rotation.y=m.ry=-PI/2;if(faza<2){m.hl=0;m.c.L[0]=0;}ft+=dt;
     if(!faza&&d<4.6&&p.z>4.4&&(m.lit||A.seen(m))&&W.los(p.x,p.z,m.x,m.z,FS+1.5,2)){faza=1;ft=0;bg(()=>X.wr.glos({x:m.x,y:m.y+1.6,z:m.z},'he12'));}
     if(faza===1&&ft>1.9){faza=2;ft=0;G.look(m.x,m.y+1.62,m.z,.5);}
     // głowa obraca się do tyłu, a ciało nie
     if(faza===2){const e=sst(.1,1.0,ft);m.c.L[0]=m.hl=2.75*e;m.c.L[2]=.5*sst(.7,1.1,ft);m.c.licz();G.fearMin=.5*e;if(ft<dt*1.5||(m.ch=(m.ch||0)-dt)<0){m.ch=.22;S.at('chrup',{x:m.x,y:m.y+1.6,z:m.z},{vol:.8,rate:1.1+.4*R(),ref:3,occ:0});}if(ft>1.7&&!m.kr)X.wr.kracz(m);}}});
   f.fh2=1;f.wab=1;X.wr.cd([60,45,30][lat]);if(!M.kr){f.tur=1;D_.tr=Math.min(D_.tr||20,20);}X.odnow('hall');X.zapis();};
  if(f.fh&&!f.fh2){f.fh2=1;f.wab=1;f.tur=1;D_.tr=25;}
  if(!f.fh){let t=0;kiedy(dt=>{if(W.cur!=='szat'||p.y>FS+.5)return false;if(!G.mowi&&!G.scena)t+=dt;const n=ile();return(n>2||n&&t>45||t>80)&&!G.camF&&!(G.lockMove>0)&&H(p.x+8.9,p.z-4.9)>6;},falszywa);}
  // ---------- 5. jadalnia: numer okrycia jest numerem miejsca ----------
  X.przy('dining',()=>{X.goscie(STOL.map(([n,k],i)=>{const[x,z,ry]=miejsce(n).s;return[k,x,z<4?2.93:5.27,1.6,ry,{sied:i,pat:1}];}));X.kartka('wizytowka',19.62,2.408,3.66,{a:[G.who],w:.15,h:.10,rx:-.35,ry:1.35,l:'Obejrzyj karteczkę',r:1.6,cos:.93,wg:1.8});
   X.prop('taca',19.60,2.36,4.16,0,0,0,1,2);const k=X.prop('klosz',19.60,2.37,4.16,0,0,0,1,2),kartka=()=>X.kartka('nieod',19.60,2.384,4.16,{w:.17,h:.13,rx:-PI/2,ry:PI/2+.1,era:2,l:'Obejrzyj kartkę',r:1.9,cos:.6,if:()=>L.r>1||G.full});if(f.pok2){k.position.set(19.42,2.375,4.72);kartka();return;}
   const u=G.on('Podnieś pokrywę',19.60,2.5,4.16,2,()=>{G.off(u);f.pok2=1;let t=0;S.at('klosz',{x:19.6,y:2.5,z:4.16},{vol:1,ref:2.4,occ:0});bg(async()=>{await G.until(dt=>{t+=dt;const a=sst(0,.7,t),c=sst(.6,1.5,t);k.position.set(19.60-.18*c,2.37+.26*a-.255*sst(1.2,1.7,t),4.16+.56*c);return t>1.75||!W.Z.dining;});if(W.Z.dining)kartka();X.zapis();});},{lit:1,cos:.4,w:1.1});});
  // ---------- pokoje po niedzieli ----------
  X.przy('kit',()=>X.prop('tabl',24.4,-1.22,-5.585));
  X.przy('nurs',()=>{X.prop('lalz',11.86,7.92,8.2,3.04);const N=W.Z.nurs;for(let i=0;i<4;i++){const o=N?.objs['lal'+i];if(o)o.rotation.y=Math.atan2(18.85-o.position.x,5.15-o.position.z);}});
  X.przy('lib',()=>{const sw=(a,b,c)=>[-21.28+c,1.6+b,-3.93-a];X.prop('szz',-21.28,1.6,-3.93,PI/2);X.prop('szd',...sw(-.265,.2,.362),PI/2);X.prop('szg',...sw(0,1.62,.378),PI/2).rotation.z=-(11.95/12)*2*PI;X.prop('szm',...sw(0,1.62,.383),PI/2).rotation.z=-(57/60)*2*PI;});
  // ---------- pracownia: domek dla lalek i rura ----------
  iz.domek(v=>{const T=A.turon;if(!T||T.off||T.y<FS-.2)return false;v[0]=T.x;v[1]=T.y;v[2]=T.z;return true;});
  X.rura([35,55,70][lat],()=>{if(A.turon)idz(10.9,4.2,7.6,'głos',60);},()=>{const k=f.rl=f.rl||{};for(const[id,ok]of[['hp7',f.kn&&!f.mech],['hp5',f.imw],['hp6',f.kn],['hp2',f.fh2],['hp3',f.cmb||f.fh2],['hp1',!f.sz1||!f.fh2],['hp4',f.sz1],['he15',1]])if(ok&&!k[id]){k[id]=1;X.wr?.slysz(id);return id;}return null;});
  // ---------- 6. błazen, 8. wnętrze zegara ----------
  blazen(X,D_,I);const Wz=wieza(X,D_,I);
  // ---------- pomoc na żądanie ----------
  X.cel=()=>!f.list2&&f.zm?{t:'Pod drzwiami leży list.',p:[-10.75,7.6,-4.75]}:!f.sz1?{t:'Szatnia jest pod dużymi schodami, po prawej.',w:'f0',p:[3.6,1.7,-5.25]}:!f.ks[f.nr.w]&&!f.kar.length?{t:'Na ladzie leży spis okryć. W kieszeniach coś zostało.',w:'f5',p:[5.95,-.8,.15]}
   :!f.imw?!f.kar.includes(f.nr.w)?{t:'Numer okrycia jest numerem miejsca przy stole. Na odwrocie wizytówki stoi nazwisko.',w:'d3',p:[16,2.4,4.1]}:f.im[f.nr.w]?.z?{t:'Przy Hrabim wizytówka kłamie. Przeczytaj ją jeszcze raz, kiedy go nie ma.',p:null}:{t:'Kto szuka dzieci? Kiedy stanie w świetle, powiedz imię.',p:null}
   :!f.kn?{t:'Podnieś klucz.',p:f.kkn?[f.kkn[0],f.kkn[1]+.1,f.kkn[2]]:null}:!f.mech?{t:'Klucz ma kwadratowe gniazdo. Na strychu są drzwi, które mają kwadratowy trzpień.',w:'a1',p:[-2.3,15,2.9]}:{t:'Wróć do pracowni i zamknij za sobą drzwi.',w:'g1',p:[-10.6,7.7,-4.8]};
  // koniec: gracz jest z powrotem w pracowni, a drzwi są zamknięte
  await G.until(()=>f.uch&&iz.wPrac()&&W.D.tow.to===0&&W.D.tow.open<.05&&!G.dead&&!G.loading&&!G.scena&&G.lockMove<=0);void Wz;};};
