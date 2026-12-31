// Opowieść: narzędzia dla rozdziałów, ekran tytułowy, kolejność i zapis
import * as THREE from 'three';
import * as GL from './gl.js';
import {S} from './audio.js';
import {ui,ekran,store} from './ui.js';
import {STOP} from './game.js';
import {zoneAt} from './world.js';
import {N,tx} from './text.js';
import {Rece} from './rece.js';
import {RZ} from './rzeczy.js';
import {ekwipunek} from './eq.js';
import {duchy} from './duchy.js';
import {szatnia} from './szatnia.js';
import {rzut} from './rzut.js';
import {izba} from './izba.js';
import {przejscie} from './przejscie.js';
import {poczatek} from './poczatek.js';
import {noc} from './noc.js';
import {pon} from './pon.js';
import {dyzur} from './dyzur.js';
import {dyzurp} from './dyzurp.js';
const {U}=GL,H=Math.hypot,PI=Math.PI,cl=(x,a,b)=>x<a?a:x>b?b:x,sst=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);};
// zapisy sprzed przebudowy niedzieli nie pasują do nowych rozdziałów
export const WER=3;
// uchwyty, które rozdział ustawia sobie na G, a przy zmianie rozdziału znikają
const UCH=['onheard','tspot','onlamp','onban','ondoor','onlocked','onklucz','onshut','onobronil','oncaught','onfell','ontspot','zoneCb','pushX','iceAt','oncrunch','onhide','onsmierc','onsnuff','onkrok','drugi'];
export function story(G){const W=G.W,A=G.ai,L=G.lamp,p=G.p,X={G,W,A,L,p,H,PI,cl,sst,tx:t=>tx(t,G.who)};
 const bg=X.bg=f=>{Promise.resolve().then(f).catch(e=>{if(e!==STOP)console.error(e);});};
 // ---------- rzeczy przywiązane do sali: powstają razem z nią i znikają, gdy sala schodzi z pamięci ----------
 let PRZ=[];X.zb=null;X.zap=f=>{X.zb?.push(f);};
 const zdejm=q=>{const l=q.l;if(!l)return;q.l=null;for(const f of l.reverse())f();},postaw=q=>{if(q.l||!W.Z[q.z])return;const b=X.zb;X.zb=q.l=[];try{q.fn(W.Z[q.z]);}finally{X.zb=b;}};
 X.przy=(z,fn)=>{const q={z,fn,l:null};PRZ.push(q);postaw(q);return q;};X.odnow=z=>{for(const q of[...PRZ])if(!z||q.z===z){zdejm(q);postaw(q);}};
 {const on=G.on;G.on=(...a)=>{const u=on.apply(G,a);X.zap(()=>G.off(u));return u;};}
 let props=[];X.prop=(n,x,y,z,ry=0,rx=0,rz=0,s=1,ep)=>{const g=W.item(n,ep);g.position.set(x,y,z);g.rotation.set(rx,ry,rz,'YXZ');g.scale.setScalar(s);const Z=W.Z[zoneAt(x,y+.3,z)]||W.Z[W.cur];if(Z)g.zone(Z);props.push(g);X.zap(()=>X.drop(g));return g;};X.drop=g=>{W.kill(g);g.removeFromParent();props=props.filter(q=>q!==g);};
 let sparks=[];X.spark=(x,y,z,s=.3)=>{const f=G.spark(s);f.position.set(x,y,z);sparks.push(f);X.zap(()=>X.unspark(f));return f;};X.unspark=f=>{if(!sparks.includes(f))return;G.unspark(f);sparks=sparks.filter(q=>q!==f);};
 X.zk=[];
 X.clean=()=>{for(const q of PRZ)zdejm(q);PRZ=[];X.zb=null;for(const g of[...props])X.drop(g);for(const f of[...sparks])X.unspark(f);X.eq?.czysc();X.du?.reset();A.clear(1);A.kill();for(const a of[...G.actors])G.rm(a);for(const f of X.zk)f();X.zk=[];A.grace=3;A.spokoj=0;G.canM=G.mooM=1;for(const k of UCH)G[k]=null;Object.assign(G,{gold:null,ghost:null,sit:0,beacon:null,zeg:null,safe:null,cold:0,mir:null,camF:null,lookF:null,zdomku:null,nowaltz:0,crowd:1,quiet:0,snowIn:0,snowNow:0,nohand:0,slow:0,roll:0,fovA:0,fearMin:0,lockMove:0,lockLook:0,lockUse:0,expMul:1,hid:null,bl:null,flash:0,gp:null,gpL:null,pulsL:0});G.szp.off();X.rz?.clean();L.ban=0;L.hold=0;L.out=false;A.still=false;A.wipe();W.keepVis=[];W.keep.clear();ui.slit(null);ui.goal('');ui.tip('');X.cel=null;X.onload=null;for(const k of['nuci','pozy','ogien','tyka'])S.stop(k);};
 // ---------- kartki i rzeczy w dłoniach ----------
 const dl=G.rece=new Rece(G,RZ);X.grz=(id,...a)=>dl.grzej(id,...a);
 X.note=async(id,...a)=>{const n=N[id]?.(...a),ok=!!RZ[id]&&await dl.wez(id,...a);if(n){const[t,h,c]=n;if(ok)ui.keep(t,h,c);else{S.play('kartka',{vol:.6,wet:.2});await ui.note(h,c,t);}}G.f['n_'+id]=1;};
 X.look=(label,id,x,y,z,r=1.7,o={})=>{const a=()=>typeof o.a==='function'?o.a():o.a||[];return G.on(label,x,y,z,r,()=>X.note(id,...a()),{cos:.55,pre:()=>X.grz(id,...a()),...o});};
 // ---------- drzwi ----------
 // open: zwykłe drzwi. o.key {drzwi: klucz}, o.bolt {drzwi: strona, po której jest rygiel}, o.kl: ślepe, ale klamka stuka
 X.doors=(open=[],o={})=>{const f=G.f,dr=f.dr||{},ot=f.otw||[];for(const k in W.D){if(k==='stair')continue;const d=W.D[k],i=o.key?.[k],b=o.bolt?.[k];Object.assign(d,{key:null,bolt:0,ryg:0,tr:0,kl:0,gra:0,stoi:0,otwT:0,slam:0,slow:1,shutcb:null,czeka:0,gt:-99});
   d.lock=open.includes(k)||i||b||(d.inner&&k!=='att')?0:2;if(i&&!dr[k]){d.lock=1;d.key=i;}if(b&&!dr[k])d.bolt=b;if(o.kl?.includes(k)){d.lock=2;d.kl=1;}
   d.to=d.open=!d.lock&&!d.bolt&&ot.includes(k)?1:0;}};
 // goście: [imię,x,z,y?,obrót?,ustawienia?]
 X.guests=async(l,q={})=>Promise.all(l.map(([n,x,z,y=1.6,ry=0,e={}])=>A.guest(n,x,y,z,ry,{...q,...e})));
 // to samo, ale goście należą do sali
 X.goscie=(l,q={})=>{const M=[];let ok=1;X.zap(()=>{ok=0;for(const m of M)A.rm(m);M.length=0;});bg(async()=>{const o=await X.guests(l,q);if(ok)M.push(...o);else for(const m of o)A.rm(m);});return M;};
 X.fade=async(o,s=.6)=>{ui.veil(o,s);await G.wait(s+.05);};
 X.free=async f=>{G.lockMove=99;try{await f();}finally{G.lockMove=0;}};
 // lampa gaśnie od podmuchu
 X.snuff=(q=.35)=>{if(L.up){L.up=false;S.play('blow',{vol:.9});}L.lock=1.6;L.q=Math.min(L.q,q);};
 // ---------- sale ----------
 // zegar w sieni: krótka wskazówka na swoim miejscu, długiej nie ma
 X.clock=Z=>{const c=[0,9.98,-5.60],put=(n,s,a)=>{const g=W.item(n);g.position.set(...c);g.rotation.z=a;g.scale.setScalar(s);g.zone(Z);return g;};X.ck={h:put('hand1',.62,.03),m:G.f.hand?put('hand1',1.05,.314):null};};
 const zi={hall:Z=>X.clock(Z),front(Z){for(const k of['doorL','doorR'])if(Z.objs[k])Z.objs[k].visible=false;X.kreski(Z);},nurs(Z){Z.J.extra.push(['hide',10.62,7.6,1.2,PI/2,'szafa']);}};
 W.hook=(n,Z)=>{zi[n]?.(Z);X.onload?.[n]?.(Z);for(const q of PRZ)if(q.z===n)postaw(q);};
 W.unhook=n=>{for(const q of PRZ)if(q.z===n)zdejm(q);if(n==='hall'&&X.ck){W.kill(X.ck.h);X.ck.m&&W.kill(X.ck.m);X.ck=null;}if(n==='front'&&X.tl){W.sc.remove(X.tl);X.tl=null;}};
 // dziewiętnaście kresek wydrapanych w kamieniu przy drzwiach: tyle, ile zim
 X.KR=[-2.04,3.06,9.675,0];
 X.kreski=()=>{const c=document.createElement('canvas');c.width=512;c.height=384;const g=c.getContext('2d');g.lineCap='round';let s=11;const r=()=>{s=(s*16807)%2147483647;return s/2147483647;};
  for(let i=0;i<19;i++){const w=Math.floor(i/10),k=i%10,x=46+k*46+(r()-.5)*12,y=60+w*150+(r()-.5)*12,a=(r()-.5)*10,b=(r()-.5)*14,h=88+r()*16,st=.55+.45*Math.min(1,i/14);for(const[d,l,al,q]of[[-2.5,4,.8*st,'#cfcabb'],[1,9,.95*st,'#000']]){g.strokeStyle=q;g.globalAlpha=al;g.lineWidth=l;g.beginPath();g.moveTo(x+d,y);g.quadraticCurveTo(x+a+d,y+h*.5,x+b+d,y+h);g.stroke();}}
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.NoColorSpace;t.anisotropy=8;const m=new THREE.Mesh(new THREE.PlaneGeometry(.60,.45),new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,uniforms:{t:{value:t},uL:U.uL,uLC:U.uLC},vertexShader:'out vec2 vU;out vec3 vW;void main(){vU=uv;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:'precision highp float;in vec2 vU;in vec3 vW;out vec4 o;uniform sampler2D t;uniform vec3 uL,uLC;void main(){vec4 c=texture(t,vU);vec3 l=uL-vW;o=vec4(c.rgb*(vec3(.26,.33,.44)+uLC*.5/(1.+dot(l,l))),c.a);}'}));m.position.set(X.KR[0],X.KR[1],X.KR[2]);m.rotation.y=X.KR[3];W.sc.add(m);X.tl=m;};
 // ---------- zapis: co chwilę, po każdej ważnej rzeczy i przy wyjściu z gry ----------
 X.zapis=()=>{const f=G.f;if(!(G.ch>=1)||G.ran||G.dead||G.falling||G.titleCam||G.loading||G.bal||!X.gotowe)return;if(!G.str&&!G.hid&&!G.camF){const q=p.safe[Math.max(0,p.safe.length-2)];if(q)f.gp=[...q.map(v=>+v.toFixed(2)),+p.yaw.toFixed(2)];}f.otw=Object.keys(W.D).filter(k=>W.D[k].g&&!W.D[k].free&&W.D[k].to===1);G.save(G.ch);};
 let zt=0;X.tick=dt=>{X.eq.tick(dt);X.sz?.tick(dt);if((zt+=dt)>9){zt=0;X.zapis();}};
 ui.onstop=()=>{try{X.zapis();}catch(e){console.warn(e);}};
 // ---------- tytuł ----------
 async function title(){ui.title(1);ui.veil(1,0);G.titleCam=true;G.full=false;L.have=false;G.f={};X.clean();X.eq.rys();X.doors([]);W.D.front.nosol=0;await G.place(0,0,52,0,['front']);G.lockMove=99;G.camF=(c,t)=>{const a=t*.05;c.position.set(Math.sin(a)*3.2,1.5+Math.sin(a*.7)*.3,49+Math.cos(a*.8)*2.5);c.rotation.set(.135,Math.sin(a)*.06,0);};if(!G.running)G.start();ui.play(0);let sv=store.get('save');if(sv?.v!==WER)sv=null;ui.ready(sv);{const l=document.querySelector('#title .lead');if(l)l.textContent=sv?sv.ch>4?'Noc druga: poniedziałek':'Noc pierwsza: niedziela':store.get('noc2')?'Dwie noce minęły':store.get('noc1',0)>0?'Noc druga: poniedziałek':'Noc pierwsza: niedziela';}ui.veil(0,2.2);
  const $=i=>document.getElementById(i),pick=new Promise(r=>{let who='m',n=0;$('lat').hidden=$('ktn').hidden=true;for(const b of document.querySelectorAll('#who button'))b.onclick=()=>{who=b.dataset.w;$('who').hidden=true;$('ktn').hidden=false;};const n1=store.get('noc1',0)>0;for(const b of document.querySelectorAll('#ktn button')){b.classList.toggle('alt',(b.dataset.n>0)!==n1);b.onclick=()=>{n=+b.dataset.n;{const l=document.querySelector('#title .lead');if(l)l.textContent=n?'Noc druga: poniedziałek':'Noc pierwsza: niedziela';}$('ktn').hidden=true;$('lat').hidden=false;};}for(const b of document.querySelectorAll('#lat button'))b.onclick=()=>r({who,n,lat:+b.dataset.l});$('go').onclick=()=>r({cont:1});$('new').onclick=()=>{$('cont').hidden=true;$('who').hidden=false;};});
  document.addEventListener('pointerdown',()=>{S.init().then(()=>S.decode()).then(()=>{if(G.titleCam)S.music('tytul',{vol:.8});});},{once:true});
  G.run++;bg(async()=>{G.quiet=1;for(;;){await G.wait(3.2);S.play('burn',{vol:.25});await G.wave(1,5.5,[0,1,46]);await G.wait(5.5);await G.wave(0,3.2,[0,6,14]);await G.wait(1.5);}});
  const q=await pick;ekran.enter();await S.init();S.decode();ui.veil(1,.9);await new Promise(r=>setTimeout(r,1000));ui.title(0);G.titleCam=false;G.camF=null;G.reset();S.music(null,{fade:1.5});G.lockMove=0;
  if(q.cont){G.f=sv.f;G.masks=sv.masks||[];G.who=sv.who;ui.log=sv.log||[];X.ust();return play(sv.ch);}
  G.f=q.n?X.ponf(X.nowa(q.lat)):X.nowa(q.lat);G.masks=[];G.who=q.who;ui.log=[];X.ust();return play(q.n||0);}
 // stopień trudności: 0 opowieść, 1 trzy świece, 2 szalone dni
 X.nowa=lat=>({lat,zyc:3,eq:[]});
 // poniedziałek zaczyna się od tego, co zostało z niedzieli: rzeczy, nafta, otwarte drzwi i miejsce, w którym ostatnio ktoś dopadł gracza
 X.ponf=f=>({lat:f.lat,zyc:f.lat===2?f.zyc:3,eq:(f.eq||[]).filter(i=>['plan','wsk','buty'].includes(i)),list:1,lampa:1,bal1:1,tab:1,prac:1,rura:1,kol:1,pok:1,lal:1,lal2:1,kbk:1,kb:1,zeg:1,plan:f.plan||0,nies:1,mk:1,mp:3,reg:1,bl:2,bd:1,dzk:1,pil:1,naf:Math.max(f.naf||0,.75),zl:f.zl||null,dr:{tow:1,nurs:1,lib:1,ball:1,nb:1,up:1,kor:1}});
X.ust=()=>{A.lat=G.f.lat??1;L.sec=[20,16,12][A.lat];};
 // fresh: rozdział zaczęty od zapisu, a nie prosto z poprzedniego
 // rozdziały: 0 brama, 1 sień, 2 niedziela, 3 dyżur, 4 ranek; 5 poniedziałek, 6 dyżur, 7 ranek
 const ROZ=ch=>{G.noc=ch>4?1:0;G.wol=ch===2||ch===5;G.str=ch===3||ch===6;G.ran=ch===4||ch===7;};
 async function play(ch){let fresh=true;for(;;){try{X.gotowe=0;G.reset();X.clean();G.paused=false;X.fresh=fresh;X.t0=G.t;if(!fresh){delete G.f.gp;delete G.f.otw;}G.ch=ch;ROZ(ch);if(ch>0)G.save(ch);X.eq.rys();X.du.start(ch);const r=await CH[ch](fresh);if(r==='title')return title();ch=typeof r==='number'?r:ch+1;fresh=false;}catch(e){if(e===STOP)return;console.error(e);throw e;}}}
 X.play=play;ui.onback=()=>{if(G.cp&&!G.dead&&!G.titleCam)bg(async()=>{ui.veil(1,.3);await new Promise(r=>setTimeout(r,400));await G.back('back');ui.veil(0,.8);});};
 ui.onpause=v=>{S.hold(v);if(v)document.getElementById('back').textContent=G.f.prac?'Cofnij do pracowni':'Cofnij do drzwi';};
 X.title=title;
 async function dev(h){const m=h.match(/dev=([^&]+)/),a=m?m[1].split(',').map(Number):[0,1.6,7.6,0];ui.title(0);G.who='m';L.have=true;G.f=X.nowa(1);await G.place(a[0],a[1],a[2],a[3]||0);if(/full/.test(h))G.setFull(true);G.paused=false;ui.play(1);G.start();document.title='ok';}
 // #ch=N: start od rozdziału (do prób); G.f0: flagi na start
 async function from(ch,who='m'){ui.title(0);G.who=who;L.have=ch>1;const l=location.hash.match(/lat=(\d)/);G.f={...(ch>4?X.ponf(X.nowa(l?+l[1]:1)):X.nowa(l?+l[1]:1)),...G.f};try{const j=location.hash.match(/f=([^&]+)/);if(j)Object.assign(G.f,JSON.parse(decodeURIComponent(j[1])));}catch(e){console.warn(e);}X.ust();G.paused=false;if(!G.running)G.start();document.title='ok';return play(ch);}
 G.X=X;X.eq=ekwipunek(X);X.du=duchy(X);X.rz=rzut(X);X.iz=izba(X);X.pj=przejscie(X);szatnia(X);
 const CH=[...poczatek(X),noc(X),...dyzur(X),pon(X),...dyzurp(X)];
 return{dev,title,from,X};}
