// Ekwipunek: kilka rzeczy naraz, w rogu ekranu, do obejrzenia w dłoniach. Klucze same trafiają do swoich zamków.
// Tu też: rzeczy leżące w pokojach (błysk z daleka, poświata z bliska) i kartki z tym samym rysunkiem, który trzyma się w rękach.
import * as THREE from 'three';
import {S} from './audio.js';
import {ui} from './ui.js';
import {img,plaska} from './gl.js';
import {RZ} from './rzeczy.js';
import {Blysk} from './blysk.js';
const el=i=>document.getElementById(i),H=Math.hypot,cl=(x,a,b)=>x<a?a:x>b?b:x,sst=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);};
const gw=(()=>{let s='';for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?3.3:7.6;s+=(i?'L':'M')+(20+Math.cos(a)*r).toFixed(1)+' '+(11+Math.sin(a)*r).toFixed(1);}return s+'Z';})();
const TRZ='<path d="M20 18.5V36M20 33H26.5M20 28.5H24.5"/>',I=s=>`<svg viewBox="0 0 40 40">${s}</svg>`;
// n: nazwa, i: znak na przycisku, s: dźwięk przy podniesieniu
export const RZECZY={
 kprac:{n:'Klucz z zębatką',s:'brzdek',i:I('<circle cx="20" cy="11" r="4.3"/><path d="M20 3.6V6M20 16V18.5M12.6 11H15M25 11H27.4M14.8 5.8L16.5 7.5M23.5 14.5L25.2 16.2M25.2 5.8L23.5 7.5M16.5 14.5L14.8 16.2"/>'+TRZ)},
 khel:{n:'Klucz z gwiazdą',s:'brzdek',i:I(`<path d="${gw}"/>`+TRZ)},
 kbib:{n:'Klucz z księżycem',s:'brzdek',i:I('<path d="M23.4 4.4A7.2 7.2 0 1 0 26.8 13.8A6 6 0 0 1 23.4 4.4Z"/>'+TRZ)},
 klis:{n:'Klucz z liściem',s:'brzdek',i:I('<path d="M20 3L23 8.2L27.6 7.6L26.4 11.4L29 14.6L23.4 15.6L20 18.4L16.6 15.6L11 14.6L13.6 11.4L12.4 7.6L17 8.2Z"/>'+TRZ)},
 buty:{n:'Filcowe buty',s:'silk',i:I('<path d="M12.5 5H20.5V24.5C24 26 28.5 26.8 29.5 29.6C30 31.4 29.4 33.5 28.6 34.5H12C11.4 29 12.5 27 12.5 5ZM12.3 11H20.5"/>')},
 lalka:{n:'Lalka',s:'silk',i:I('<circle cx="20" cy="9.5" r="4.7"/><path d="M15 9C14.4 3 25.6 3 25 9M17.2 15.5L11 31H29L22.8 15.5ZM16 19L10.5 24M24 19L29.5 24M17 31V36M23 31V36"/>')},
 wsk:{n:'Długa wskazówka',s:'brzdek',i:I('<path d="M20 2.5L23.2 11.5L21.3 13.6V29.4A3.5 3.5 0 1 1 18.7 29.4V13.6L16.8 11.5Z"/>')},
 swieca:{n:'Świeca',s:'silk',i:I('<path d="M16 16H24V35H16ZM20 16V12.5M20 3.5C23 7 23.6 8.6 23.2 10.4A3.3 3.3 0 0 1 16.8 10.4C16.4 8.6 17 7 20 3.5Z"/>')},
 karty:{n:'Wizytówki',s:'kartka',i:I('<path d="M10 9H35V25M5 14H30V31H5ZM9.5 20H25.5M9.5 25H18"/>')},
 laska:{n:'Laska',s:'stuk',i:I('<path d="M25.5 36.5V11.5A5.3 5.3 0 0 0 14.9 11.5V14M23.4 18.5H27.6M23.4 21H27.6"/>')},
 rekaw:{n:'Rękawiczka',s:'silk',i:I('<path d="M14.5 34V26.5C11.6 21 12 11.5 17.4 8C22.6 5 28 9.4 28 16V34ZM14.5 29.5H28M13 21.6C9.6 19.6 6.6 22.4 8.6 25.6L14.5 29"/>')},
 knak:{n:'Klucz do zegara',s:'brzdek',i:I('<circle cx="14.4" cy="9.6" r="4.9"/><circle cx="25.6" cy="9.6" r="4.9"/><path d="M20 12V28M17.2 28H22.8V35.5H17.2ZM17.6 17.5H22.4"/>')},
 plan:{n:'Plan domu',s:'kartka',i:I('<path d="M6.5 17L20 6L33.5 17V34H6.5ZM6.5 25.5H33.5M20 17V34M11 34V30H15V34"/>')}};
