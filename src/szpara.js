// Widok z kryjówki: skrzydła szafy, prześcieradła, krata konfesjonału, zasłona, żywopłot, obrus albo sam blat stołu.
// Stoją w świecie przed oczami i nie obracają się razem z głową, więc przez szparę widać to samo pod każdym kątem.
import * as THREE from 'three';
import {U} from './gl.js';
const cl=(x,a,b)=>x<a?a:x>b?b:x;
// k: rodzaj, d: odległość od oczu, th: grubość, g: połowa szpary [ekran poziomy, pionowy], yl: jak daleko obraca się głowa, l: ile się wychyla
const ROD={szafa:{k:0,d:.15,th:.026,g:[.042,.025],yl:[.30,.14],l:[.020,.012]},pranie:{k:1,d:.17,th:.004,g:[.050,.030],yl:[.30,.14],l:[.022,.014]},'konfesjonał':{k:2,d:.17,th:.013,g:[0,0],yl:[.42,.36],l:[.03,.02]},zaslona:{k:3,d:.17,th:.010,g:[.046,.028],yl:[.30,.14],l:[.022,.014]},zywoplot:{k:4,d:.20,th:.05,g:[.075,.05],yl:[.34,.16],l:[.03,.018]},obrus:{k:5,d:.20,th:.002,g:[.03,.03],yl:[.60,.50],l:[.03,.02]},blat:{k:6,d:.20,th:.030,g:[.03,.03],yl:[1.05,.95],l:[.05,.04]}};
const VS='out vec2 vP;out vec3 vK,vW;void main(){vP=position.xy;vK=(inverse(modelMatrix)*vec4(cameraPosition,1.)).xyz;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}';
const FS=k=>`precision highp float;in vec2 vP;in vec3 vK,vW;out vec4 o;uniform sampler2D tNoise;uniform float uT,uR,uG,uTh,uOp;uniform vec3 uC,uO,uW;uniform vec4 uE;
float tn(vec2 p){return texture(tNoise,p).r;}
#define KIND ${k}
#if KIND==4
// liście: dwie warstwy losowo obróconych blaszek, które rosną tylko poza otworem
vec4 gI;float ot(vec2 p){return length(p/vec2(uG*1.45,uG*1.10)+.16*vec2(sin(p.y*41.+1.),sin(p.x*37.)));}
float war(vec2 p,float s,float o){float m=-1.;vec2 g=floor(p/s);for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){vec2 k=g+vec2(i,j);vec4 h=fract(sin(dot(k,vec2(127.1,311.7))+o+vec4(0.,1.7,3.1,5.3))*43758.5453);vec2 c=(k+.5+(h.xy-.5)*.95)*s;if(ot(c)<1.12+.30*(h.z-.5))continue;float a=h.w*6.2832,x=cos(a),y=sin(a);vec2 q=mat2(x,-y,y,x)*(p-c)/s;float d=(.80-length(vec2(q.x*.92,q.y*(1.9+.8*q.x))))*s*.62;if(d>m){m=d;gI=vec4(q,h.z,1.-o*.05);}}return m;}
#endif
// odległość od krawędzi: dodatnia w materiale, ujemna w otworze
float sz(vec2 p){
#if KIND==0
 return abs(p.x-.0020*sin(p.y*9.+1.)-.0012*sin(p.y*27.))-uG*(1.+.07*sin(p.y*2.3+.5))+.0016*(tn(vec2(p.y*.9,.3))-.5);
#elif KIND==1
 float x=p.x-.012*sin(p.y*3.1+uT*.23)-.005*sin(p.y*9.+1.);return abs(x)-uG*(1.+.35*sin(p.y*2.1+.8));
#elif KIND==2
 vec2 q=vec2(p.x+p.y,p.x-p.y)/.052,f=abs(fract(q)-.5);return(max(f.x,f.y)-.335)*.037;
#elif KIND==3
 float x=p.x-.010*sin(p.y*2.3+uT*.17)-.004*sin(p.y*8.);return abs(x)-uG*(1.-.30*smoothstep(-.1,.35,p.y));
#elif KIND==4
 float w0=war(p,.062,3.);vec4 k=gI;float w1=war(p,.040,9.);if(w0>w1+.004)gI=k;return max(max(w0,w1),(ot(p)-1.75)*.02);
#elif KIND==6
 return p.y-.052-.0010*sin(p.x*23.);
#else
 float e=-.012+.010*abs(sin(p.x*31.))+.006*sin(p.x*5.);return p.y-e;
#endif
}
void main(){vec2 a=vP,b=vK.xy+(vP-vK.xy)*((vK.z+uTh)/vK.z);float db=sz(b),da=sz(a),w=max(fwidth(da),.0003)+${[.0007,.0022,.0006,.0022,.0014,.0012,.0014][k]};float ia=smoothstep(-w,w,da),ib=smoothstep(-w,w,db);if(max(ia,ib)<.004)discard;
 float in_=step(distance(vW,uC),uR);vec3 L=mix(uO,uW,in_),E=vec3(1.,.30,.05)*uE.w/(.02+dot(vW-uE.xyz,vW-uE.xyz));vec3 c,s;
#if KIND==0
 float gr=tn(vec2(a.x*2.9+.05*tn(a*.7),a.y*.13))*.62+tn(vec2(a.x*11.,a.y*.42))*.38,pl=abs(fract(a.x/.118+.5)-.5)*.118;vec3 wd=mix(vec3(.030,.016,.009),vec3(.120,.070,.038),smoothstep(.22,.78,gr))*(.35+.65*smoothstep(.0,.0045,pl));
 c=wd*(L*(.05+.62*exp(-max(da,0.)*46.))+E*.10*exp(-max(da,0.)*30.));float f=clamp(-da/max(db-da,1e-4),0.,1.);s=mix(vec3(.10,.058,.030),vec3(.20,.125,.070),tn(vec2(b.y*3.,f*.2+.4)))*(L*(.35+1.5*f*f)+E*(.15+.5*f));s*=.55+.45*tn(b*6.);
#elif KIND==1
 float fo=.5+.5*sin(a.x*46.+2.4*sin(a.y*1.9)+3.*tn(a*.4));c=vec3(.62,.68,.78)*(.20+.80*fo)*(L*(.30+.55*exp(-max(da,0.)*22.))+E*.35)*(.75+.5*tn(a*1.9));s=vec3(.7,.75,.85)*(L*.9+E*.4);
#elif KIND==2
 c=mix(vec3(.022,.012,.007),vec3(.07,.04,.022),tn(a*vec2(1.4,2.2)))*(L*(.10+.5*exp(-max(da,0.)*160.))+E*.16);s=vec3(.12,.07,.035)*(L*1.2+E*.4);
#elif KIND==3
 float fo=.5+.5*sin(a.x*64.+1.6*sin(a.y*1.3)+4.*tn(a*vec2(.5,.1)));c=vec3(.20,.018,.016)*(.12+.88*fo*fo)*(L*(.14+.62*exp(-max(da,0.)*30.))+E*.22);s=vec3(.32,.05,.03)*(L*.8+E*.4);
#elif KIND==4
 {float o=ot(a),bl=exp(-max(o-1.,0.)*1.5),ve=1.-smoothstep(.0,.055,abs(gI.y+.12*gI.x*gI.x));vec3 zi=mix(vec3(.020,.034,.012),vec3(.052,.050,.018),gI.z*gI.z);c=zi*(.35+.8*gI.z+.55*ve)*(.55+.45*smoothstep(0.,.006,da))*(L*(.035+.40*bl)+E*(.10+.35*bl));s=vec3(.016,.022,.010)*(L*(.05+.16*bl)+E*.25);}
#elif KIND==6
 {float gr=tn(vec2(a.x*.35,a.y*6.));c=mix(vec3(.020,.012,.007),vec3(.085,.052,.030),smoothstep(.25,.8,gr))*(L*(.04+.40*exp(-max(da,0.)*34.))+E*.10);s=mix(vec3(.05,.03,.017),vec3(.11,.068,.038),gr)*(L*.55+E*.3);}
#else
 vec2 q=vec2(a.x*40.,a.y*46.);float la=smoothstep(.16,.24,length(fract(q)-.5));la=mix(la,1.,smoothstep(.055,.075,a.y));ia*=mix(1.,la,.85);ib=ia;c=vec3(.55,.52,.46)*(.45+.55*sin(a.x*33.+2.*sin(a.y*3.))*.5+.25)*(L*.42+E*.25);s=c;
#endif
 c=mix(s,c,ia);o=vec4(max(c,0.),max(ia,ib)*uOp);}`;
