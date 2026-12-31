// Rzeczy w dłoniach: kartkę, książkę czy maskę bierze się do ręki, obraca i samemu znajduje to, co jest z tyłu
import * as THREE from 'three';
import {img} from './gl.js';
import {P} from './post.js';
import {ui,opt,touch,store} from './ui.js';
import {S} from './audio.js';
const val=v=>({value:v}),V3=THREE.Vector3,PI=Math.PI,cl=(x,a,b)=>x<a?a:x>b?b:x,sst=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);},$=i=>document.getElementById(i);
const FQ='out vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}';
const VS=/*glsl*/`in float k;out vec2 vU;out vec3 vN,vP;out vec3 vX;flat out float vK;void main(){vU=uv;vK=k;vX=position;vN=normalMatrix*normal;vec4 p=modelViewMatrix*vec4(position,1.);vP=p.xyz;gl_Position=projectionMatrix*p;}`;
// strona 0: przód, 1: tył, 2: brzeg. Ciepłe światło latarni z prawej ręki, zimny brzeg od okna
const FS=/*glsl*/`precision highp float;in vec2 vU;in vec3 vX,vN,vP;flat in float vK;out vec4 o;uniform sampler2D tA,tB;uniform vec3 uE,uC0;uniform vec2 uH;uniform float uX,uG,uT,uD,uEm,uTr,uTop,uA,uBm,uS,uBt,uCut;
float h2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
void main(){vec3 N=normalize(vN);if(!gl_FrontFacing)N=-N;vec3 V=normalize(-vP);float rim=0.;
 if(uTr>0.){vec2 e=uH-abs(vX.xy);float n=ns(vX.xy*38.)*.5+ns(vX.xy*90.)*.3+ns(vX.xy*210.)*.2,t=uTr*(n-.12),q=min(e.x,e.y)-t;if(vX.y>0.)q=min(q,uH.y-vX.y-uTop*(.35*ns(vX.xx*21.)+.5*ns(vX.xx*57.+3.)+.35*ns(vX.xx*160.)));if(q<0.)discard;rim=1.-smoothstep(0.,.0035,q);}
 if(uCut>-9.){float z=vX.z-uCut-.012*ns(vX.xy*26.);if(z<0.)discard;rim=1.-smoothstep(.0,.010,z);}
 vec3 a=vK<.5?texture(tA,vU).rgb:vK<1.5?texture(tB,vU).rgb:uE*(1.+uS*sin(vP.z*900.));float em=vK<.5?uEm:0.;
 {float l=dot(a,vec3(.33));vec3 dx=dFdx(vP),dy=dFdy(vP);float bx=dFdx(l),by=dFdy(l);vec3 r1=cross(dy,N),r2=cross(N,dx);float d=dot(dx,r1);vec3 g=sign(d)*(bx*r1+by*r2);if(abs(d)>1e-12)N=normalize(abs(d)*N-uBm*g);}
 a=mix(a,vec3(.86,.80,.68)*.8,rim*.55);
 vec3 c=uC0*a;vec3 l=vec3(.30,-.16,-uD+.62)-vP;float d2=dot(l,l);l/=sqrt(d2);float nl=max(dot(N,l),0.);vec3 h=normalize(l+V);float fl=1.+.035*sin(uT*9.7)+.025*sin(uT*15.3);
 c+=a*vec3(1.,.79,.56)*(.18+.82*nl)*nl*.90/(d2+.42)*fl;c+=vec3(1.,.72,.42)*uG*pow(max(dot(N,h),0.),mix(18.,90.,uG))*.55*fl/(d2+.4);
 vec3 m=normalize(vec3(-.75,.8,.45));c+=a*vec3(.42,.56,.82)*max(dot(N,m),0.)*.36;c+=vec3(.36,.52,.85)*pow(1.-max(dot(N,V),0.),4.)*(.10+.35*uG);
 c=mix(c,a*vec3(.95,1.,1.08)*1.15,em);o=vec4(c*uBt/max(uX,.02),uA);}`;
