// Silnik obrazu: wczytywanie stref i tekstur, światło wypieczone, dwie epoki rozdzielone kulą latarni.
import * as THREE from 'three';
import {run,uparcie} from './pliki.js';
export const MOON=new THREE.Vector3(-.52,.74,.42).normalize();
const V3=THREE.Vector3,val=v=>({value:v});
export const Q={etc:false,aniso:4,nrm:true,spec:true,shadow:true,cube:128};
export const plaska=(()=>{const t=new THREE.DataTexture(new Uint8Array([128,128,180,255]),1,1);t.needsUpdate=true;return t;})();
const blank=(()=>{const t=new THREE.DataTexture(new Uint8Array([90,84,78,255]),1,1);t.needsUpdate=true;return t;})(),flat=plaska;
const noCube=new THREE.CubeTexture();
export const U={uT:val(0),uC:val(new V3(0,-99,0)),uR:val(0),uDay:val(0),uL:val(new V3(0,-99,0)),uLC:val(new V3()),uLR:val(10),uLF:val(0),uMoon:val(new V3(.60,.80,1.14).multiplyScalar(5.5)),uSky:val(new V3(.40,.62,1.).multiplyScalar(13)),uCan:val(new V3(1.,.675,.375).multiplyScalar(.60)),uMist:val(new THREE.Vector4(.03,.042,.058,0)),uPud:val(1),uAmb:val(new V3(.034,.047,.070)),uFogN:val(new THREE.Vector4(.012,.018,.028,.012)),uFogT:val(new THREE.Vector4(.05,.028,.012,.004)),uFogH:val(0),tNoise:val(null),tSh:val(null),uShM:val(new THREE.Matrix4()),uShOn:val(0),tRf:val(null),uRf:val(new THREE.Vector4(0,0,1,1)),uEdge:val(1),uDark:val(0),uSnow:val(0),uShake:val(0),tKol:val(null),uHr:val(new THREE.Vector4(0,-99,0,0))};
// stan okryć w szatni (prowadzi go src/szatnia.js): do 250 okryć, wiersz 0 wychylenie, wiersz 1 miejsce
export const KOL=new Float32Array(256*8);for(let i=0;i<256;i++)KOL[(256+i)*4+2]=-99;
{const t=new THREE.DataTexture(KOL,256,2,THREE.RGBAFormat,THREE.FloatType);t.needsUpdate=true;U.tKol.value=t;}
// szum powtarzalny 128x128 (r: chmury, g: drobny, b: komórki)
(()=>{const n=128,d=new Uint8Array(n*n*4),rnd=(s=>()=>((s=Math.imul(s^s>>>15,2246822519)+0x9E3779B9|0)>>>0)/4294967296)(7);const lat=k=>{const g=new Float32Array(k*k);for(let i=0;i<k*k;i++)g[i]=rnd();return(x,y)=>{x*=k/n;y*=k/n;const i=x|0,j=y|0;let f=x-i,h=y-j;f=f*f*(3-2*f);h=h*h*(3-2*h);const a=(p,q)=>g[(q%k)*k+p%k];return(a(i,j)*(1-f)+a(i+1,j)*f)*(1-h)+(a(i,j+1)*(1-f)+a(i+1,j+1)*f)*h;};};
 const L=[4,8,16,32,64].map(lat),M=[16,32,64].map(lat);for(let y=0;y<n;y++)for(let x=0;x<n;x++){let s=0,a=.5;for(const f of L){s+=a*f(x,y);a*=.55;}let t=0;a=.5;for(const f of M){t+=a*f(x,y);a*=.6;}const i=(y*n+x)*4;d[i]=Math.min(255,s*268);d[i+1]=Math.min(255,t*262);d[i+2]=rnd()*255;d[i+3]=255;}
 const t=new THREE.DataTexture(d,n,n);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.generateMipmaps=true;t.needsUpdate=true;U.tNoise.value=t;})();
// ---------- pliki ----------
const base=new URL('../',import.meta.url).href;
let nA=0,nB=0;const pg=d=>{if(d)nA++;else nB++;Q.prog?.(nA,nB);};
// Dane czyta kilka wątków w tle; gdy przeglądarka ich nie da, robi to wątek główny.
let TH=null,tk=0;const TQ=new Map();
function threads(){if(TH)return TH;TH=[];try{const n=Math.min(3,Math.max(1,(navigator.hardwareConcurrency||4)>>1));for(let i=0;i<n;i++){const w=new Worker(new URL('./watek.js',import.meta.url),{type:'module'});
 w.onmessage=({data:d})=>{const q=TQ.get(d.id);if(!q)return;TQ.delete(d.id);if(d.x)q.j(Error(d.x));else q.r(d.r);};
 w.onerror=()=>{const k=TH.indexOf(w);if(k>=0)TH.splice(k,1);w.terminate();for(const[id,q]of[...TQ])if(q.w===w){TQ.delete(id);run(q.m).then(q.r,q.j);}};TH.push(w);}}catch{}return TH;}
function job(m){const L=threads();if(!L.length)return run(m);return new Promise((r,j)=>{const w=L[tk%L.length],id=++tk;m.id=id;TQ.set(id,{r,j,w,m});w.postMessage(m);});}
async function get(m){pg(0);const r=await uparcie(()=>job(m));pg(1);return r;}
export const bin=async p=>(await get({u:base+p+'.json',k:'b'})).b;
export const dane=p=>uparcie(async()=>{const r=await fetch(base+p);if(!r.ok)throw Error(p+' '+r.status);return r.json();});
export async function img(p){pg(0);const q=await uparcie(async()=>{const r=await fetch(base+p);if(!r.ok)throw Error(p+' '+r.status);return createImageBitmap(await r.blob(),{colorSpaceConversion:'none',premultiplyAlpha:'none'});});pg(1);return q;}
const TX={};
// po wysłaniu do karty graficznej kopia w pamięci jest zbędna (po utracie obrazu strona wczytuje się od nowa)
const lose=t=>{t.onUpdate=null;const i=t.image;t.mipmaps=[];if(i?.close)i.close();else if(i?.data)i.data=null;};
export function tex(n){if(TX[n])return TX[n];const o=TX[n]={a:val(blank),n:val(flat)};
 const set=t=>{t.wrapS=t.wrapT=THREE.RepeatWrapping;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.anisotropy=Q.aniso;t.flipY=false;t.needsUpdate=true;t.onUpdate=lose;return t;};
 o.p=Promise.all([get({u:base+`assets/t/${n}.json`,k:'t',etc:Q.etc}).then(({w,h,etc,M})=>{const t=etc?new THREE.CompressedTexture(M,w,h,THREE.RGB_ETC2_Format,THREE.UnsignedByteType):new THREE.DataTexture(M[0].data,w,h);if(!etc){t.mipmaps=M;t.generateMipmaps=false;}t.colorSpace=THREE.SRGBColorSpace;o.a.value=set(t);}),img(`assets/t/${n}.jpg`).then(i=>{const t=new THREE.Texture(i);t.generateMipmaps=true;o.n.value=set(t);})]).then(()=>o);return o;}