export function szpara(G){const M={},P=Array.from({length:6},()=>new THREE.Vector3()),q={h:null,R:null,m:null,k:0,op:0,ow:0};
 const mat=k=>M[k]||(M[k]=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthTest:false,depthWrite:false,vertexShader:VS,fragmentShader:FS(k),uniforms:{uT:U.uT,tNoise:U.tNoise,uR:U.uR,uC:U.uC,uG:{value:.04},uTh:{value:.02},uOp:{value:0},uO:{value:new THREE.Vector3()},uW:{value:new THREE.Vector3()},uE:{value:new THREE.Vector4(0,-50,0,0)}}}));
 const m=q.m=new THREE.Mesh(new THREE.PlaneGeometry(2.6,2.6),mat(0));m.frustumCulled=false;m.renderOrder=30;m.visible=false;G.sc.add(m);G.fxs.push(m);
 const i=()=>G.port?1:0;
 q.show=h=>{q.op=q.ow=0;const R=q.R=ROD[h.kind]||ROD.szafa;q.h=h;m.material=mat(R.k);const u=m.material.uniforms;u.uTh.value=R.th;u.uOp.value=0;q.k=1;h.yl=R.yl[i()];h.ln=R.l[i()];const f=[Math.sin(h.ry),Math.cos(h.ry)];m.position.set(h.x+f[0]*R.d,h.y+h.h,h.z+f[1]*R.d);m.rotation.set(0,h.ry+Math.PI,0);m.visible=true;q.lt=0;q.tick(0);};
 q.hide=()=>{q.k=0;if(!q.h)return;q.h=null;};
 q.off=()=>{q.h=null;q.k=0;m.visible=false;};
 q.tick=dt=>{if(!m.visible)return;const u=m.material.uniforms;u.uOp.value=cl(u.uOp.value+(q.k?dt*5:-dt*6),0,1);if(!q.k&&u.uOp.value<=0){m.visible=false;return;}const h=q.h,R=q.R;if(!h)return;q.ow+=(q.op-q.ow)*Math.min(1,dt*16);if(R.k===2&&q.ow>.01)u.uOp.value=Math.min(u.uOp.value,1-.9*q.ow);u.uG.value=R.g[i()]*(1+q.ow*(R.k===0?9:3.2));h.yl=R.yl[i()];h.ln=R.l[i()];
  if((q.lt-=dt)<0){q.lt=.5;const Z=G.W.Z[G.W.cur];if(Z){Z.probe(h.x+Math.sin(h.ry)*.7,h.y+h.h,h.z+Math.cos(h.ry)*.7,P);let a=0,b=0,c=0;for(const p of P){a+=p.x/6;b+=p.y/6;c+=p.z/6;}const A=U.uMoon.value,B=U.uSky.value;u.uO.value.set(a*A.x+b*B.x+.004,a*A.y+b*B.y+.006,a*A.z+b*B.z+.010).multiplyScalar(1.5);u.uW.value.set(c*1.5+.02,c*.92+.012,c*.46+.005);}}
  const T=G.ai?.turon,E=u.uE.value;if(T&&!T.off&&T.c.vis){const d=.62,x=T.x+Math.sin(T.ry)*d,z=T.z+Math.cos(T.ry)*d;E.set(x,T.y+1.75-(T.c.lw||0),z,.010*T.c.m.u.uSha.value.z);}else E.w=0;};
 return q;}
