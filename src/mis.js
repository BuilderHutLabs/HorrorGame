// Niedźwiedź: strój, w którym nie ma człowieka. Po pierwszym spotkaniu stoi w kolejnych salach, za każdym razem bliżej, i nuci
// zwolnioną kołysankę. Po ciemku nie rusza się, dopóki ktoś na niego patrzy. Do światła podchodzi, a powstrzymuje go tylko mocny
// płomień. Kiedy lampa wypali się tuż przy nim, gracz traci świecę (za pierwszym razem tylko strach). Można ją samemu opuścić i odejść po ciemku.
// Flagi: nies było pierwsze spotkanie, misn ile razy już stał.
import {S} from './audio.js';
const R=Math.random,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
// w paszczy są oczy, a na brzuchu szew, który się rozchodzi
const PASZCZA=`{float k=uUst;c*=.30;float sx=vQ.x+.012*sin(vQ.y*37.)+.007*sin(vQ.y*83.),sy=smoothstep(.84,.98,vQ.y)*smoothstep(1.46,1.32,vQ.y)*step(.03,vQ.z),so=(.004+.034*k*k)*sy*(.75+.25*sin(vQ.y*61.));
  if(sy>0.){float r=abs(sx);c*=1.-.6*sy*smoothstep(so+.05,so,r);if(r<so){vec3 g=vec3(.010,.0016,.0012);float zb=abs(fract(vQ.y*34.+.5*step(0.,sx))-.5)*2.;if(r>so*(1.-.62*zb)&&so>.012)g=vec3(.26,.21,.13)*(.4+.6*zb);vec2 o=vec2(sx,fract(vQ.y*5.5)-.5);float e=length(o*vec2(1.,.19)),mr=step(.06,fract(uT*.17+floor(vQ.y*5.5)*.37))*smoothstep(.55,.95,k);
    g+=mr*(vec3(.42,.38,.32)*smoothstep(.0125,.0105,e)*(1.-smoothstep(.0062,.0050,e)));c=g;}
   float st=smoothstep(.0035,.0015,abs(fract(vQ.y*17.)-.5)/17.)*step(r,so+.032)*step(so,r);c=mix(c,vec3(.055,.048,.036),st*.9);}
  if(vJ>.004&&vQ.y<1.712&&vQ.y>1.648&&vQ.z>.085){float t=(1.712-vQ.y)/.064,x=vQ.x,b=smoothstep(.112,.090,abs(x))*smoothstep(.03,.12,vJ/(.02+vJ));
   vec3 g=vec3(.0016,.0009,.0008)+vec3(.030,.0035,.002)*smoothstep(.62,1.,t)*k;
   vec2 oc=vec2(abs(x)-.026,(t-.44)*(vJ*.62+.05));float mr=step(.035,fract(uT*.21))*smoothstep(.35,.8,k),e=length(oc*vec2(1.,1.35));
   g+=mr*(vec3(.34,.31,.27)*smoothstep(.0135,.0115,e)*(1.-smoothstep(.0068,.0056,length(oc)))*(1.-.45*smoothstep(.004,.013,e))+vec3(.9)*smoothstep(.0022,.0012,length(oc-vec2(.002,.0025))));
   float zb=abs(fract(x*41.+.5)-.5)*2.,zd=abs(fract(x*37.)-.5)*2.,L=.30*(1.-.5*smoothstep(.02,.10,abs(x)));
   if(t<L*(.35+.65*zb)+.05||t>1.-L*(.30+.7*zd)*.85-.04)g=vec3(.30,.245,.15)*(.35+.65*(t<.5?zb:zd))*(.45+.55*smoothstep(.0,.3,abs(t-.5)));
   c=mix(c,g,b*step(.004,vJ));}}`;