export let MAT={};export const setMat=m=>{MAT=m;};
// ---------- shader ----------
export const HEAD=/*glsl*/`
#define MD vec3(${MOON.x.toFixed(5)},${MOON.y.toFixed(5)},${MOON.z.toFixed(5)})
uniform float uT,uR,uEdge,uFogH,uLR,uLF,uDark,uDay;uniform vec3 uC,uL,uLC,uMoon,uSky,uCan,uAmb;uniform vec4 uFogN,uFogT;uniform sampler2D tNoise;
float f5(float x){x=clamp(1.-x,0.,1.);float y=x*x;return y*y*x;}vec3 nz(vec3 v){return v*inversesqrt(max(dot(v,v),1e-12));}
vec3 cz(vec3 c){return mix(clamp(c,0.,60.),vec3(0.),equal(floatBitsToUint(c)&0x7f800000u,uvec3(0x7f800000u)));}
float field(vec3 w){float d=distance(w,uC)-uR;if(abs(d)<1.4){float n=textureLod(tNoise,w.xz*.17+vec2(w.y*.05,-w.y*.04)+uT*.006,0.).r+.6*textureLod(tNoise,w.zy*.43+w.x*.25-uT*.012,0.).g;d+=(n-.86)*1.5*min(1.,uR*.6);}return d;}
vec3 ember(float d,vec3 w,vec3 N){vec3 s=nz(w-uC);d/=max(.42,length(s-N*dot(s,N)));float e=exp(-abs(d)*13.)*2.1+exp(-abs(d)*3.)*.07;return vec3(2.6,.74,.13)*e*uEdge;}
vec3 moonR(vec3 R){vec3 q=R*34.,i=floor(q),f=q-i-.5,h=fract(sin(vec3(dot(i,vec3(12.99,78.23,37.72)),dot(i,vec3(39.35,11.14,83.16)),dot(i,vec3(73.16,52.24,9.15))))*4375.85);f-=(h-.5)*.6;return vec3(1.,.93,.80)*11.*smoothstep(.99902,.99926,dot(R,MD))+vec3(.85,.93,1.1)*step(.80,h.z)*smoothstep(.11,.01,length(f))*(.5+5.*h.x*h.x)*smoothstep(.05,.3,R.y);}
uniform vec4 uMist;
vec3 fogC(vec3 c,vec3 a,vec3 b,vec4 f){float L=distance(a,b);if(uFogH<=0.)return mix(f.rgb,c,exp(-L*f.w));float dy=(b.y-a.y)*uFogH;float k=abs(dy)<.001?1.:(1.-exp(-dy))/dy;vec2 w=(a.xz+(b.xz-a.xz)*.7)*.018+uT*vec2(.006,.002);float n=.45+1.1*textureLod(tNoise,w,0.).r;float D=L*f.w*n*k*exp(-uFogH*max(a.y,0.));
 float E=0.;if(uMist.w>0.){float ay=max(a.y,-.4),dm=(max(b.y,-.4)-ay)*1.15;float km=abs(dm)<.001?1.:(1.-exp(-dm))/dm;vec2 q=b.xz*.021+uT*vec2(.0045,-.0028);float m=textureLod(tNoise,q,0.).r*.8+textureLod(tNoise,q*3.1-uT*.006,0.).g*.35;E=min(L,70.)*uMist.w*km*exp(-1.15*ay)*max(0.,m*3.1-1.05)*smoothstep(1.,9.,L);}
 return mix((f.rgb*D+uMist.rgb*E)/max(D+E,1e-5),c,exp(-D-E));}
`;
// okrycia na wieszakach: każde ma swój stan w tablicy tKol (wiersz 0: wychylenie x, z i skręt; wiersz 1: środek x, z, wysokość haka, ile jeździ po drążku)
export const WISI=/*glsl*/`
#ifdef WIS
uniform highp sampler2D tKol;
void kolysz(inout vec3 w,inout vec3 n,float id){int i=int(id*255.+.5);if(i>250)return;vec4 s=texelFetch(tKol,ivec2(i,0),0),c=texelFetch(tKol,ivec2(i,1),0);if(c.z<-90.)return;
 float k=clamp((c.z-w.y)/1.12,0.,1.25),a=s.z*smoothstep(-.06,.22,c.z-w.y),q=cos(a),p=sin(a);vec2 d=w.xz-c.xy;d=vec2(q*d.x+p*d.y,-p*d.x+q*d.y);n.xz=vec2(q*n.x+p*n.z,-p*n.x+q*n.z);
 w.xz=c.xy+d+s.xy*vec2(mix(c.w,1.,k),k);w.y+=dot(s.xy,s.xy)*.40*k;}
#endif
`;
const VERT=/*glsl*/`
uniform vec3 uLo,uSz;uniform vec2 uUm;
in vec4 aU;${WISI}
#ifdef MOLE
flat out float vKo;
#endif
#if MODE==0
centroid out vec2 vLm;
#else
centroid out vec3 vLi;
#endif
out vec3 vW,vN;out vec2 vUv;
void main(){vec4 w=modelMatrix*vec4(uLo+position*uSz,1.);vec3 n=normal;
#ifdef WIS
 kolysz(w.xyz,n,aU.w);
#endif
#ifdef MOLE
 vKo=floor(aU.w*255.+.5);
#endif
 vW=w.xyz;vN=mat3(modelMatrix)*n;vUv=uv*uUm.x;
#if MODE==0
vLm=aU.xy;
#elif MODE==1
vLi=aU.xyz;
#endif
gl_Position=projectionMatrix*viewMatrix*w;}`;
export const CVERT=/*glsl*/`
uniform vec3 uLo,uSz;uniform vec2 uUm;uniform vec4 uSw;uniform float uT;
in vec4 aC,aX;
#ifdef SK
in vec4 aB,aW;uniform mat4 uBn[24];
#endif
out vec3 vW,vN;out vec2 vUv,vX;out vec4 vC;
#ifdef GNI
out vec3 vO;
#endif
void main(){vec3 p=uLo+position*uSz,n=normal;
#ifdef GNI
 vO=p;
#endif
#ifdef SK
 mat4 M=uBn[int(aB.x+.5)]*aW.x+uBn[int(aB.y+.5)]*aW.y+uBn[int(aB.z+.5)]*aW.z+uBn[int(aB.w+.5)]*aW.w;p=(M*vec4(p,1.)).xyz;n=mat3(M)*n;
#endif
 float s=aX.y;if(s>.004){float a=uSw.y*s,c=cos(a),q=sin(a);mat2 r=mat2(c,-q,q,c);p.xz=r*p.xz*(1.+uSw.z*s);n.xz=r*n.xz;p.xz+=s*uSw.x*vec2(sin(uT*1.1+uSw.w+p.y*2.),cos(uT*.83+uSw.w*1.7+p.y*1.6));}
 vec4 w=modelMatrix*vec4(p,1.);
#ifdef LOD
 {float q=float(LOD)-w.y;if(q<.26)w.y=float(LOD)-.02-.24*exp((q-.26)/.24);}   // pod taflą: wszystko, co by ją przebiło, rozpłaszcza się od spodu
#endif
#ifdef EYE
 if(aC.a<.07)w.xyz+=normalize(mat3(modelMatrix)*n)*clamp((distance(w.xyz,cameraPosition)-2.)*.0030,0.,.034);   // z daleka żar nie może zniknąć
#endif
 vW=w.xyz;vN=mat3(modelMatrix)*n;vUv=uv*uUm.x;vX=aX.xy;vC=aC;gl_Position=projectionMatrix*viewMatrix*w;}`;
export const LIGHT=/*glsl*/`
uniform sampler2D tSh;uniform mat4 uShM;uniform float uShOn;
float shadow(vec3 w,float nl){if(uShOn<.5)return 1.;vec4 p=uShM*vec4(w,1.);if(p.w<=.05)return 1.;vec3 q=p.xyz/p.w*.5+.5;if(q.x<.01||q.y<.01||q.x>.99||q.y>.99)return 1.;float z=p.w,b=.035+.05*(1.-nl)+z*.008;vec2 s=1./vec2(textureSize(tSh,0));vec2 u=q.xy/s-.5,f=fract(u);u=(floor(u)+.5)*s;
 vec4 d=vec4(textureLod(tSh,u,0.).r,textureLod(tSh,u+vec2(s.x,0),0.).r,textureLod(tSh,u+vec2(0,s.y),0.).r,textureLod(tSh,u+s,0.).r);const float n=.10,fa=14.;d=n*fa/(fa-d*(fa-n));vec4 c=step(vec4(z-b),d);float v=mix(mix(c.x,c.y,f.x),mix(c.z,c.w,f.x),f.y);float e=max(abs(q.x-.5),abs(q.y-.5));return mix(v,1.,smoothstep(.42,.49,e));}
vec3 lantern(vec3 w,vec3 n,vec3 N,vec3 V,vec3 alb,float ro,float me){vec3 ld=uL-w;float d2=dot(ld,ld);if(d2>uLR*uLR)return vec3(0);vec3 l=ld*inversesqrt(max(d2,1e-6));float nl=dot(n,l),g=dot(N,l);if(nl<=0.)return vec3(0);float at=(1.14+uLF*.11)/(d2+1.2+uLF);float q=1.-d2/(uLR*uLR);at*=q*q*smoothstep(-.05,.15,g);
 vec3 h=nz(l+V);float nh=max(dot(n,h),0.),nv=max(dot(n,V),.05),a=max(ro*ro,.02),a2=a*a,dn=nh*nh*(a2-1.)+1.;float D=a2/(3.1416*dn*dn),G=.25/((nl*(1.-a*.5)+a*.5)*(nv*(1.-a*.5)+a*.5));vec3 F0=mix(vec3(.04),alb,me);vec3 F=F0+(1.-F0)*f5(dot(h,V));
 return uLC*at*nl*(alb*(1.-me)/3.1416+min(D*G,8.)*F)*3.1416*shadow(w,g);}`;
