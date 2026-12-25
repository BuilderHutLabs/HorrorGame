// Postacie: wczytywanie siatek z assets/c, stany pozy, szkielet
import * as THREE from 'three';
import {bin,charMat,blob} from './gl.js';
const V3=THREE.Vector3,B=THREE.BufferAttribute,CA=new Map();
export function loadChar(name){if(CA.has(name))return CA.get(name);const p=bin(`assets/c/${name}`).then(b=>{const dv=new DataView(b.buffer,b.byteOffset),jl=dv.getUint32(0,true),J=JSON.parse(new TextDecoder().decode(b.subarray(4,4+jl)));let o=4+jl;
 const r16=(A,st,k,n)=>{let c=0;const h=o+n;for(let i=0,j=k;i<n;i++,j+=st){c=c+b[o+i]+(b[h+i]<<8)&0xffff;A[j]=c;}o+=2*n;},r8=(A,st,k,n)=>{let c=0;for(let i=0,j=k;i<n;i++,j+=st){c=c+b[o+i]&255;A[j]=c;}o+=n;};J.g={};
 for(const m of J.m){const n=m.v,P=new Uint16Array(n*4),N=new Uint8Array(n*4),T=new Uint16Array(n*2),C=new Uint8Array(n*4),X=new Uint8Array(n*4);for(let k=0;k<3;k++)r16(P,4,k,n);for(let k=0;k<3;k++)r8(N,4,k,n);for(let k=0;k<2;k++)r16(T,2,k,n);for(let k=0;k<4;k++)r8(C,4,k,n);r8(X,4,0,n);r8(X,4,1,n);const g=new THREE.BufferGeometry();g.setAttribute('position',new B(P,4,true));g.setAttribute('normal',new B(new Int8Array(N.buffer),4,true));g.setAttribute('uv',new B(new Int16Array(T.buffer),2,true));g.setAttribute('aC',new B(C,4,true));g.setAttribute('aX',new B(X,4,true));
  if(m.sk){const Q=new Uint8Array(n*4),W=new Uint8Array(n*4);for(let k=0;k<4;k++)r8(Q,4,k,n);for(let k=0;k<4;k++)r8(W,4,k,n);g.setAttribute('aB',new B(Q,4,false));g.setAttribute('aW',new B(W,4,true));}
  const I=new Uint16Array(m.i);let mx=-1;for(let i=0;i<m.i;i++){const v=mx+1-(b[o+i]|b[o+m.i+i]<<8);I[i]=v;if(v>mx)mx=v;}o+=m.i*2;g.setIndex(new B(I,1));const lo=new V3(...m.lo),hi=new V3(...m.hi),c=lo.clone().add(hi).multiplyScalar(.5);g.boundingSphere=new THREE.Sphere(c,m.sk?2.2:c.distanceTo(hi)+.1);g.boundingBox=new THREE.Box3(lo,hi);J.g[m.n]={g,lo,sz:hi.clone().sub(lo),um:m.um,fp:m.fp};}
 J.raw=b.slice(o);return J;});CA.set(name,p);return p;}
const v=new V3();
export class Char{ // jedna postać w scenie
 constructor(J,era=2,pose){this.J=J;const sk=!!J.m[0].sk;const hand=J.name==='hand';this.m=charMat(era,sk,!hand,J.name==='turon');this.o=new THREE.Mesh();this.o.userData={ch:this.m,era};this.o.matrixAutoUpdate=true;if(!hand){this.o.layers.enable(3);this.sh=blob(era);this.o.add(this.sh);}this.pose(pose||J.m[0].n);this.vis=true;this.set(1);}
 pose(n){const g=this.J.g[n]||Object.values(this.J.g)[0];this.pn=n;this.o.geometry=g.g;const u=this.m.u;u.uLo.value.copy(g.lo);u.uSz.value.copy(g.sz);u.uUm.value.set(g.um,1);if(this.sh&&g.fp){const[x,z,a,b]=g.fp;this.sh.position.set(x,.012,z);this.sh.scale.set(a*1.55+.10,1,b*1.55+.10);}}
 at(x,y,z,ry,Z){this.o.position.set(x,y,z);this.o.rotation.y=ry;if(Z){this.Z=Z;this.m.zone(Z);this.light();}return this;}
 light(h=1.15){const p=this.o.position,P=this.m.u.uP.value;if(!this.Z)return;this.Z.probe(p.x,p.y+h,p.z,P);const x=P[2].z-P[3].z,y=P[0].z-P[1].z,z=P[4].z-P[5].z,l=Math.hypot(x,y,z),s=P.reduce((a,q)=>a+q.z,1e-6);this.m.u.uKd.value.set(x/(l+1e-6),y/(l+1e-6),z/(l+1e-6),Math.min(.85,l/s*3.2));}
 set(vr){const m=this.m.mats[vr];this.o.visible=this.vis&&!!m&&this.m.u.uDis.value<1&&(vr||this.m.era!==2||this.m.u.uSha.value.x>.004);if(m)this.o.material=m;if(this.sh)this.sh.visible=this.m.u.uDis.value<.35;}
}

