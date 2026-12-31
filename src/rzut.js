// Kieliszki: można je zabrać i rzucić, a brzęk tłuczonego szkła odciąga Turonia
import * as THREE from 'three';
import {S} from './audio.js';
import {ui,touch,inp,store} from './ui.js';
import {ZIMNY} from './blysk.js';
const H=Math.hypot,rnd=Math.random,MAX=3,NB=26;
export function rzut(X){const {G,W,p}=X,L=[],B=[];let n=0;
 const set=v=>{n=Math.max(0,Math.min(MAX,v));G.f.szk=n;ui.glass(n);};
 const q={get n(){return n;},set,clean(){for(const k of L)W.kill(k.g);L.length=0;for(const b of B)gone(b);B.length=0;set(G.f.szk||0);}};
 const zdejm=u=>{G.off(u);X.drop(u.g);X.blysk.rm(u.b);};
 // kieliszek, który stoi i czeka
 q.put=(x,y,z,s=1)=>{const g=X.prop('kiel',x,y,z,rnd()*6,0,0,s),u=G.on('Weź kieliszek',x,y+.08,z,1.85,()=>{if(n>=MAX){ui.tip('Trzy to już dużo.',2.5);return;}zdejm(u);u.wz=1;u.cb0?.();S.play('kieliszki',{vol:.35,rate:1.5,wet:.2});set(n+1);if(!store.get('rzut')){store.set('rzut',1);ui.tip(touch?'Kieliszek można rzucić.':'Q: rzut kieliszkiem.',4);}},{cos:.5});u.g=g;u.b=X.blysk.add(x,y+.150*s,z,{c:ZIMNY,r:9.5});X.zap(()=>zdejm(u));return u;};
 // iskry szkła
 const gone=b=>{G.sc.remove(b.m);const i=G.fxs.indexOf(b.m);if(i>=0)G.fxs.splice(i,1);b.m.geometry.dispose();b.m.material.dispose();};
 const burst=(x,y,z,vx,vz)=>{const P=new Float32Array(NB*3),V=[];for(let i=0;i<NB;i++){P.set([x,y+.03,z],i*3);const a=rnd()*6.28,r=.4+rnd()*2.1;V.push([Math.sin(a)*r+vx*.16,.6+rnd()*2.4,Math.cos(a)*r+vz*.16]);}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(P,3));const m=new THREE.Points(g,new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{k:{value:1},h:{value:G.post.h}},vertexShader:'uniform float h;out float vS;void main(){vec4 v=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*v;vS=fract(sin(float(gl_VertexID)*78.2)*43758.5);gl_PointSize=clamp(h*.0085*(.5+vS)/max(.3,-v.z),1.5,9.);}',fragmentShader:'precision highp float;in float vS;uniform float k;out vec4 o;void main(){vec2 q=gl_PointCoord*2.-1.;float d=abs(q.x*.8+q.y*.5)+abs(q.y*.7-q.x*.3);if(d>.9)discard;o=vec4(vec3(.16,.22,.30)*(.4+vS)*k,1.);}'}));m.frustumCulled=false;G.sc.add(m);G.fxs.push(m);B.push({m,V,t:0,y});
  for(let i=0;i<3;i++)X.prop('odl',x+(rnd()-.5)*.5,y+.004,z+(rnd()-.5)*.5,rnd()*6,-Math.PI/2,0,.7+rnd()*.7);};
 const lec=()=>{const c=G.cam.matrixWorld.elements,d=[-c[8],-c[9],-c[10]],r=[c[0],c[1],c[2]],o=G.cam.position,g=W.item('kiel');g.zone(W.Z[W.cur]);L.push({g,x:o.x+r[0]*.16+d[0]*.3,y:o.y-.10+d[1]*.3,z:o.z+r[2]*.16+d[2]*.3,vx:d[0]*8.6+p.vx*.5,vy:d[1]*8.6+2.5,vz:d[2]*8.6+p.vz*.5,t:0});S.play('silk',{vol:.5,rate:1.5});set(n-1);};
 q.tick=dt=>{if(inp.toss&&!G.hid?.tyl&&!G.dr2){inp.toss=false;if(n>0&&!G.hid&&!G.dead&&!G.camF&&!(G.lockMove>0)&&!G.loading&&!G.falling)lec();}
  for(let i=L.length-1;i>=0;i--){const k=L[i];k.t+=dt;let hit=0;for(let s=0;s<4&&!hit;s++){const e=dt/4;k.vy-=9.8*e;const x=k.x+k.vx*e,y=k.y+k.vy*e,z=k.z+k.vz*e,ph=H(x-p.x,z-p.z)<G.lamp.r&&G.lamp.r>1||G.full?2:1;if(W.blocked(x,z,y-.5,.05,ph)){hit=1;}else{const f=W.ground(x,z,y+.25,ph,.1);k.x=x;k.y=y;k.z=z;if(f>-50&&y<=f+.03){k.y=f;hit=2;}}}
   k.g.position.set(k.x,k.y,k.z);k.g.rotation.set(k.t*9,k.t*4,0,'YXZ');if(hit||k.t>4||k.y<-9){W.kill(k.g);L.splice(i,1);if(!hit)continue;const f=W.ground(k.x,k.z,k.y+.2,1,.3);S.at('szklo',{x:k.x,y:k.y+.1,z:k.z},{vol:1.5,ref:4,occ:0,wet:1.1});burst(k.x,hit===2?k.y:k.y,k.z,hit===1?-k.vx:k.vx,hit===1?-k.vz:k.vz);if(!G.noise(k.x,k.z,16,'rzut',k.y))G.nz=0;}}
  for(let i=B.length-1;i>=0;i--){const b=B[i],P=b.m.geometry.attributes.position,a=P.array;b.t+=dt;for(let j=0;j<NB;j++){const v=b.V[j];v[1]-=8*dt;for(let c=0;c<3;c++)a[j*3+c]+=v[c]*dt;const f=W.ground(a[j*3],a[j*3+2],a[j*3+1]+.3,1,.1);if(f>-50&&a[j*3+1]<f+.01){a[j*3+1]=f+.01;v[0]*=.4;v[2]*=.4;v[1]=Math.abs(v[1])*.28;}}P.needsUpdate=true;b.m.material.uniforms.k.value=Math.max(0,1-b.t/1.5);if(b.t>1.5){gone(b);B.splice(i,1);}}};
 return q;}