// Postać w TERAZ. Goście: to, co zostało z ludzi po stu latach – zbutwiałe ubrania, popękane maski, pusto w środku.
// Turoń: z krwi i kudłów, oświetla go noc (koniec FRAG). uSha: x obecność, y podłoga, z żar oczu Turonia, w siła światła na krawędziach
const SHADE=/*glsl*/`
float dith(){return fract(52.9829189*fract(dot(gl_FragCoord.xy+floor(uT*20.)*vec2(5.3,3.1),vec2(.06711056,.00583715))));}
#ifdef GNI
in vec3 vO;uniform vec4 uOk;uniform float uZ;   // uOk: oczy maski (|x|, y, z) i skala; uZ: ziarno postaci
float gn(vec2 p){return texture(tNoise,p).r;}float l3(vec3 a){return dot(a,vec3(.3,.6,.1));}
// x: ile zostało (ujemne = dziura), y: brzeg dziury, z: maska
vec3 zjedz(bool mk){vec3 o=vO;float a=gn(o.xy*1.15+o.z*vec2(.8,.5)+uZ),b=texture(tNoise,o.zy*vec2(3.3,2.7)+o.x*1.9+uZ).g,z;
 if(mk){float sg=uZ>.5?1.:-1.;vec2 e=vec2(o.x*sg-uOk.x,o.y-uOk.y)/uOk.w;z=length((e-vec2(.036,-.062))*vec2(1.,.72))-.030-(b-.5)*.050-(a-.5)*.03;z=min(z*9.,length((e-vec2(-.052,.082))*vec2(.8,1.))*9.-.10-(b-.5)*.5);}
 else{z=(.640-a*.72-b*.34)*(vX.y>.02?1.35:1.);if(vX.y>.12){float r=texture(tNoise,vec2(atan(o.x,o.z+.02)*.95+uZ,o.y*.10)).g,q=texture(tNoise,vec2(atan(o.x,o.z+.02)*3.1,o.y*.21+uZ)).r;z=min(z,(o.y-.02-.62*pow(clamp(r*1.25-.10,0.,1.),2.2)-.16*q)*1.6);}
  // nogawki i rękawy są cienkie: dziura nie może połknąć całej nogi
  else if(vX.y<.03)z=max(z,mix(.055,-.5,smoothstep(.72,1.,o.y)));}
 // zjawia się i znika strzępami, nie kropkami
 float w=uSha.x*1.5-(a*.8+b*.42);z=min(z,w);return vec3(z,smoothstep(0.,mk?.10:.085,z),mk?1.:0.);}
void zgnilizna(inout vec3 alb,inout float ro,inout float me,bool mk,vec3 z){vec3 o=vO;float l=dot(alb,vec3(.3,.6,.1)),a=gn(o.xy*2.3+o.z*1.1+uZ),b=texture(tNoise,o.zy*7.1+o.x*5.3).g;
 if(mk){vec2 e=vec2(abs(o.x)-uOk.x,o.y-uOk.y)/uOk.w;float c1=abs(gn(o.xy*2.2+o.z*.9+uZ*3.)-.5),c2=abs(texture(tNoise,o.xy*5.2+o.zx*2.1+uZ).g-.5),pk=min(smoothstep(.0,.011,c1),smoothstep(.0,.014,c2+.05*step(.55,a)));
  alb=mix(vec3(l),alb,.45)*vec3(.92,.80,.57)*mix(.50,1.,smoothstep(.25,.75,a*.7+b*.4));
  float dl=.05+.13*gn(vec2(sign(o.x)*.37+uZ,.3)),lz=smoothstep(.0125,.004,abs(e.x+(gn(vec2(o.y*3.1,uZ+sign(o.x)))-.5)*.020))*smoothstep(.004,-.006,e.y)*smoothstep(-dl,-dl*.55,e.y)*smoothstep(.25,.5,b+.25);
  float oc=exp(-dot(e*vec2(34.,46.),e*vec2(34.,46.)));alb*=(1.-.93*lz)*(1.-.75*oc)*mix(.12,1.,pk);ro=mix(ro,.35,lz);}
 else{float pl=smoothstep(.38,.66,a);alb=mix(vec3(l),alb,.40)*vec3(.50,.46,.38)*mix(.30,1.,smoothstep(.25,.75,b*.6+a*.4));alb=mix(alb,vec3(.050,.056,.040)*(.5+b),pl*.62);ro=mix(ro,1.,.7);me*=.25;}
 alb*=mix(.10,1.,z.y);}
#endif
`;
const FRAG=/*glsl*/`
precision highp float;
#if MODE==0
centroid in vec2 vLm;uniform sampler2D tLm;
#else
centroid in vec3 vLi;
#endif
#if MODE==2
uniform vec3 uP[6];
#endif
in vec3 vW,vN;in vec2 vUv;
#ifdef MOLE
flat in float vKo;
#endif
uniform sampler2D aN,nN,aT,nT;uniform vec3 cN,cT;uniform vec4 pN,pT;uniform vec3 uSc;uniform float uGlow;
uniform samplerCube tEN,tET;uniform vec3 uB0,uB1,uBP;uniform float uEnv,uPud;uniform sampler2D tRose;
#if MODE==0&&defined(SPEC)
uniform sampler2D tRf;uniform vec4 uRf;
#endif
layout(location=0) out vec4 oC;
#ifndef LB
#define LB .0
#endif
#ifdef VC
in vec4 vC;in vec2 vX;uniform float uDis;uniform vec4 uKd,uSha;
#ifdef MSK
uniform sampler2D aM,nM;
#endif
#endif
${HEAD}${LIGHT}
#ifdef SHA
${SHADE}
#endif
vec3 bump(vec3 N,vec2 t,vec2 uv){vec3 a=dFdx(vW),b=dFdy(vW);vec2 d=dFdx(uv),e=dFdy(uv);d.y=-d.y;e.y=-e.y;vec3 p=cross(b,N),q=cross(N,a);vec3 T=p*d.x+q*e.x,B=p*d.y+q*e.y;float m=max(dot(T,T),dot(B,B));if(m<1e-20)return N;m=inversesqrt(m);return nz(T*m*t.x+B*m*t.y+N*sqrt(max(.05,1.-dot(t,t))));}
#ifdef EDG
uniform sampler2D tG,aE,nE;uniform vec4 uGm;uniform vec3 cE;uniform vec4 pE;
#endif
vec3 boxR(vec3 R){vec3 i=1./(abs(R)+1e-4)*sign(R+1e-6);vec3 m=max((uB1-vW)*i,(uB0-vW)*i);return vW+R*max(.1,min(min(m.x,m.y),m.z))-uBP;}
void main(){
 vec3 N=nz(vN+vec3(0.,1e-6,0.)),V=nz(cameraPosition-vW);
#ifdef DS
 if(dot(N,V)<0.)N=-N;
#endif
#if VAR==0
 const float k=0.;float d=9.;
#elif VAR==2
 const float k=1.;float d=9.;
#else
 float d=field(vW),k=step(d,0.);
#if ERA==1
 if(k>.5)discard;
#elif ERA==2&&!defined(SHA)
 if(k<.5)discard;
#endif
#endif
#ifdef SHA
#ifdef GNI
 bool tyl=!gl_FrontFacing,mk=vUv.y>1.;vec3 zj=vec3(1.);if(k<.5){if(uSha.x<.004)discard;zj=zjedz(mk);if(zj.x<0.)discard;if(tyl)N=-N;}else if(tyl)discard;
#else
 if(k<.5&&(uSha.x<.004||uSha.x<dith()))discard;
#endif
#endif
#ifdef VC
 float dn=1.;if(uDis>0.){dn=texture(tNoise,vW.xy*.9+vW.z*.37).r*.8+texture(tNoise,vW.zy*2.3).g*.35-uDis*1.3;if(dn<0.)discard;}
#endif
 vec3 L3,gob=vec3(1.);
#if MODE==0
 L3=texture(tLm,vLm).rgb;L3=L3*L3*uSc;
#elif MODE==1
 L3=clamp(vLi,0.,1.);L3*=L3*uSc;
#else
 vec3 n2=N*N;L3=n2.y*(N.y>0.?uP[0]:uP[1])+n2.x*(N.x>0.?uP[2]:uP[3])+n2.z*(N.z>0.?uP[4]:uP[5]);
#endif
#if defined(ROSE)&&MODE!=2
 if(k<.5&&L3.x>.001){vec3 q=vW+MD*((ROSE.x-vW.x)/MD.x);vec2 r=vec2(q.z-ROSE.z,q.y-ROSE.y)/ROSE.w;float m=smoothstep(1.08,.98,length(r));vec3 t=texture(tRose,vec2(-r.x,r.y)*.5+.5).rgb;gob=mix(vec3(1.),(t*t*3.4+t*.5)*vec3(1.25,1.,.9),m);}
#endif
 vec3 alb,nr;vec4 pp;vec2 uv;
#ifdef VC
 uv=vUv;{vec3 tx=texture(aT,uv).rgb;nr=texture(nT,uv).rgb;
#ifdef MSK
 vec2 gx=dFdx(vUv),gy=dFdy(vUv);if(vUv.y>1.){vec2 q=vec2(uv.x,uv.y-1.);alb=textureGrad(aM,q,gx,gy).rgb;nr=textureGrad(nM,q,gx,gy).rgb;float mt=smoothstep(.21,.15,nr.b);nr.b=mix(nr.b<.36?mix(.07,.36,smoothstep(.30,.36,nr.b)):nr.b,.27,mt);pp=vec4(1.,1.,mt*.92,0.);}else
#endif
 {float own=smoothstep(.42,.38,nr.b),mt=smoothstep(.24,.17,nr.b),sa=max(vC.r,max(vC.g,vC.b)),mi=min(vC.r,min(vC.g,vC.b)),vm=smoothstep(.27,.19,vC.a)*smoothstep(.2,.4,(sa-mi)/max(sa,.01));alb=mix(tx*vC.rgb*vC.rgb*1.2,tx,own);nr.b=mix(mix(vC.a*(.62+.6*clamp((nr.b-.4)/.6,0.,1.)),.6,own),.3,mt);pp=vec4(1.,1.,max(mt,vm)*.9,0.);}}
#else
 if(k<.5){uv=vUv*pN.x;alb=texture(aN,uv).rgb*cN;nr=texture(nN,uv).rgb;pp=pN;
#ifdef MOLE
  // dziewiętnaście zim: mole i pleśń, każde okrycie inaczej
  {float q=fract(vKo*.6180339);vec2 m=vUv*vec2(4.,8.);float a=texture(tNoise,m*vec2(.85,.52)+q*vec2(7.3,3.1)).r,b=texture(tNoise,m*vec2(2.6,1.8)-q*5.).g,h=a*.62+b*.50+.10*(q-.5);if(h>.76)discard;alb*=mix(.22,1.,smoothstep(.76,.66,h))*mix(.50,1.08,smoothstep(.25,.72,b*.6+a*.4));alb=mix(alb,vec3(.060,.066,.050),smoothstep(.55,.80,texture(tNoise,m*.41-q*2.).r)*.6);}
#endif
#ifdef PROP
  float du=smoothstep(.35,.95,N.y)*.75+.18;vec3 g=vec3(dot(alb,vec3(.3,.6,.1)));float q1=texture(tNoise,vW.xz*.83+vW.yy*vec2(.61,.47)).g,q2=texture(tNoise,vW.xz*7.1+vW.yx*vec2(6.3,3.7)).g;alb=mix(alb,g,.18)*vec3(.80,.70,.58)*mix(.50,.92,smoothstep(.32,.70,q1*.8+q2*.22));alb=mix(alb,vec3(.115,.105,.088),clamp(du*smoothstep(.30,.75,texture(tNoise,vW.xz*.9+vW.y*.7).r+.10),0.,1.));nr.b=mix(nr.b,1.,(1.-pN.z)*(.45+.45*q1));
#endif
 }else{uv=vUv*pT.x;alb=texture(aT,uv).rgb*cT;nr=texture(nT,uv).rgb;pp=pT;}
#endif
#ifdef EDG
 float gn=EDG>0.?1.:0.;if(k<.5){float sd=(textureLod(tG,(vW.xz-uGm.xy)*uGm.zw,0.).r-.5)*2.4,q1=texture(tNoise,vW.xz*.37+.13).g,q2=texture(tNoise,vW.xz*1.35).r,q3=texture(tNoise,vW.xz*5.3).g;float e=EDG*(sd+(q1-.5)*.62+(q2-.5)*.50+(q3-.5)*.22);if(EDG>0.)e=max(e,smoothstep(-.45,-.95,sd));vec2 ue=vec2(vW.x,-vW.z)*pE.x;vec3 a2=texture(aE,ue).rgb*cE,nn2=texture(nE,ue).rgb;
  float w=smoothstep(-.09,.09,e+(dot(alb,vec3(.33))-dot(a2,vec3(.33)))*.9);alb=mix(a2,alb,w);nr=mix(nn2,nr,w);pp=mix(vec4(1.,pE.yz,0.),pp,w);alb*=1.-.34*exp(-e*e*26.);gn=EDG>0.?w:1.-w;
  float n1=textureLod(tNoise,vW.xz*.043+.2,0.).r,n3=textureLod(tNoise,vW.xz*.31,0.).g,st=smoothstep(.28,.70,n3*.55+n1*.5);vec3 gc=mix(vec3(.052,.070,.026),vec3(.128,.104,.058),st)*(.12+dot(alb,vec3(.3,.6,.1))*5.2);alb=mix(alb,gc,gn*.55*(1.-uDay));}
#endif
#ifdef GND
 if(k<.5&&uDay>.0){float gl=dot(alb,vec3(.35,.5,.15)),w=smoothstep(.30,.62,texture(tNoise,vW.xz*.05+.4).r*.6+texture(tNoise,vW.xz*.43).g*.5+GND);alb=mix(alb*vec3(1.05,1.02,1.),vec3(.40,.66,.19)*(gl*1.9+.035),w*uDay);}
#endif
 float ro=clamp(nr.b*pp.y,.04,1.),me=pp.z;vec3 n=N;
#ifdef GNI
 if(k<.5)zgnilizna(alb,ro,me,mk,zj);
#endif
#ifdef NRM
 n=bump(N,(nr.xy*2.-1.)*1.25,uv);
#endif
#ifdef VC
 {vec3 m=nz(mix(N,n,.8)),q=m*m;L3=q.y*(m.y>0.?uP[0]:uP[1])+q.x*(m.x>0.?uP[2]:uP[3])+q.z*(m.z>0.?uP[4]:uP[5]);L3.z*=mix(1.,.42+1.25*max(dot(m,uKd.xyz),0.),uKd.w);}
#endif
#ifdef PUD
 float pud=0.;vec3 nW=vec3(0.,1.,0.);if(k<.5&&N.y>.92){float hg=dot(alb,vec3(.35)),a=texture(tNoise,vW.xz*.041+.31).r*.70+texture(tNoise,vW.xz*.17+.7).g*.36+(texture(tNoise,vW.xz*.83).g-.5)*.035-min(hg*.22,.05)+.02,we=smoothstep(PUD-.15,PUD,a);pud=smoothstep(PUD-.004,PUD+.022,a)*uPud;alb*=1.-.55*we;ro=mix(ro,ro*.45,we);vec2 rp=(texture(tNoise,vW.xz*.9+uT*.03).rg+texture(tNoise,vW.xz*1.7-uT*.04).gr-1.05)*.026;nW=normalize(vec3(rp.x,1.,rp.y));float pw=smoothstep(.7,1.,pud);n=nz(mix(n,nW,pw));ro=mix(ro,.07,pw);}
#endif
#ifdef SNOW
 if(k>.5){float s=smoothstep(.30,.62,N.y*.8+.35*n.y-.25+.35*texture(tNoise,vW.xz*.6+vW.y*.31).g
#ifdef SNB
  -SNB*step(.5,N.y)+1.5*(texture(tNoise,vW.xz*.23).r-.5)+.9*(texture(tNoise,vW.xz*1.7).g-.5)-.55*smoothstep(.11,.03,dot(alb,vec3(.35)))
#endif
 );alb=mix(alb,vec3(.80,.85,.95),s*SNOW);ro=mix(ro,.85,s);me*=1.-s;}
#endif
 float mM=clamp(1.+1.5*dot(n-N,MD),.2,2.2),mS=clamp(1.+1.1*(n.y-N.y),.35,1.8),mC=clamp(1.+1.1*dot(n-N,nz(V+vec3(0,.7,0))),.35,1.9);
 vec3 E=mix(uMoon*gob*L3.x*mM+uSky*L3.y*mS+uAmb*(.6+.4*n.y),uCan*L3.z*mC+uAmb*.2
#ifdef OUTS
  +uSky*L3.y*mS*.62+uMoon*L3.x*mM*.16
#endif
  ,k);
#ifdef VC
 E*=vX.x*mix(vX.x,1.,.35)*1.12;
#endif
 vec3 c=alb*(1.-me*.85)*E;
#ifdef VC
 {float fr=1.-max(dot(n,V),0.);fr*=fr*fr;c+=E*(alb*.55+.030)*fr*(1.-me)*smoothstep(.3,.6,ro);}
#endif
#ifdef SPEC
 {vec3 rn=n;
#ifdef GLS
  rn=nz(mix(N,n,GLS)+vec3(texture(tNoise,vW.xz*.37).r-.55,0.,texture(tNoise,vW.zx*.31+.4).r-.55)*.022*step(.9,N.y));
#endif
  vec3 R=reflect(-V,rn);float nv=max(dot(rn,V),0.);vec3 F0=mix(vec3(SP0),alb,me);vec3 F=F0+(max(vec3(1.-ro),F0)-F0)*f5(nv);vec3 q=boxR(R);float lod=ro*5.5+LB;vec3 e=(k<.5?textureLod(tEN,q,lod).rgb:textureLod(tET,q,lod).rgb)*uEnv;float oc=clamp(dot(E,vec3(.33))*(k<.5?9.:2.2)+.12,0.,1.);
#if MODE==0
  if(uRf.y>.5&&N.y>.95&&abs(vW.y-uRf.x)<.04){vec2 s=gl_FragCoord.xy*uRf.zw;s=vec2(s.x,1.-s.y)+n.xz*vec2(.05,-.05);vec2 b=vec2(.0018,.0030)*(1.+ro*6.);vec4 rf=(texture(tRf,s+b*vec2(-1.,-.4))+texture(tRf,s+b*vec2(1.,.4))+texture(tRf,s+b*vec2(-.4,1.))+texture(tRf,s+b*vec2(.4,-1.)))*.25;e=e*(1.-rf.a)+rf.rgb;oc=mix(oc,1.,rf.a);}
#endif
  c+=e*F*oc*mix(1.,.55,ro);}
#endif
#ifdef PUD
 if(pud>.01){vec3 R=reflect(-V,nW);R.y=abs(R.y);float F=.04+.96*f5(dot(nW,V));c=mix(c,c*.10,pud)+(textureLod(tEN,boxR(R),0.).rgb*uEnv*PUG+moonR(R)*smoothstep(.10,.32,L3.x)*(1.-uDay))*F*pud;alb*=1.-.85*pud;}
#endif
 c+=lantern(vW,n,N,V,alb,ro,me)
#ifdef VC
 *mix(.3,1.,vX.x)
#endif
 ;
#ifdef GLOW
 c+=alb*uGlow*(k<.5?uMoon*.35:uCan*2.2)
#ifdef PAP
 *(k<.5?1.:.16+.84*pow(max(dot(N,V),0.),1.6))
#endif
 ;
#endif
#ifdef EYE
#if defined(SHA)
 // w ciemności: mokre kudły łapią zimne światło na krawędziach
 if(k<.5){float rm=1.-max(dot(nz(mix(N,n,.5)),V),0.);rm*=rm;float sm=textureLod(tNoise,vW.xy*vec2(1.7,.9)+vec2(vW.z*1.3,-uT*.10),0.).r;c=mix(vec3(dot(c,vec3(.3,.6,.1))),c,.55)*vec3(.80,.80,.82)+vec3(.0016,.0022,.0034)*(.4+dot(alb,vec3(1.2)))+vec3(.013,.022,.037)*rm*(.15+1.1*sm)*(.35+2.2*dot(alb,vec3(.33)))*uSha.w;}
#endif
 {float ey=smoothstep(.07,.04,vC.a);c=mix(c,vec3(6.4,1.30,.13)*(.18+1.15*smoothstep(.25,.75,textureLod(tNoise,vW.xy*5.+vW.z*3.+uT*vec2(.13,-.31),0.).r))*(.25+.75*max(dot(N,V),0.))*uSha.z,ey);}
#endif
#ifdef GNI
 // w ciemności widać krawędzie ubrania i bladą maskę; przez dziury widać, że w środku nikogo nie ma
 if(k<.5){if(tyl)c*=.05;else{float nv=abs(dot(N,V)),rm=(1.-nv)*(1.-nv);c=mix(vec3(dot(c,vec3(.3,.6,.1))),c,.6)*vec3(.86,.90,1.)+vec3(.0105,.0160,.0250)*rm*(.25+.9*gn(vO.xy*1.6))*(.4+1.6*l3(alb))*zj.y;if(mk)c+=alb*vec3(.020,.026,.036)*(.25+.75*nv)*zj.y;}c*=smoothstep(.0,.55,uSha.x);}
#endif
#ifdef LOD
 {float q=float(LOD)-vW.y;c=mix(c*1.9,vec3(.022,.050,.068)*(.25+.75*exp(-q*1.5)),1.-exp(-max(q-.03,0.)*2.9));}
#endif
 vec4 fg=k<.5?uFogN:uFogT;c=fogC(c,cameraPosition,vW,fg);
#if VAR==1
 c+=ember(d,vW,N);
#endif
#ifdef VC
 if(uDis>0.)c+=vec3(3.4,1.05,.22)*exp(-dn*24.);
#endif
 oC=vec4(cz(c),1.);}`;
