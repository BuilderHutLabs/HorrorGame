// Hrabia ze światłem. Czarna sylwetka, pęknięta maska słońca, a pod maską nikogo, samo światło.
// To, na co ono pada, wygląda pięknie. Prawdę mówią cienie: elegancki gość rzuca cień z rogami.
import * as THREE from 'three';
import * as GL from './gl.js';
import {S} from './audio.js';
import {touch} from './ui.js';
import {loadChar,mkChar} from './chars.js';
const {U}=GL,V3=THREE.Vector3,H=Math.hypot,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
// oczy i usta świecą, a przez pęknięcia wycieka reszta; uPek: jak bardzo maska jest popękana
const KOD=`{bool mq=vUv.y>1.;float rm=pow(1.-abs(dot(N,V)),2.5);
 float e1=length((vec2(abs(vQ.x)-.045,vQ.y-1.795)+vec2(0.,-.006)*(abs(vQ.x)-.045)*(-16.))/vec2(.034,.0125)),e2=length((vQ.xy-vec2(0.,1.698))/vec2(.040,.009));float ge=smoothstep(1.15,.75,min(e1,e2));
 float n1=texture(tNoise,vQ.xy*.9+.31).r,n2=texture(tNoise,vQ.xy*1.7+.7).r,cr=(smoothstep(.016,.002,abs(n1-.40))+uPek*smoothstep(.016,.002,abs(n1-.62))+uPek*.7*smoothstep(.02,.002,abs(n2-.5)))*smoothstep(.150,.05,length(vQ.xy-vec2(.012,1.80)))*(.35+.65*uPek);
 if(mq)c=c*.0045+(vec3(46.,25.,8.)*ge+vec3(20.,8.4,1.9)*cr)*uZa+vec3(.20,.09,.022)*rm*uZa;else c=c*.0012+vec3(.040,.019,.0055)*rm*uZa;}
 `;
