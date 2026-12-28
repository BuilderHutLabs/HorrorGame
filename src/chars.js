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
// ---------- gość: jeden szkielet, pozy zapisane jako kierunki kości ----------
const KD=['LS','LA','LF','LH','LG','RS','RA','RF','RH','RG','LL','LK','LT','RL','RK','RT'],KB=[6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21],NP=12+KD.length*4,RB=22;
// oczy na masce względem środka oczu: x, y, głębokość; w ciemności coś się w nich odbija
const OCZY={stork:[.040,.006,.070],goat:[.053,.012,.071],bear:[.046,.028,.097],crow:[.043,.010,.065],moon:[.046,.006,.058],cat:[.041,.012,.073],fox:[.044,.010,.071],owl:[.047,.010,.092],swan:[.040,.008,.046],butterfly:[.034,.003,.032],death:[.035,.000,.026],peacock:[.0335,0,.038],dom1:[.0335,0,.038],dom2:[.0335,0,.038]};
const SUK=new Set(['crow','moon','owl','peacock','swan','butterfly','death','vol1','vol3','dom1']);
// pozy w ciemności: c* – stoi pokrzywiony, r* – sięga
const CIEMNE={
 c0:{sp:[.46,.06,.15],nk:[.02,0,.14],hd:[-.26,0,.60],LS:[.96,.26,.06],LA:[.24,-.94,.24],LF:[.02,-.78,.62],LH:[-.10,-.95,.28],LG:[-.05,-.99,-.15],RA:[-.24,-.97,.04],RF:[-.06,-.99,.10],RH:[.04,-.99,.10],RG:[0,-.96,.26]},
 c1:{sp:[.20,-.04,-.26],nk:[.06,0,-.30],hd:[.10,0,-.70],LA:[.16,-.98,.05],LF:[.05,-.99,.08],LH:[.02,-.99,.12],LG:[0,-.94,.32],RS:[-.94,.33,.05],RA:[-.42,-.88,-.20],RF:[-.10,-.60,.79],RH:[.20,-.90,.40],RG:[.10,-.96,-.25]},
 c2:{sp:[.62,0,-.05],nk:[-.10,0,-.10],hd:[-.42,0,-.34],LS:[.93,.36,.10],LA:[.40,-.90,.18],LF:[-.12,-.95,.28],LH:[-.05,-.90,.42],LG:[0,-.99,.05],RS:[-.93,.36,.10],RA:[-.40,-.90,.18],RF:[.12,-.95,.28],RH:[.05,-.90,.42],RG:[0,-.99,.05]},
 r0:{sp:[.40,-.12,.06],nk:[-.04,0,.10],hd:[-.26,0,.52],LS:[.94,.24,.24],LA:[.24,.02,.97],LF:[-.04,.20,.98],LH:[-.06,-.20,.98],LG:[-.02,-.86,.50],RS:[-.95,.20,.22],RA:[-.36,-.46,.81],RF:[.06,.10,.99],RH:[.04,-.34,.94],RG:[.02,-.90,.42]},
 r1:{sp:[.50,.14,-.06],nk:[-.04,0,-.10],hd:[-.34,0,-.58],LS:[.95,.20,.22],LA:[.40,-.40,.82],LF:[-.10,.24,.96],LH:[-.10,-.26,.96],LG:[-.04,-.88,.46],RS:[-.94,.26,.24],RA:[-.22,.06,.97],RF:[.04,.28,.96],RH:[.06,-.18,.98],RG:[.02,-.86,.50]}};