const GLASS=/*glsl*/`
precision highp float;centroid in vec3 vLi;in vec3 vW,vN;in vec2 vUv;uniform vec3 uSc;uniform samplerCube tEN,tET;uniform vec3 uB0,uB1,uBP;uniform float uEnv;layout(location=0) out vec4 oC;${HEAD}
void main(){vec3 N=nz(vN+vec3(0.,1e-6,0.)),V=nz(cameraPosition-vW);if(dot(N,V)<0.)N=-N;float d=field(vW),k=uR>90.?1.:uR<=0.?0.:step(d,0.);
#if ERA==1
 if(k>.5)discard;
#elif ERA==2
 if(k<.5)discard;
#endif
 float f=.05+.95*f5(dot(N,V));float g=texture(tNoise,vUv*.7).r*.6+texture(tNoise,vUv*3.1).g*.4;vec3 R=reflect(-V,N);
#ifdef WATER
 {vec2 q=vW.xz;float t=uT*.35;vec2 nn=(texture(tNoise,q*.11+t*vec2(.05,.03)).rg+texture(tNoise,q*.23-t*vec2(.04,.06)).gr-1.05)*(k<.5?.075:.05);vec3 n=normalize(vec3(nn.x,1.,nn.y));vec3 r2=reflect(-V,n);r2.y=abs(r2.y);float F=.055+.945*pow(clamp(1.-dot(n,V),1e-4,1.),4.2);vec3 i=1./(abs(r2)+1e-4)*sign(r2+1e-6);vec3 mm=max((uB1-vW)*i,(uB0-vW)*i);vec3 bq=vW+r2*max(.1,min(min(mm.x,mm.y),mm.z))-uBP;vec3 e=(k<.5?textureLod(tEN,bq,.0).rgb:textureLod(tET,bq,.4).rgb)*uEnv;vec3 c=e*F*1.3+vec3(.002,.004,.006);
 vec3 h=nz(MD+V);if(k<.5)c+=(uMoon*.30*pow(max(dot(n,h),0.),420.)+moonR(r2)*F)*step(.02,vLi.x)*(1.-uDay);vec3 l=uL-vW;float d2=dot(l,l);c+=uLC*pow(max(dot(n,nz(nz(l)+V)),0.),180.)*1.2/(1.+d2*.08);vec4 fg=k<.5?uFogN:uFogT;c=fogC(c,cameraPosition,vW,fg);if(uR>0.&&uR<90.)c+=ember(d,vW,N);oC=vec4(cz(c),.94);return;}
#endif
#ifdef ICE
 {if(k<.5)discard;float a1=texture(tNoise,vW.xz*.05).r,b=texture(tNoise,vW.xz*.31).g,cr=smoothstep(.035,.0,abs(texture(tNoise,vW.xz*.021+a1*.08).r-.52))+.7*smoothstep(.03,.0,abs(texture(tNoise,vW.zx*.043+b*.05).r-.55));vec3 n=normalize(vec3((b-.5)*.10,1.,(a1-.5)*.10)),r2=reflect(-V,n);float F=.04+.96*f5(dot(n,V));float sn=smoothstep(.50,.72,a1*.7+b*.4),ok=uR>0.&&uR<90.?smoothstep(3.3,1.2,length(uL.xz-vW.xz)+.7*(b-.5))*smoothstep(7.6,10.,length(vW.xz-vec2(0.,-98.))):0.;sn*=1.-.95*ok;cr*=1.-.45*ok;vec3 E=vec3(dot(uCan,vec3(.33)))*vec3(1.05,1.,.98)*vLi.z*vLi.z*uSc.z*.55+uSky*vLi.y*vLi.y*uSc.y*.62+uMoon*vLi.x*vLi.x*uSc.x*.16;vec3 l=uL-vW;float d2=dot(l,l);E+=mix(uLC,vec3(dot(uLC,vec3(.33))),.55)*max(l.y,0.)*inversesqrt(max(d2,1e-6))/(d2+.45)*2.2;
 vec3 c=mix(vec3(.035,.085,.13)*(1.-.72*ok),vec3(.66,.77,.92),clamp(sn+cr*.6+.10*b*(1.-ok),0.,1.))*E+mix(vec3(dot(textureLod(tET,r2,1.2).rgb,vec3(.33)))*vec3(.62,.80,1.12),textureLod(tET,r2,1.2).rgb,.35)*uEnv*F;c+=uLC*pow(max(dot(n,nz(nz(l)+V)),0.),90.)*.8/(1.+d2*.08);c=fogC(c,cameraPosition,vW,uFogT);float al=clamp(.42-.26*ok+sn*.55+cr*.3+F,0.,1.);if(uR>0.&&uR<90.)c+=ember(d,vW,N);oC=vec4(cz(c*al),al);return;}
#endif
#ifdef SZK
 // cienkie szkło kieliszka: odbicia sali, jasna krawędź i błysk latarni
 {float nv=abs(dot(N,V)),F=.04+.96*f5(nv),e1=pow(1.-nv,2.);vec3 E=k<.5?textureLod(tEN,R,1.).rgb:textureLod(tET,R,.8).rgb,B=k<.5?textureLod(tEN,-V,2.5).rgb:textureLod(tET,-V,2.5).rgb,c=E*uEnv*(F*1.5+.06)+B*uEnv*e1*.40;
 vec3 l=uL-vW,h=nz(nz(l)+V);c+=uLC*(pow(max(dot(N,h),0.),240.)*1.5+e1*.010)/(.35+dot(l,l));if(k<.5)c+=uMoon*.016*pow(max(dot(N,nz(MD+V)),0.),70.)+uSky*.026*e1;
 if(uR>0.&&uR<90.)c+=ember(d,vW,N)*.4;oC=vec4(cz(c),clamp(.05+F*.6+e1*.32,0.,.9));return;}
#endif
#ifdef WEB
 vec2 u=vUv;float w=0.;for(int i=0;i<2;i++){w=max(w,smoothstep(.06,.0,abs(fract(length(u)*9.+texture(tNoise,u*.3).r*2.)-.5)));u=u.yx*1.3+.3;}oC=vec4((uSky*.10+uLC*.02/(1.+dot(uL-vW,uL-vW)))*w*(1.-k),0.);return;
#endif
 vec3 c;float a;if(k<.5){float dr=smoothstep(.35,.75,g);c=vec3(.10,.13,.17)*dr*(.12+.55*max(dot(V,-MD),0.)*max(dot(V,-MD),0.));c+=textureLod(tEN,R,1.).rgb*uEnv*f;a=.12+.42*dr;}else{c=textureLod(tET,R,.5).rgb*uEnv*(f+.04);a=.10+f*.5;}
 float q=max(1.-dot(uL-vW,uL-vW)/(uLR*uLR),0.);vec3 h=nz(nz(uL-vW)+V);c+=uLC*.05*q*pow(max(dot(N,h),0.),220.)*2.;
 if(uR>0.&&uR<90.)c+=ember(d,vW,N)*.6;oC=vec4(cz(c),clamp(a,0.,1.));}`;