// ---------- postać ze szkieletem i klipami ruchu ----------
const M4=THREE.Matrix4,cl=(x,a,b)=>x<a?a:x>b?b:x;
export class Actor extends Char{
 constructor(J,era=3){super(J,era,'a');this.nb=J.nb;const r=J.raw;this.D=new Int16Array(r.buffer.slice(r.byteOffset,r.byteOffset+J.bin));this.X=new Float32Array(J.nb*7);this.Y=new Float32Array(J.nb*7);this.c=null;this.p=null;this.w=1;this.tilt=0;this.rate=1;}
 play(n,f=.35,rate=1){this.rate=rate;if(this.c&&this.c.n===n)return this;const k=this.J.clips[n];if(!k)return this;this.p=this.c;this.c={n,t:0,k};this.w=this.p?0:1;this.f=f||.001;return this;}
 smp(c,o){const k=c.k,x=c.t*k.fps,i=Math.floor(x)%k.f,j=(i+1)%k.f,f=x-Math.floor(x),D=this.D,s=this.nb*7,a=k.o/2+i*s,b=k.o/2+j*s;for(let n=0;n<this.nb;n++){const e=n*7;let d=0;for(let q=0;q<4;q++)d+=D[a+e+q]*D[b+e+q];const g=d<0?-f:f;for(let q=0;q<4;q++)o[e+q]=(D[a+e+q]*(1-f)+D[b+e+q]*g)/32767;for(let q=4;q<7;q++)o[e+q]=(D[a+e+q]*(1-f)+D[b+e+q]*f)/8000;}}
 up(dt){if(!this.c)return;this.c.t+=dt*this.rate;const X=this.X,Y=this.Y;this.smp(this.c,X);if(this.p){this.w=Math.min(1,this.w+dt/this.f);this.p.t+=dt;if(this.w>=1)this.p=null;else{this.smp(this.p,Y);const w=this.w*this.w*(3-2*this.w);for(let n=0;n<this.nb;n++){const e=n*7;let d=0;for(let q=0;q<4;q++)d+=X[e+q]*Y[e+q];const g=d<0?-1:1;for(let q=0;q<4;q++)X[e+q]=X[e+q]*w*g+Y[e+q]*(1-w);for(let q=4;q<7;q++)X[e+q]=X[e+q]*w+Y[e+q]*(1-w);}}}
  const B=this.m.u.uBn.value;for(let n=0;n<this.nb;n++){const e=n*7;let x=X[e],y=X[e+1],z=X[e+2],w=X[e+3];const l=1/Math.hypot(x,y,z,w);x*=l;y*=l;z*=l;w*=l;B[n].set(1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),X[e+4],2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),X[e+5],2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y),X[e+6],0,0,0,1);}}
 bone(n,v3){return v3.applyMatrix4(this.m.u.uBn.value[n]).applyMatrix4(this.o.matrixWorld);}
}
// ---------- Turoń: ruch liczony w biegu ----------
const E=new THREE.Euler(),qa=new THREE.Quaternion(),ta=new M4(),tb=new M4();
export class Turon extends Char{
 constructor(J,era=2){super(J,era,'a');this.pv=J.pv.map(p=>new V3(...p));this.ph=0;this.sp=0;this.jaw=0;this.jv=0;this.yaw=0;this.pit=0;this.rol=0;this.rear=0;this.t=0;this.low=0;this.ty=0;this.tp=0;this.m.u.uSw.value.x=.05;this.rr=0;this.jh=0;this.hn=0;this.hu=0;this.rl=0;this.tw=[0,0,0];this.tg=[0,0,0];this.tn=1.5;this.tq=0;}
 bn(i,par,x,y,z,tx=0,ty=0,tz=0){const p=this.pv[i],B=this.m.u.uBn.value;E.set(x,y,z,'YXZ');qa.setFromEuler(E);ta.makeRotationFromQuaternion(qa);tb.makeTranslation(-p.x,-p.y,-p.z);ta.multiply(tb);tb.makeTranslation(p.x+tx,p.y+ty,p.z+tz);ta.premultiply(tb);if(par>=0)ta.premultiply(B[par]);B[i].copy(ta);}
 snap(){this.jv=1;}
 // nagłe szarpnięcie łbem w stronę a
 jerk(a){this.tg=[cl(a,-1.1,1.1)*.8,-.1,(Math.random()-.5)*.5];this.tq=1;this.tn=.45;}
 up(dt,speed=0){this.t+=dt;const t=this.t;this.sp+=(speed-this.sp)*Math.min(1,dt*6);const s=this.sp,a=cl(s/2.2,0,1);this.ph+=dt*(1.2+s*2.5)*(s>.03?1:.0);const ph=this.ph,S=Math.sin,C=Math.cos;if(this.jv>0){this.jv-=dt*2.6;}
  // za szybkie, urywane ruchy głowy: chwilę wisi krzywo i wraca
  if((this.tn-=dt)<0){const r=Math.random;if(this.tq){this.tq=0;this.tg=[0,0,0];this.tn=.6+r()*(this.hn?.9:3.2);}else{this.tq=1;this.tg=[(r()-.5)*.9,(r()-.6)*.34,(r()-.5)*1.05];this.tn=.09+r()*.34;}}
  const tw=this.tw,tk=Math.min(1,dt*(this.tq?26:9));for(let i=0;i<3;i++)tw[i]+=(this.tg[i]-tw[i])*tk;this.rear+=(this.rr-this.rear)*Math.min(1,dt*8.5);this.hu+=(this.hn-this.hu)*Math.min(1,dt*5);const hu=this.hu;this.rol+=(this.rl-this.rol)*Math.min(1,dt*10);
  const j=this.jh>0?this.jh:this.jv>0?(this.jv>.28?cl((1-this.jv)*2.2,0,1)*.62:cl((this.jv-.16)/.12,0,1)*.62):.05+.04*S(t*1.7);this.jaw+=(j-this.jaw)*Math.min(1,dt*30);
  this.yaw+=(this.ty-this.yaw)*Math.min(1,dt*3.5);this.pit+=(this.tp-this.pit)*Math.min(1,dt*3.5);const R=this.rear,br=S(t*1.25)*.018;
  this.lw=(this.lw||0)+(this.low-(this.lw||0))*Math.min(1,dt*2.2);this.bn(0,-1,-.62*R+.05*a*S(ph*2)+.10*this.lw+.05*a+.17*hu,.07*a*S(ph),.085*a*S(ph)+.02*S(t*.8),0,.045*a*Math.abs(S(ph))+br*.5+.12*R-this.lw-.05*hu,-.1*R);this.bn(1,0,.25*R+br-.08*hu,this.yaw*.45+tw[0]*.35,tw[2]*.2);this.bn(2,1,this.pit+tw[1]+.35*R-.14*hu+.07*a*S(ph*2+.6)+.03*S(t*.9),this.yaw*.55+tw[0]*.65,this.rol+tw[2]*.8+.10*S(t*.7)*(1-a)+.11*a*S(ph));this.bn(3,2,this.jaw,0,0);
  for(const g of[1,-1]){const o=g>0?0:Math.PI,k=g>0?4:6,q=g>0?8:10,u=S(ph+o),lift=Math.max(0,C(ph+o));this.bn(k,0,-.42*a*u-1.15*R,0,g*(.05*a+.45*R));this.bn(k+1,k,.30*a*u-.55*a*lift+.2*R,0,0);this.bn(q,0,.45*a*u+.62*R,0,0);this.bn(q+1,q,-.2*a*u+.65*a*Math.max(0,-C(ph+o))-.1*R,0,0);}
  this.m.u.uSw.value.x=.022+.05*a;}
}
