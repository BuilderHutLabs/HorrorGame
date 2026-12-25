// Trawa: kępy źdźbeł w kratkach wokół kamery. Światło i gęstość bierze z mapy wypieczonej razem ze strefą
// (assets/z/<strefa>_trawa.jpg), kołysze się na wietrze i rozchyla przed wszystkim, co przez nią idzie.
import * as THREE from 'three';
import {U,HEAD,MOON} from './gl.js';
const V3=THREE.Vector3,V4=THREE.Vector4,val=v=>({value:v}),NB=8;
const VS=/*glsl*/`precision highp float;precision highp sampler2D;
in vec4 ip;out vec3 vC;
uniform vec3 uCell;uniform vec4 uGm,uTr,uPo;uniform sampler2D tG;uniform vec2 uGs;uniform float uFar,uDn,uPx;uniform vec4 uBd[${NB}];
${HEAD}
float hh(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){vec2 c0=uCell.xy;float S=uCell.z;gl_Position=vec4(2.,2.,2.,1.);vC=vec3(0.);
 vec2 sh=vec2(hh(c0+.5),hh(c0+7.3)),q=(fract(ip.xy+sh)+c0)*S;vec3 g=textureLod(tG,(q-uGm.xy)*uGm.zw,0.).rgb;float sd=(g.r-.5)*2.4+(textureLod(tNoise,q*.37+.13,0.).g-.5)*.62+(textureLod(tNoise,q*1.35,0.).r-.5)*.50;if(sd<-.10)return;g.r=smoothstep(-.10,.62,sd);
 float ds=distance(q,cameraPosition.xz);float D=uDn*clamp(1.45*exp(-ds*.15),.05,1.);float k=ip.w/max(g.r*.85+.15,.05),fd=1.-smoothstep(D*.70,D,k);fd*=1.-smoothstep(uFar*.80,uFar,ds+ip.z*2.);if(fd<.02)return;
 float r1=ip.z,r2=fract(ip.z*37.7+ip.w*13.1),r3=fract(ip.z*91.3+position.z*.37+ip.w*5.);
 float n1=textureLod(tNoise,q*.043+.2,0.).r,n2=textureLod(tNoise,q*.31,0.).g;
 float stalk=step(.955,r2)*step(position.z,.5);
 float h=mix(.13,.36,r3)*(.45+1.15*smoothstep(.30,.72,n1))*(.35+.65*g.r)*fd;h=mix(h,h*1.75+.12*fd,stalk);
 float y0=0.;if(uTr.x>0.){float a=clamp((abs(q.x)-uTr.x)/uTr.y,0.,1.);if(q.y>uTr.z)y0=a*(.25*sin(q.x*.21+q.y*.13)+.18*sin(q.x*.09-q.y*.17)-.18);}
 if(uPo.w>0.){float s=clamp((distance(q,uPo.xy)-uPo.z+.8)/3.,0.,1.);y0=-1.5+1.5*s*s*(3.-2.*s);}
 float a=(position.z*2.094+r1*6.283+r2*3.),t=position.y;vec2 d=vec2(cos(a),sin(a));vec3 p=vec3(q.x,y0,q.y);p.xz+=d*(.015+.055*r3)*(1.+ds*.02);vec3 b0=p;
 float lean=mix(.25,.95,r3*r3)*(1.-.7*stalk);p.xz+=d*h*lean*t*t;p.y+=h*(t-.26*lean*t*t);
 float gu=smoothstep(.42,.78,textureLod(tNoise,q*.017-uT*vec2(.030,.013),0.).r),sw=.07+.50*gu+(.05+.12*gu)*sin(uT*(2.3+r3)+q.x*1.7+q.y*1.1+r1*6.);
 vec2 wd=vec2(.88,.47);p.xz+=wd*sw*h*t*t;p.y-=.42*sw*sw*h*t*t;
 for(int i=0;i<${NB};i++){vec4 B=uBd[i];if(B.w<.01)continue;vec2 e=q-B.xy;float l=length(e);if(l<B.z){float f=(1.-l/B.z);f=f*f*(3.-2.*f)*B.w;p.xz+=e/max(l,.05)*f*h*1.05*t;p.y-=(p.y-y0)*f*.72;}}
 vec3 tc=cameraPosition-p;vec2 si=normalize(vec2(-tc.z,tc.x)+1e-4);float w=(.0026+.0022*r3)*(1.-.35*stalk),pw=length(tc)*uPx*.60;w=max(w*(1.+ds*.05),pw);w*=mix(1.,stalk>.5?1.7:.62,t)*step(t,.99);p.xz+=si*position.x*w;
 float dF=9.;if(uR>90.)return;if(uR>0.){dF=field(b0);if(dF<0.)return;}
 vec3 dry=mix(vec3(.205,.158,.080),vec3(.135,.112,.062),r3),grn=mix(vec3(.042,.062,.020),vec3(.078,.092,.034),r2);grn=mix(grn,vec3(.13,.24,.05),uDay);
 vec3 al=mix(grn,dry,clamp(smoothstep(.28,.70,n2*.55+n1*.5+.22*(r1-.5))*(1.-.55*uDay)+stalk,0.,1.))*mix(vec3(.13,.15,.13),vec3(1.),t*(.55+.45*t));
 vec3 L=g*g*vec3(1.,uGs),V=normalize(tc+1e-6);vec3 nn=normalize(vec3(d.x*.55+wd.x*sw,1.,d.y*.55+wd.y*sw));
 float ml=clamp(dot(nn,MD)*.72+.28,0.,1.),tr=pow(max(dot(-V,MD),0.),3.)*t,hs=pow(max(dot(nn,normalize(V+MD)),0.),14.)*.30*t;
 vec3 c=al*(uMoon*L.y*(ml*1.1+tr*2.2)+uSky*L.z*(.45+.55*t)+uAmb*.8)+uMoon*L.y*hs*(.035+.09*gu)*vec3(.9,.95,1.);
 vec3 l=uL-p;float d2=dot(l,l),q2=max(0.,1.-d2/(uLR*uLR));c+=al*uLC*q2*q2/(d2+.45)*clamp(l.y*inversesqrt(max(d2,1e-6))*.5+.55,0.,1.)*(.35+.65*t);
 if(dF<1.6)c+=vec3(2.4,.70,.13)*exp(-dF*7.)*(.3+t)*uEdge;
 vec3 f0=fogC(vec3(0.),cameraPosition,p,uFogN),f1=fogC(vec3(1.),cameraPosition,p,uFogN);vC=min(f0+c*(f1-f0),vec3(30.));
 gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`;