const PUDS={gravel:[.62,1.35],cobble:[.60,1.35],ground:[.70,1.2],flag:[.655,1.2],herr:[.70,1.15],checker:[.70,1.1],star:[.69,1.15],mosaic:[.66,1.1],tiles:[.72,1.]};
const MC=new Map();
export const allMats=new Set();
function mk(name,era,mode,Z,v,obj,um=1){const m=MAT[name],key=[name,era,mode,Z.J.name,v,obj?obj.id:'',um.toFixed(3)].join('|');let r=MC.get(key);if(r)return r;const f=[1,3,5],hx=h=>new V3(...f.map(i=>Math.pow(parseInt(h.slice(i,i+2),16)/255,2.2)));
 const N=tex(m.n.t),T=tex(m.t.t),df={MODE:mode==='L'?0:mode==='V'?1:2,ERA:era,VAR:v};df.SP0=m.gl?'.10':'.04';if(m.gl)df.GLS='.32';if(name==='paper')df.PAP=1;if(m.ds)df.DS=1;if(m.ru&&mode==='V'){df.WIS=1;if(!/^num|^hak/.test(name))df.MOLE=1;}if(m.pr)df.PROP=1;if((Z.J.snow||m.sn)&&!/snow|gravel|leaves|ground|cobble|ice|paper|winlit|dial/.test(name)){df.SNOW=(Z.J.snow||.7).toFixed(2);if(name==='plank')df.SNB='.44';}if(name==='ground'||name==='leaves')df.GND='.14';if(name==='gravel')df.GND='-.16';const oth=Q.spec&&mode!=='D'&&(era&1)&&Z.gT&&(name==='ground'?'gravel':name==='gravel'?'ground':0);if(oth)df.EDG=name==='ground'?'1.':'-1.';if(m.em)df.GLOW=1;if(Q.spec&&mode!=='D'&&PUDS[name]&&!(Z.J.dry)){const q=PUDS[name];df.PUD=q[0].toFixed(3);df.PUG=q[1].toFixed(2);}if(Z.J.snow)df.OUTS=1;if(Z.J.rose)df.ROSE=`vec4(${Z.J.rose.map(v=>v.toFixed(3)).join(',')})`;if(Q.nrm&&mode!=='D')df.NRM=1;if(Q.spec&&(m.gl||m.sp||m.n.m||m.t.m||/mwhite|mred|mgreen|wood|panel/.test(name)))df.SPEC=1;
 const u={...U,uLo:Z.uLo,uSz:Z.uSz,uUm:val(new THREE.Vector2(1,1)),tLm:Z.lm,uSc:Z.uSc,aN:N.a,nN:N.n,aT:T.a,nT:T.n,cN:val(hx(m.n.c)),cT:val(hx(m.t.c)),pN:val(new THREE.Vector4(m.n.s,m.n.r,m.n.m,0)),pT:val(new THREE.Vector4(m.t.s,m.t.r,m.t.m,0)),uGlow:val(m.em||0),tEN:Z.eN,tET:Z.eT,uB0:Z.b0,uB1:Z.b1,uBP:Z.bp,uEnv:Z.env};if(Z.J.rose)u.tRose=tex('rose').a;
 if(oth){const e=MAT[oth],x=tex(e.n.t);Object.assign(u,{tG:Z.gT,uGm:Z.gM,aE:x.a,nE:x.n,cE:val(hx(e.n.c)),pE:val(new THREE.Vector4(1/(e.u||1),e.n.r,e.n.m,0))});}
 if(mode==='D')u.uP=obj.uP;
 if(m.tr){r=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,defines:{...df,MODE:1,...(m.tr==='web'?{WEB:1}:m.tr==='water'?{WATER:1}:m.tr==='ice'?{ICE:1}:m.tr==='szk'?{SZK:1}:{})},uniforms:u,vertexShader:VERT,fragmentShader:GLASS,transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor});}
 else r=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,defines:df,uniforms:u,vertexShader:VERT,fragmentShader:FRAG,side:m.ds?THREE.DoubleSide:THREE.FrontSide});
 r.userData={tr:m.tr,name};MC.set(key,r);return r;}