// bryły z pokoju (klucz, lalka, wskazówka): ta sama siatka i te same farby, tylko światło jest z dłoni
const V3D=/*glsl*/`uniform vec3 uLo,uSz;uniform vec2 uUm;out vec2 vU;out vec3 vN,vP;void main(){vU=uv*uUm.x;vN=normalMatrix*normal;vec4 p=modelViewMatrix*vec4(uLo+position*uSz,1.);vP=p.xyz;gl_Position=projectionMatrix*p;}`;
const F3D=/*glsl*/`precision highp float;in vec2 vU;in vec3 vN,vP;out vec4 o;uniform sampler2D aT;uniform vec3 cT,uC0;uniform vec4 pT;uniform float uX,uT,uD;
void main(){vec3 N=normalize(vN);if(!gl_FrontFacing)N=-N;vec3 V=normalize(-vP),a=texture(aT,vU*pT.x).rgb*cT;float m=pT.z,r=clamp(pT.y,.18,1.);
 {float l=dot(a,vec3(.33));vec3 dx=dFdx(vP),dy=dFdy(vP);float bx=dFdx(l),by=dFdy(l);vec3 r1=cross(dy,N),r2=cross(N,dx);float d=dot(dx,r1);vec3 g=sign(d)*(bx*r1+by*r2);if(abs(d)>1e-12)N=normalize(abs(d)*N-.0016*g);}
 float nv=max(dot(N,V),0.),f=pow(1.-nv,4.);vec3 F0=mix(vec3(.04),a*1.25,m),D=a*(1.-.86*m);
 vec3 l=vec3(.30,-.16,-uD+.62)-vP;float d2=dot(l,l);l/=sqrt(d2);float nl=max(dot(N,l),0.);vec3 h=normalize(l+V);float fl=1.+.035*sin(uT*9.7)+.025*sin(uT*15.3),e=mix(140.,9.,r);
 vec3 c=uC0*D+D*vec3(1.,.79,.56)*(.18+.82*nl)*nl*.95/(d2+.42)*fl;c+=F0*vec3(1.,.74,.44)*pow(max(dot(N,h),0.),e)*(e+8.)*.030*nl*fl/(d2+.4);
 vec3 q=reflect(-V,N);float w=smoothstep(-.2,.9,q.x*.55+q.z*.5-q.y*.25),k=smoothstep(.1,1.,-q.x*.6+q.y*.6);c+=F0*(vec3(1.,.62,.30)*w*.55+vec3(.30,.44,.78)*k*.42+.05)*(.35+.65*m)*(1.-.5*r);
 vec3 s=normalize(vec3(-.75,.8,.45));c+=D*vec3(.42,.56,.82)*max(dot(N,s),0.)*.36;c+=vec3(.36,.52,.85)*f*(.06+.22*m);o=vec4(c/max(uX,.02),1.);}`;
// tło: świat rozmywa się, gdy wzrok skupia się na dłoni
const BG=/*glsl*/`precision highp float;in vec2 vU;out vec4 o;uniform sampler2D t0,t1;uniform float k,asp;uniform vec2 px;void main(){vec3 b=vec3(0.);for(int i=0;i<4;i++){float a=float(i)*1.5708+.6;b+=texture(t1,vU+vec2(cos(a),sin(a))*px*1.3).rgb;}b*=.25;vec2 q=(vU-.5)*vec2(min(asp,1.),1.);vec3 c=mix(texture(t0,vU).rgb,b*(.42+.22*smoothstep(.55,.0,length(q))),k);o=vec4(c,1.);}`;
const DN='precision highp float;in vec2 vU;out vec4 o;uniform sampler2D t;uniform vec2 px;vec3 z(vec2 u){vec3 c=texture(t,u).rgb;return mix(clamp(c,0.,12.),vec3(0.),equal(floatBitsToUint(c)&0x7f800000u,uvec3(0x7f800000u)));}void main(){vec3 s=vec3(0.);for(int y=-1;y<2;y++)for(int x=-1;x<2;x++)s+=z(vU+vec2(x,y)*px);o=vec4(s/9.,1.);}';
const sm=(f,u,x={})=>new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,vertexShader:FQ,fragmentShader:f,uniforms:u,depthTest:false,depthWrite:false,...x});
// ---------- bryły ----------
const zloz=(P,U,K,I)=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setAttribute('k',new THREE.Float32BufferAttribute(K,1));g.setIndex(I);g.computeVertexNormals();return g;};
// arkusz o wymiarach w×h, wygięty według f(x,y); t: grubość
function arkusz(w,h,t,f,n=22){const P=[],U=[],K=[],I=[],m=Math.round(n*h/w);for(const s of[0,1]){const b=P.length/3;for(let j=0;j<=m;j++)for(let i=0;i<=n;i++){const x=(i/n-.5)*w,y=(.5-j/m)*h;P.push(x,y,f(x,y)+(s?-t/2:t/2));U.push(s?1-i/n:i/n,j/m);K.push(s);}for(let j=0;j<m;j++)for(let i=0;i<n;i++){const a=b+j*(n+1)+i,c=a+n+1;s?I.push(a,a+1,c,a+1,c+1,c):I.push(a,c,a+1,a+1,c,c+1);}}
 if(t>.001){const R=[];for(let i=0;i<=n;i++)R.push([(i/n-.5)*w,h/2]);for(let j=1;j<=m;j++)R.push([w/2,(.5-j/m)*h]);for(let i=n-1;i>=0;i--)R.push([(i/n-.5)*w,-h/2]);for(let j=m-1;j>=0;j--)R.push([-w/2,(.5-j/m)*h]);for(let q=0;q<R.length-1;q++){const b=P.length/3;for(const[x,y]of[R[q],R[q+1]])for(const s of[1,-1]){P.push(x,y,f(x,y)+s*t/2);U.push(0,0);K.push(2);}I.push(b,b+2,b+1,b+1,b+2,b+3);}}return zloz(P,U,K,I);}