const wek=P=>{const X=new Float32Array(NP),f=(k,o)=>{const v=P[k];if(v)for(let i=0;i<3;i++)X[o+i]=v[i];};f('sp',0);f('nk',3);f('hd',6);f('t',9);KD.forEach((k,i)=>{const v=P[k];if(v){const l=Math.hypot(...v)||1;for(let j=0;j<3;j++)X[12+i*4+j]=v[j]/l;X[15+i*4]=1;}});return X;};
const CW={};for(const k in CIEMNE)CW[k]=wek(CIEMNE[k]);
const eg=new THREE.Euler(),qe=new THREE.Quaternion(),qm=new THREE.Quaternion(),va=new V3(),vb=new V3(),QS=Array.from({length:RB},()=>new THREE.Quaternion()),TS=Array.from({length:RB},()=>new V3()),SC=new Float32Array(RB);
// długie szyje, przedramiona i palce: przy pełnej ciemności
const WYD=new Float32Array(RB);WYD[4]=.34;WYD[8]=WYD[13]=.13;WYD[9]=WYD[14]=.20;WYD[10]=WYD[15]=.62;
const EV='in float s;uniform float pxH,k;out float vA;void main(){vec4 v=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*v;float q=.0135*pxH*projectionMatrix[1][1]*.5/max(.2,-v.z);gl_PointSize=clamp(q*2.,4.,40.);vA=s*k*min(1.,q*.4+.45);}',EF='precision highp float;in float vA;out vec4 o;void main(){vec2 p=gl_PointCoord*2.-1.;float r=dot(p,p);if(r>1.)discard;float a=exp(-r*13.)*1.5+.10*exp(-r*3.)*(1.-r);o=vec4(vec3(.86,.93,1.)*a*vA,1.);}';
export class Guest extends Char{
 constructor(J,era=2,pose){super(J,era,pose);const R=J.rig;if(!J.rg){J.rg={h:R.h.map(p=>new V3(...p)),d:R.d.map(p=>new V3(...p)),P:{}};for(const k in J.poses)J.rg.P[k]=wek(J.poses[k]);}this.rg=J.rg;this.par=R.p;const n=J.name.replace(/2$/,''),e=OCZY[J.name]||[.0335,0,.037],E=R.e[0],s=R.s,z=Math.random();this.oe=[1,-1].map(g=>new V3(g*e[0]*s,E[1]+e[1]*s,E[2]+e[2]*s));const u=this.m.u;if(u.uOk){u.uOk.value.set(e[0]*s,E[1]+e[1]*s,E[2],s);u.uZ.value=z;}
  this.X=new Float32Array(NP);this.Y=null;this.dk=0;this.suk=SUK.has(J.name);this.v=(z*3|0)%3;this.wr=z>.5?1:0;this.L=[0,0,0];this.lk=[0,0,0];this.tr=[0,0,0];this.nt=0;this.sz=0;this.tz=2+Math.random()*4;this.fz=0;this.go=0;this.kl=1;this.pn=null;this.pose(pose||'a');}
 // od razu: tak stoją w świetle
 pose(n){super.pose('a');if(!this.rg)return;this.pn=n;this.dk=0;this.L.fill(0);this.X.set(CW[n]||this.rg.P[n]||this.rg.P.a);if(CW[n])this.dk=1;this.licz();if(this.oc)this.oc.visible=false;}
 // siedzi przy stole: uda w przód, dłonie na obrusie; v: odmiana ułożenia, h: wysokość siedziska
 siad(v=0,h=.46){if(!this.rg)return;this.pose('a');const X=this.X,k=(i,x,y,z)=>{const q=12+i*4,l=Math.hypot(x,y,z);X[q]=x/l;X[q+1]=y/l;X[q+2]=z/l;X[q+3]=1;};X[9]=0;X[10]=h-.93;X[11]=-.02;X[0]=.05+.04*(v%3);X[1]=.05*Math.sin(v*2.1);X[2]=.03*Math.sin(v*3.7);X[6]=.03;
  for(const[o,s]of[[0,1],[5,-1]]){const w=Math.sin(v*1.7+o),a=.34+.06*w;k(o+1,s*.22,-.86,a);k(o+2,-s*(.30+.12*w),-.02,.95);k(o+3,-s*.35,-.10,.93);}
  k(10,.13,-.10,.98);k(11,.02,-1,.05+.05*Math.sin(v));k(13,-.13,-.10,.98);k(14,-.02,-1,.05);this.sied=1;this.licz();}
 licz(){const X=this.X,{h,d}=this.rg,B=this.m.u.uBn.value,par=this.par,L=this.L,dk=this.dk;for(let i=0;i<RB;i++){const p=par[i],q=QS[i],T=TS[i];SC[i]=WYD[i]*dk;if(p<0){q.identity();T.set(h[0].x+X[9],h[0].y+X[10],h[0].z+X[11]);}else{q.copy(QS[p]);va.copy(h[i]).sub(h[p]);if(SC[p])va.addScaledVector(d[p],SC[p]*va.dot(d[p]));T.copy(va.applyQuaternion(QS[p])).add(TS[p]);}
   let o=-1,f=1;if(i>0&&i<4){o=0;f=1/3;}else if(i===4)o=3;else if(i===5)o=6;if(o>=0){eg.set(X[o]*f,X[o+1]*f,X[o+2]*f,'YXZ');q.multiply(qe.setFromEuler(eg));if(i>3&&(L[0]||L[1]||L[2])){const w=i===4?.35:.65;eg.set(L[1]*w,L[0]*w,L[2]*w,'YXZ');q.premultiply(qe.setFromEuler(eg));if(i===5)q.normalize();}}
   if(i>5){const k=12+(i-6)*4,w=X[k+3];if(w>.001){va.copy(d[i]).applyQuaternion(q);vb.set(X[k],X[k+1],X[k+2]).multiplyScalar(w).addScaledVector(va,1-w);if(vb.lengthSq()>1e-5)q.premultiply(qm.setFromUnitVectors(va.normalize(),vb.normalize()));}}
   const M=B[i],s=SC[i];M.makeRotationFromQuaternion(q);const e=M.elements;if(s){const a=d[i],x=a.x,y=a.y,z=a.z;for(let r=0;r<3;r++){const m0=e[r],m1=e[4+r],m2=e[8+r],g=(m0*x+m1*y+m2*z)*s;e[r]=m0+g*x;e[4+r]=m1+g*y;e[8+r]=m2+g*z;}}const H_=h[i];e[12]=T.x-(e[0]*H_.x+e[4]*H_.y+e[8]*H_.z);e[13]=T.y-(e[1]*H_.x+e[5]*H_.y+e[9]*H_.z);e[14]=T.z-(e[2]*H_.x+e[6]*H_.y+e[10]*H_.z);}
  if(this.oc&&this.oc.visible){const a=this.oc.geometry.attributes.position;for(let i=0;i<2;i++){va.copy(this.oe[i]).applyMatrix4(B[5]);a.setXYZ(i,va.x,va.y,va.z);}a.needsUpdate=true;}}
 // po ciemku: ruch urywany, jak na starym filmie. ya, pt – gdzie jest twarz gracza względem ciała; w – 0 stoi, 1 sięga; s – ile przeszedł
 up(dt,ya,pt,w,s,calm){this.kl=0;this.nt-=dt;this.fz+=s;this.tz-=dt;if(this.nt>0)return 0;this.kl=1;let zd=0;const r=Math.random;if(this.sz>0){this.sz--;this.nt=.034+r()*.03;}else{this.nt=(calm?.13:.085)+r()*.055;if(this.tz<0){this.tz=(w>.5?1.6:3.2)+r()*(calm?9:5);this.sz=calm?0:4+(r()*5|0);this.nt=.03;zd=1;}}
  const C=CW['c'+this.v],R=CW['r'+this.wr],X=this.X,k=this.dk<.5?.38:.5;this.dk+=(1-this.dk)*.34;const S=Math.sin,g=this.fz*4.6,a=S(g),st=this.go=this.go*.6+(s>0?.4:0);for(let i=0;i<NP;i++)X[i]+=(C[i]+(R[i]-C[i])*w-X[i])*k;
  if(!this.suk){const j=(o,x,y,z)=>{const q=12+(o)*4;X[q]=x;X[q+1]=y;X[q+2]=z;X[q+3]=1;};const l=a*.40*st,m=-a*.22*st,b=Math.max(0,Math.cos(g))*.75*st;j(10,.07,-1,l);j(11,.02,-1,l-b);j(13,-.12,-1,m);j(14,-.03,-1,m-.10);}
  X[10]=-.035-.02*Math.abs(a)*st;X[2]+=a*.07*st;
  const t=this.tr,z=this.sz>0;for(let i=0;i<3;i++)t[i]=z?(r()-.5)*[1.3,.5,1.5][i]:t[i]*.35+(r()-.5)*.03;const q=this.lk,e=[cl(ya,-1.45,1.45),cl(pt,-.6,.6),0],kq=this.dk<.4?.2:.62;for(let i=0;i<3;i++){q[i]+=(e[i]-q[i])*kq;this.L[i]=q[i]+t[i];}this.licz();return zd;}
 set(vr){super.set(vr);if(vr<2&&this.oc&&this.oc.visible&&this.vis&&this.m.mats[vr])this.o.visible=true;}
 // oczy: dwa blade odbicia, widać je z daleka, zanim widać resztę
 oczy(k,px){let o=this.oc;if(!o){if(k<.01)return;const G=new THREE.BufferGeometry();G.setAttribute('position',new B(new Float32Array(6),3));G.setAttribute('s',new B(new Float32Array([1,.86]),1));G.boundingSphere=new THREE.Sphere(new V3(0,1.6,0),1.5);o=this.oc=new THREE.Points(G,new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{pxH:px,k:{value:0}},vertexShader:EV,fragmentShader:EF}));o.renderOrder=6;this.o.add(o);}o.material.uniforms.k.value=k;const v=k>.01;if(v&&!o.visible||!o.jest){o.visible=v;o.jest=1;this.licz();}o.visible=v;}
}
// goście mają szkielet; tańczące pary i dłoń z latarnią są ze stałej siatki
export const mkChar=(J,era,pose)=>J.rig?new Guest(J,era,pose):new Char(J,era,pose);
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