const latka=(m,u)=>{if(!m||m.__h)return;m.__h=1;m.vertexShader=m.vertexShader.replace('out vec2 vUv,vX;','out vec2 vUv,vX;out vec3 vQ;').replace('n=normal;','n=normal;vQ=p;');const f=m.fragmentShader,i=f.lastIndexOf('if(uDis>0.)c+=');m.fragmentShader=(f.slice(0,i)+KOD+f.slice(i)).replace('in vec2 vX;','in vec2 vX;in vec3 vQ;uniform float uPek,uZa;');m.uniforms.uPek=u.uPek;m.uniforms.uZa=u.uZa;m.needsUpdate=true;};
const E=new THREE.Euler();
export async function hrabia(G,X,o={}){const a=await G.act('count',o.x||0,o.y||0,o.z||0,o.ry||0,'idle',o.era||2),u={uPek:{value:o.pek??.35},uZa:{value:0}};for(const m of a.m.mats)latka(m,u);
 // k: siła światła, do: dokąd zmierza; oddycha, a kiedy Hrabia mówi, drży w rytm słów
 const h={a,u,o:a.o,k:0,do:0,zar:0,v:1.4,mowi:0,cie:[],fig:[],hd:new V3(),kat:0,z:0,on:true,niz:0,cel:null};
 {const n=touch?1024:2048;h.T=new THREE.WebGLRenderTarget(n,n,{depthTexture:new THREE.DepthTexture(n,n,THREE.UnsignedIntType),colorSpace:THREE.NoColorSpace});}
 a.tick=dt=>{h.mig=Math.max(0,(h.mig||0)-dt);h.k+=(h.do-h.k)*Math.min(1,dt*h.v);h.zar+=((h.do>0?1:0)-h.zar)*Math.min(1,dt*h.v);h.z+=((h.mowi?1:0)-h.z)*Math.min(1,dt*7);u.uZa.value=Math.min(1.1,h.zar)*(1+h.z*.30*Math.sin(G.t*19+2*Math.sin(G.t*7.3)));};
 // światło wychodzi z głowy, trochę przed maską
 h.pos=()=>{const q=a.o.position,s=Math.sin(a.o.rotation.y),c=Math.cos(a.o.rotation.y);a.o.updateMatrixWorld(true);a.bone(5,h.hd.set(0,1.79,.14));h.hd.x+=s*.22;h.hd.z+=c*.22;h.hd.y-=h.niz;return h.hd;};
 h.sila=()=>h.k*(h.mig>.04?.18:1)*(1+.05*Math.sin(G.t*2.1)+.03*Math.sin(G.t*5.7)+h.z*.16*Math.sin(G.t*19+2*Math.sin(G.t*7.3)));
 // z daleka cienie biegną do gracza, z bliska kładą się na ścianach za plecami Hrabiego; przy zmianie światło mruga
 // h.cel: punkt, za którym cień ma być widoczny (pokaz prawdziwego cienia); h.niz: o ile niżej świeci, bo niskie światło rzuca wysoki cień
 h.kam=(s,F,c)=>{if(h.cel)return s.lookAt(h.cel.x,F.y+.35,h.cel.z);const dx=c.position.x-F.x,dz=c.position.z-F.z,d=H(dx,dz),b=d<(h.tyl?6.6:5.6);if(b!==h.tyl){if(h.tyl!==undefined)h.mig=.22;h.tyl=b;}s.quaternion.setFromEuler(E.set(b?-.12:-.40,Math.atan2(-dx,-dz)+(b?Math.PI:0),0,'YXZ'));};
 // na czas liczenia cieni elegancki gość zamienia się z tym, czym jest naprawdę
 h.pre=()=>{const B=[];const v=(o,x)=>{B.push([o,o.visible]);o.visible=x;},daj=q=>{q.o.updateMatrixWorld(true);if(q.gr){for(const c of q.o.children)if(c.isMesh){B.push([c,c.visible,c.material]);c.visible=true;c.material=GL.depthOf(c);}return v(q.o,true);}const mt=q.o.material;q.o.material=GL.depthOf(q.o);v(q.o,true);B.push([q.o,false,mt]);};v(a.o,false);for(const[m,q]of h.cie){if(!m.c.o.visible)continue;v(m.c.o,false);q.o.position.copy(m.c.o.position);q.o.rotation.y=m.c.o.rotation.y;daj(q);}
  // postaci, które istnieją tylko jako cień; q.za: czyj zwykły cień zastępują
  for(const q of h.fig)if(q.on){for(const o of q.za||[])v(o,false);daj(q);}return()=>{for(const[o,x,m]of B.reverse()){if(m)o.material=m;o.visible=x;}};};
 h.cienie=async L=>{const J=await loadChar('goat');for(const m of L){const q=mkChar(J,3,'a');await q.m.p;q.vis=false;q.o.visible=false;if(q.sh)q.sh.visible=false;q.o.scale.set(1.30,1.12,1.30);G.sc.add(q.o);h.cie.push([m,q]);}};
 h.cien=async(n,poza='a',s=1)=>{const q=mkChar(await loadChar(n),3,poza);await q.m.p;q.vis=false;q.o.visible=false;if(q.sh)q.sh.visible=false;q.o.scale.setScalar(s);q.on=0;q.za=null;if(!h.on)return q;G.sc.add(q.o);h.fig.push(q);return q;};
 h.mow=async(id,q={})=>{h.mowi=1;try{await G.line(id,{o:a.o,ref:6,...q});}finally{h.mowi=0;}};
 h.zwroc=(x,z,k)=>{const e=wr(Math.atan2(x-a.o.position.x,z-a.o.position.z)-a.o.rotation.y);a.o.rotation.y+=e*k;};
 // sunie bez kroków, słychać tylko płaszcz
 h.sun=(L,sp,o={})=>{let i=0,sd=0;return G.until(dt=>{const q=L[i],p=a.o.position,dx=q[0]-p.x,dz=q[1]-p.z,d=H(dx,dz),s=Math.min(d,sp*dt);if(d<.05)return++i>=L.length;p.x+=dx/d*s;p.z+=dz/d*s;const g=q[2]??G.W.ground(p.x,p.z,p.y,2,.7);if(g>-50)p.y+=(g-p.y)*Math.min(1,dt*5);if(!o.wstecz)a.o.rotation.y+=wr(Math.atan2(dx,dz)-a.o.rotation.y)*Math.min(1,dt*3);else h.zwroc(G.p.x,G.p.z,Math.min(1,dt*3));sd+=s;if(sd>1.7){sd=0;S.at('silk',{x:p.x,y:p.y+.4,z:p.z},{vol:.55,ref:3,rate:.8+Math.random()*.15});}return false;});};
 h.koniec=()=>{if(!h.on)return;h.on=false;if(G.hr===h)G.hr=null;for(const[,q]of h.cie)G.sc.remove(q.o);for(const q of h.fig)G.sc.remove(q.o);h.cie=[];h.fig=[];G.rm(a);h.T.dispose();h.T.depthTexture.dispose();U.uHr.value.w=0;U.tSh.value=G.shT.depthTexture;};
 X.zk.push(h.koniec);G.hr=h;return h;}