// otwarta książka: wybrzuszone kartki, blok, okładka
function ksiazka(w,h){const P=[],U=[],K=[],I=[],n=40,m=6,T=.030,pg=x=>{const a=Math.abs(x)/(w/2);return T*(1-Math.exp(-a*13))*(1-.42*a*a)+.004;},sur=(f,k,u,rev)=>{const b=P.length/3;for(let j=0;j<=m;j++)for(let i=0;i<=n;i++){const x=(i/n-.5)*w,y=(.5-j/m)*h;P.push(...f(x,y));U.push(...u(i/n,j/m));K.push(k);}for(let j=0;j<m;j++)for(let i=0;i<n;i++){const a=b+j*(n+1)+i,c=a+n+1;rev?I.push(a,a+1,c,a+1,c+1,c):I.push(a,c,a+1,a+1,c,c+1);}};
 sur((x,y)=>[x*.955,y*.95,pg(x)],0,(a,b)=>[a,b]);const wa=x=>-.012-.010*Math.exp(-Math.abs(x)*40);sur((x,y)=>[x,y,wa(x)],1,(a,b)=>[1-a,b],1);sur((x,y)=>[x,y,wa(x)+.005],3,(a,b)=>[a,b]);
 const pas=(L,k)=>{for(let q=0;q<L.length-1;q++){const b=P.length/3;for(const[x,y,z0,z1]of[L[q],L[q+1]]){P.push(x,y,z1,x,y,z0);U.push(0,0,0,0);K.push(k,k);}I.push(b,b+1,b+2,b+1,b+3,b+2);}};
 for(const s of[1,-1]){const L=[];for(let i=0;i<=n;i++){const x=(i/n-.5)*w;L.push([x*.955,s*h*.475,wa(x)+.005,pg(x)]);}pas(s>0?L.reverse():L,2);pas((s>0?[[s*w*.4775,h*.475],[s*w*.4775,-h*.475]]:[[s*w*.4775,-h*.475],[s*w*.4775,h*.475]]).map(([x,y])=>[x,y,wa(x)+.005,pg(w/2)]).reverse(),2);}
 return zloz(P,U,K,I);}