// materiał postaci: era 2 = tylko WTEDY, 3 = obie, 1 = tylko TERAZ
export function charMat(era,sk,msk=1,tur=0){let T=tex('ppl');const u={...U,uLo:val(new V3()),uSz:val(new V3(1,1,1)),uUm:val(new THREE.Vector2(1,1)),uSw:val(new THREE.Vector4(.012,0,0,Math.random()*6)),uDis:val(0),uSha:val(new THREE.Vector4(0,0,1,1)),uSc:val(new V3(1,1,1)),aT:T.a,nT:T.n,uGlow:val(0),tEN:val(noCube),tET:val(noCube),uB0:val(new V3()),uB1:val(new V3()),uBP:val(new V3()),uEnv:val(0),uP:val(Array.from({length:6},()=>new V3(.1,.1,.1))),uKd:val(new THREE.Vector4(0,1,0,0))};if(msk){const M=tex('maski');u.aM=M.a;u.nM=M.n;T={a:T.a,n:T.n,p:Promise.all([T.p,M.p])};}if(sk)u.uBn=val(Array.from({length:24},()=>new THREE.Matrix4()));
 if(era===2&&msk&&!tur){u.uOk=val(new THREE.Vector4(.032,1.6,.05,1));u.uZ=val(Math.random());}
 const mats=[0,1,2].map(v=>{const sh=era===2&&msk&&v<2;if(v!==1&&!(era&(v?2:1))&&!sh)return null;const df={MODE:2,ERA:era,VAR:v,VC:1,SP0:'.045',SPEC:1,NRM:1};if(sk)df.SK=1;if(msk)df.MSK=1;if(tur)df.EYE=1;if(sh)df.SHA=tur?2:1;if(sh&&!tur)df.GNI=1;return new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,defines:df,uniforms:u,vertexShader:CVERT,fragmentShader:FRAG,side:df.GNI?THREE.DoubleSide:THREE.FrontSide});});
 return{u,mats,era,sk,zone(Z){u.tEN.value=Z.eN.value;u.tET.value=Z.eT.value;u.uB0.value=Z.b0.value;u.uB1.value=Z.b1.value;u.uBP.value=Z.bp.value;u.uEnv.value=Z.env.value;},p:T.p};}