const SKALA=1.17;
export function mis(X,o){const{G,W,A,L,p,H,PI,cl,sst,bg}=X,f=G.f,lat=f.lat;let m=null,cd=o.cd??[40,26,18][lat],sala='',ts=0;
 // staje tylko tam, gdzie da się go obejść: wokół musi być wolna podłoga
 const luz=a=>{let n=0;for(let i=0;i<8;i++){const x=a[0]+Math.sin(i*PI/4)*1.25,z=a[1]+Math.cos(i*PI/4)*1.25,g=W.ground(x,z,a[2],1,.5,1);if(Math.abs(g-a[2])<.3&&!W.blocked(x,z,g,.28,3))n++;}return n>5;};
 const malo=()=>L.naf!=null&&L.naf<.2;
 // w świetle: kołysze się na granicy blasku, a im słabszy płomień, tym stoi bliżej i dalej wyciąga ręce
 const wSwietle=m=>{const u={value:0};for(const q of m.c.m.mats)if(q&&!q.__p){q.__p=1;q.vertexShader=q.vertexShader.replace('out vec2 vUv,vX;','out vec2 vUv,vX;out vec3 vQ;out float vJ;uniform float uUst;').replace('n=normal;','n=normal;vQ=p;vJ=0.;if(int(aB.x+.5)==5&&aW.x>.55){float w=smoothstep(1.712,1.648,p.y)*smoothstep(-.01,.12,p.z)*uUst,a=w*.62,y=p.y-1.715,z=p.z-.03;p.y=1.715+y*cos(a)-z*sin(a);p.z=.03+z*cos(a)+y*sin(a);vJ=z*uUst;}');const s=q.fragmentShader,i=s.lastIndexOf('if(uDis>0.)c+=');q.fragmentShader=(s.slice(0,i)+PASZCZA+s.slice(i)).replace('in vec2 vX;','in vec2 vX;in vec3 vQ;in float vJ;uniform float uUst;');q.uniforms.uUst=u;q.needsUpdate=true;}
  let B=null,sz=0,gl=2,kat=0,kc=0;m.sw=0;return(m,dt,d)=>{const c=m.c;if(!m.lit||!B){c.pose('a');B=c.X.slice();}m.sw+=dt;const t=G.t,k=Math.min(1,dt*3),q=L.up&&!G.full?L.q:.6,cel=1.45+2.5*q*q+.3-(malo()?.35:0);let vx=(p.x-m.x)/(d||1),vz=(p.z-m.z)/(d||1),v=cl((d-cel)*1.5,-2.6,malo()?1.6:1.05);if(Math.abs(d-cel)<.12)v=0;if(m.slucha)vx=vz=0;const w={x:m.x+vx*v*dt+vz*.35*Math.sin(t*.9)*dt,y:m.y,z:m.z+vz*v*dt-vx*.35*Math.sin(t*.9)*dt};if(A.inS(w.x,w.z,m.y,.4)){w.x=m.x;w.z=m.z;}W.push(w,.30,2);let g=W.ground(w.x,w.z,m.y,2,.7,1);if(g<m.y-.7)g=m.y;else{m.x=w.x;m.z=w.z;}if(g>-50)m.y+=(g-m.y)*Math.min(1,dt*7);m.ry+=wr(Math.atan2(p.x-m.x,p.z-m.z)-m.ry)*k;
   const s=Math.sin(t*1.55),s2=Math.sin(t*1.55-.7),e=Math.min(1,m.sw*.7),z=e*Math.max(sst(3.1,1.7,d),.25*sst(.5,.2,q));
   c.X.set(B);c.dk=.95*e;c.X[2]+=.17*s*e;c.X[0]+=.16*e+.12*z;c.X[5]+=.16*s2*e;c.X[8]-=.34*s2*e;c.X[9]+=.075*s*e;c.X[10]-=.03*Math.abs(s)*e;
   // ręce: zwisają do kolan, potem się podnoszą
   for(const[i,g_]of[[0,1],[5,-1]]){const K=(j,a,b_,h)=>{const n=12+(i+j)*4,x0=c.X[n],y0=c.X[n+1],z0=c.X[n+2],w0=c.X[n+3];c.X[n]=x0*w0*(1-z)+a*z;c.X[n+1]=(w0?y0*w0:-1)*(1-z)+b_*z;c.X[n+2]=z0*w0*(1-z)+h*z;c.X[n+3]=1;const l=H(c.X[n],c.X[n+1],c.X[n+2])||1;c.X[n]/=l;c.X[n+1]/=l;c.X[n+2]/=l;};K(1,g_*.34,-.42+.10*s*g_,.86);K(2,-g_*.06,.08-.12*s2*g_,.99);K(3,-g_*.04,-.34,.94);}
   // głowa przekrzywia się z trzaskiem
   if((gl-=dt)<0){gl=2.2+2.6*R();kc=(R()<.5?-1:1)*(.35+.45*R());S.at('chrup',{x:m.x,y:m.y+1.9,z:m.z},{vol:.6,rate:.7+.2*R(),ref:2.4,occ:0});}kat+=(kc-kat)*Math.min(1,dt*14);
   c.L[0]=0;c.L[1]=.06*Math.sin(t*3.1);c.L[2]=(-.12*s2+kat)*e;c.licz();c.o.position.set(m.x,m.y,m.z);c.o.rotation.y=m.ry;u.value+=(e*(.35+.65*sst(3.6,1.7,d))-u.value)*Math.min(1,dt*2);
   if((sz-=dt)<0){sz=3.4;S.at('nuci',{x:m.x,y:m.y+1.8,z:m.z},{vol:.7,rate:.52,ref:2,occ:0});}G.fearMin=Math.max(.32*sst(4.5,1.6,d),.55*sst(.35,.08,L.q)*sst(4.6,2.6,d));m.lt=(m.lt||0)-dt;if(m.lt<0){m.lt=.5;c.light();}};};
 // jedno spotkanie: od chwili, gdy stanął w sali, aż zniknie
 const stan=async(d0,d1,pierw=0)=>{const s=o.scn?.(d0,d1,luz)||o.miejsce(d0,d1,luz);if(!s)return false;o.blok(1);const s0=o.gdzie(),n0=f.nc||0;
  m=(await X.guests([['bear',s[0],s[1],s[2],Math.atan2(p.x-s[0],p.z-s[1])]]))[0];m.act=false;m.sh=9.5;m.c.o.scale.setScalar(SKALA);m.zly=wSwietle(m);let t=0,wid=0,kon=0,kr=0,bl=0,out=0,sz=1.2,po=0;const M=m,dl=o.dl||[34,46,60][lat];
  const stoi=(x,z)=>{const v={x,y:m.y,z};W.push(v,.30,2);const g=W.ground(v.x,v.z,m.y,2,.7,1);if(g<-50||Math.abs(g-m.y)>.6||H(v.x-x,v.z-z)>.3)return false;m.x=v.x;m.z=v.z;m.y+=(g-m.y)*.5;m.c.o.position.set(m.x,m.y,m.z);return true;};
  // za pierwszym razem tylko straszy: gaśnie światło, ktoś oddycha przy uchu i już go nie ma
  const chwyt=()=>{S.at('wydech',{x:p.x,y:p.y+1.5,z:p.z},{vol:1.3,ref:1.4,occ:0});if(!pierw)return G.caught('guest',m);kon=1;G.shock=1;G.shake=.45;S.play('cue_reveal',{vol:1,rate:.7});navigator.vibrate?.([60,30,120]);if(L.up)X.snuff(.3);};
  await G.until(dt=>{if(M.trzym)return!!M.koniec||G.dead;t+=dt;const dx=p.x-m.x,dz=p.z-m.z,d=H(dx,dz)||1,blisko=Math.abs(p.y-m.y)<1.4;out=o.gdzie()!==s0?out+dt:0;
   if(m.lit){if(!wid){G.shock=Math.max(G.shock,.3);S.play('cue_reveal',{vol:.7});}wid+=dt;po=0;}
   else{po+=dt;G.fearMin=.22*sst(5,1.5,d);const widz=A.seen(m);if(!widz||po<.2){m.ry=Math.atan2(dx,dz);m.c.o.rotation.y=m.ry;}
    if((sz-=dt)<0){sz=5.2;S.at('nuci',{x:m.x,y:m.y+1.8,z:m.z},{vol:.5,rate:.52,ref:2,occ:0});}
    // do światła idzie ciężkim krokiem, a po ciemku tylko wtedy, gdy nikt nie patrzy
    const v=L.up&&L.r>3?(d>3.4?(malo()?1.9:1.2):0):!widz&&d>2.8?.85:0;if(v&&W.los(m.x,m.z,p.x,p.z,m.y+1.2,2)&&stoi(m.x+dx/d*v*dt,m.z+dz/d*v*dt)&&(kr-=dt)<0){kr=v>1?.82:1.1;S.at('st'+(1+(t*3|0)%6),{x:m.x,y:m.y+.1,z:m.z},{vol:v>1?.8:.45,rate:.62,ref:3.5,occ:0});}
    // kto przy nim opuści lampę, ma go przed sobą
    if(!v&&!L.up&&L.lock<=0&&wid>1&&!bl&&po>.7&&d<6){const a=p.yaw,x0=m.x,z0=m.z,y0=m.y;for(const r of[2.3,1.9,2.8]){m.y=p.y;const X_=p.x-Math.sin(a)*r,Z_=p.z-Math.cos(a)*r;if(W.los(p.x,p.z,X_,Z_,p.y+1.2,2)&&stoi(X_,Z_)){bl=1;m.ry=Math.atan2(p.x-m.x,p.z-m.z);m.c.o.rotation.y=m.ry;break;}m.x=x0;m.z=z0;m.y=y0;}}
    if(blisko&&d<.66&&t>1.5&&!kon)chwyt();}
   // płomień skończył się przy nim
   if(blisko&&d<3.6&&wid>.6&&L.zg&&G.t-L.zg<.25&&W.los(m.x,m.z,p.x,p.z,m.y+1.2,2)){L.zg=0;chwyt();}
   const T=A.turon;return kon||M.koniec||G.dead||(f.nc||0)!==n0||out>1.1||d>19||t>dl&&!A.seen(m)&&!m.lit||t>90||T&&!T.off&&(T.hot||T.nd<6)||G.wv||!!f.ucz;});
  G.fearMin=0;m=null;A.rm(M);o.blok(0);f.misn=(f.misn||0)+1;cd=[62,44,32][lat];return true;};
 const mozna=()=>G.wol&&f.kb&&!f.imb&&!f.ucz&&!o.stop?.()&&!G.wv&&!G.dead&&!G.hid&&!G.camF&&!(G.lockMove>0)&&!G.quiet&&!o.zajety()&&!['tow','taj','front'].includes(W.cur)&&!X.pj.gon()&&!A.tz&&!(A.turon&&!A.turon.off&&(A.turon.hot||A.turon.nd<9));
 let zaj=0;bg(()=>G.until(dt=>{if(m||zaj)return false;const r=o.gdzie();if(r!==sala){sala=r;ts=0;}ts+=dt;cd-=dt*(malo()?2:1);if(!r||!mozna())return false;
  if(!f.nies){if(W.cur!=='hall'||!L.up||L.r<3||!o.miejsce(5.6,13,luz))return false;f.nies=1;zaj=1;bg(async()=>{try{await stan(5.6,13,1);}finally{zaj=0;}});return false;}
  if(cd>0||ts<.5||ts>7&&!malo())return false;const[a,b]=[[8,14],[6.6,11.5],[5.4,9.5],[4.6,8],[3.9,7]][Math.min(4,(f.misn||0)+(malo()?1:0))];zaj=1;bg(async()=>{try{if(!await stan(a,b))cd=2.5;}finally{zaj=0;}});return false;}));
 return{jest:()=>m,stan};}