// płytka o zaokrąglonych rogach (telefon)
function plytka(w,h,t,r){const s=new THREE.Shape(),x=w/2,y=h/2;s.moveTo(-x+r,-y);s.lineTo(x-r,-y);s.absarc(x-r,-y+r,r,-PI/2,0);s.lineTo(x,y-r);s.absarc(x-r,y-r,r,0,PI/2);s.lineTo(-x+r,y);s.absarc(-x+r,y-r,r,PI/2,PI);s.lineTo(-x,-y+r);s.absarc(-x+r,-y+r,r,PI,PI*1.5);const e=.0035,g=new THREE.ExtrudeGeometry(s,{depth:t-2*e,bevelEnabled:true,bevelThickness:e,bevelSize:e,bevelOffset:-e,bevelSegments:3,curveSegments:8});g.translate(0,0,-t/2+e);const p=g.attributes.position,n=g.attributes.normal,U=[],K=[];for(let i=0;i<p.count;i++){const f=n.getZ(i);K.push(f>.95?0:f<-.95?1:2);const a=p.getX(i)/w+.5;U.push(f<-.95?1-a:a,.5-p.getY(i)/h);}g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setAttribute('k',new THREE.Float32BufferAttribute(K,1));return g;}
function kula(r){const g=new THREE.SphereGeometry(r,48,32),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i),1-u.getY(i));g.setAttribute('k',new THREE.Float32BufferAttribute(new Float32Array(u.count),1));return g;}
export const bryly={arkusz,ksiazka,plytka,kula,zloz};
const wyg=(a=.010,b=.006,s=0)=>(x,y)=>a*Math.sin((x*2.3+y*1.1+s)*3.1)+b*Math.sin((y*4.1-x*1.7+s)*2.6)+.9*a*(x*x+y*y)*9;
// ---------- dłoń ----------
export class Rece{
 constructor(G,rz){this.G=G;this.rz=rz;this.on=false;this.sc=new THREE.Scene();this.cam=new THREE.PerspectiveCamera(30,1,.05,20);this.C=new Map();this.n=0;
  this.u={tA:val(null),tB:val(null),uE:val(new V3(.4,.33,.22)),uC0:val(new V3(.085,.080,.085)),uH:val(new THREE.Vector2(1,1)),uX:P.exp,uG:val(0),uT:val(0),uD:val(1),uEm:val(0),uTr:val(0),uTop:val(0),uA:val(1),uBm:val(.004),uS:val(0),uBt:val(1),uCut:val(-99)};
  this.m=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,vertexShader:VS,fragmentShader:FS,uniforms:this.u});this.o=new THREE.Mesh(new THREE.BufferGeometry(),this.m);this.o.frustumCulled=false;this.o.rotation.order='XYZ';this.sc.add(this.o);
  this.b={t0:val(null),t1:val(null),k:val(0),asp:val(1),px:val(new THREE.Vector2())};this.bm=sm(BG,this.b);this.d={t:val(null),px:val(new THREE.Vector2())};this.dm=sm(DN,this.d);this.q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),this.bm);this.q.frustumCulled=false;this.s2=new THREE.Scene();this.s2.add(this.q);this.c2=new THREE.Camera();this.bind();}
 // obrazki do pamięci, zanim gracz sięgnie
 tex(k,f){let q=this.C.get(k);if(!q){q=(async()=>{const i=await f();if(!i||i.wspolna)return i;const t=i?.isTexture?i:new THREE.Texture(i);t.colorSpace=THREE.SRGBColorSpace;t.flipY=false;t.generateMipmaps=true;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.anisotropy=8;t.needsUpdate=true;return t;})();q.catch(()=>this.C.delete(k));this.C.set(k,q);}else{this.C.delete(k);this.C.set(k,q);}while(this.C.size>10){const[a,b]=this.C.entries().next().value;if(b===this.kA||b===this.kB)break;this.C.delete(a);b.then(t=>t?.wspolna||t?.dispose?.()).catch(()=>{});}return q;}
 strona(id,a,s){return typeof a==='string'?this.tex(a,()=>img('assets/r/'+a+'.jpg')):this.tex(id+s,a);}
 pre(id,...a){const d=this.rz[id];if(!d)return;const q=d(...a),k=id+'|'+a.join()+'|';if(q.p3)return Promise.resolve({q,r:[null,null,new THREE.BufferGeometry()]});return Promise.all([this.strona(k,q.a,'a'),this.strona(k,q.b,'b'),q.g()]).then(r=>({q,r}));}
 // dzieci: siatki rzeczy ze strefy prop, ustawione tak, żeby środek wypadał w zerze
 // lalka w rękach też ma dwie twarze: zależnie od tego, czy świeci lampa
 bryla(q){const v_=q.v??(q.stan&&!(this.G.full||this.G.lamp.r>1)?1:2),L=this.G.W.P.objs[q.p3].children,lo=new V3(1e9,1e9,1e9),hi=new V3(-1e9,-1e9,-1e9),g=this.b3=new THREE.Group();for(const c of L){const l=c.userData.l.value,s=c.userData.s.value;lo.min(l);hi.max(new V3().copy(l).add(s));}const m=lo.clone().add(hi).multiplyScalar(-.5);for(const c of L){const M=c.userData.mats[v_]||c.userData.mats[1]||c.userData.mats[0];if(!M?.uniforms?.aT)continue;const u=M.uniforms,e=new THREE.Mesh(c.geometry,new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,vertexShader:V3D,fragmentShader:F3D,side:THREE.DoubleSide,uniforms:{uLo:c.userData.l,uSz:c.userData.s,uUm:u.uUm,aT:u.aT,cT:u.cT,pT:u.pT,uC0:this.u.uC0,uX:this.u.uX,uT:this.u.uT,uD:this.u.uD}}));e.frustumCulled=false;e.position.copy(m);g.add(e);}if(q.nap)g.add(q.nap(m));g.rotation.set(...(q.r3||[0,0,0]));this.o.add(g);}
 grzej(id,...a){const d=this.rz[id];if(!d||this.on)return;const q=d(...a);if(q.p3)return;const k=id+'|'+a.join()+'|';this.strona(k,q.a,'a').catch(()=>{});this.strona(k,q.b,'b').catch(()=>{});}
 async wez(id,...a){const G=this.G;if(this.on||!this.rz[id])return false;let p;try{p=await Promise.race([this.pre(id,...a),new Promise((_,j)=>setTimeout(()=>j(Error('wolno')),6000))]);}catch(e){console.warn('rece',id,e.message);return false;}
  const{q,r}=p,u=this.u;this.kA=r[0];this.kB=r[1];u.tA.value=r[0];u.tB.value=r[1];this.o.geometry=r[2];this.m.visible=!q.p3;if(q.p3)this.bryla(q);this.id=id;this.def=q;this.W=q.w;this.H=q.h;u.uE.value.set(...(q.e||[.42,.34,.22]));u.uG.value=q.gl||0;u.uEm.value=q.em||0;u.uTr.value=q.tr||0;u.uTop.value=q.top||0;u.uBm.value=q.bm??.0035;u.uS.value=q.s||0;u.uBt.value=q.bt||1;u.uCut.value=r[2].userData.cut??-99;u.uH.value.set(q.w/2,q.h/2);
  Object.assign(this,{on:true,ya:(q.y0??-1.15),pi:.38,vy:0,vp:0,ty:0,idle:9,z:1,zt:1,ox:0,oy:0,lift:0,a:0,out:0,t:0,cap:0,dr:null,flips:0,side:-1,pts:new Map(),px0:G.px});this.n++;ui.modal++;ui.rd=(ui.rd||0)+1;document.body.classList.add('rd');$('rece').classList.add('on');this.txt();{const p=!store.get('obrot');if(p)store.set('obrot',1);$('rH').textContent=p?(touch?'Przesuń palcem, żeby obrócić':'Rusz myszą, żeby obrócić'):'';}$('rO').hidden=!!q.solo;S.play(q.snd||'kartka',{vol:.7,wet:.2});
  return new Promise(res=>{this.res=res;ui.unnote=()=>this.odloz(1);if(G.manual)this.a=1;});}
 odwroc(){if(!this.on||this.out)return;const k=Math.round(this.ty/PI);this.ty=(k+(this.dir||1))*PI;this.dir=-(this.dir||1);this.vy=0;this.idle=9;this.lift=1;this.flips++;S.play(this.def.snd2||this.def.snd||'kartka',{vol:.5,rate:1.08,wet:.2});}
 odloz(now){if(!this.on||this.out&&!now)return;if(!this.out){this.out=1;S.play(this.def.snd||'kartka',{vol:.4,rate:.92,wet:.2});}if(now||this.G.manual)this.koniec();}
 koniec(){if(!this.on)return;this.on=false;const G=this.G;ui.modal--;ui.rd--;document.body.classList.remove('rd');$('rece').classList.remove('on');if(this.px0&&this.cap&&!G.manual){G.px=this.px0;G.resize();}this.kA=this.kB=null;if(this.b3){for(const e of this.b3.children)e.material.dispose();this.o.remove(this.b3);this.b3=null;}const g=this.o.geometry;this.o.geometry=new THREE.BufferGeometry();g.dispose();this.cap=0;ui.unnote=null;const r=this.res;this.res=null;r?.(true);}
 txt(){const s=Math.cos(this.ya)>=0?0:1;if(s===this.side)return;this.side=s;const q=this.def;$('rT').textContent=(s?q.tb:q.ta)||'';}
 // ---------- sterowanie ----------
 bind(){const el=$('rece'),R=e=>this.on&&!this.out,dn=e=>{if(!R())return;if(e.target.closest?.('button'))return;this.pts.set(e.pointerId,{x:e.clientX,y:e.clientY,x0:e.clientX,y0:e.clientY,t:performance.now(),m:0});this.idle=0;if(this.pts.size===2){const[a,b]=[...this.pts.values()];this.pd=Math.hypot(a.x-b.x,a.y-b.y);this.pz=this.zt;}},
  mv=e=>{if(!R())return;const q=this.pts.get(e.pointerId);if(!q||document.pointerLockElement)return;const dx=e.clientX-q.x,dy=e.clientY-q.y;q.x=e.clientX;q.y=e.clientY;q.m=Math.max(q.m,Math.hypot(q.x-q.x0,q.y-q.y0));if(this.pts.size>=2){const[a,b]=[...this.pts.values()],d=Math.hypot(a.x-b.x,a.y-b.y);this.zoom(this.pz*d/Math.max(20,this.pd));this.pinch=1;return;}if(q.m>5)this.ruch(dx,dy,1);},
  up=e=>{if(!this.on)return;const q=this.pts.get(e.pointerId);if(!q)return;this.pts.delete(e.pointerId);if(!this.pts.size){const p=this.pinch;this.pinch=0;if(this.out||p)return;if(e.type==='pointerup'&&q.m<9&&performance.now()-q.t<450&&this.a>.6)this.odwroc();}};
  addEventListener('pointerdown',dn,true);addEventListener('pointermove',mv);addEventListener('pointerup',up);addEventListener('pointercancel',up);
  document.addEventListener('mousemove',e=>{if(R()&&document.pointerLockElement&&this.t>.35)this.ruch(e.movementX,e.movementY,.62);});
  addEventListener('wheel',e=>{if(R()){this.zoom(this.zt*Math.exp(-e.deltaY*.0011));e.preventDefault();}},{passive:false});
  addEventListener('keydown',e=>{if(!R()||e.repeat||this.t<.3)return;if(/^(KeyR|Space|KeyF|ArrowLeft|ArrowRight|KeyA|KeyD)$/.test(e.code)){e.preventDefault();this.odwroc();}else if(/^(KeyE|KeyJ|Escape|Enter)$/.test(e.code)){e.stopImmediatePropagation();this.odloz();}},true);
  const b=(i,f)=>$(i).addEventListener('click',e=>{e.stopPropagation();if(R())f();});b('rO',()=>this.odwroc());b('rX',()=>this.odloz());}
 zoom(z){this.zt=cl(z,1,3.4);if(z>1.3)$('rH').textContent='';}
 ruch(dx,dy,k){if(!dx&&!dy)return;const s=opt.sen;if(this.zt>1.12){const w=2/innerHeight*k*s;this.ox+=dx*w;this.oy-=dy*w;this.idle=0;return;}const g=.0092*k*s;this.ya+=dx*g;this.vy=this.vy*.5+dx*g*30;this.pi=cl(this.pi+dy*g*.8,-1.15,1.15);this.vp=0;if(this.def.trz&&(this.tz=(this.tz||0)+Math.abs(dx)*g+Math.abs(dy)*g)>.7){this.tz=0;S.play(this.def.trz,{vol:.22+.2*Math.random(),rate:.94+.14*Math.random()});}this.idle=0;this.dir=dx>0?1:dx<0?-1:this.dir;this.moved=(this.moved||0)+Math.abs(dx)*g;if(this.moved>1.6)$('rH').textContent='';}
 // ---------- klatka ----------
 tick(dt){this.t+=dt;this.u.uT.value=this.t;this.def?.tick?.(this,dt);const hold=this.pts.size>0||document.pointerLockElement&&this.idle<.55;this.idle+=dt;
  if(!hold){if(this.idle<8&&this.idle>0){const q=this.ya+this.vy*.16;this.ty=Math.round(q/PI)*PI;this.idle=9;}const w=8.5,x=this.ya-this.ty,ac=-w*w*x-2*w*this.vy;this.vy+=ac*dt;this.ya+=this.vy*dt;const a2=-60*this.pi-15.5*this.vp;this.vp+=a2*dt;this.pi+=this.vp*dt;}else this.vy*=Math.exp(-dt*6);
  this.lift=Math.max(0,this.lift-dt*2.1);this.z+=(this.zt-this.z)*Math.min(1,dt*12);const L=(this.z-1)*.55;if(this.zt<=1.12){this.ox*=Math.exp(-dt*10);this.oy*=Math.exp(-dt*10);}this.ox=cl(this.ox,-L*.62,L*.62);this.oy=cl(this.oy,-L,L);
  this.a=this.out?Math.max(0,this.a-dt/.26):Math.min(1,this.a+dt/.55);this.txt();if(this.out&&this.a<=0)this.koniec();}
 pas(m,t){const r=this.G.r;this.q.material=m;r.setRenderTarget(t);r.render(this.s2,this.c2);}
 lapka(){const G=this.G,p=G.post,w=p.w,h=p.h;this.cap=1;if(this.r0&&this.dn===G.dn)return this.gest();this.dn=G.dn;for(const k of['r0','r1','r2'])this[k]?.dispose();const o={type:THREE.HalfFloatType,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,generateMipmaps:false,depthBuffer:false},R=(a,b)=>new THREE.WebGLRenderTarget(Math.max(2,a|0),Math.max(2,b|0),o);this.r0=R(w,h);this.r1=R(w/4,h/4);this.r2=R(w/8,h/8);const d=this.d,go=(s,t,k)=>{d.t.value=s.texture;d.px.value.set(k/s.width,k/s.height);this.pas(this.dm,t);};go(p.rt,this.r0,0);go(p.rt,this.r1,1.33);go(this.r1,this.r2,1.2);go(this.r2,this.r1,1.);go(this.r1,this.r2,1.4);this.b.t0.value=this.r0.texture;this.b.t1.value=this.r2.texture;this.b.px.value.set(1/this.r2.width,1/this.r2.height);this.gest();}
 // tekst ma być ostry: na czas oglądania obraz jest gęstszy
 gest(){const G=this.G;if(!G.manual){const q=Math.min(window.devicePixelRatio||1,2.2);if(q>G.px+.1){G.px=q;G.resize();}}}
 draw(){const G=this.G,r=G.r,p=G.post;if(!this.cap)this.lapka();const e=sst(0,1,this.a),as=G.w/G.h,c=this.cam,T=Math.tan(c.fov*PI/360),D=1.35;this.u.uD.value=D;if(c.aspect!==as){c.aspect=as;c.updateProjectionMatrix();}
  const vh=2*T*D,vw=vh*as,ni=as>=.85&&innerHeight<520,kh=as<.85?.60:ni?.565:.61,s=Math.min(vw*.88/this.W,vh*kh/this.H)*(this.def.s0||1)*this.z,cy=vh*(as<.85?.045:ni?.105:.055);const sw=Math.sin(this.t*.9),lf=Math.sin(this.lift*PI);
  this.o.position.set(this.ox*T*D+.006*sw,cy+this.oy*T*D-(1-e)*vh*.55+.012*Math.sin(this.t*1.3),-D+.10*lf-(1-e)*.2);this.o.rotation.set(this.pi+.030*Math.sin(this.t*1.1)+(1-e)*.5,this.ya+.045*sw,.012*Math.sin(this.t*.7)+(1-e)*.25);this.o.scale.setScalar(s*(.8+.2*e));
  this.b.k.value=e;this.b.asp.value=as;r.info.reset();r.setRenderTarget(p.rt);r.clear();const ac=r.autoClear;r.autoClear=false;this.q.material=this.bm;r.render(this.s2,this.c2);r.clearDepth();r.render(this.sc,c);r.autoClear=ac;const f=P.fear.value,sh=P.shock.value,st=P.sat.value,to=P.toe.value;P.fear.value*=1-e;P.shock.value*=1-e;P.sat.value+=(1.04-st)*e;P.toe.value+=(.16-to)*e;P.t.value=(P.t.value+.0167)%100;const bl=P.bloom.value;P.bloom.value=bl+(.035-bl)*e;p.render(null);P.bloom.value=bl;P.fear.value=f;P.shock.value=sh;P.sat.value=st;P.toe.value=to;}
}
export const ark=(w,h,o={})=>()=>arkusz(w,h,o.t||0,o.f||wyg(o.wa,o.wb,o.ws));