export function ekwipunek(X){const {G,W,p}=X,q={},BL=X.blysk=new Blysk(G),bar=el('eq'),nap=el('eqn');let Z=[],nt=0;
 const L=()=>{const a=G.f.eq||(G.f.eq=[]);for(let i=a.length;i--;)if(!RZECZY[a[i]])a.splice(i,1);return a;};
 // przyciski w rogu; nowa rzecz wlatuje na swoje miejsce ze środka ekranu
 const rys=nowa=>{const a=L();document.body.classList.toggle('ma',a.length>0);for(const b of[...bar.children])if(!a.includes(b.dataset.id)&&!b.classList.contains('out')){b.classList.add('out');setTimeout(()=>b.remove(),420);}
  a.forEach((id,i)=>{let b=[...bar.children].find(e=>e.dataset.id===id&&!e.classList.contains('out'));if(!b){b=document.createElement('button');b.dataset.id=id;b.setAttribute('aria-label',RZECZY[id].n);b.innerHTML=RZECZY[id].i;b.addEventListener('pointerdown',v=>{v.preventDefault();v.stopPropagation();q.pokaz(L().indexOf(id));});bar.append(b);if(id===nowa){const r=b.getBoundingClientRect();b.style.setProperty('--dx',(innerWidth/2-r.left-r.width/2)+'px');b.style.setProperty('--dy',(innerHeight*.52-r.top-r.height/2)+'px');b.classList.add('nowa');}}b.dataset.n=i+1;});
  if(nowa){nap.textContent=RZECZY[nowa].n;nap.classList.add('on');clearTimeout(nt);nt=setTimeout(()=>nap.classList.remove('on'),2600);}};
 q.lista=L;q.ma=id=>L().includes(id);q.rys=()=>rys();
 q.daj=(id,cicho)=>{if(q.ma(id))return;L().push(id);if(!cicho)S.play(RZECZY[id].s,{vol:.9,wet:.2});rys(cicho?null:id);X.zapis?.();};
 q.zabierz=id=>{const i=L().indexOf(id);if(i<0)return;L().splice(i,1);rys();X.zapis?.();};
 q.pokaz=i=>{const id=L()[i];if(!id||G.rece.on||ui.modal||G.dead||G.falling||G.loading||G.camF||G.lockMove>0||G.wv)return;nap.classList.remove('on');X.bg(()=>id==='karty'?X.karty?.():G.rece.wez(id,G.who));};
 ui.oneq=q.pokaz;
 // ---------- rzeczy leżące w pokojach ----------
 const jasno=(g,x,y,z,k=1)=>{const o={g,x,y,z,k,b:g.userData.uP.value.map(v=>v.clone()),a:0};Z.push(o);return o;},ciemno=o=>{Z=Z.filter(e=>e!==o);};
 // o: label, r, cb, era (2: tylko w świetle lampy), ry, rx, rz, s, blysk ({c,r,s,y} albo 0), if, zostaje (nie znika po użyciu)
 X.rzecz=(prop,x,y,z,o={})=>{const g=X.prop(prop,x,y,z,o.ry||0,o.rx||0,o.rz||0,o.s||1,o.era),sw=()=>G.full||G.lamp.r>1,j=jasno(g,x,y,z,o.jas??1),b=o.blysk===0?null:BL.add(x,y+(o.blysk?.y||0),z,{...(o.blysk||{}),if:o.era===2?()=>sw()&&(!o.if||o.if()):o.if});
  const k={g,x,y,z,jest:1};k.zdejm=()=>{if(!k.jest)return;k.jest=0;ciemno(j);if(b)BL.rm(b);if(k.u)G.off(k.u);X.drop(g);};
  if(o.label)k.u=G.on(o.label,x,y,z,o.r||1.9,()=>{if(!o.zostaje)k.zdejm();o.cb?.(k);},{cos:o.cos??.45,ry:o.zas,w:o.wg,lit:o.era===2,if:o.if});X.zap?.(k.zdejm);return k;};
 // obrazek z rece/rzeczy położony na kartce w pokoju
 const TX=new Map(),obrazek=(id,a)=>{const k=id+'|'+a.join();let t=TX.get(k);if(!t){t=(async()=>{const d=RZ[id](...a).a,i=typeof d==='string'?new THREE.Texture(await img('assets/r/'+d+'.jpg')):await d();i.colorSpace=THREE.SRGBColorSpace;i.flipY=false;i.generateMipmaps=true;i.minFilter=THREE.LinearMipmapLinearFilter;i.magFilter=THREE.LinearFilter;i.anisotropy=8;i.needsUpdate=true;return i;})();t.catch(()=>TX.delete(k));TX.set(k,t);}return t;};
 const maluj=(g,t,N=[.62,.60,.56],T=[1,1,1],pN=[1,.55,.35,0],pT=[1,.35,.5,0])=>{for(const c of g.children)for(const m of c.userData.mats)if(m){const u=m.uniforms;u.aN={value:t};u.aT={value:t};u.nN={value:plaska};u.nT={value:plaska};u.cN={value:new THREE.Vector3(...N)};u.cT={value:new THREE.Vector3(...T)};u.pN={value:new THREE.Vector4(...pN)};u.pT={value:new THREE.Vector4(...pT)};}},plotno=c=>{const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.flipY=false;t.anisotropy=8;return t;};
 // tabliczka albo kartka narysowana na miejscu; c: płótno
 X.plansza=(c,x,y,z,w,h,o={})=>{const g=X.prop('arkusz',x,y,z,o.ry||0,o.rx||0,o.rz||0,1,o.era);g.scale.set(w,h,1);maluj(g,plotno(c),o.N,o.T,o.pN,o.pT);return g;};
 // o: w, h rozmiar w metrach; a argumenty; l napis przy podnoszeniu (bez niego kartka tylko wisi); bierz: znika z pokoju; cb
 X.kartka=(id,x,y,z,o={})=>{const a=o.a||[G.who],g=X.prop('arkusz',x,y,z,o.ry||0,o.rx||0,o.rz||0,1,o.era),j=jasno(g,x,y,z,o.jas??.25);g.scale.set(o.w||.2,o.h||.28,1);g.visible=false;
  obrazek(id,a).then(t=>{maluj(g,t,o.N||[.60,.57,.51],o.T||[1,1,1],[1,.9,0,0],[1,.9,0,0]);g.visible=true;}).catch(e=>console.warn('kartka',id,e));
  const b=o.blysk?BL.add(x,y+(o.blysk.y||0),z,o.blysk):null,k={g,jest:1};k.zdejm=()=>{if(!k.jest)return;k.jest=0;ciemno(j);if(b)BL.rm(b);if(k.u)G.off(k.u);X.drop(g);};
  if(o.l)k.u=G.on(o.l,x,y,z,o.r||1.7,async()=>{if(o.bierz)k.zdejm();await X.note(id,...a);o.cb?.(k);},{cos:o.cos??.5,ry:o.zas,w:o.wg,v:o.v,if:o.if,pre:()=>X.grz(id,...a)});X.zap?.(k.zdejm);return k;};
 q.jasno=jasno;q.ciemno=ciemno;
 // mosiężna tabliczka ze znakiem klucza, przykręcona do skrzydła drzwi od strony sieni
 q.znak=(k,nr,st)=>{const d=W.D[k];if(!d||d.znak)return;d.znak=1;const c=document.createElement('canvas');c.width=192;c.height=256;const g=c.getContext('2d');let z=nr*97+5;const r=()=>{z=(z*16807)%2147483647;return z/2147483647;};g.fillStyle='#7d5f2a';g.fillRect(0,0,192,256);for(let i=0;i<900;i++){g.globalAlpha=.05+.1*r();g.fillStyle=r()<.5?'#2a1c08':'#d9b060';g.fillRect(r()*192,r()*256,1+r()*26,1);}g.globalAlpha=1;
  const gr=g.createLinearGradient(0,0,192,256);gr.addColorStop(0,'#fff0c03a');gr.addColorStop(.5,'#0000');gr.addColorStop(1,'#0006');g.fillStyle=gr;g.fillRect(0,0,192,256);g.strokeStyle='#241704';g.lineWidth=5;g.strokeRect(11,11,170,234);g.strokeStyle='#e8c47a';g.lineWidth=1.5;g.strokeRect(14.5,14.5,170,234);for(const[x,y]of[[24,24],[168,24],[24,232],[168,232]]){g.fillStyle='#2a1a06';g.beginPath();g.arc(x,y,6,0,7);g.fill();g.strokeStyle='#d9b468';g.lineWidth=2;g.beginPath();g.moveTo(x-4,y-3);g.lineTo(x+4,y+3);g.stroke();}
  const P=nr===0?(()=>{const p=new Path2D();for(let i=0;i<8;i++){const a=i*Math.PI/4;for(const[e,R]of[[-.24,38],[-.15,53],[.15,53],[.24,38]]){const x=96+Math.cos(a+e)*R,y=128+Math.sin(a+e)*R;i||e>-.24?p.lineTo(x,y):p.moveTo(x,y);}}p.closePath();p.moveTo(112,128);p.arc(96,128,16,0,7);return p;})():nr===1?(()=>{const p=new Path2D();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,R=i%2?22:56;p[i?'lineTo':'moveTo'](96+Math.cos(a)*R,130+Math.sin(a)*R);}p.closePath();return p;})():(()=>{const p=new Path2D();p.arc(94,128,50,-.92,.92,true);p.arc(121,128,41,1.25,-1.25,false);p.closePath();return p;})();
  g.save();g.translate(1.6,1.6);g.fillStyle='#f3d492';g.fill(P,'evenodd');g.restore();g.fillStyle='#1c1104';g.fill(P,'evenodd');
  const m=W.item('arkusz');maluj(m,plotno(c));
  const l=d.L[1],sx=d.w/2,sy=d.h/3;l.add(m);m.position.set(-.5,1.60/sy,st*.036);m.rotation.y=st>0?0:Math.PI;m.scale.set(.135/sx,.18/sy,1);m.userData.py=0;const zo=l.zone;l.zone=Z=>{zo(Z);const o=m.position.clone();m.position.copy(l.position);m.zone(Z);m.position.copy(o);};d.zn=null;};
 q.czysc=()=>{Z=[];BL.czysc();};
 // z bliska rzecz wyłania się z mroku i lekko pulsuje
 q.tick=dt=>{BL.tick(dt);for(const o of Z){const d=H(o.x-p.x,o.z-p.z)+Math.max(0,Math.abs(o.y-p.y-1.1)-1.2),c=sst(3.1,1.2,d)*o.k;o.a+=(c-o.a)*Math.min(1,dt*4);if(o.a<.004&&!o.on)continue;o.on=o.a>=.004;const f=o.a*(.72+.28*Math.sin(G.t*3.1)),P=o.g.userData.uP.value;for(let i=0;i<6;i++){P[i].y=o.b[i].y+f*.085;P[i].z=o.b[i].z+f*.30;}}};
 return q;}
