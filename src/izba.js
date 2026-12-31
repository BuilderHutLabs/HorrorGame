// Pracownia: trzy świece, maska, która leży coraz bliżej, dźwignia i klatka na strych, domek dla lalek, rura.
// Tu także: pobudka po złapaniu, trzecia świeca, obraz z błaznem i dzwoneczki za plecami.
import * as THREE from 'three';
import {U,tex} from './gl.js';
import {S} from './audio.js';
import {ui,store,inp,touch} from './ui.js';
import {loadChar,Turon} from './chars.js';
import {hrabia} from './hrabia.js';
const el=i=>document.getElementById(i),R=Math.random,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
// świece na stole w pracowni, łóżko, rura
export const SW=[[-15.30,8.671,-5.70,.25],[-14.96,8.671,-5.70,.25],[-14.62,8.671,-5.70,.25]],LOZKO=[-12.2,7.6,-3.55,.75],RURA=[-12,8.96,-8.52],rura={pos:{x:RURA[0],y:RURA[1],z:RURA[2]},fx:'tuba',ref:2.2};
// stolik w sieni: lampa, list i trzy świeczki, dopóki pracownia jest zamknięta
export const STOL=[-1.55,5.75],SWS=[[-1.87,2.459,5.55,.20],[-1.78,2.459,5.50,.20],[-1.69,2.459,5.47,.20]];
// maska: na stołku, na brzegu łóżka, na poduszce
const MASKA=[[-10.70,8.10,-2.32,-Math.PI/2,-1.25,0],[-12.95,8.20,-2.45,.4,-1.35,0],[-11.62,8.24,-2.62,-1.2,-1.2,0]];
export function izba(X){const{G,W,A,L,p,H,PI,cl,sst,bg}=X,q={};let I=null;const obj=n=>W.Z.tow?.objs[n];
 q.obj=obj;q.wPrac=()=>p.y>7&&p.y<9&&p.x<-10.2&&p.x>-21.4&&p.z<-1.4;
 // w trakcie nocy ta sama sztaba zamyka drzwi od środka
 q.rygiel=()=>{const D=W.D.tow,v=I?.s;if(v){if(D.open>0||D.to)W.shut('tow',1);D.lock=1;D.sztaba=1;}else if(D.sztaba){D.lock=0;D.sztaba=0;}};
 // I.s: 1 = drzwi zaryglowane, a klatka na strych otwarta; 0 = klatka zamknięta, a drzwi bez rygla
 const ustaw=()=>{if(!I||!W.Z.tow)return;const e=I.a,k=obj('krata'),d=obj('dzwi'),s=obj('sztaba');if(k)k.rotation.y=e*1.05+(I.tk||0);if(d){const w=.52-1.04*e;d.rotation.z=w;const g=I.kd?.g;if(g){g.position.set(-13.6-Math.sin(w)*.70,7.70+Math.cos(w)*.70,-3.765);g.rotation.set(0,PI,-w,'YXZ');}}if(s)s.position.z=-6.4+1.6*e;};
 q.swiece=()=>{if(!I?.m)return;const n=G.f.lat?G.f.zyc:3;while(I.sp.length<n)I.sp.push(X.spark(...SW[I.sp.length]));I.m.material.uniforms.zy.value=I.sp.length;G.zeg=I.sp.length?{x:-14.96,y:7.73,z:-5.55,k:.30+.17*I.sp.length,f:[0,1]}:null;};
 q.zgas=()=>{if(I?.sp.length){const f=I.sp.pop();S.at('blow',f.position,{vol:1,ref:2.6,occ:0});X.unspark(f);I.m.material.uniforms.zy.value=I.sp.length;G.zeg=I.sp.length?{...G.zeg,k:.30+.17*I.sp.length}:null;}};
 // wszystko, co stoi w pracowni; wraca samo, kiedy sala wczyta się od nowa
 q.otworz=(s=0)=>{const J=q.I=I={s,a:s,tk:0,on:1,m:null,sp:[]};
  X.przy('tow',()=>{const m=J.m=X.du.wax(SW);m.material.uniforms.n.value=3;J.sp=[];X.zap(()=>{X.du.zgas(m);J.sp=[];J.m=null;G.zeg=null;});q.swiece();ustaw();const l=obj('lala');if(l)l.visible=false;maska(MASKA[Math.min(2,G.f.nc||0)]);
   G.on('Postaw świecę',-14.96,8.6,-5.70,2.1,()=>{X.eq.zabierz('swieca');G.f.zyc++;S.at('zapal',{x:-14.8,y:8.7,z:-5.7},{vol:1,ref:2.2,occ:0});q.swiece();X.zapis?.();},{cos:.5,w:.8,if:()=>X.eq.ma('swieca')&&!!G.f.lat&&G.f.zyc<3&&!G.camF&&!G.ran});
   J.kd=X.kartka('dzwignia',-13.6,8.40,-3.765,{w:.17,h:.132,ry:PI,l:'Obejrzyj kartkę',r:1.5,cos:.8,v:1,wg:.9,if:()=>G.wol&&!G.f.dzk,cb:()=>{G.f.dzk=1;}});ustaw();
   G.on(()=>J.s?G.wol?'Odrygluj drzwi':'Zamknij kratę':'Zarygluj drzwi',-13.6,7.95,-3.72,2,()=>{if(Math.abs(J.a-J.s)>.05)return;q.dzwignia(J.s?0:1);},{cos:.35,v:G.wol,if:()=>!G.ran&&!q.zajD?.()});});
  X.pj.zegar();X.zk.push(()=>{J.on=0;if(I===J)q.I=I=null;U.uHr.value.w=0;});
  bg(()=>G.until(dt=>{if(!J.on)return true;if(J.a!==J.s)J.a=J.s?Math.min(1,J.a+dt/.55):Math.max(0,J.a-dt/.55);ustaw();return false;}));
  // klatka wokół schodów na strych: pręty dookoła, a od strony pokoju brama między dwoma słupkami
  const B0=-.419,B1=.628,PR=1.24;G.pushX=e=>{const h=e.y-7.6;if(h<-1.2||h>2.2)return;const o=(r,k)=>{e.x=-19.6+r*Math.cos(k);e.z=-3.5-r*Math.sin(k);};let a=e.x+19.6,b=e.z+3.5,r=H(a,b),k=Math.atan2(-b,a);if(r<.01||r>1.56)return;
   if(J.s&&J.a>.7&&k>B0&&k<B1){for(const q of[B0,B1]){const x=-19.6+PR*Math.cos(q),z=-3.5-PR*Math.sin(q),d=H(e.x-x,e.z-z);if(d<.31&&d>1e-4){e.x=x+(e.x-x)/d*.31;e.z=z+(e.z-z)/d*.31;}}a=e.x+19.6;b=e.z+3.5;r=H(a,b);k=Math.atan2(-b,a);}
   else if(r>=PR){if(r<1.54)o(r=1.54,k);}else if(r>.94)o(r=.94,k);
   // na dole, w środku: od bramy da się przejść tylko do pierwszego stopnia
   if(r<PR&&h<.25){const q=k>.96?.96:k<-2.3?-2.3:k;if(q!==k||r<.34)o(Math.max(r,.34),q);}};
  return J;};
 q.dzwignia=v=>{if(!I||I.s===v)return;I.s=v;G.f.dzw=v;if(G.wol)q.rygiel();S.at('zebatki',{x:-13.6,y:8.2,z:-3.7},{vol:.9,ref:2.4,occ:0,rate:1.15});S.at('locked',{x:-10.1,y:8.8,z:-4.8},{vol:1.1,ref:2.4,occ:0,rate:.7,delay:.4});S.at('thud',{x:-18.4,y:8.6,z:-3.5},{vol:.8,ref:2.6,occ:0,rate:1.3,delay:.5});G.shake=Math.max(G.shake,.08);};
 // ---------- maska: można ją wziąć do ręki, a potem przyłożyć do twarzy. Za każdym razem Hrabia stoi bliżej ----------
 const maska=k=>{const f=G.f,mozna=()=>f.mk&&(f.mp||0)<3&&G.wol&&!G.noc;X.rzecz('maska',k[0],k[1],k[2],{ry:k[3],rx:k[4],rz:k[5],label:()=>mozna()?'Przyłóż maskę do twarzy':'Obejrzyj maskę',r:1.9,cos:.7,jas:.22,zostaje:1,blysk:0,if:()=>!G.camF&&!(G.lockMove>0),cb:()=>bg(async()=>{if(mozna())return przymierz();await G.rece.wez('maska');f.mk=1;})});};
 const przymierz=async()=>{const f=G.f,n=f.mp=(f.mp||0)+1,rn=G.run;L.up=false;G.lockMove=99;S.play('silk',{vol:.8,rate:.8});ui.veil(1,.3);await G.wait(.5);
  // stoi tam, gdzie patrzy gracz: najpierw pod ścianą, potem w pół drogi, na końcu tuż przed twarzą
  const a=Math.atan2(-(-15.2-p.x),-(-4.5-p.z)),d=[3.9,2.1,.95][n-1],v={x:p.x-Math.sin(a)*d,y:7.6,z:p.z-Math.cos(a)*d};W.push(v,.3,2);p.yaw=a+(n===1?.35:0);p.pitch=.02;
  el('mask').classList.add('on');G.setFull(true);G.nowaltz=1;S.music('walc',{vol:.24,fade:.5});const h=await hrabia(G,X,{x:v.x,y:7.6,z:v.z,ry:Math.atan2(p.x-v.x,p.z-v.z),pek:.35+.12*n});h.do=[9,15,26][n-1];h.a.play('idle');
  ui.veil(0,n===3?.12:.5);if(n<3){G.look(v.x,9.25,v.z,1.3);await G.wait(n===1?2.2:1.2);h.a.play(n===1?'bow':'open');let t=0;await G.until(dt=>{h.zwroc(p.x,p.z,dt);return(t+=dt)>(n===1?2.6:1.9);});}else{G.look(v.x,9.3,v.z,.15);G.shock=.6;G.shake=.3;S.scare('guest');await G.wait(.95);S.play('blow',{vol:1.2});}
  ui.veil(1,.12);await G.wait(.3);el('mask').classList.remove('on');h.koniec();if(G.run!==rn)return;G.nowaltz=0;G.setFull(false);S.music('groza',{vol:.24,fade:2});if(n===3){L.q=.1;L.lock=2;}S.play('silk',{vol:.6});await G.wait(.4);ui.veil(0,.6);G.lockMove=0;};
 // ---------- domek dla lalek: dwie figurki stoją tam, gdzie naprawdę są gracz i Turoń ----------
 // gdzie(v): wpisuje do v położenie Turonia w domu [x,y,z, obrót cienia, ściany sali]; 'skok' przestawia go bez chodzenia, false: nie ma go w domu i czeka na trawniku przed wejściem
 // o.drugi(v): druga figurka Turonia, taka sama; obie stoją w plamie światła, ale cień rzuca tylko pierwsza
 // o.ciemno(): figurkę Turonia widać tylko w świetle lampy; po ciemku co kilka sekund mignie sam żar w oczach
 q.domek=(gdzie,o_={})=>X.przy('tow',Z=>{const D=Z.J.marks.doll,k=D[3]||.0156522,m3=(a,v)=>v.set(D[0]+a[0]*k,D[1]+(a[1]-1.6*cl((7.6-a[1])/6,0,1))*k,D[2]+a[2]*k),c=new THREE.Vector3(),o0=[0,0,0],T0=new THREE.Vector3();let ok=1,mt=null;
  const swiatlo=(r,q)=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),a=g.createRadialGradient(32,32,1,32,32,31);q.forEach((w,i)=>a.addColorStop([0,.16,.5,1][i],w));g.fillStyle=a;g.fillRect(0,0,64,64);const t=new THREE.CanvasTexture(c),o=new THREE.Sprite(new THREE.SpriteMaterial({map:t,blending:THREE.AdditiveBlending,depthTest:false,depthWrite:false,transparent:true,toneMapped:false}));o.scale.setScalar(r);o.renderOrder=4;W.sc.add(o);X.zap(()=>{W.sc.remove(o);t.dispose();o.material.dispose();});return o;};
  const oc=swiatlo(.10,['#ffd0b0','#ff3c18','#7a100455','#0000']),jz=swiatlo(.085,['#fff2d0','#ffb040','#7a400c50','#0000']),fig=X.prop('figb',0,0,0,0,0,0,k*2.5),ja=X.spark(0,0,0,.045),dr=[X.prop('precik',0,0,0),X.prop('precik',0,0,0)];
  // kto stoi na piętrze, tego figurkę trzyma mosiężny pręcik, jak kukiełkę
  const pret=(g,x,y,z)=>{const h=y-D[1]-.003;g.visible=h>.05;g.position.set(x,D[1],z);g.scale.set(1.4,Math.max(h,.001),1.4);};
  let mt2=null;const pl=[];X.zap(()=>{ok=0;if(mt)G.rm(mt);if(mt2)G.rm(mt2);for(const g of pl){W.sc.remove(g);g.geometry.dispose();g.material.uniforms.m.value.dispose();g.material.dispose();}});
  bg(()=>G.until(()=>{if(!ok)return true;const v=H(p.x-D[0],p.z-D[2])<5.5&&Math.abs(p.y-7.6)<1.6;fig.visible=ja.visible=jz.visible=dr[0].visible=v;if(!mt?.vis)dr[1].visible=false;for(const g of pl)g.visible=!!mt?.vis&&v;if(!v)return false;m3([p.x,p.y,p.z],c);fig.position.copy(c);fig.rotation.y=p.yaw+PI;pret(dr[0],c.x,c.y,c.z);const s=Math.sin(p.yaw+PI),o=Math.cos(p.yaw+PI),a=-.22*k*2.5,b=.33*k*2.5;ja.position.set(c.x+a*o+b*s,c.y+1.20*k*2.5,c.z-a*s+b*o);jz.position.copy(ja.position);jz.material.opacity=.28+.05*Math.sin(G.t*9.1);if(o_.ja?.())ja.visible=jz.visible=false;return false;}));
  bg(async()=>{const J=await loadChar('turon');if(!ok)return;const zrob=async(gdzie,oc,pr,T0,pm)=>{const mt=new Turon(J,3);await mt.m.p;if(!ok)return null;mt.o.scale.setScalar(k*2.5);mt.at(0,0,0,0,Z);G.actors.push(mt);G.sc.add(mt.o);let st=0,mg=2;const o0=[0,0,0],c=new THREE.Vector3();
   mt.tick=dt=>{const o=mt.o.position,v=H(p.x-D[0],p.z-D[2])<5.5&&Math.abs(p.y-7.6)<1.6;let w=gdzie(o0);if(!w){o0[0]=1.6;o0[1]=0;o0[2]=15.5;w='skok';}m3(o0,c);const cm=!!o_.ciemno?.()&&!G.full&&!(L.up&&L.r>1);if(!st||w==='skok'||!mt.vis&&!v||cm){o.copy(c);st=1;}const dx=c.x-o.x,dy=c.y-o.y,dz=c.z-o.z,d=H(dx,dy,dz),s=Math.min(d,dt*.085);mt.spd=d>.004?1.6:0;if(d>.001){o.x+=dx/d*s;o.y+=dy/d*s;o.z+=dz/d*s;if(H(dx,dz)>.004)mt.o.rotation.y+=wr(Math.atan2(dx,dz)-mt.o.rotation.y)*Math.min(1,dt*6);}else if(o0[2]>15)mt.o.rotation.y=PI;else if(o_.ja?.())mt.o.rotation.y=Math.atan2(p.x-o0[0],p.z-o0[2]);mt.vis=v&&!cm;if((mg-=dt)<-.32)mg=[3.2,3.8,5][G.f.lat??1]*(.8+.5*R());oc.visible=v&&(!cm||mg<0);oc.position.set(o.x+.012*Math.sin(mt.o.rotation.y),o.y+.079,o.z+.012*Math.cos(mt.o.rotation.y));oc.material.opacity=o_.ja?.()?.62:cm?.20:.31+.12*Math.sin(G.t*4.2);if(mt.vis)pret(pr,o.x,o.y,o.z);else pr.visible=false;T0.copy(o);if(pm){pm.position.set(o.x,o.y+.0028,o.z);pm.rotation.y=o0[3]||0;const r=o0[4],u=pm.material.uniforms.r.value;if(r)u.set(D[0]+r[0]*k,D[0]+r[1]*k,D[2]+r[2]*k,D[2]+r[3]*k);else u.set(-1e3,1e3,-1e3,1e3);}};return mt;};mt=await zrob(gdzie,oc,dr[1],T0,o_.drugi&&plama(1));if(ok&&mt&&o_.drugi){dr.push(X.prop('precik',0,0,0));mt2=await zrob(o_.drugi,swiatlo(.10,['#ffd0b0','#ff3c18','#7a100455','#0000']),dr[2],new THREE.Vector3(),plama(0));}});
  // plama światła pod nogami figurki: czerwony kanał to blask, a zielony to cień z rogami, który pada w stronę patrzącego; r przycina ją do ścian sali
  const plama=cn=>{const e=document.createElement('canvas');e.width=e.height=256;const x=e.getContext('2d'),g0=x.createRadialGradient(128,128,6,128,128,122);x.fillStyle='#000';x.fillRect(0,0,256,256);g0.addColorStop(0,'#f00');g0.addColorStop(.66,'#b00');g0.addColorStop(1,'#000');x.fillStyle=g0;x.fillRect(0,0,256,256);
   if(cn){x.globalCompositeOperation='lighter';x.filter='blur(1.2px)';x.fillStyle=x.strokeStyle='#0f0';x.translate(128,66);x.beginPath();x.moveTo(-20,-4);x.quadraticCurveTo(-37,40,-29,70);x.lineTo(-11,81);x.lineTo(11,81);x.lineTo(29,70);x.quadraticCurveTo(37,40,20,-4);x.fill();x.beginPath();x.ellipse(0,93,14,21,0,0,7);x.fill();x.lineCap='round';x.lineWidth=9;for(const s of[-1,1]){x.beginPath();x.moveTo(9*s,95);x.quadraticCurveTo(46*s,94,37*s,133);x.stroke();}}
   const t=new THREE.CanvasTexture(e),q=new THREE.PlaneGeometry(.176,.176);q.rotateX(-PI/2);q.translate(0,0,.0426);const g=new THREE.Mesh(q,new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,uniforms:{m:{value:t},r:{value:new THREE.Vector4(-1e3,1e3,-1e3,1e3)}},vertexShader:'out vec2 v;out vec2 w;void main(){v=uv;vec4 p=modelMatrix*vec4(position,1.);w=p.xz;gl_Position=projectionMatrix*viewMatrix*p;}',fragmentShader:'in vec2 v;in vec2 w;out vec4 o;uniform sampler2D m;uniform vec4 r;void main(){if(w.x<r.x||w.x>r.y||w.y<r.z||w.y>r.w)discard;vec2 t=texture(m,v).rg;float s=min(1.,t.g*1.25);o=vec4(vec3(.80,.50,.23)*t.r*(1.-s),s*.97);}',side:THREE.DoubleSide,transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor}));g.renderOrder=3;W.sc.add(g);pl.push(g);return g;};
  // zbliżenie: widać dom, można się po nim rozglądać, a nie widać, co się dzieje za plecami
  const pochyl=()=>{G.lockMove=99;const P=G.port,b=P?1.18:1,c0=G.cam.position.clone(),y0=wr(p.yaw),p0=p.pitch,LX=P?.76:.56,gh={x:D[0],y:D[1]+.62,z:D[2]+.42,R:2.4,k:.9,c:[1,.70,.42]};let e=0,wy=0,x=cl((T0.y&&!o_.ciemno?.()?(p.x+(T0.x-D[0])/k)/2:p.x)*k,-LX,LX),z=0,x0=x,z0=0;
   const F=G.camF=c=>{const q=e*e*(3-2*e);c.position.set(c0.x+(D[0]-.02+x0-c0.x)*q,c0.y+(8.36+.70*b-c0.y)*q,c0.z+(-3.73+.56*b+z0-c0.z)*q);c.rotation.set(-.84*q+(1-q)*p0,(1-q)*y0,0,'YXZ');};
   const koniec=()=>{if(G.camF===F){G.camF=null;G.lockMove=0;}if(G.zdomku===wyj){G.zdomku=null;G.lookF=null;}if(G.ghost===gh)G.ghost=null;},wyj=G.zdomku=()=>{wy=1;};G.lookF=(a,b)=>{x=cl(x+a*.42,-LX,LX);z=cl(z+b*.34,-.26,.20);};
   if(!store.get('domekT')){store.set('domekT',1);ui.tip(touch?'Przesuń palcem, żeby rozejrzeć się po domu.':'Rusz myszą, żeby rozejrzeć się po domu.',4);}
   else if(o_.ciemno?.()&&!G.f.dmc){G.f.dmc=1;ui.tip('W domku zgasło. Poświeć lampą.',4);}
   bg(()=>G.until(dt=>{e=cl(e+(wy?-dt:dt)/.45,0,1);x0+=(x-x0)*Math.min(1,dt*10);z0+=(z-z0)*Math.min(1,dt*10);if(!ok||G.camF!==F||G.dead||wy&&e<=0){koniec();return true;}if(!G.ghost)G.ghost=gh;if(o_.ja?.())x+=(cl(p.x*k,-LX,LX)-x)*Math.min(1,dt*6);x=cl(x+inp.mx*dt*.8,-LX,LX);z=cl(z+inp.my*dt*.5,-.26,.20);return false;}));};
  G.on(()=>G.zdomku?'Odejdź od domku':'Pochyl się nad domkiem',-16.7,8.6,-3.4,1.9,()=>G.zdomku?G.zdomku():pochyl(),{cos:.4,if:()=>!G.dead&&(!G.camF||!!G.zdomku)&&(!!G.zdomku||!(G.lockMove>0))});});
 // ---------- złapany: czarno, a potem pobudka przy świecach. Jedna mniej ----------
 q.smierc=async kind=>{const f=G.f;f.nc=(f.nc||0)+1;f.zl={x:+p.x.toFixed(2),y:+p.y.toFixed(2),z:+p.z.toFixed(2),k:kind};
  if(kind==='turon'){await G.wait(.8);if(f.nc===1)await G.line('zo1',{pos:{x:p.x+.3,y:p.y+1,z:p.z+.5},ref:4});else S.play('nuci',{vol:.4,rate:.8,wet:.4});await G.wait(1);}else{S.whisper();await G.wait(1.5);}
  if(f.lat&&f.zyc<=1&&X.eq.ma('swieca')){X.eq.zabierz('swieca');f.zyc=2;}const ost=f.lat&&f.zyc<=1;if(f.lat)f.zyc=Math.max(0,f.zyc-1);
  if(ost){store.set('maska',1);G.reset();bg(q.bal);return true;}
  A.kill();q.poSmierci?.(kind);await G.back(kind);const H0=L.have,tw=!!f.prac;L.have=false;G.lockMove=99;G.quiet=1;
  S.play('silk',{vol:.9,rate:.7});await G.wait(.7);let k=0;const t0=G.t;
  if(tw){if(f.lat)f.zyc++;X.odnow('tow');if(f.lat)f.zyc--;
   G.camF=c=>{k=G.t-t0;const o=sst(3.4,4.9,k);c.position.set(-11.32-.42*o,8.44+.72*o+.010*Math.sin(k*1.7),-2.34-.35*o);c.rotation.set(-.20+.02*Math.sin(k*.6)+.02*o,PI/2-.04-.72*o,.42*(1-o),'YXZ');};}
  else{const a=STOL[0]+.55,b=STOL[1]+1.0;G.camF=c=>{k=G.t-t0;const o=sst(3.4,4.9,k);c.position.set(a,1.86+1.36*o+.010*Math.sin(k*1.7),b);c.rotation.set(.34-.62*o,.52-.05*Math.sin(k*.6),-.55*(1-o),'YXZ');};}
  ui.veil(0,1.6);await G.wait(5.3);if(f.lat){if(tw)q.zgas();else q.zgasS?.();}G.shock=Math.max(G.shock,.15);await G.wait(1.6);
  G.camF=null;G.lockMove=0;G.quiet=0;L.have=H0;L.q=1;G.save(G.ch);return false;};
 // ---------- trzecia świeca: zostajesz na balu, a świat widać przez otwory maski ----------
 q.bal=async()=>{const f=G.f;X.clean();G.bal=1;G.dead=false;G.fear=0;G.lockMove=99;L.have=false;ui.play(0);ui.veil(1,0);X.doors(['front']);await G.place(-1.9,1.6,1.2,PI+.24,['hall','front']);p.pitch=.02;W.shut('front',0,true);G.setFull(true);G.canM=.55;G.mooM=.4;G.quiet=1;G.nowaltz=1;q.obraz(2);
  el('mask').classList.add('on');X.zk.push(()=>{el('mask').classList.remove('on');G.bal=0;});S.music('walc',{vol:.4,fade:3});
  const h=await hrabia(G,X,{x:1.1,y:1.6,z:-.6,ry:0,pek:.5});h.do=16;
  await X.guests([['vol1',-2.7,4.4],['dom1',1.7,4.9],['bear',2.7,3.0],['vol3',-1.75,6.3],['fox',-4.4,3.4],['stork',3.9,5.4]].map(([n,x,z])=>[n,x,z,1.6,.04*R()]));
  G.fearMin=.25;ui.veil(0,3);await G.wait(3.4);S.at('stuk',{x:0,y:3,z:9.4},{vol:1.2,ref:5,occ:0});await G.wait(1.8);W.D.front.nosol=1;W.open('front');S.at('door',{x:0,y:2.5,z:9.5},{vol:1,ref:6});await G.wait(1.1);
  // wchodzi ktoś, kogo zza maski nie widać. Widać tylko jego lampę
  const s=X.spark(0,2.65,12,.60),gh={x:0,y:2.5,z:12,R:6,k:2.2,c:[1,.60,.25],st:1};X.zk.push(()=>{if(G.ghost===gh)G.ghost=null;});let z=12,sd=0;bg(()=>G.until(dt=>{z-=dt*.95;G.ghost=gh;gh.z=z;gh.x=s.position.x;sd+=dt*.95;if(sd>.7){sd=0;S.at('kamyk',{x:0,y:1.7,z},{vol:.8,ref:3,occ:0,rate:.75});}s.position.set(.05*Math.sin(z*4),2.62+.03*Math.sin(z*8),z);return z<6.6;}));
  await G.wait(2.4);h.a.play('open');await G.wait(3.4);h.a.play('bow');await G.wait(2.6);h.a.play('idle');let t=0;await G.until(dt=>{h.zwroc(p.x,p.z,Math.min(1,dt*1.6));return(t+=dt)>1.8;});G.look(h.o.position.x,3.3,h.o.position.z,1.2);h.a.play('hush');h.do=11;G.fearMin=.6;await G.wait(3.2);ui.veil(1,1.6);S.music(null,{fade:1.5});await G.wait(1.9);
  if(f.lat===2)store.del('save');await ui.end('Zostajesz','Drzwi otworzył już ktoś następny.',f.lat===2?'Szalone dni nie dają drugiej szansy.':'Noc zaczyna się od nowa.');
  G.bal=0;if(f.lat===2)return X.title();if(G.noc){G.f=X.ponf(f);return X.play(5);}const w=f.lat;G.f=X.nowa(w);return X.play(1);};
 // ---------- Błazen na obrazie nad podestem schodów ----------
 // f.bl: 0 zamyślony; 1 po ciemku patrzy, a w świetle lampy udaje, że śpi; 2 pusty fotel. Zmienia się tylko wtedy, gdy nikt nie patrzy
 q.obraz=st=>{const f=G.f,O={x:0,y:5.25,z:-5.94},d=()=>Math.hypot(p.x,p.y+1.6-6.25,p.z-O.z),stan=()=>st??f.bl??0;let Z=null,g=null,r=null,s=-1;
  // z daleka, w ciemności, widać na płótnie samą bladą twarz
  const TW=tex('blaz_b'),tw=new THREE.Mesh(new THREE.PlaneGeometry(.36,.44),new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{t:TW.a,uC:U.uC,uR:U.uR},vertexShader:'out vec2 q;out vec3 w;void main(){q=uv*2.-1.;vec4 m=modelMatrix*vec4(position,1.);w=m.xyz;gl_Position=projectionMatrix*viewMatrix*m;}',fragmentShader:'precision highp float;in vec2 q;in vec3 w;out vec4 o;uniform sampler2D t;uniform vec3 uC;uniform float uR;void main(){vec3 c=texture(t,vec2(.41,.325)+q*vec2(.0726,-.1183)).rgb;float l=max(c.g,c.b),e=smoothstep(1.,.45,length(q*vec2(1.25,1.)))*smoothstep(uR+.1,uR+.9,distance(w,uC)),f=smoothstep(3.,9.,distance(w,cameraPosition));o=vec4(vec3(.62,.80,1.)*l*l*e*mix(.02,.85,f),1.);}'}));tw.position.set(-.223,6.576,-5.945);tw.visible=false;tw.renderOrder=3;W.sc.add(tw);X.zk.push(()=>{W.sc.remove(tw);tw.geometry.dispose();tw.material.dispose();});
  bg(()=>G.until(dt=>{const h=W.Z.hall;if(st===undefined&&W.cur!=='hall'&&!A.seen(O)){if(f.prac&&!f.bl)f.bl=1;if(f.kb&&f.bl===1)f.bl=2;}if(!h){if(g){X.drop(g);X.drop(r);g=r=null;}Z=null;tw.visible=false;return false;}
   const widac=W.cur==='hall'&&A.seen(O),e=d();
   if(G.wol&&!G.noc&&f.bl===2&&!f.bd&&!G.mowi&&!G.dead&&!(G.lockMove>0)&&(A.turon?.nd??99)>11){f.bt=(f.bt||0)+(widac&&e<6.5||W.cur==='hall'&&p.y>7&&p.x<-5.4?dt:0);if(f.bt>1.1){f.bd=1;bg(q.dzwoneczki);}}
   const n=stan();if(Z!==h||n!==s||!g?.parent){if(g){X.drop(g);X.drop(r);}Z=h;s=n;g=X.prop('obraz'+n,0,6.25,-5.985);r=X.prop('obrazr',0,6.25,-5.985);}tw.visible=n===1&&W.cur==='hall';return false;}));};
 // dzwoneczki przy czapce: idą za plecami i milkną, gdy się obejrzeć
 const brzek=q.brzek=(x,y,z,o={})=>S.at('brzek',{x,y,z},{vol:.6,rate:.94+.1*R(),ref:2.2,occ:0,wet:.35,...o});
 q.dzwoneczki=async()=>{const a=p.yaw,X_=e=>[cl(p.x+Math.sin(a)*e,-9.3,9.3),p.y+1.2,cl(p.z+Math.cos(a)*e,-5.4,8.6)];for(let i=0;i<8;i++){const e=X_(4.-.42*i);brzek(...e,{vol:.45+.06*i});let t=0;if(await G.until(dt=>(t+=dt)>.47?1:i>1&&A.seen({x:e[0],y:e[1]-1,z:e[2]})?2:0)===2)break;}
  await G.wait(1.7);if(G.dead)return;const b=p.yaw;brzek(p.x+Math.sin(b)*1.3,p.y+1.6,p.z+Math.cos(b)*1.3,{vol:.5,rate:.9});G.shock=Math.max(G.shock||0,.18);};
 q.zycie=()=>{G.onsmierc=q.smierc;if(G.f.prac)G.check(...LOZKO);else G.check(STOL[0]+.55,1.6,STOL[1]+1.0,.52);};
 return q;}