const FS='precision highp float;in vec3 vC;layout(location=0) out vec4 oC;void main(){oC=vec4(clamp(vC,0.,30.),1.);}';
export class Grass{
 constructor(sc,lo){this.sc=sc;this.N=lo?560:900;this.R=lo?26:32;const N=this.N,ip=new Float32Array(N*4);
  const blades=(nb,T)=>{const P=[],I=[];for(let b=0;b<nb;b++){const o=P.length/3;T.forEach((t,i)=>{P.push(-1,t,b,1,t,b);if(i)I.push(o+2*i-2,o+2*i-1,o+2*i+1,o+2*i-2,o+2*i+1,o+2*i);});const e=T.length*2;P.push(0,1,b);I.push(o+e-2,o+e-1,o+e);}return[new THREE.BufferAttribute(new Float32Array(P),3),I];};
  let s=9;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<N;i++)ip.set([(.5+i*.7548776662)%1,(.5+i*.5698402910)%1,r(),(i+.5)/N],i*4);
  const ia=new THREE.InstancedBufferAttribute(ip,4);this.G=[[1,4,[0,.32,.66]],[.62,4,[0,.5]],[.28,4,[0,.5]],[.12,3,[0]]].map(([k,nb,T])=>{const g=new THREE.InstancedBufferGeometry(),[pa,I]=blades(nb,T);g.setAttribute('position',pa);g.setAttribute('ip',ia);g.setIndex(I);g.instanceCount=Math.ceil(N*k);g.k=k;return g;});
  this.bd=Array.from({length:NB},()=>new V4(0,0,0,0));this.u={};for(const k of['uT','uR','uEdge','uFogH','uLR','uDark','uDay','uC','uL','uLC','uMoon','uSky','uCan','uAmb','uFogN','uFogT','tNoise','uMist'])this.u[k]=U[k];
  Object.assign(this.u,{uCell:val(new V3()),uGm:val(new V4()),uTr:val(new V4()),uPo:val(new V4()),tG:val(null),uGs:val(new THREE.Vector2(1,1)),uFar:val(this.R),uDn:val(1),uPx:val(.002),uBd:val(this.bd)});
  this.m=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,vertexShader:VS,fragmentShader:FS,uniforms:this.u,side:THREE.DoubleSide});this.g=new THREE.Group();this.g.matrixAutoUpdate=false;this.pool=[];sc.add(this.g);this.fr=new THREE.Frustum();this.pm=new THREE.Matrix4();this.sp=new THREE.Sphere(new V3(),0);this.tr=[];this.dn=1;}
 cell(i){let m=this.pool[i];if(m)return m;m=this.pool[i]=new THREE.Mesh(this.G[0],this.m);m.frustumCulled=false;m.matrixAutoUpdate=false;const u=this.u.uCell.value,mt=this.m;m.onBeforeRender=()=>{u.set(m.ci,m.cj,m.S);mt.uniformsNeedUpdate=true;};this.g.add(m);return m;}
 // co rozchyla trawę: gracz i to, czego nie widać; ślad kładzie się i wolno wstaje
 press(dt,p,L){const B=this.bd;let n=0;const put=(x,z,r,w)=>{if(n<NB)B[n++].set(x,z,r,w);};if(p.y<.6)put(p.x,p.z,.62,.85);for(const q of L){put(q.x,q.z,q.r||.95,1);const T=this.tr;let l=T[T.length-1];if(!l||Math.hypot(l.x-q.x,l.z-q.z)>.8){T.push({x:q.x,z:q.z,a:1});if(T.length>5)T.shift();}}
  for(const q of this.tr)q.a-=dt*.16;this.tr=this.tr.filter(q=>q.a>0);for(let i=this.tr.length-1;i>=0&&n<NB;i--)put(this.tr[i].x,this.tr[i].z,.85,Math.min(.85,this.tr[i].a));for(;n<NB;n++)B[n].w=0;}
 draw(c,Z,h){let n=0;const on=Z&&Z.gm&&U.uR.value<90&&this.dn>.05;this.g.visible=!!on;if(on){const e=Z.gm;if(this.Z!==Z){this.Z=Z;this.u.uGm.value.set(e.b[0],e.b[1],1/(e.b[2]-e.b[0]),1/(e.b[3]-e.b[1]));this.u.tG.value=Z.gT.value;this.u.uGs.value.set(Z.J.sc[0],Z.J.sc[1]);const t=e.tr;this.u.uTr.value.set(t?t[0]:0,t?t[1]:1,t?t[2]:0,0);const w=Z.J.extra.find(q=>q[0]==='pond');this.u.uPo.value.set(w?w[1]:0,w?w[2]:0,w?w[3]:0,w?1:0);}
   this.u.uDn.value=this.dn;this.u.uPx.value=2*Math.tan(c.fov*Math.PI/360)/h;this.fr.setFromProjectionMatrix(this.pm.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse));const S=e.S,x=c.position.x,z=c.position.z,R=this.R,s=this.sp;s.radius=S*.78;
   for(let j=Math.floor((z-R)/S);j<=Math.floor((z+R)/S);j++)for(let i=Math.floor((x-R)/S);i<=Math.floor((x+R)/S);i++){if(!e.c.has(i*4096+j))continue;const dx=Math.max(0,Math.abs((i+.5)*S-x)-S/2),dz=Math.max(0,Math.abs((j+.5)*S-z)-S/2),d=Math.hypot(dx,dz);if(d>R)continue;s.center.set((i+.5)*S,.2,(j+.5)*S);if(!this.fr.intersectsSphere(s))continue;
    const k=Math.min(1,Math.max(.05,1.45*Math.exp(-d*.15)))*this.dn,m=this.cell(n++);let g=this.G[0];for(const q of this.G)if(q.k>=k)g=q;m.geometry=g;m.ci=i;m.cj=j;m.S=S;m.visible=true;m.renderOrder=d*.3;}}
  for(let i=n;i<this.pool.length;i++)this.pool[i].visible=false;this.n=n;}
}
// Liście spadające z drzew: każdy wiruje, siada na ziemi i znika. W świetle latarni nie istnieją.
const LV=/*glsl*/`precision highp float;precision highp sampler2D;
in vec4 ip;out vec3 vC;uniform sampler2D tG;uniform vec4 uGm;uniform vec2 uGs;uniform float uK;uniform vec4 uPo;
${HEAD}
float hh(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){gl_Position=vec4(2.,2.,2.,1.);vC=vec3(0.);if(ip.w>uK||uR>90.)return;const float S=26.,H=7.5;float T=8.+7.*ip.z,ph=uT/T+ip.x*9.+ip.y*5.,cy=floor(ph),f=fract(ph),a=min(1.,f*1.22),air=1.-step(1.,a);
 vec2 b=vec2(hh(ip.xy*91.+cy),hh(ip.yx*57.+cy*1.7))*S;float gu=smoothstep(.42,.78,textureLod(tNoise,b*.017-uT*vec2(.030,.013),0.).r);vec2 dr=vec2(sin(a*17.+ip.x*20.),cos(a*13.+ip.y*20.))*.55*(1.-a)+vec2(.88,.47)*a*(3.+2.5*ip.z);
 vec2 q=mod(b+dr-cameraPosition.xz+S*.5,S)-S*.5+cameraPosition.xz;vec2 e=(q-uGm.xy)*uGm.zw;if(e.x<.01||e.y<.01||e.x>.99||e.y>.99)return;vec3 g=textureLod(tG,e,0.).rgb;if(g.b<.04)return;
 float y=mix(H,uPo.w>0.&&distance(q,uPo.xy)<uPo.z+.9?-.262:.035,a);vec3 c0=vec3(q.x,y,q.y);float dF=9.;if(uR>0.){dF=field(c0);if(dF<0.)return;}
 float s=(.036+.030*ip.z)*smoothstep(0.,.08,f)*(1.-smoothstep(.93,1.,f)),t1=(1.-a)*(22.+20.*ip.x)+ip.y*6.,t2=(1.-a)*(15.+13.*ip.y)+ip.x*6.;t2*=air;
 vec3 u=vec3(cos(t1),0.,sin(t1)),v=vec3(-sin(t1),0.,cos(t1)),n=vec3(0.,1.,0.);{float c=cos(t2),d=sin(t2);vec3 v2=v*c+n*d;n=n*c-v*d;v=v2;}
 vec3 p=c0+(u*position.x*1.25+v*position.y*.72+n*abs(position.y)*.32)*s,V=normalize(cameraPosition-p);if(dot(n,V)<0.)n=-n;
 vec3 al=mix(mix(vec3(.25,.105,.030),vec3(.34,.20,.055),ip.z),vec3(.15,.075,.035),step(.6,ip.x)),L=g*g*vec3(1.,uGs);float m0=max(smoothstep(1.5,5.,y)*.20,L.y*.6);
 vec3 c=al*(uMoon*m0*(.25+.75*abs(dot(n,MD)))+uSky*max(L.z,.02)*.8+uAmb);vec3 l=uL-p;float d2=dot(l,l),q2=max(0.,1.-d2/(uLR*uLR));c+=al*uLC*q2*q2/(d2+.45)*.8;if(dF<1.6)c+=vec3(2.6,.74,.13)*exp(-dF*5.)*uEdge;
 vC=min(fogC(c,cameraPosition,p,uFogN),vec3(30.));gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`;
export function leaves(gr,n=90){const g=new THREE.InstancedBufferGeometry(),a=new Float32Array(n*4);for(let i=0;i<n;i++)a.set([Math.random(),Math.random(),Math.random(),(i+.5)/n],i*4);
 g.setAttribute('position',new THREE.BufferAttribute(new Float32Array([-1,0,0,1,0,0,-.05,1,0,-.05,-1,0]),3));g.setAttribute('ip',new THREE.InstancedBufferAttribute(a,4));g.setIndex([0,1,2,0,3,1]);g.instanceCount=n;
 const m=new THREE.Mesh(g,new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,vertexShader:LV,fragmentShader:FS,side:THREE.DoubleSide,uniforms:{...gr.u,uK:val(0)}}));m.frustumCulled=false;m.matrixAutoUpdate=false;m.k=m.material.uniforms.uK;return m;}
