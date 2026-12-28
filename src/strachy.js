// Ciche zdarzenia nocy: niedźwiedź, którego światło nie zatrzymuje, i piłka, która wytacza się z ciemności.
import {S} from './audio.js';
export function strachy(X){const{G,W,A,L,p,H,PI,cl,sst,bg}=X,wr=a=>Math.atan2(Math.sin(a),Math.cos(a)),q={};
 // straszydło: światło go nie zatrzymuje. Kołysze się na granicy blasku, a im słabszy płomień, tym stoi bliżej
 const PASZCZA=`{float k=uUst;c*=.44;if(vJ>.004&&vQ.y<1.712&&vQ.y>1.648&&vQ.z>.085){float t=(1.712-vQ.y)/.064,x=vQ.x,b=smoothstep(.112,.090,abs(x))*smoothstep(.03,.12,vJ/(.02+vJ));
   vec3 g=vec3(.0016,.0009,.0008)+vec3(.030,.0035,.002)*smoothstep(.62,1.,t)*k;
   vec2 oc=vec2(abs(x)-.026,(t-.44)*(vJ*.62+.05));float mr=step(.035,fract(uT*.21))*smoothstep(.35,.8,k),e=length(oc*vec2(1.,1.35));
   g+=mr*(vec3(.34,.31,.27)*smoothstep(.0135,.0115,e)*(1.-smoothstep(.0068,.0056,length(oc)))*(1.-.45*smoothstep(.004,.013,e))+vec3(.9)*smoothstep(.0022,.0012,length(oc-vec2(.002,.0025))));
   float zb=abs(fract(x*41.+.5)-.5)*2.,zd=abs(fract(x*37.)-.5)*2.,L=.30*(1.-.5*smoothstep(.02,.10,abs(x)));
   if(t<L*(.35+.65*zb)+.05||t>1.-L*(.30+.7*zd)*.85-.04)g=vec3(.30,.245,.15)*(.35+.65*(t<.5?zb:zd))*(.45+.55*smoothstep(.0,.3,abs(t-.5)));
   c=mix(c,g,b*step(.004,vJ));}}`;
 const straszydlo=m=>{const u={value:0};for(const q of m.c.m.mats)if(q&&!q.__p){q.__p=1;q.vertexShader=q.vertexShader.replace('out vec2 vUv,vX;','out vec2 vUv,vX;out vec3 vQ;out float vJ;uniform float uUst;').replace('n=normal;','n=normal;vQ=p;vJ=0.;if(int(aB.x+.5)==5&&aW.x>.55){float w=smoothstep(1.712,1.648,p.y)*smoothstep(-.01,.12,p.z)*uUst,a=w*.62,y=p.y-1.715,z=p.z-.03;p.y=1.715+y*cos(a)-z*sin(a);p.z=.03+z*cos(a)+y*sin(a);vJ=z*uUst;}');const s=q.fragmentShader,i=s.lastIndexOf('if(uDis>0.)c+=');q.fragmentShader=(s.slice(0,i)+PASZCZA+s.slice(i)).replace('in vec2 vX;','in vec2 vX;in vec3 vQ;in float vJ;uniform float uUst;');q.uniforms.uUst=u;q.needsUpdate=true;}
  let B=null,sz=0;m.sw=0;return(m,dt,d)=>{const c=m.c;if(!m.lit||!B){c.pose('a');B=c.X.slice();}m.sw+=dt;const t=G.t,k=Math.min(1,dt*3),q=L.up&&!G.full?L.q:.6,cel=1.32+2.7*q*q+.3;let vx=(p.x-m.x)/(d||1),vz=(p.z-m.z)/(d||1),v=cl((d-cel)*1.5,-2.6,1.05);if(Math.abs(d-cel)<.12)v=0;const w={x:m.x+vx*v*dt+vz*.35*Math.sin(t*.9)*dt,y:m.y,z:m.z+vz*v*dt-vx*.35*Math.sin(t*.9)*dt};if(A.inS(w.x,w.z,m.y,.4)){w.x=m.x;w.z=m.z;}W.push(w,.30,2);let g=W.ground(w.x,w.z,m.y,2,.7,1);if(g<m.y-.7)g=m.y;else{m.x=w.x;m.z=w.z;}if(g>-50)m.y+=(g-m.y)*Math.min(1,dt*7);m.ry+=wr(Math.atan2(p.x-m.x,p.z-m.z)-m.ry)*k;
   const s=Math.sin(t*1.55),s2=Math.sin(t*1.55-.7),e=Math.min(1,m.sw*.7);c.X.set(B);c.X[2]+=.17*s*e;c.X[0]+=.07*e;c.X[5]+=.16*s2*e;c.X[8]-=.34*s2*e;c.X[9]+=.075*s*e;c.X[10]-=.03*Math.abs(s)*e;c.L[0]=0;c.L[1]=.06*Math.sin(t*3.1);c.L[2]=-.12*s2*e;c.licz();c.o.position.set(m.x,m.y,m.z);c.o.rotation.y=m.ry;u.value+=(e*(.35+.65*sst(3.6,1.7,d))+0-u.value)*Math.min(1,dt*2);
   if((sz-=dt)<0){sz=3.4;S.at('nuci',{x:m.x,y:m.y+1.6,z:m.z},{vol:.7,rate:.52,ref:2,occ:0});}G.fearMin=.32*sst(4.5,1.6,d);m.lt=(m.lt||0)-dt;if(m.lt<0){m.lt=.5;c.light();}};};
 // idzie do światła po ciemku, na jego brzegu staje i już się kołysze. Kto przy nim zgasi lampę, ten zapali ją twarzą w twarz
 q.niedzwiedz=async(x,y,z)=>{const m=(await X.guests([['bear',x,z,y,Math.atan2(p.x-x,p.z-z)]]))[0];m.act=false;m.zly=straszydlo(m);let t=0,c=0,kr=0,bl=0;
  const stoi=(x,z)=>{const v={x,y:m.y,z};W.push(v,.30,2);const g=W.ground(v.x,v.z,m.y,2,.7,1);if(g<-50||Math.abs(g-m.y)>.6||H(v.x-x,v.z-z)>.3)return false;m.x=v.x;m.z=v.z;m.y+=(g-m.y)*.5;return true;};
  await G.until(dt=>{t+=dt;const dx=p.x-m.x,dz=p.z-m.z,d=H(dx,dz)||1;
   if(m.lit){if(!m.wid){m.wid=0;G.shock=Math.max(G.shock,.3);S.play('cue_reveal',{vol:.7});}m.wid+=dt;c=0;}
   else{c+=dt;G.fearMin=0;m.ry=Math.atan2(dx,dz);if(L.up&&L.r>3){if(d>3.4&&W.los(m.x,m.z,p.x,p.z,m.y+1.2,2)){stoi(m.x+dx/d*1.15*dt,m.z+dz/d*1.15*dt);if((kr-=dt)<0){kr=.82;S.at('st'+(1+(t*3|0)%6),{x:m.x,y:m.y+.1,z:m.z},{vol:.8,rate:.62,ref:3.5,occ:0});}}}
    else if(m.wid>1&&!bl&&c>.7&&d<8){const a=p.yaw,x0=m.x,z0=m.z,y0=m.y;for(const r of[1.9,1.5,2.4]){m.y=p.y;const X_=p.x-Math.sin(a)*r,Z_=p.z-Math.cos(a)*r;if(W.los(p.x,p.z,X_,Z_,p.y+1.2,2)&&stoi(X_,Z_)){bl=1;break;}m.x=x0;m.z=z0;m.y=y0;}}}
   return W.cur!=='hall'||G.dead||c>16||m.wid>26&&c>2||t>90;});G.fearMin=0;A.rm(m);return m.wid||0;};
 // piłka toczy się od strony, w którą nikt nie patrzy, i zatrzymuje się przy nogach
 q.pilka=async(x,y,z,o={})=>{const b=X.prop('pilka',x,y+.115,z);let v=o.v||2.1,t=0,pk=0;S.at('pilka',b.position,{vol:.9,ref:3,occ:0});await G.until(dt=>{t+=dt;const dx=p.x-b.position.x,dz=p.z-b.position.z,d=H(dx,dz)||1;if(d<.55)v*=Math.exp(-dt*6);v*=Math.exp(-dt*.42);const u={x:b.position.x+dx/d*v*dt,y,z:b.position.z+dz/d*v*dt};W.push(u,.12,3);b.position.x=u.x;b.position.z=u.z;b.rotation.x+=v*dt/.115;if((pk-=dt)<0&&v>.5){pk=1.1;S.at('pilka',b.position,{vol:.35*v,ref:3,occ:0});}return v<.2||t>7;});G.on('Obejrzyj piłkę',b.position.x,b.position.y+.3,b.position.z,1.8,()=>X.note('pilka'),{cos:.4});return b;};
 return q;}