export const DV=/*glsl*/`uniform vec3 uLo,uSz;out vec3 vW;${WISI}
#ifdef WIS
in vec4 aU;
#endif
void main(){vec4 w=modelMatrix*vec4(uLo+position*uSz,1.);
#ifdef WIS
 vec3 n=vec3(0.,1.,0.);kolysz(w.xyz,n,aU.w);
#endif
 vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`;
const DF=e=>`precision highp float;in vec3 vW;uniform float uR;uniform vec3 uC;out vec4 o;void main(){${e===1?'if(distance(vW,uC)<uR)discard;':e===2?'if(distance(vW,uC)>uR)discard;':''}o=vec4(1.);}`;
// miękki cień pod stopami; znika razem z epoką postaci
const BG=new THREE.PlaneGeometry(2,2);BG.rotateX(-Math.PI/2);const BM=new Map();
export function blob(era){let m=BM.get(era);if(!m){m=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4,uniforms:{uR:U.uR,uC:U.uC},vertexShader:'out vec3 vW;out vec2 vP;void main(){vP=position.xz;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:`precision highp float;in vec3 vW;in vec2 vP;uniform float uR;uniform vec3 uC;out vec4 o;void main(){float e=${era===3?'1.':era===2?'step(distance(vW,uC),uR)':'step(uR,distance(vW,uC))'};float r=length(vP),a=smoothstep(1.,.22,r);a=.80*a*a*e*exp(-distance(cameraPosition,vW)*.03);if(a<.004)discard;o=vec4(.004,.003,.003,a);}`});BM.set(era,m);}const q=new THREE.Mesh(BG,m);q.renderOrder=1;return q;}
const DM=new WeakMap();
export function depthOf(m){let d=DM.get(m);if(d)return d;const c=m.userData.ch;d=c?new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,defines:c.sk?{SK:1}:{},uniforms:c.u,side:THREE.DoubleSide,vertexShader:CVERT,fragmentShader:DF(c.era)}):new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,defines:m.userData.wis?{WIS:1}:{},uniforms:{...U,uLo:m.userData.l,uSz:m.userData.s},side:THREE.DoubleSide,vertexShader:DV,fragmentShader:DF(m.userData.era)});DM.set(m,d);return d;}
// ---------- strefa ----------
export const setLoTo=(ms,lo,sz)=>{};
export class Zone{
 constructor(J){this.J=J;this.g=new THREE.Group();this.g.matrixAutoUpdate=false;this.uLo=val(new V3(...J.lo));this.uSz=val(new V3().fromArray(J.hi).sub(this.uLo.value));this.uSc=val(new V3(...J.sc));this.lm=val(blank);this.eN=val(noCube);this.eT=val(noCube);this.env=val(0);this.b0=val(new V3(-1e3,-1e3,-1e3));this.b1=val(new V3(1e3,1e3,1e3));this.bp=val(new V3());this.objs={};this.ms=[];this.v=-1;const b=J.box||[...J.lo,...J.hi];this.b0.value.set(b[0],b[1],b[2]);this.b1.value.set(b[3],b[4],b[5]);const c=J.cam||[(b[0]+b[3])/2,b[1]+2.2,(b[2]+b[5])/2];this.bp.value.set(...c);const t=J.extra?.find(e=>e[0]==='trawa');if(t){const[x,z,X,Y]=t[1];this.gT=val(blank);this.gM=val(new THREE.Vector4(x,z,1/(X-x),1/(Y-z)));this.gm={b:t[1],S:t[2],c:new Set(t[3].map(c=>c[0]*4096+c[1])),tr:t[4]||null};}}
 // wariant: 0 tylko TERAZ, 1 obie, 2 tylko WTEDY
 set(v){if(this.v===v)return;this.v=v;for(const m of this.ms){const e=m.userData.era;m.visible=v===1||(v===0?e&1:e&2)>0;if(m.visible)m.material=m.userData.mats[m.userData.tr?1:v];}}
 probe(x,y,z,out){const p=this.J.probe;if(!p)return;const L=this.pl,[x0,x1,nx]=p.x,[z0,z1,nz]=p.z,Ys=p.y,ny=Ys.length;const cl=(v,a,b)=>v<a?a:v>b?b:v;let fx=cl((x-x0)/(x1-x0)*(nx-1),0,nx-1.001),fz=cl((z-z0)/(z1-z0)*(nz-1),0,nz-1.001),j=0;while(j<ny-2&&y>Ys[j+1])j++;let fy=ny>1?cl((y-Ys[j])/(Ys[j+1]-Ys[j]),0,1):0;const ix=fx|0,iz=fz|0;fx-=ix;fz-=iz;const n=nx*nz*ny,s=this.J.sc;
  for(let f=0;f<6;f++){let r=0,g=0,b=0;for(let c=0;c<8;c++){const a=c&1,e=c>>1&1,h=c>>2&1,w=(a?fx:1-fx)*(e?fz:1-fz)*(h?fy:1-fy);if(w<1e-4)continue;const q=(f*n+(Math.min(ny-1,j+h)*nz+Math.min(nz-1,iz+e))*nx+Math.min(nx-1,ix+a))*3,u=L[q]/255,v=L[q+1]/255,t=L[q+2]/255;r+=w*u*u;g+=w*v*v;b+=w*t*t;}out[f].set(r*s[0],g*s[1],b*s[2]);}return out;}
 dispose(){for(const m of this.ms)m.geometry.dispose();this.lm.value.dispose?.();this.gT?.value.dispose?.();for(const[k,m]of MC)if(k.split('|')[3]===this.J.name){m.dispose();MC.delete(k);}for(const e of[this.rtN,this.rtT])e&&e.dispose();}
}
export function parse(b){const dv=new DataView(b.buffer,b.byteOffset),jl=dv.getUint32(0,true),pl=dv.getUint32(4,true),J=JSON.parse(new TextDecoder().decode(b.subarray(8,8+jl)));let o=8+jl;const probe=b.subarray(o,o+pl);o+=pl;const out=[];
 const r16=(A,st,k,n)=>{let c=0;const h=o+n;for(let i=0,j=k;i<n;i++,j+=st){c=c+b[o+i]+(b[h+i]<<8)&0xffff;A[j]=c;}o+=2*n;},r8=(A,st,k,n)=>{let c=0;for(let i=0,j=k;i<n;i++,j+=st){c=c+b[o+i]&255;A[j]=c;}o+=n;};
 for(const g of J.groups){const n=g.v,P=new Uint16Array(n*4),N=new Uint8Array(n*4),T=new Uint16Array(n*2);for(let k=0;k<3;k++)r16(P,4,k,n);for(let k=0;k<3;k++)r8(N,4,k,n);for(let k=0;k<2;k++)r16(T,2,k,n);let L=null;if(g.l==='L'){L=new Uint16Array(n*2);r16(L,2,0,n);r16(L,2,1,n);}else if(g.l==='V'){L=new Uint8Array(n*4);for(let k=0;k<3;k++)r8(L,4,k,n);if(g.k)r8(L,4,3,n);}
  const I=g.w?new Uint32Array(g.i):new Uint16Array(g.i),a=o,c=o+g.i,e=g.w?c+g.i:0;let mx=-1;for(let i=0;i<g.i;i++){const v=mx+1-(b[a+i]|b[c+i]<<8|(e?b[e+i]<<16:0));I[i]=v;if(v>mx)mx=v;}o+=g.i*(g.w?3:2);out.push({g,P,N:new Int8Array(N.buffer),T:new Int16Array(T.buffer),L,I});}
 return{J,probe,out};}
