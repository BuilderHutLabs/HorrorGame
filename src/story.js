// Opowieść: narzędzia, tytuł, rozdziały 0–2
import * as THREE from 'three';
import * as GL from './gl.js';
import {S} from './audio.js';
import {ui,ekran,store,touch,inp} from './ui.js';
import {P} from './post.js';
import {STOP} from './game.js';
import {loadChar,Char,Turon} from './chars.js';
import {zoneAt} from './world.js';
import {N,WHO} from './text.js';
import {Rece} from './rece.js';
import {RZ,MASKI} from './rzeczy.js';
import {east,west} from './story2.js';
import {garden,ball} from './story3.js';
import {duchy} from './duchy.js';
import {rzut} from './rzut.js';
const {U}=GL,V3=THREE.Vector3,H=Math.hypot,PI=Math.PI,cl=(x,a,b)=>x<a?a:x>b?b:x,sst=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);};
// czego nie da się wziąć do ręki, o tym mówi tylko podpis u dołu
const MYSL=new Set(['kreski','hustawka','lalki','lustro','dzwonki','zegary','fresk','fresk2']);
for(const id in MASKI){const R=MASKI[id];N['m_'+id]=()=>['Maska: '+WHO[id],R?`<p>Od środka jest podpisana:</p><p class="me">${R.join('<br>')}</p>`:'<p>Od środka nie ma nic.</p>','print'];}
export function story(G){const W=G.W,A=G.ai,L=G.lamp,p=G.p,X={G,W,A,L,p,H,PI,cl,sst};
 // ---------- narzędzia ----------
 const bg=X.bg=f=>{Promise.resolve().then(f).catch(e=>{if(e!==STOP)console.error(e);});};
 X.loops=()=>store.get('loops',0);
 // rzeczy ustawione w rozdziale (znikają przy zmianie)
 let props=[];X.prop=(n,x,y,z,ry=0,rx=0,rz=0,s=1)=>{const g=W.item(n);g.position.set(x,y,z);g.rotation.set(rx,ry,rz,'YXZ');g.scale.setScalar(s);const Z=W.Z[X.za(x,y,z)]||W.Z[W.cur];if(Z)g.zone(Z);props.push(g);return g;};X.drop=g=>{W.kill(g);props=props.filter(q=>q!==g);};
 let sparks=[];X.spark=(x,y,z,s=.3)=>{const f=G.spark(s);f.position.set(x,y,z);sparks.push(f);return f;};X.unspark=f=>{G.unspark(f);sparks=sparks.filter(q=>q!==f);};
 X.za=(x,y,z)=>GLz(x,y+.3,z);
 X.clean=()=>{for(const g of props)W.kill(g);props=[];for(const f of sparks)G.unspark(f);sparks=[];X.du?.reset();if(X.rz)X.rz.auto=0;X.zegar(null);A.clear(1);A.kill();for(const a of[...G.actors])G.rm(a);if(X.zk)for(const f of X.zk)f();X.zk=[];X.mk={};A.grace=3;for(const k of['onheard','tspot','onlamp','onban','ondoor','onlocked','oncaught','onfell','ontspot','zoneCb','pushX','iceAt','oncrunch','onhide'])G[k]=null;Object.assign(G,{gold:null,ghost:null,sit:0,beacon:null,cold:0,mir:null,camF:null,nowaltz:0,crowd:1,quiet:0,snowIn:0,snowNow:0,nohand:0,slow:0,roll:0,fovA:0,fearMin:0,lockMove:0,lockLook:0,lockUse:0,expMul:1,hid:null,bl:null});G.szp.off();X.rz?.clean();L.ban=0;L.hold=0;L.out=false;A.still=false;A.wipe();W.keepVis=[];ui.slit(null);ui.goal('');G.gp=G.gpL=null;for(const k of['tyka','nuci','pozy','ogien','zeg'])S.stop(k);};
 X.zk=[];
 // kartka: treść do przeczytania i na stałe w dzienniku
 // rzecz do wzięcia w ręce (rece.js), a gdy się nie wczyta: zwykła kartka z treścią. W dzienniku zostaje tekst
 const dl=G.rece=new Rece(G,RZ),PARY={wizytowki:['wiz1','wiz2']};X.note=async(id,...a)=>{const[t,h,c]=N[id](...a),L=PARY[id]||[id];let ok=!!RZ[L[0]];if(ok)for(const q of L)if(!(await dl.wez(q,...a))){ok=false;break;}if(ok)ui.keep(t,h,c);else{S.play('kartka',{vol:.6,wet:.2});await ui.note(h,c,t);}G.f['n_'+id]=1;};
 // spostrzeżenie: podpis u dołu, bez zatrzymywania gry
 X.mysl=async(id,...a)=>{const[t,h,c]=N[id](...a),L=h.split('</p>').map(q=>q.replace(/<[^>]*>/g,'').trim()).filter(Boolean);ui.keep(t,h,c);G.f['n_'+id]=1;const n=X.myN=(X.myN||0)+1;for(const q of L){if(G.mowi||n!==X.myN)break;const k=G.sayN;ui.sub('',q,1);let s=0;const T=1.3+q.length*.058;await G.until(dt=>(s+=dt)>T||G.sayN!==k||n!==X.myN);if(G.sayN!==k||n!==X.myN)return;ui.sub('','');await G.wait(.15);}};
 X.sheet=(id,x,y,z,ry,o={})=>{const g=X.prop('note',x,y,z,ry,o.rx||0,o.rz||0,o.s||1);const u=G.on('Weź kartkę',x,y,z,o.r||1.7,async()=>{await X.note(id,...(o.a||[]));o.cb?.();},{cos:.5,if:()=>g.parent,pre:()=>dl.grzej(id,...(o.a||[]))});return{g,u};};
 const grz=X.grz=(id,...a)=>{for(const q of PARY[id]||[id])dl.grzej(q,...a);};X.look=(label,id,x,y,z,r=1.7,o={})=>G.on(label,x,y,z,r,async()=>{const a=typeof o.a==='function'?o.a():o.a||[];await(MYSL.has(id)?X.mysl(id,...a):X.note(id,...a));o.cb?.();},{cos:.55,pre:()=>grz(id,...(typeof o.a==='function'?o.a():o.a||[])),...o});
 // drzwi: wszystko zamknięte poza podanymi
 X.doors=(open=[],hidden=[])=>{for(const k in W.D){const d=W.D[k];if(k==='stair')continue;const o=open.includes(k);d.lock=o?0:hidden.includes(k)||d.free?2:1;if(!o||!d.open){d.to=0;}d.slam=0;}};
 X.gate=(k,label)=>{const d=W.D[k];return G.on(label||'Zamknięte',d.x,d.y+1,d.zz,1.7,()=>{S.at('locked',{x:d.x,y:d.y+1,z:d.zz},{vol:.8});},{if:()=>d.to===0});};
 // goście: [imię,x,z,y?,obrót?]
 X.guests=async(L,q={})=>{const o=[];await Promise.all(L.map(async([n,x,z,y=1.6,ry=0,e={}],i)=>{o[i]=await A.guest(n,x,y,z,ry,{...q,...e});}));return o;};
 // gdzie czekają maski: [strefa, x, z, y, rozdział od którego, ustawienia]
 const MASK={stork:['dining',11.7,7.3,1.6,3],cat:['nurs',17.4,-3.0,7.6,3],goat:['kit',14.4,-6.4,-2.6,3],butterfly:['ora',47.0,10.6,1.6,3],peacock:['mir',24.5,7.2,1.6,3],bear:['lib',-18.9,-4.4,1.6,4],owl:['lib',-20.15,4.55,1.6,5],moon:['por',-38.6,7.4,1.6,5],death:['cha',-57.55,3.,1.92,4],swan:['gar',1.5,-72.9,0,5],fox:['tow',-13.2,-4.6,7.6,6],crow:['tow',-7.6,-3.0,14.2,6]};
 X.mk={};X.masksIn=async n=>{for(const id in MASK){const[z,x,zz,y,ch]=MASK[id];if(z!==n||(G.ch||0)<ch||G.masks.includes(id)||X.mk[id])continue;X.mk[id]=1;const m=await X.mask(id,x,y,zz,0,{keep:1});if(m){if(!W.Z[z]){A.rm(m);G.off(m.u);X.mk[id]=0;}else X.mk[id]=m;}}};
 // część zegara leci na swoje miejsce, a sień na chwilę wraca do życia
 X.fit=async(n,o={})=>{const g=W.item(n),c=[0,9.98,-5.60],s=o.s||1.05;g.zone(W.Z.hall);G.lockMove=99;L.up=false;const a={x:p.x-Math.sin(p.yaw)*.8,y:p.y+1.35,z:p.z-Math.cos(p.yaw)*.8};S.play('cue_odkryc',{vol:.9});let t=0;G.look(...c,1.);G.lockLook=99;await G.until(dt=>{t=Math.min(1,t+dt/3.1);const e=sst(0,1,t);g.position.set(a.x+(c[0]-a.x)*e,a.y+(c[1]-a.y)*e+Math.sin(e*PI)*1.2,a.z+(c[2]-a.z)*e);g.rotation.z=(1-e)*9+(o.a||0);g.rotation.y=(1-e)*5;g.scale.setScalar(.7+(s-.7)*e);G.lk={x:g.position.x,y:g.position.y,z:g.position.z,t:0,s:.5};return t>=1;});
  if(o.stay){if(X.ck)X.ck.m=g;}else W.kill(g);S.play(o.snd||'cue_zegar',{vol:1.1});G.shake=.7;G.shock=.25;G.wave(1,1.5,[0,8,-5]).catch(()=>{});await G.wait(1.6);await o.then?.();await G.wave(0,2.2,[0,8,-5]);G.lockLook=0;G.lockMove=0;L.q=1;};
 // maska: w świetle można ją zdjąć; gość opowiada i znika
 X.mask=async(id,x,y,z,ry,q={})=>{if(G.masks.includes(id))return null;const m=await A.guest(id,x,y,z,ry,{face:1,...q});m.u=G.on('Zdejmij maskę',x,y+1,z,1.75,()=>bg(async()=>{if(m.busy)return;m.busy=1;G.off(m.u);m.gone=true;L.hold=(L.hold||0)+1;A.still=true;G.lockMove=99;const o=m.c.o;G.look(o.position.x,o.position.y+1.5,o.position.z,.7);S.play('cue_odkryc',{vol:.7});await G.wait(.5);await G.line(id+'1',{o});await G.line(id+'2',{o});G.lockMove=0;S.at('burn',o.position,{vol:.8});await G.until(dt=>(m.c.m.u.uDis.value+=dt/1.7)>=1);A.rm(m);L.hold--;A.still=false;G.masks.push(id);ui.masks(G.masks.length);store.set('masks',G.masks);A.still=true;try{await G.wait(.35);await X.note('m_'+id);}finally{A.still=false;A.grace=Math.max(A.grace||0,2.5);}X.savem();if(G.masks.length===1)ui.tip('Ta maska już nie musi tańczyć. Szukaj pozostałych.',5);q.after?.();}),{lit:1,o:m.c.o,cos:.45,ry:1.6,pre:()=>dl.grzej('m_'+id)});return m;};
 X.savem=()=>{const s=store.get('save');if(s){s.masks=G.masks;s.log=ui.log;store.set('save',s);}};
 // punkt powrotu: stolik z tykającym zegarem. Stoi pod ścianą, świeci, pokazuje prawdziwą godzinę, a tam, gdzie go słychać, nikt gracza nie dosięgnie
 let zg=null,zt=0;const kat=(x,y,z,yaw)=>{let b=null,bd=1e9;const fx=-Math.sin(yaw),fz=-Math.cos(yaw);for(const r of[1.05,1.3,1.55,1.8,2.05])for(let i=0;i<28;i++){const a=i*PI/14,X_=x+Math.sin(a)*r,Z_=z+Math.cos(a)*r;let bad=0;for(const h of[1,2])if(!bad&&(Math.abs(W.ground(X_,Z_,y+.1,h,.4)-y)>.05||W.blocked(X_,Z_,y,.23,h)||W.blocked(X_,Z_,y-.35,.23,h)))bad=1;if(bad||!W.los(x,z,X_,Z_,y+.7,1))continue;for(const k in W.D){const d=W.D[k];if(Math.abs(d.y-y)<1.6&&H(d.x-X_,d.zz-Z_)<d.w/2+.75)bad=1;}if(bad)continue;
   let w=1.2,wa=null;for(let k=0;k<16;k++){const c=k*PI/8;for(let q=.24;q<w;q+=.06)if(W.blocked(X_+Math.sin(c)*q,Z_+Math.cos(c)*q,y,.02,1)&&W.blocked(X_+Math.sin(c)*q,Z_+Math.cos(c)*q,y,.02,2)){w=q;wa=c;break;}}
   const to=Math.atan2(x-X_,z-Z_);let ry=to,e=0;if(wa!=null){e=Math.atan2(Math.sin(to-wa-PI),Math.cos(to-wa-PI));ry=wa+PI+cl(e,-.6,.6);}const c=w*1.5+Math.abs(r-1.3)*.35+(1-((X_-x)*fx+(Z_-z)*fz)/r)*.30+Math.max(0,Math.abs(e)-1.1)*2;if(c<bd){bd=c;b=[X_,Z_,ry];}}return b;};
 const STOI=[[0,1.6,7.4,-2.55,6.75,PI/2],[12.4,7.6,3.2,10.42,2.62,1.27],[10.9,7.6,4,10.40,5.55,2.15],[10.7,1.6,3.6,10.42,2.42,.85],[10.7,-2.6,-2.9,10.27,-3.47,.69],[51.6,2.22,3,50.55,3.92,2.29],[0,1.6,-28.6,-1.85,-26.5,PI-.3]];
 const miejsce=([x,y,z,yaw])=>{const w=STOI.find(e=>H(e[0]-x,e[2]-z)<.3&&Math.abs(e[1]-y)<.5);return w?w.slice(3):kat(x,y,z,yaw||0);};
 X.zegar=(c,q)=>{zt++;X.zw=null;if(zg){for(const g of zg.g)W.kill(g);G.unspark(zg.s);zg=null;}G.zeg=G.safe=null;S.stop('tyka',.3);if(!c){X.rz?.przy(null);return;}const[x,y,z]=c,b=q||miejsce(c);if(!b){X.rz?.przy(null);return console.warn('zegar: brak miejsca',c);}const[a,e,ry]=b,s=Math.sin(ry),k=Math.cos(ry),at=(u,h,v)=>[a+u*k+v*s,y+h,e-u*s+v*k],Z=W.Z[X.za(a,y,e)]||W.Z[W.cur],it=(n,P)=>{const g=W.item(n);g.position.set(...P);g.rotation.set(0,ry,0,'YXZ');g.userData.py=.9;if(Z)g.zone(Z);return g;};
  const g0=it('zeg',[a,y,e]),h=it('zegg',at(-.030,.725+.187*.7,-.020+.0605*.7)),m=it('zegm',at(-.030,.725+.187*.7,-.020+.0628*.7));h.scale.setScalar(.7);m.scale.setScalar(.7);h.userData.py=m.userData.py=.05;const f=G.spark(.115);f.position.set(...at(.140,.951,.060));const me=zg={g:[g0,h,m],s:f};
  const ust=()=>{const d=new Date(),u=d.getMinutes()+d.getSeconds()/60;h.rotation.z=-(d.getHours()%12+u/60)*PI/6;m.rotation.z=-u*PI/30;};ust();let t=0;bg(()=>G.until(dt=>{if(zg!==me)return true;if((t+=dt)>5){t=0;ust();}return false;}));
  G.zeg={x:a,y,z:e,k:.62,f:[s,k]};G.safe={x:a,y,z:e,r:Math.max(2.7,H(a-x,e-z)+1.2)};S.loop('tyka','tyka',{vol:.62,pos:{x:a,y:y+.9,z:e},ref:1.3,bus:'sfx'});X.rz?.przy(G.zeg);return b;};
 // zegar staje: na czas sceny nie chroni
 X.stanal=v=>{if(!zg||!G.zeg)return;if(v){X.sf0=G.safe;G.safe=null;G.zeg.k=.10;S.stop('tyka',.05);zg.s.visible=false;}else{G.safe=X.sf0||G.safe;G.zeg.k=.62;zg.s.visible=true;S.loop('tyka','tyka',{vol:.62,pos:{x:G.zeg.x,y:G.zeg.y+.9,z:G.zeg.z},ref:1.3,bus:'sfx'});}};
 // zegar nie wyrasta na oczach: czeka, aż gracz odwróci wzrok; po złapaniu (ekran jest czarny) staje od razu
 const widac=(a,y,e)=>{const dx=a-p.x,dz=e-p.z,d=H(dx,dz);if(d>13||Math.abs(y-p.y)>3.4)return false;if(d<.8)return true;return-(dx*Math.sin(p.yaw)+dz*Math.cos(p.yaw))/d>.45&&W.los(p.x,p.z,a,e,Math.max(y,p.y)+1.1,1);};
 X.cp=(x,y,z,yaw,quiet)=>{G.check(x,y,z,yaw);X.savem();if(quiet)return;const c=G.cp,b=miejsce(c);if(!b||G.t-(X.t0||0)<1.5){X.zegar(c,b);return;}const n=++zt,wd=()=>widac(b[0],c[1],b[1])||!!zg&&!!G.zeg&&widac(G.zeg.x,G.zeg.y,G.zeg.z),go=()=>{if(n===zt)X.zegar(c,b);};if(!wd()){go();return;}X.zw=go;bg(async()=>{await G.until(()=>n!==zt||!wd());go();});};
 // co zrobić inaczej: podpowiedź po złapaniu, za każdym razem inna; potem goście i Turoń trochę łagodnieją
 const FF=touch?'Dotknij płomienia':'Naciśnij F';
 G.onhelp=(kind,n,w)=>{const T=A.turon,L_=kind==='guest'?[`Goście łapią tylko po ciemku. ${FF}, a w świetle zastygną.`,G.safe?'Przy tykającym zegarze nikt Cię nie dosięgnie. Zaczekaj tu, aż latarnia się napełni.':'Zaczekaj, aż latarnia się napełni, i dopiero wtedy idź.','Zanim światło zgaśnie, odejdź od nich jak najdalej.']:kind==='turon'&&T&&!T.calm?[w==='kryjówka'?'Widział, gdzie się chowasz. Najpierw zgub go z oczu.':w==='światło'?'Zobaczył światło. Kiedy słychać dzwonki, zgaś latarnię.':w==='kroki'||w==='drzwi'?'Usłyszał kroki. Kucnij, wtedy idziesz prawie bezgłośnie.':'Po ciemku wyczuwa tylko z bliska. Omiń go szerokim łukiem.',X.rz?.n?(touch?'Rzuć kieliszek. Pobiegnie do brzęku, a Ty przejdziesz.':'Rzuć kieliszek klawiszem Q. Pobiegnie do brzęku, a Ty przejdziesz.'):'Kiedy ryczy, masz sekundę. Biegnij, zniknij za rogiem i dopiero wtedy się schowaj.','Obserwuj, którędy chodzi, i idź za jego plecami.']:kind==='count'?['Hrabia rusza dopiero, kiedy Ty ruszysz. Złap oddech i nie stawaj w drodze.',touch?'Biegnij: przesuń palec do samego brzegu kółka.':'Biegnij: trzymaj Shift.','Idź po śladach kopyt i nie oglądaj się.']:[];const t=L_[(n-1)%3];if(t&&n<7)bg(async()=>{await G.wait(1.5);ui.tip(t,8);});};
 X.fade=async(o,s=.6)=>{ui.veil(o,s);await G.wait(s+.05);};
 X.free=async(f,t)=>{G.lockMove=99;try{await f();}finally{G.lockMove=0;}};
 // Turoń prowadzony krok po kroku
 X.tgo=async(T,L,sp)=>{T.mode='go';for(const q of L){T.go=[q[0],q[1],q[2]||sp];T.arr=false;await G.until(()=>T.arr);}};
 // coś, czego nie widać, idzie przez trawę obok gracza: staje, kiedy on staje, a potem przechodzi mu drogę
 X.unseen=()=>bg(async()=>{const u={x:-6.6,z:p.z+8,r:1.05};let off=8,v=0,sd=0,idle=0;G.unseen=u;X.zk.push(()=>{G.unseen=null;});
  const foot=(on,l)=>{S.at(on?'hoof':'gr',{x:u.x,y:.2,z:u.z},{vol:l,rate:on?.84+Math.random()*.1:.60+Math.random()*.1,ref:3.6});if(Math.random()<.4)S.at('bell',{x:u.x,y:1.6,z:u.z},{vol:.16,rate:.78+Math.random()*.2,ref:3});};
  const run=(L,sp)=>{let i=0;return G.until(dt=>{const q=L[i],dx=q[0]-u.x,dz=q[1]-u.z,d=H(dx,dz),s=Math.min(d,sp*dt);if(d<.1)return++i>=L.length;u.x+=dx/d*s;u.z+=dz/d*s;sd+=s;if(sd>.74){sd=0;const on=Math.abs(u.x)<3.5;foot(on,on?.95:.85);if(on)A.print(u.x,.004,u.z,Math.atan2(dx,dz));}return false;});};
  await G.until(dt=>{const mv=p.sp>.5;idle=mv?0:idle+dt;if(mv)off-=dt*(p.sp>3?2.1:1.4);const w=mv||idle<.8?cl((u.z-p.z-off)*1.4,0,5.2):0;v+=(w-v)*Math.min(1,dt*6);u.z-=v*dt;u.x+=(-6.2+Math.sin(u.z*.35)*.7-u.x)*Math.min(1,dt);sd+=v*dt;if(sd>.95){sd=0;foot(0,.8);}return off<-12.5||p.z<67;});
  await G.wait(.9);const z=Math.min(u.z,p.z-9);u.z=z;G.shock=Math.max(G.shock,.12);await run([[-3.8,z-.4],[4.2,z-1.6],[8.6,z-2.4]],2.7);await G.wait(1.1);S.at('clack',{x:u.x,y:1.9,z:u.z},{vol:1,rate:.9,ref:4});G.shock=Math.max(G.shock,.3);await G.wait(.9);S.at('galaz',{x:u.x+2,y:1,z:u.z},{vol:.9,ref:3});await run([[15,z+1],[25,z+4]],4.6);G.unseen=null;});
 // kula WTEDY wokół punktu na chwilę
 X.snuff=(q=.35)=>{if(L.up){L.up=false;S.play('blow',{vol:.9});}L.lock=1.6;L.q=Math.min(L.q,q);};
 // zegar w sieni: wskazówki, serce, klucz
 X.clock=Z=>{const c=[0,9.98,-5.60];const put=(n,s,a,v=1)=>{const g=W.item(n);g.position.set(...c);g.rotation.z=a;g.scale.setScalar(s);g.visible=!!v;g.zone(Z);return g;};const h=X.ck={h:put('hand1',.62,PI/5.2*0+ .03),m:G.f.hand?put('hand1',1.05,.314):null};X.ckz=Z;};
 const zi={hall(Z){X.clock(Z);},
  front(Z){W.D.front.nosol=0;for(const k of['doorL','doorR'])if(Z.objs[k])Z.objs[k].visible=false;X.tally(Z);},
  nurs(Z){Z.J.extra.push(['hide',10.62,7.6,1.2,PI/2,'szafa']);},
  lib(Z){const d=W.D.por,g=Z.objs.regal,z0=g.position.z;d.fn=e=>{const a=e*e*(3-2*e);g.position.z=z0+a*1.62;g.position.x=-21.3+.2-.30*Math.min(1,e*4);};},
  cha(Z){X.sinkInit?.(Z);},cry(Z){},
  // dziury w żywopłotach na szlaku Turonia: kryjówki
  gar(Z){const e=Z.J.extra.find(e=>e[0]==='maze');if(!e)return;const[,x0,z0,cs,nx,nz,E,PT]=e,ed=(a,b)=>{const k=E.find(k=>k[2]===(a[0]!==b[0]?0:1)&&k[0]===Math.min(a[0],b[0])&&k[1]===Math.min(a[1],b[1]));return k?k[3]:3;},g=[];for(let i=1;i<PT.length;i++)if(ed(PT[i-1],PT[i]))g.push(i-1);
   const cp=[g[1],g[1]+3,g[3]];let l=-9;for(let i=g[0]+1;i<=g[3]+1&&i<PT.length;i++){if(cp.includes(i)||i-l<2)continue;const c=PT[i];for(const[a,b,ry]of[[1,0,-PI/2],[-1,0,PI/2],[0,1,PI],[0,-1,0]]){const n=[c[0]+a,c[1]+b],out=n[0]<0||n[0]>=nx||n[1]<0||n[1]>=nz;if(out?c[0]===4&&c[1]===0&&b<0||c[0]===5&&c[1]===nz-1&&b>0:ed(c,n)!==3)continue;const x=x0+cs*(c[0]+.5+a*.5),z=z0+cs*(c[1]+.5+b*.5),d=W.item('dziura');Z.J.extra.push(['hide',x-a*.17,0,z-b*.17,ry,'zywoplot']);d.position.set(x-a*.475,0,z-b*.475);d.rotation.set(0,ry,0);d.zone(Z);(X.dz=X.dz||[]).push(d);l=i;break;}}}};
 W.hook=(n,Z)=>{zi[n]?.(Z);X.onload?.[n]?.(Z);bg(()=>X.masksIn(n));};W.unhook=n=>{if(n==='gar'&&X.dz){for(const d of X.dz)W.kill(d);X.dz=null;}for(const id in X.mk)if(MASK[id]&&MASK[id][0]===n&&X.mk[id].c){A.rm(X.mk[id]);G.off(X.mk[id].u);delete X.mk[id];}if(n==='hall'&&X.ck){W.kill(X.ck.h);X.ck.m&&W.kill(X.ck.m);X.ck=null;}if(n==='front'&&X.tl){W.sc.remove(X.tl);X.tl=null;}const d=W.D[n];};
 // kreski na słupie bramy: tyle, ile zim
 X.tally=Z=>{const n=7+X.loops();const c=document.createElement('canvas');c.width=256;c.height=192;const g=c.getContext('2d');g.lineCap='round';let s=11;const r=()=>{s=(s*16807)%2147483647;return s/2147483647;};for(let i=0;i<n;i++){const row=Math.floor(i/12),k=i%12,x=20+k*18+(r()-.5)*5,y=20+row*56;for(const[w,a,q]of[[6,.55,'#000'],[2.2,.95,'#c9c2b0']]){g.strokeStyle=q;g.globalAlpha=a;g.lineWidth=w;g.beginPath();g.moveTo(x,y);g.lineTo(x+(r()-.5)*4,y+20);g.lineTo(x+(r()-.5)*7,y+42);g.stroke();}}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.NoColorSpace;const m=new THREE.Mesh(new THREE.PlaneGeometry(.62,.46),new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,uniforms:{t:{value:t},uL:U.uL,uLC:U.uLC},vertexShader:'out vec2 vU;out vec3 vW;void main(){vU=uv;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:'precision highp float;in vec2 vU;in vec3 vW;out vec4 o;uniform sampler2D t;uniform vec3 uL,uLC;void main(){vec4 c=texture(t,vU);vec3 l=uL-vW;o=vec4(c.rgb*(vec3(.26,.33,.44)+uLC*.5/(1.+dot(l,l))),c.a);}'}));const M=Z.J.marks.tally2;m.position.set(M[0],1.62,M[2]+.012);W.sc.add(m);X.tl=m;};
 const GLz=zoneAt;
 // ---------- tytuł ----------
 async function title(){ui.title(1);ui.veil(1,0);G.titleCam=true;G.full=false;L.have=false;X.clean();X.doors([]);await G.place(0,0,52,0,['front']);G.lockMove=99;let t0=0;G.camF=(c,t)=>{const a=t*.05;c.position.set(Math.sin(a)*3.2,1.5+Math.sin(a*.7)*.3,49+Math.cos(a*.8)*2.5);c.rotation.set(.135,Math.sin(a)*.06,0);};if(!G.running)G.start();ui.play(0);const sv=store.get('save');ui.ready(sv);ui.veil(0,2.2);
  const nx=document.getElementById('new'),go=document.getElementById('go');const pick=new Promise(r=>{for(const b of document.querySelectorAll('#who button'))b.onclick=()=>r({who:b.dataset.w});go.onclick=()=>r({cont:1});nx.onclick=()=>{document.getElementById('cont').hidden=true;document.getElementById('who').hidden=false;};});
  document.addEventListener('pointerdown',()=>{S.init().then(()=>S.decode()).then(()=>{if(G.titleCam)S.music('tytul',{vol:.8});});},{once:true});
  G.run++;bg(async()=>{G.quiet=1;for(;;){await G.wait(3.2);S.play('burn',{vol:.25});await G.wave(1,5.5,[0,1,46]);await G.wait(5.5);await G.wave(0,3.2,[0,6,14]);await G.wait(1.5);}});
  const q=await pick;ekran.enter();await S.init();S.decode();ui.veil(1,.9);await new Promise(r=>setTimeout(r,1000));ui.title(0);G.titleCam=false;G.camF=null;G.reset();S.music(null,{fade:1.5});G.lockMove=0;
  if(q.cont){Object.assign(G.f,sv.f);G.masks=sv.masks||[];G.who=sv.who;ui.log=sv.log||[];L.sec=sv.sec||16;return play(sv.ch);}
  G.f={};G.masks=[];G.who=q.who;ui.log=[];L.sec=16;return play(0);}
 const CH=[avenue,hall,nursery,()=>east(X),()=>west(X),()=>garden(X),()=>ball(X)];
 async function play(ch){let fresh=true;for(;;){try{X.clean();G.paused=false;X.fresh=fresh;X.t0=G.t;if(ch>0)G.save(ch);else G.ch=0;X.du.start(ch);for(const n in W.Z)bg(()=>X.masksIn(n));const r=await CH[ch](fresh);if(r==='title')return title();ch=typeof r==='number'?r:ch+1;fresh=false;}catch(e){if(e===STOP)return;console.error(e);throw e;}}}
 X.play=play;ui.onback=()=>{if(G.cp&&!G.dead&&!G.titleCam)bg(async()=>{ui.veil(1,.3);await new Promise(r=>setTimeout(r,400));await G.back('back');ui.veil(0,.8);});};
 ui.onpause=v=>S.hold(v);
 X.title=title;
 // ---------- 0. Aleja ----------
 async function avenue(){X.doors([]);L.have=false;L.q=1;L.up=false;G.setFull(false);ui.veil(1,0);G.lockMove=99;ui.play(0);await G.place(-1.6,0,136.4,.02,['front']);const z=await G.act('zosia',.5,0,103,0,'idle',3);z.vis=false;A.turon&&A.kill();
  const lan=X.prop('lan',0,0,46,.5,0,0,1.15),fl=X.spark(0,.125,46,.95);G.beacon={x:0,y:.32,z:46,k:1.5};
  G.on('Obejrzyj kreski',-3.05,1.5,127.6,2.1,async()=>{await X.mysl('kreski',7+X.loops());},{cos:.6});X.look('Przeczytaj tablicę','tablica',5.2,1.3,129.5,2.2);
  // telefon dzwoni, a kamera schodzi znad bramy do oczu gracza
  G.quiet=1;{let k=0;const c0=G.t;G.camF=c=>{k=Math.min(1,(G.t-c0)/12.5);const e=k*k*(3-2*k);c.position.set(-.4-1.2*e,10.5-8.88*e,128.4+8*e);c.rotation.set(-.03+.03*e+.05*Math.sin(Math.PI*e),.02,0);};X.zk.push(()=>{G.camF=null;});const ready=G.until(()=>G.t-c0>=12.5);ui.veil(0,3.2);await G.wait(1.4);S.play('wibruje',{vol:.5,wet:.1});await G.wait(1.8);S.play('sygnal',{vol:.6,wet:0});await G.wait(.9);await G.talk({fx:'tel'},'tel1',.35,'tel2',.7);await ready;G.camF=null;}G.quiet=0;
  ui.play(1);G.lockMove=0;S.music('tytul',{vol:.32,fade:5});ui.tip(touch?'Lewy kciuk chodzi, prawy rozgląda się.':'WASD chodzi, mysz rozgląda się. J otwiera dziennik.',6);G.guide('Znajdź Zosię',[[0,126],[0,60],[0,46]]);
  await G.until(()=>p.z<123);z.vis=true;z.at(.7,0,p.z-19,PI,W.Z.front);z.o.rotation.y=0;z.play('wave');G.look(z.o.position.x,1.2,z.o.position.z,.9);await G.line('al1',{o:z.o,ref:7});
  await G.go(z,[[.6,z.o.position.z-6],[.3,52.2]],4.4,'run','look');z.o.rotation.y=0;
  X.unseen();bg(async()=>{await G.until(()=>p.z<100);S.at('sowa',{x:-14,y:7,z:86},{vol:.9,ref:5});});
  let ran=0,lit=0;W.need('hall');await G.until(()=>H(p.x-z.o.position.x,p.z-z.o.position.z)<13);await G.line('al2',{o:z.o,ref:7});G.go(z,[[6.6,44],[7.2,30],[2.6,19.5],[1.2,14.6],[.6,10.4]],4.6,'run',null).then(async()=>{const d=W.D.front;S.at('door',{x:0,y:2.5,z:9.5},{vol:1,ref:7});d.slam=0;d.to=1;await G.until(()=>d.open>.45);await G.go(z,[[.35,8.8],[.2,5.6]],3.4,'run',null);z.vis=false;d.slam=1;d.to=0;await G.until(()=>d.open<.03);S.at('trzask',{x:0,y:2.8,z:9.3},{vol:1,ref:7});d.slam=0;ran=1;}).catch(()=>{});
  // drzwi nie puszczą bez latarni: powiedz to przy drzwiach i zawróć wzrok
  G.pushX=q=>{if(q.z<10.3&&q.y>1&&Math.abs(q.x)<3)q.z=10.3;};const lat=()=>L.have?(touch?'Dotknij płomienia, żeby podnieść latarnię.':'Naciśnij F, żeby podnieść latarnię.'):'Latarnia stoi na drodze, za fontanną.';
  const kd=G.on('Otwórz drzwi',0,2.8,9.2,2.6,()=>{S.at('locked',{x:0,y:2.8,z:9},{vol:.9});ui.tip('Zamknięte. '+lat(),7);if(!L.have){G.look(0,.8,46,1.3);G.goal('Wróć po latarnię',[0,2,46]);}},{if:()=>!L.up&&W.D.front.open<.02&&ran});
  bg(async()=>{await G.until(()=>L.have||p.z<37);if(!L.have){ui.tip('Zosia zostawiła latarnię na drodze.',6);G.goal('Wróć po latarnię',[0,2,46]);}});
  G.goal('Weź latarnię',[0,2,46]);
  await G.use('Weź latarnię',0,.5,46,3,{cos:.3,ry:3});X.drop(lan);X.unspark(fl);G.beacon=null;S.play('locked',{vol:.35,rate:1.5});L.have=true;G.goal('');S.music(null,{fade:3});await X.note('latarnia');await G.until(()=>ran);
  G.look(0,8.5,9,1.);G.goal('Podnieś latarnię',[0,3,9]);ui.tip(touch?'Dotknij płomienia, żeby podnieść latarnię.':'Naciśnij F, żeby podnieść latarnię.',9);bg(async()=>{for(;;){await G.wait(13);if(lit)return;ui.tip(lat(),8);}});await G.until(()=>L.up);lit=1;ui.tip('');G.off(kd);
  // wielka fala
  G.lockMove=99;L.hold=1;G.look(0,p.z<20?3.4:9.,9,1.4);await G.wait(1.);G.quiet=1;S.play('burn',{vol:1.1});S.play('cue_odkryc',{vol:.9});S.waltz();G.goal('');bg(async()=>{await G.wait(.7);S.at('sanie',{x:-9,y:1,z:30},{vol:1,ref:8});});G.nowaltz=0;
  const gs=X.guests([['vol2',-3.6,17.9,0,PI],['pair2',3.3,18.4,0,PI],['vol3',5.6,15.6,1.0,PI],['dom1',-5.4,15.3,1.0,PI],['fox',-1.7,12.6,1.6,PI],['vol4',1.9,12.3,1.6,PI]].map(g=>{g[3]=W.ground(g[1],g[2],2.2,2,3);return g;}));
  G.shake=.4;await G.wave(1,5.2,[0,1,44]);const gg=await gs;L.hold=0;L.up=false;G.quiet=0;G.lockMove=0;for(const m of gg)m.face=1;z.vis=true;z.at(.4,1.6,10.2,0,W.Z.front);z.play('wave');G.pushX=null;W.D.front.nosol=1;W.open('front');S.at('door',{x:0,y:2.5,z:9.5},{vol:1,ref:6});S.at('chichot',{x:0,y:2.5,z:10},{vol:1,ref:9});ui.card('Ostatki');
  G.goal('Zosia weszła do środka',[0,2,9]);W.need('hall');await G.wait(2.4);bg(()=>G.go(z,[[.2,8.8],[.2,5.5]],2.6,'run',null).then(()=>{z.vis=false;}));
  await G.until(()=>p.z<11.3);}
 // ---------- 1. Sień ----------
 async function hall(fresh){X.doors([]);W.D.front.lock=0;if(fresh){await G.place(0,1.6,10.8,0,['front','hall']);S.waltz();}else{await W.need('hall');}L.have=true;L.up=false;L.q=1;G.setFull(true);await W.open('front',fresh);W.D.front.nosol=1;ui.veil(0,1);ui.play(1);X.cp(0,1.6,7.4,0,1);
  const c=await G.act('count',0,W.ground(0,-4.5,5,2,1),-4.5,0,'idle',2),z=await G.act('zosia',2.4,W.ground(2.4,-4.7,5,2,1),-4.7,PI/2,'idle',3);
  const row=[];const N_=['vol1','stork','vol2','goat','dom1','bear','vol3','crow','vol4','moon','dom2','cat','fox','vol1','owl','vol2','peacock','vol3','butterfly','death'].filter(n=>!G.masks.includes(n));N_.forEach((n,i)=>{const s=i&1?1:-1,k=i>>1;const a=k<5?[s*(1.42+(k%2)*.22),5.7-k*.68]:[s*(3.0+((k*7)%3)*.8),6.0-(k-5)*1.2];row.push([n,a[0],a[1],1.6,0]);});
  const gs=await X.guests(row,{face:1});const gu=await X.guests([['vol4',-3.6,7.55,7.6,0],['swan',-1.2,7.5,7.6,0],['vol2',2.2,7.5,7.6,0],['dom1',4.6,7.6,7.6,0]].filter(g=>!G.masks.includes(g[0])),{face:1});for(const m of gs)m.ry=m.c.o.rotation.y=0;
  G.goal('');await G.until(()=>p.z<8.2);G.pushX=q=>{if(q.z<5.9)q.z=5.9;};G.look(0,4.9,-4.5,1.1);G.slow=.6;await G.wait(.9);G.nowaltz=1;G.crowd=0;G.quiet=1;S.play('kieliszki',{vol:.5});for(const m of gs){m.ry=Math.atan2(p.x-m.x,p.z-m.z);m.c.o.rotation.y=m.ry;}await G.wait(1.7);
  c.play('open');await G.line('h1',{o:c.o,ref:6});c.play('idle');await G.wait(.4);await G.line('h2',{o:c.o,ref:6});W.D.front.slam=1;W.D.front.nosol=0;W.shut('front',1);bg(async()=>{await G.until(()=>W.D.front.open<.03);S.at('trzask',{x:0,y:3,z:9},{vol:1.2,ref:7});G.shake=.35;G.shock=.4;});
  await G.wait(1.5);c.play('offer');G.look(0,8.6,-5.7,.8);await G.line('h3',{o:c.o,ref:6});z.play('wave');G.look(z.o.position.x,6.1,z.o.position.z,.8);await G.line('z1',{o:z.o,ref:6});
  W.need('nurs');bg(async()=>{const d=W.D.nurs;await G.go(z,[[7.6,-4.9],[8.35,-4.2],[8.35,2.6]],3.7,'run',null);S.at('door',{x:9.7,y:8.8,z:4},{vol:1,ref:5});d.slam=0;d.sd=-1;d.to=1;await G.go(z,[[8.45,4]],2.4,'run',null);await G.until(()=>d.open>.4);await G.go(z,[[11.6,4]],3.4,'run',null);z.vis=false;d.to=0;await G.until(()=>d.open<.03);S.at('door',{x:9.7,y:8.8,z:4},{vol:.8,rate:.85,ref:5});});c.play('hush');await G.wait(1.2);await G.line('h4',{o:c.o,ref:6});G.look(0,5.9,-4.5,.7);c.play('bow');await G.line('h5',{o:c.o,ref:6});await G.wait(.5);
  // światło gaśnie: ruina
  S.play('blow',{vol:1.2});G.slow=0;G.wave(0,1.5,[p.x,p.y+1,p.z]).catch(()=>{});await G.wait(1.7);G.pushX=null;G.rm(c);G.full=false;W.ph=1;S.play('cue_reveal',{vol:.8});G.crowd=1;await G.wait(1.4);G.quiet=0;G.nowaltz=0;G.save(1);S.music('groza',{vol:.35,fade:6});
  X.cp(0,1.6,7.4,0);W.D.nurs.lock=0;W.need('nurs');
  G.on('Otwórz drzwi',0,2.8,9,1.9,()=>{S.at('locked',{x:0,y:2.8,z:9},{vol:.9});ui.tip('Z tej strony nie ma klamki.',4);},{if:()=>W.D.front.open<.02});
  // w ciemności podchodzą, ale tutaj jeszcze nie sięgają
  for(const m of[...gs,...gu]){m.face=0;m.act=true;m.stop=2.1+Math.random()*1.3;m.sp=1.15;m.range=0;}
  // najpierw światło: dopiero w nim widać, co tu robić
  const jak=touch?'Dotknij płomienia, żeby podnieść latarnię.':'Naciśnij F, żeby podnieść latarnię.',dr=[[0,3.2],[0,-4.6,4.6],[8,-4.7,7.6],[8.4,3.4,7.6],[9.6,4,7.6]];let lt=0;
  G.guide('Podnieś latarnię',dr.map(q=>[...q]));ui.tip(jak,9);
  bg(async()=>{for(;;){await G.wait(12);if(lt)return;ui.tip(jak,8);}});
  bg(async()=>{await G.until(()=>L.up&&L.r>3);lt=1;G.guide('Znajdź Zosię na piętrze',dr);await G.wait(.7);ui.tip('W świetle latarni wraca dawny dom. Goście zastygają, a schody są całe.',7);await G.until(()=>!L.up);await G.wait(.6);if(p.y<3.4)ui.tip('Opuszczona latarnia nabiera sił.',4);});
  // kto stoi w miejscu albo krąży na dole, dostaje jeszcze raz to samo, tylko krócej
  bg(async()=>{let t=0;await G.until(dt=>{if(p.y>5)return true;t=L.up||p.sp>2.6?Math.max(0,t-dt*.5):t+dt;if(lt&&t>22){t=0;ui.tip('Podnieś latarnię i wejdź po schodach, zanim zgaśnie.',7);}return false;});});
  bg(async()=>{await G.until(()=>p.z<1.4&&p.y<3.4&&!L.up&&Math.abs(p.x)<2);ui.tip('Schody runęły dawno temu. W świetle latarni wciąż stoją.',6);});G.onfell=()=>ui.tip('Bez światła tych stopni nie ma.',4);
  await G.until(()=>p.y>7&&p.x>6.6);S.at('chichot',{x:11,y:8.6,z:4},{vol:1,ref:5});await G.until(()=>p.x>10.4&&p.y>7);G.onfell=null;}
 // ---------- 2. Pokój Helenki ----------
 async function nursery(fresh){X.doors(['nurs']);await W.need('nurs');if(fresh){await G.place(10.9,7.6,4,-PI/2,['nurs','hall']);S.waltz();}L.have=true;G.setFull(false);ui.veil(0,1);ui.play(1);S.music('groza',{vol:.28,fade:3});await G.wait(.1);
  W.D.nurs.slam=1;W.shut('nurs',1);S.at('trzask',{x:9.8,y:8.6,z:4},{vol:.6,rate:1.25,ref:4});ui.card('Pokój Helenki');X.cp(12.4,7.6,3.2,-PI/2);
  X.look('Weź rysunek','rysunki',17.8,9.2,-.5,1.9);X.look('Weź telefon','telefon',19.4,8.3,1.5,2.,{cos:.4,a:()=>[G.f.tel2,G.who]});
  G.goal('Zosia tu była. Rozejrzyj się',null);S.loop('pozy','pozytywka',{vol:.9,pos:{x:14.9,y:8.6,z:4.7},ref:2,bus:'sfx'});await G.wait(3.5);
  const T_={x:10.28,y:8.96,z:6.9};S.at('szept',T_,{vol:1,ref:3});G.goal('Ktoś mówi w rurze na ścianie',[10.6,8.9,6.9]);bg(async()=>{for(;;){await G.wait(5.5);if(X.tube)return;S.at('szept',T_,{vol:.8,ref:2.5});}});
  await G.use('Przyłóż ucho do rury',10.4,8.9,6.9,1.6,{cos:.3});X.tube=1;S.stop('pozy',2);G.goal('');G.lockMove=99;const V={fx:'tuba',pos:T_,ref:2};await G.talk(V,'hel1',.5,'hel2',.35,'hel3',.6,'hel4',.4,'hel5',.3,'hel6');G.lockMove=0;
  G.goal('Zajrzyj do domku dla lalek',[14.9,8.5,4.7]);await G.use('Zajrzyj do domku',14.9,8.5,4.7,2.2,{cos:.25});G.goal('');
  // domek: żywa mapa
  L.up=false;G.lockMove=99;G.lockLook=99;ui.play(1);const D=new V3(14.9,8.28,4.7),m=(x,y,z)=>new V3(D.x+x/46,D.y+y/46,D.z+z/46),me=m(15.4,1.6,4.2),f=X.spark(me.x,me.y+.035,me.z,.085);
  const J=await loadChar('turon'),mt=new Turon(J,3);await mt.m.p;mt.o.scale.setScalar(1/46*1.25);mt.at(0,0,0,0,W.Z.nurs);G.actors.push(mt);G.sc.add(mt.o);mt.vis=false;
  const from={x:p.x,y:p.y+p.h,z:p.z},v0=new V3(from.x,from.y,from.z),v1=new V3(14.95,9.02,5.55),v2=new V3(14.93,8.68,5.02);let k=0,k2=0,tg=new V3(14.95,8.3,4.72);const t1=me.clone();let tt=tg.clone(),cam=v0.clone();G.camF=(c,t)=>{const a=sst(0,1,k),b=sst(0,1,k2);cam.copy(v0).lerp(v1,a).lerp(v2,b*.8);c.position.copy(cam);tt.copy(tg).lerp(t1,.55);c.rotation.set(0,0,0,'YXZ');c.lookAt(tt);c.rotation.reorder('YXZ');};const kk=(o,to,s)=>G.until(dt=>{if(o)k2=Math.min(to,k2+dt/s);else k=Math.min(to,k+dt/s);return(o?k2:k)>=to;});G.cold=.55;
  await kk(0,1,2.);await G.line('hel7',V);S.at('cue_near',{x:14.9,y:8.5,z:4.7},{vol:.35});mt.vis=true;const path=[[0,8.2],[0,3],[0,-4.6],[7.6,-4.8],[8.3,-4],[8.3,3.2]];let q=0;const ps=new V3(...path[0].slice(0,1),1.6,path[0][1]);mt.o.position.copy(m(ps.x,1.75,ps.z));mt.tick=dt=>{const g=path[q];if(!g){mt.spd=0;return;}const dx=g[0]-ps.x,dz=g[1]-ps.z,d=H(dx,dz),s=Math.min(d,dt*2.1);if(d<.05){q++;return;}ps.x+=dx/d*s;ps.z+=dz/d*s;mt.o.rotation.y=Math.atan2(dx,dz);mt.o.position.copy(m(ps.x,1.75,ps.z));mt.spd=1.2;if((mt.cc=(mt.cc||0)-dt)<0){mt.cc=1.1;mt.snap();S.at('clack',{x:14.9,y:8.4,z:4.7},{vol:.10,rate:1.7});}};t1.copy(m(3,1.6,3));
  await kk(1,1,2.6);await G.line('hel8',V);await G.wait(.8);
  // oko w oknie: ktoś zagląda także do nas
  const eye=mkEye();eye.position.set(18.2,9.75,9.75);eye.rotation.y=PI;G.sc.add(eye);G.fxs.push(eye);X.zk.push(()=>{G.sc.remove(eye);const i=G.fxs.indexOf(eye);if(i>=0)G.fxs.splice(i,1);});G.expMul=1;S.play('cue_near',{vol:.9});G.fearMin=.35;await G.wait(.7);
  p.x=17.05;p.z=5.7;p.yaw=Math.atan2(-(18.2-p.x),-(8.8-p.z));p.pitch=.2;G.camF=null;G.cold=0;G.fear=.6;G.shock=.5;G.shake=.3;S.play('cue_reveal',{vol:1});G.look(18.2,9.75,8.8,2.6);const eu=eye.material.uniforms;eu.op.value=1;await G.wait(1.1);await G.until(dt=>(eu.pu.value-=dt*1.1)<=.13);await G.wait(.7);await G.until(dt=>(eu.op.value-=dt/.10)<=0);await G.until(dt=>(eu.op.value+=dt/.16)>=1);await G.wait(1.1);await G.until(dt=>{eye.position.x+=dt*3.2;eye.position.z+=dt*1.5;return eye.position.x>21.5;});eye.visible=false;G.fearMin=0;G.lockLook=0;G.rm(mt);X.unspark(f);
  // wizyta
  for(;;){let bad=false;G.oncaught=()=>{bad=true;};G.lockMove=0;A.kill();await W.need('hall');const T=await A.spawn(0,-4.6,4.6,[[15.6,1.6,.7],[17.4,5.6,.8],[12.6,6.4,.6],[12.2,2.6,.6]],{calm:true,run:3.3});T.mode='go';T.go=[0,-4.6];T.arr=true;L.up=false;
   // zegar przestaje tykać: od tej chwili nic nie chroni
   X.stanal(1);S.play('cue_zegar',{vol:.35,rate:.6});await G.wait(.8);G.goal('Schowaj się w szafie',[10.9,8.5,1.2]);bg(()=>G.line('hel9',V));
   const run=bg_(async()=>{await X.tgo(T,[[7.7,-4.8],[8.35,-4.1],[8.35,3.6],[9.1,4]],1.5);W.D.nurs.slow=.8;S.at('door',{x:9.8,y:8.8,z:4},{vol:1,ref:3});await W.open('nurs');await G.wait(1.3);
    // nieukryty: poluje w pokoju, aż złapie albo zgubi trop
    if(!G.hid){T.calm=false;T.tx=p.x;T.tz=p.z;T.los=true;A.spot(T,'blisko',1);await G.until(()=>bad||G.hid&&!T.hot&&T.mode!=='sniff');if(bad)return 0;T.calm=true;poz(T);}
    G.hid.lock=1;await wizyta(T);return 1;});
   const ok=await Promise.race([run,G.until(()=>bad).then(()=>0)]);G.fearMin=0;if(ok){A.kill();break;}await G.until(()=>!G.dead);A.kill();X.stanal(0);W.shut('nurs',1);await G.wait(2.2);}
  X.stanal(0);
  G.oncaught=null;if(G.hid)G.hid.lock=0;G.goal('');W.D.nurs.slow=1;await G.wait(.8);await G.line('hel10',V);await G.until(()=>!G.hid);await G.line('hel11',V);W.D.nurs.lock=0;}
 const poz=T=>{T.c.rr=T.c.jh=T.c.hn=T.c.low=T.c.rl=T.c.tp=T.c.ty=0;};
 // Turoń przed szafą. Szpara patrzy prosto na wschód, więc wszystko, co ważne, dzieje się na jej osi (z = 1,2)
 async function wizyta(T){const c=T.c,at=(n,v,r=1,h=1.7)=>S.at(n,{x:T.x,y:T.y+h,z:T.z},{vol:v,rate:r}),fl=(d,v=1)=>{T.ct=d+.9;T.fl=T.fd=d;c.snap();at('clack',v);};T.ct=9;G.fearMin=.25;
  // przechodzi przez szparę, znika i wraca
  await X.tgo(T,[[11.9,4.1],[13.9,3.4]],1.25);c.ty=-.5;await G.wait(.7);c.ty=0;await X.tgo(T,[[15.3,1.3],[15.7,-.7]],1.15);G.fearMin=.4;await G.wait(1.5);at('snort',.9);await G.wait(1.1);
  await X.tgo(T,[[15.5,1.12]],.8);T.go=[15.44,1.14];await G.wait(.5);
  // staje bokiem i nagle odwraca łeb prosto w stronę szafy
  await obrot(T,PI-.1,.9);await G.wait(.9);c.jerk(-1.3);c.ty=-1.1;at('snort',1.1,.86);G.shock=Math.max(G.shock,.45);G.fearMin=.55;await G.wait(1.5);fl(.8);await G.wait(.9);c.ty=0;await obrot(T,-PI/2,.8);
  await X.tgo(T,[[14.1,1.2]],.55);await G.wait(.7);fl(.5,.8);await G.wait(.8);G.fearMin=.75;
  // podchodzi pod samą szparę, zniża łeb i patrzy
  await X.tgo(T,[[12.62,1.2]],.6);T.ct=30;c.low=.36;c.tp=-.10;await G.wait(1.3);at('snort',1.3,.9,1.35);G.shake=Math.max(G.shake,.12);await G.wait(1.);await X.tgo(T,[[12.16,1.155]],.32);await G.wait(1.7);at('oddech',1.1,.8,1.3);await G.wait(1.5);
  G.fearMin=.9;T.fl=T.fd=1.7;c.jh=.9;at('roar',.35,.7,1.4);await G.wait(.75);c.jh=0;c.snap();at('clack',1.5,.84,1.4);G.shock=.6;G.shake=.28;await G.wait(1.4);at('snort',.8,.95,1.4);await G.wait(1.2);
  c.low=0;c.tp=0;G.fearMin=.2;T.ct=3;await tyl(T,[13.4,1.3],.9);await X.tgo(T,[[14.2,2.6],[12.2,4],[8.4,4],[8.35,-4.2]],1.35);}
 const obrot=(T,a,s)=>G.until(dt=>{const e=Math.atan2(Math.sin(a-T.ry),Math.cos(a-T.ry));T.ry+=cl(e,-dt/s*2.4,dt/s*2.4);return Math.abs(e)<.05;});
 // cofa się, nie odwracając łba
 const tyl=(T,q,sp)=>{const ry=T.ry;return G.until(dt=>{const a=q[0]-T.x,b=q[1]-T.z,d=H(a,b),s=Math.min(d,sp*dt);if(d<.05)return true;T.x+=a/d*s;T.z+=b/d*s;T.go=[T.x,T.z];T.arr=true;T.ry=ry;T.v=.7;return false;});};
 const bg_=f=>{const q=f();q.catch(()=>{});return q;};
 function mkEye(){const m=new THREE.Mesh(new THREE.PlaneGeometry(4.6,4.6),new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,uniforms:{uT:U.uT,op:{value:0},pu:{value:.30},tNoise:U.tNoise},vertexShader:'out vec2 vU;void main(){vU=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`precision highp float;in vec2 vU;out vec4 o;uniform float uT,op,pu;uniform sampler2D tNoise;void main(){vec2 p=vU*1.5;vec2 g=vec2(.10*sin(uT*.9)+.05*sin(uT*7.),.05*sin(uT*1.3));vec2 q=p-g;float r=length(q),a=atan(q.y,q.x);float n=texture(tNoise,vec2(a*.9,r*.12)).r,n2=texture(tNoise,vec2(a*2.7,r*.3)).g;vec3 w=vec3(.44,.42,.40)*(1.-.75*smoothstep(.45,1.5,length(p)));float v=smoothstep(.022,.0,abs(texture(tNoise,p*.23+3.).r-.5)*.5)*smoothstep(.55,1.1,r);w=mix(w,vec3(.42,.06,.05),v*.7);vec3 ir=mix(vec3(.03,.06,.06),vec3(.22,.29,.24),smoothstep(.2,.8,n*.7+n2*.5))*(1.-.5*smoothstep(.45,.62,r));ir+=vec3(.26,.15,.04)*smoothstep(.40,.2,r)*n;vec3 c=mix(ir,w,smoothstep(.58,.64,r));c*=1.-.8*smoothstep(.07,.0,abs(r-.61));float pp=pu+.012*sin(uT*2.);c=mix(vec3(.002),c,smoothstep(pp,pp+.03,r));c+=vec3(1.3,1.2,1.)*smoothstep(.09,.05,length(q-vec2(-.16,.19)));c+=vec3(.9,.45,.12)*smoothstep(.06,.0,length((q-vec2(.10,-.10))*vec2(2.2,1.)))*.9;float lid=.95*op-.62*p.x*p.x*op;float sh=smoothstep(lid,lid-.35,p.y)*smoothstep(-lid*.8,-lid*.8+.25,p.y);vec3 sk=vec3(.034,.019,.014)*(.6+.6*texture(tNoise,p*.4).r)*(1.-.45*smoothstep(.0,.5,abs(abs(p.y)-lid)));float in_=step(p.y,lid)*step(-lid*.8,p.y);c=mix(sk,c*(.25+.75*sh),in_);float la=smoothstep(.05,.0,abs(p.y-lid)-.03*sin(p.x*70.+sin(p.x*31.)*2.));c=mix(c,vec3(.004),la*.8);o=vec4(c*.5,1.);}`}));return m;}
 async function dev(h){const m=h.match(/dev=([^&]+)/),a=m?m[1].split(',').map(Number):[0,1.6,7.6,0];ui.title(0);G.who='m';L.have=true;await G.place(a[0],a[1],a[2],a[3]||0);if(/full/.test(h))G.setFull(true);G.paused=false;ui.play(1);G.start();document.title='ok';}
 // #ch=N: start od rozdziału (do prób)
 async function from(ch,who='m',b=0){if(b)G.f['b'+ch]=b;ui.title(0);G.who=who;L.have=ch>0;L.sec=[16,16,16,16,22,28,34][ch];if(ch>3)G.f.hand=1;if(ch>4)G.f.heart=1;if(ch>5)G.f.key=1;G.paused=false;if(!G.running)G.start();document.title='ok';return play(ch);}
 G.X=X;X.du=duchy(X);X.rz=rzut(X);
 X.mkEye=mkEye;return{dev,title,from,X};}