export async function loadZone(name){const[b,lm]=await Promise.all([bin(`assets/z/${name}`),name==='prop'?null:img(`assets/z/${name}.jpg`).catch(()=>null)]);const{J,probe,out}=parse(b),Z=new Zone(J);Z.pl=probe;if(Z.gT){const t=new THREE.Texture(await img(`assets/z/${name}_trawa.jpg`));t.flipY=false;t.minFilter=t.magFilter=THREE.LinearFilter;t.generateMipmaps=false;t.needsUpdate=true;t.onUpdate=lose;Z.gT.value=t;}if(lm){const t=new THREE.Texture(lm);t.flipY=false;t.minFilter=t.magFilter=THREE.LinearFilter;t.generateMipmaps=false;t.needsUpdate=true;t.onUpdate=lose;Z.lm.value=t;}
 for(const[n,t]of Object.entries(J.objs)){const g=new THREE.Group();g.position.set(t[0],t[1],t[2]);g.rotation.y=t[3];g.name=n;g.userData={id:n,uP:val(Array.from({length:6},()=>new V3(.1,.1,.1)))};Z.objs[n]=g;Z.g.add(g);}
 const B=THREE.BufferAttribute,W=[];
 for(const{g,P,N,T,L,I}of out){const q=new THREE.BufferGeometry();q.setAttribute('position',new B(P,4,true));q.setAttribute('normal',new B(N,4,true));q.setAttribute('uv',new B(T,2,true));if(L)q.setAttribute('aU',new B(L,L.length/g.v,true));q.setIndex(new B(I,1));const ob=g.o?Z.objs[g.o]:null;const lo=g.o?g.lo:g.b.slice(0,3),hi=g.o?g.hi:g.b.slice(3);const c=new V3().fromArray(lo).add(new V3().fromArray(hi)).multiplyScalar(.5);q.boundingSphere=new THREE.Sphere(c,c.distanceTo(new V3(...hi))+.01);q.boundingBox=new THREE.Box3(new V3(...lo),new V3(...hi));
  const mt=MAT[g.m];if(!mt){console.warn('brak materiału',g.m);continue;}const dyn=ob&&{id:g.o,uP:ob.userData.uP},mats=[0,1,2].map(v=>v!==1&&!(g.e&(v?2:1))?null:mk(g.m,g.e,g.l,Z,v,dyn,g.um));const m=new THREE.Mesh(q,mats[1]);const um=g.um,l=val(new V3(...(g.o?g.lo:J.lo))),s=val(new V3(...(g.o?g.hi:J.hi)).sub(l.value));m.userData={era:g.e,mats,tr:mt.tr,um,name:g.m,l,s,wis:!!(mt.ru&&g.k)};for(const x of mats)if(x){x.uniforms.uLo=l;x.uniforms.uSz=s;x.uniforms.uUm=val(new THREE.Vector2(um,1));}m.renderOrder=mt.tr?5:0;m.matrixAutoUpdate=!!ob;(ob||Z.g).add(m);Z.ms.push(m);W.push(tex(mt.n.t).p,tex(mt.t.t).p);}
 // ruchome przedmioty: światło z sondy w środku bryły (wcześniej miały stałe, więc świeciły w ruinie, a na balu były czarne)
 {const B={};for(const{g}of out)if(g.o){const b=B[g.o]??=[[9e9,9e9,9e9],[-9e9,-9e9,-9e9]];for(let i=0;i<3;i++){b[0][i]=Math.min(b[0][i],g.lo[i]);b[1][i]=Math.max(b[1][i],g.hi[i]);}}
 const c=new V3();for(const n in Z.objs){const o=Z.objs[n],b=B[n];if(!b)continue;o.updateMatrix();c.set((b[0][0]+b[1][0])/2,(b[0][1]+b[1][1])/2,(b[0][2]+b[1][2])/2).applyMatrix4(o.matrix);o.userData.c=c.clone();Z.probe(c.x,c.y,c.z,o.userData.uP.value);}}
 Z.ready=Promise.all(W);Z.set(0);return Z;}
