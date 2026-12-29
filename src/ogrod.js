// Sala balowa i ogród, za drzwiami na klucz z liściem.
// Sala: póki gra muzyka, goście tańczą i nie zwracają na nikogo uwagi. Kiedy milknie, wszyscy patrzą, a kto się wtedy rusza, tego zabierają do tańca.
// Lampa tu nie pomoże: przeciąg gasi ją po chwili.
// Ogród: Turonia tu nie ma, jest Hrabia. Niesie latarnię na kiju, więc widać ją ponad żywopłotami. Idzie do światła, a w ciemności mija o krok
// tego, kto stoi. Przejścia zarosłe cierniem istnieją tylko w świetle, a te, które w 1914 roku zagradzał żywopłot, tylko po ciemku: tamtędy Hrabia nie przejdzie.
// Flagi: buty (filcowe buty z altany, ciche kroki do końca nocy), lod (zejście przez lodownię), ogr (był w ogrodzie).
import * as THREE from 'three';
import {S} from './audio.js';
import {ui,touch} from './ui.js';
import {U} from './gl.js';
import {hrabia} from './hrabia.js';
const R=Math.random,wr=a=>Math.atan2(Math.sin(a),Math.cos(a));
// na telefonie o jedną parę mniej: to jedna dziesiąta kosztu całej sali
const PARY=[['vol2','dom1'],['stork','vol3'],['vol4','dom2'],['owl','vol1']].slice(0,touch?3:4),ODST=2*Math.PI/PARY.length;
const KLAPA=[4.6,-71.9,0];
// świecąca latarnia i jej łuna we mgle: łunę widać także przez żywopłoty, więc z daleka wiadomo, gdzie jest
const luna=()=>{const g=new THREE.PlaneGeometry(2,2),V='uniform float s;out vec2 q;void main(){q=position.xy;vec4 c=viewMatrix*vec4(modelMatrix[3].xyz,1.);c.xy+=position.xy*s;gl_Position=projectionMatrix*c;}',m=(f,s,dt)=>{const a=new THREE.Mesh(g,new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,depthTest:dt,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:{s:{value:s},uT:U.uT,k:{value:1}},vertexShader:V,fragmentShader:'precision highp float;in vec2 q;out vec4 o;uniform float uT,k;void main(){float m=.93+.07*sin(uT*9.)*sin(uT*5.3);'+f+'}'}));a.frustumCulled=false;a.renderOrder=dt?7:8;return a;};
 const a=m('float r=length(q/vec2(.80,.98));if(r>1.)discard;float z=sqrt(1.-r*r),b=.80+.20*sin(q.y*46.);vec3 c=mix(vec3(1.5,.42,.07),vec3(4.4,2.3,.72),z*z)*b*m*k;o=vec4(c,smoothstep(1.,.93,r));',.21,true),
  h=(e,i)=>'float r=length(q);if(r>1.)discard;o=vec4(vec3(1.,.50,.16)*pow(1.-r,'+e+')*'+i+'*m*k,0.);',b=m(h('2.6','.30'),3.6,true),c=m(h('1.7','.075'),4.6,false),r=new THREE.Group();r.add(b,a,c);r.koniec=()=>{r.removeFromParent();g.dispose();for(const q of[a,b,c])q.material.dispose();};return r;};
export function ogrod(X,o){const{G,W,A,L,p,H,PI,cl,sst,bg}=X,f=G.f,E=X.eq,lat=f.lat,q={};
 // ---------- sala balowa ----------
 let gra=0,poz=0,ost=-99;const graj=v=>{if(v===gra)return;gra=v;if(v){ost=G.t;S.music('taniec',{vol:.42,fade:.35,off:poz});}else{poz=(poz+G.t-ost)%60;S.music(null,{fade:.16});}};
 X.przy('ball',Z=>{let ok=1;X.zap(()=>{ok=0;});
  X.kartka('karnet',-8.02,2.372,-13.2,{w:.15,h:.215,rx:-PI/2,rz:.35,l:'Weź karnet',r:2,cos:.45,blysk:{y:.06},if:()=>p.z<-13,cb:()=>{f.karn=1;}});
  const L8=PARY.flatMap((k,i)=>k.map((n,j)=>[n,6*Math.cos(i*ODST+.75),-17.6+4.6*Math.sin(i*ODST+.75)+(j?.4:-.4),1.6,j?PI:0,{sh:19,hl:0}])),M=X.goscie(L8);
  bg(async()=>{let fi=0,t=0,cz=5,faza='gra',ruch=0,ls=0,br=0,byl=0;await G.until(()=>!ok||M.length===8);if(!ok)return;
   const K=PARY.map((_,i)=>({a:i*ODST+.75,o:i*1.7}));
   const postaw=(m,x,z,ry,dt,v)=>{const dx=x-m.x,dz=z-m.z,d=H(dx,dz),s=Math.min(d,v*dt);if(d>1e-4){m.x+=dx/d*s;m.z+=dz/d*s;}m.ry+=wr(ry-m.ry)*Math.min(1,dt*(d>.6?4:12));const g=m.c.o;g.position.set(m.x,m.y,m.z);g.rotation.y=m.ry;if((m.lt=(m.lt||0)-dt)<0){m.lt=.5+.3*R();m.c.light();}};
   await G.until(dt=>{if(!ok)return true;const tu=W.cur==='ball'&&p.z<-9.7&&!G.dead&&!G.loading;
    if(!tu){if(byl){byl=0;if(gra){graj(0);if(!G.dead)S.music('groza',{vol:.24,fade:3});}faza='gra';cz=5;}return false;}
    if(!byl){byl=1;graj(1);t=0;cz=6;faza='gra';for(const m of M)m.hl=0;}
    // przeciąg
    if(L.up&&L.r>1){if((br+=dt)>1.5){br=0;S.at('gust1',{x:p.x+5,y:3.4,z:p.z},{vol:.9,ref:5,occ:0});X.snuff(.5);}}else br=0;
    t+=dt;
    if(faza==='gra'){fi+=dt*.21;K.forEach((k,i)=>{k.o+=dt*1.5;const a=k.a+fi,x=6*Math.cos(a),z=-17.6+4.7*Math.sin(a);for(const j of[0,1]){const m=M[i*2+j],s=j?1:-1,b=k.o;if(A.lit(m.x,m.y,m.z))continue;postaw(m,x+Math.sin(b)*.42*s,z+Math.cos(b)*.42*s,b+(j?PI:0),dt,2.3);}});
     if((ls-=dt)<0){ls=.42;const m=M[R()*8|0];S.at('silk',{x:m.x,y:1.8,z:m.z},{vol:.5,ref:2.5,rate:1.1+.2*R()});}
     // wpaść na tancerza znaczy przerwać taniec
     const w=M.some(m=>H(m.x-p.x,m.z-p.z)<.78);if(w||t>cz){faza='cisza';t=0;ruch=0;cz=[2.6,3.3,3.9][lat]+R();graj(0);for(const m of M)m.hl=undefined;for(let i=0;i<8;i++)S.at('chrup',{x:M[i].x,y:3.1,z:M[i].z},{vol:.55,rate:1.1+.6*R(),ref:4,occ:0,delay:.12+.05*i});G.shock=Math.max(G.shock,.12);}
     return false;}
    // cisza: kto się rusza, do tego idą
    const zl=t>.55&&p.sp>.32&&!(A.grace>0);if(zl){ruch=Math.min(1.4,ruch+dt);cz+=dt*.5;}else ruch=Math.max(0,ruch-dt*2.5);G.fearMin=X.str=ruch>0?Math.max(.15,.5*ruch):0;let nd=99;
    for(const m of M){const d=H(p.x-m.x,p.z-m.z)||1;nd=Math.min(nd,d);if(zl&&ruch>.1&&!A.lit(m.x,m.y,m.z)&&d>.6)postaw(m,p.x,p.z,Math.atan2(p.x-m.x,p.z-m.z),dt,[2.2,2.9,3.4][lat]);if(zl&&d<.86&&!A.lit(m.x,m.y,m.z)){G.caught('guest',m);return false;}}
    if(zl&&(ls-=dt)<0){ls=.22;const m=M.reduce((a,b)=>H(a.x-p.x,a.z-p.z)<H(b.x-p.x,b.z-p.z)?a:b);S.at('silk',{x:m.x,y:1.8,z:m.z},{vol:1,ref:3,rate:1.2+.3*R(),occ:0});}
    if(t>cz&&!zl){faza='gra';t=0;cz=[7.5,6,5][lat]+2.5*R();X.str=G.fearMin=0;for(const m of M)m.hl=0;graj(1);}return false;});
   X.str=0;if(gra)graj(0);});});
 // ---------- ogród ----------
 // ślady małych butów w śniegu: widać je tylko w kręgu światła
 const slady=Z=>{const mm=Z.J.extra.find(e=>e[0]==='maze'),[,X0,Z0,C]=mm,T=[[.2,-39.6],[1.75,-42.4],...mm[7].map(([i,j])=>[X0+C*(i+.5),Z0+C*(j+.5)]),[-1.75,-70.4],[-.2,-72.2]],V=[],Q=[],I=[];let s=0,k=0;
  for(let i=0;i<T.length-1;i++){const[ax,az]=T[i],[bx,bz]=T[i+1],l=H(bx-ax,bz-az),ux=(bx-ax)/l,uz=(bz-az)/l;for(;s<l;s+=.44){const g=k++&1?1:-1,x=ax+ux*s-uz*.10*g+(R()-.5)*.05,z=az+uz*s+ux*.10*g+(R()-.5)*.05,y=.016,n=V.length/3,h=.105,w=.055;for(const[a,b]of[[-1,-1],[1,-1],[1,1],[-1,1]])V.push(x+ux*h*b-uz*w*a,y,z+uz*h*b+ux*w*a);Q.push(0,0,1,0,1,1,0,1);I.push(n,n+1,n+2,n,n+2,n+3);}s-=l;}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(V,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(Q,2));g.setIndex(I);
  const m=new THREE.Mesh(g,new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,transparent:true,depthWrite:false,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4,uniforms:{uC:U.uC,uR:U.uR},vertexShader:'out vec2 q;out vec3 w;void main(){q=uv;w=position;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}',
   fragmentShader:'precision highp float;in vec2 q;in vec3 w;out vec4 o;uniform vec3 uC;uniform float uR;void main(){float r=distance(w,uC);if(r>uR-.12)discard;vec2 p=q*2.-1.;float a=length((p-vec2(0.,.34))/vec2(.86,.62)),b=length((p-vec2(0.,-.62))/vec2(.66,.34)),s=max(smoothstep(1.,.72,a),smoothstep(1.,.70,b));o=vec4(.035,.050,.095,s*.62*smoothstep(uR,uR-1.2,r));}'}));
  m.frustumCulled=false;m.renderOrder=5;Z.fx.add(m);X.zap(()=>{Z.fx.remove(m);g.dispose();m.material.dispose();});};
 const powrot=async()=>{await G.wait(.35);await X.note('filce',G.who);await G.wait(.5);if(G.dead||W.cur!=='gar')return;q.wyjdz?.();S.at('cue_reveal',{x:-1.5,y:2,z:-71},{vol:1,ref:14,max:90,occ:0});G.shock=Math.max(G.shock,.3);if(G.lockMove<=0)G.look(-1.4,1.9,-71.4,1.1);};
 // klapa lodowni przy brzegu: prowadzi do spiżarni, ale tylko w jedną stronę
 const klapa=()=>{const[x,z,ry]=KLAPA;let otw=0,b=0;X.prop('klapa',x,0,z,ry);const d=X.prop('klapd',x,.142,z-.53,ry);
  G.on(()=>otw?'Zejdź na dół':'Otwórz klapę',x,.25,z,2.1,()=>bg(async()=>{if(b)return;b=1;
   if(!otw){S.at('locked',{x,y:.3,z},{vol:.9,ref:2.5,occ:0});S.at('skrzyp',{x,y:.3,z},{vol:1,rate:.6,ref:3,occ:0});let t=0;await G.until(dt=>{t+=dt/.95;d.rotation.x=-1.95*sst(0,1,t);return t>=1;});S.at('thud',{x,y:.3,z:z-1},{vol:1,ref:3,occ:0});otw=1;b=0;return;}
   G.lockMove=99;try{L.up=false;ui.veil(1,.35);S.play('fall',{vol:.8});await G.wait(1.05);S.play('thud',{vol:1.1});S.play('kapie',{vol:.5});f.lod=1;await G.place(31.1,-2.6,-1.0,0,['kit']);G.shake=.4;p.h=1;ui.veil(0,1.6);}finally{G.lockMove=0;b=0;}G.noise(p.x,p.z,9,'lodownia',-2.6);X.zapis();}),{cos:.3,if:()=>!b&&!(G.lockMove>0)});};
 X.przy('kit',()=>{if(f.lod){const g=X.prop('klapa',31.1,q.KY??.16,-1.0,0,PI,0,.92);g.userData.lod=1;}});
 // ---------- Hrabia z latarnią ----------
 async function straz(Z,ok){const mm=Z.J.extra.find(e=>e[0]==='maze'),[,X0,Z0,C]=mm,NI=10,NJ=8,ED=new Map();for(const[i,j,d,v]of mm[6])ED.set(i+','+j+','+d,v);
  const SL=new Set(['0,1','2,2','9,4','5,6','3,7','6,7']),sr=(i,j)=>[X0+C*(i+.5),Z0+C*(j+.5)],kom=(x,z)=>[cl(Math.floor((x-X0)/C),0,NI-1),cl(Math.floor((z-Z0)/C),0,NJ-1)];
  const wolne=(i,j,a,b)=>{if(a<0||b<0||a>=NI||b>=NJ||SL.has(a+','+b))return false;const v=a>i?ED.get(i+','+j+',0'):a<i?ED.get(a+','+j+',0'):b>j?ED.get(i+','+j+',1'):ED.get(i+','+b+',1');return v===0||v===1;};
  // droga przez labirynt; kiedy do celu nie da się dojść, prowadzi do najbliższej mu komórki, do której się da
  const trasa=(a,b)=>{const k=(i,j)=>i+j*NI,P=new Int16Array(80).fill(-1),K=[a];P[k(...a)]=k(...a);let best=a,bd=1e9;while(K.length){const[i,j]=K.shift(),e=H(i-b[0],j-b[1]);if(e<bd){bd=e;best=[i,j];}if(!e)break;for(const[u,v]of[[1,0],[-1,0],[0,1],[0,-1]]){const x=i+u,z=j+v;if(wolne(i,j,x,z)&&P[k(x,z)]<0){P[k(x,z)]=k(i,j);K.push([x,z]);}}}const r=[];for(let c=k(...best);;c=P[c]){r.unshift([c%NI,c/NI|0]);if(P[c]===c)break;}return r;};
  const DR=mm[7],start=f.buty?[2,4]:[7,2],h=await hrabia(G,X,{x:sr(...start)[0],y:0,z:sr(...start)[1],ry:0,pek:.42,era:3});if(!ok()){h.koniec();return;}
  G.hr=null;h.a.vis=false;h.a.play('idle');const ob=h.o.position,lt=W.item('latar'),ogn=luna();G.sc.add(ogn);lt.zone(Z);lt.visible=ogn.visible=false;
  let st='chodzi',cel=null,pam=null,cz=0,sd=0,kr=0,cue=-99,wt=0,wp=null,ls=0,wych=0,utk=0,omin=0,blk=0,pr=0;const ZAS=[24,34,48][lat],PR=[[1.05,1.7],[1.2,2.1],[1.35,2.45]][lat];
  q.hr=h;q.stan=()=>({st,x:ob.x,z:ob.z,y:ob.y,pam});q.wyjdz=()=>{ob.set(-1.7,0,-71.4);wych=1;st='szuka';pam=[p.x,p.z];cz=0;cue=G.t;S.music('walc',{vol:.26,fade:1});};
  const punkt=(x,z)=>{const wL=ob.z>-70.1,cL=z>-70.1;if(wL){const a=kom(ob.x,ob.z);if(!cL&&wych){const T=trasa(a,[4,0]);return T.length>1?sr(...T[1]):ob.z>-68.6?sr(4,0):[-1.75,-71.6];}
    const T=trasa(a,z>-42.1?[5,7]:!cL?[4,0]:kom(x,z));if(T.length>1)return sr(...T[1]);if(cL&&z<-42.1&&H(x-ob.x,z-ob.z)<2.4)return[x,z];return sr(...T[0]);}
   if(cL)return H(ob.x+1.75,ob.z+71.4)>.5&&ob.z<-71.2?[-1.75,-71.3]:[-1.75,-68.25];return[x,z];};
  try{await G.until(dt=>{if(!ok())return true;const tu=W.cur==='gar'&&!G.dead&&!G.loading&&!G.falling;h.a.vis=lt.visible=ogn.visible=tu;
   if(!tu){h.do=0;if(G.hr===h)G.hr=null;if(st!=='chodzi'){st='chodzi';wych=0;S.music('groza',{vol:.24,fade:3});const c=sr(...(p.z<-60?[2,6]:[7,2]));ob.set(c[0],0,c[1]);}X.str=0;return false;}
   G.hr=h;const dx=p.x-ob.x,dz=p.z-ob.z,d=H(dx,dz),sw=L.up&&L.r>1,los=d<30&&W.los(ob.x,ob.z,p.x,p.z,Math.max(ob.y,p.y)+1.4,2),wid=!(A.grace>0)&&!G.camF&&(sw&&d<ZAS||los&&d<6&&p.sp>1.6);
   if(wid){if(st==='chodzi'&&G.t-cue>8){S.music('walc',{vol:.24,fade:.8});S.at('silk',{x:ob.x,y:1.4,z:ob.z},{vol:1,ref:7,rate:.7,occ:0});cue=G.t;}st='idzie';pam=[p.x,p.z];cz=0;}else if(st==='idzie'){st='szuka';cz=0;}
   if(st==='chodzi'&&(!cel||H(cel[0]-ob.x,cel[1]-ob.z)<.5)){const c=R()<.6?DR[R()*DR.length|0]:[R()*NI|0,R()*NJ|0];const x=sr(...c),dal=G.t<omin;cel=SL.has(c+'')||dal&&(H(x[0]-p.x,x[1]-p.z)<13||++pr<40&&trasa(kom(ob.x,ob.z),c).some(e=>e+''===kom(p.x,p.z)+''))?null:x;if(cel)pr=0;wt=0;}
   // nie krąży wokół kogoś, kto siedzi cicho: po kilku sekundach odchodzi daleko
   if(st==='chodzi'&&d<9)blk+=dt;else blk=Math.max(0,blk-dt*.4);if(st!=='idzie'&&blk>[4,6,9][lat]&&G.t>omin){omin=G.t+24;blk=0;cel=null;}
   const T=st==='chodzi'?cel:pam;let v=PR[st==='idzie'?1:0]*(st==='szuka'||G.t<omin?1.25:1);
   if(T){const wM=ob.z>-70.1,bez=!wM||st==='idzie'&&los&&p.z>-70.1,kon=()=>{const a=Math.abs(wp[0]-ob.x),b=Math.abs(wp[1]-ob.z);return wM?Math.max(a,b)<1.05&&Math.min(a,b)<.16:H(a,b)<.16;};
    if((wt-=dt)<0||!wp||kon()){wt=.3;wp=bez&&wM||!wM&&p.z<-70.1&&st==='idzie'?[p.x,p.z]:punkt(...T);if(st==='chodzi'){const T2=trasa(kom(ob.x,ob.z),kom(...cel)),c=sr(...T2[T2.length-1]);if(H(c[0]-ob.x,c[1]-ob.z)<1.1)cel=null;}}
    const ex=wp[0]-ob.x,ez=wp[1]-ob.z,e=H(ex,ez)||1;let mx=ex/e*Math.min(e,v*dt),mz=ez/e*Math.min(e,v*dt);
    // idzie środkiem ścieżki, ale kogoś, kto stoi w ciemności, mija drugą stroną, o krok; b to kierunek w poprzek, a gdzie jest on, c gdzie gracz
    if(!bez){const os=Math.abs(ex)>Math.abs(ez)?[Math.sign(ex),0]:[0,Math.sign(ez)],bx=-os[1],bz=os[0],a=-(bx*ex+bz*ez),c=bx*(p.x-wp[0])+bz*(p.z-wp[1]),cb=!sw&&!wid&&los&&d<5?(c>=0?cl(c-1,-1,0):cl(c+1,0,1)):0,w=cl(cb-a,-dt*.95,dt*.95),u=Math.min(Math.abs(os[0]*ex+os[1]*ez),v*dt);mx=os[0]*u+bx*w;mz=os[1]*u+bz*w;}
    const dp=st==='szuka'?H(pam[0]-ob.x,pam[1]-ob.z):9,stoj=st==='szuka'&&(dp<1.7&&W.los(ob.x,ob.z,pam[0],pam[1],1.4,2)||H(mx,mz)<v*dt*.2);
    if(!stoj&&H(mx,mz)>1e-4){const n={x:ob.x+mx,y:ob.y,z:ob.z+mz};if(!sw&&!wid&&p.sp<.3){const a=n.x-p.x,b=n.z-p.z,e=H(a,b)||1;if(e<.95){n.x=p.x+a/e*.95;n.z=p.z+b/e*.95;}}W.push(n,.34,2);const po=H(n.x-ob.x,n.z-ob.z);sd+=po;
     // ktoś albo coś stoi mu na drodze: zawraca
     utk=po<H(mx,mz)*.35?utk+dt:Math.max(0,utk-dt*2);if(utk>1.1&&st!=='idzie'){utk=0;omin=G.t+14;st='chodzi';wp=null;const T3=trasa(kom(ob.x,ob.z),kom(2*ob.x-p.x+(ob.x-p.x)*5,2*ob.z-p.z+(ob.z-p.z)*5));cel=sr(...T3[T3.length-1]);}ob.x=n.x;ob.z=n.z;h.a.o.rotation.y+=wr((los&&wid?Math.atan2(dx,dz):Math.atan2(mx,mz))-h.a.o.rotation.y)*Math.min(1,dt*3.4);}
    // staje tam, gdzie zgasło światło, i nasłuchuje
    if(stoj){cz+=dt;h.a.o.rotation.y+=wr(Math.atan2(pam[0]-ob.x,pam[1]-ob.z)+.55*Math.sin(cz*1.3)-h.a.o.rotation.y)*Math.min(1,dt*2.2);if(cz>[2.5,3.5,5][lat]){st='chodzi';cel=null;S.music('groza',{vol:.24,fade:3});}}}
   const g=W.ground(ob.x,ob.z,ob.y,2,.9);if(g>-50)ob.y+=(g-ob.y)*Math.min(1,dt*5);
   if(sd>1.6){sd=0;kr++;S.at('silk',{x:ob.x,y:ob.y+.5,z:ob.z},{vol:.7,ref:3.4,rate:.75+.12*R()});if(kr&1)S.at('skrzyp',{x:ob.x,y:2.6,z:ob.z},{vol:.42,ref:4,rate:1.5+.25*R(),wet:.2});}
   // latarnia w prawej ręce, kołysze się w rytm kroku
   const a=h.a.o.rotation.y,kx=-Math.cos(a)*.40+Math.sin(a)*.18,kz=Math.sin(a)*.40+Math.cos(a)*.18,ko=.05*Math.sin(G.t*2.3);lt.position.set(ob.x+kx,ob.y,ob.z+kz);lt.rotation.set(.02,a,ko,'YXZ');if((ls-=dt)<0){ls=.4;lt.zone(Z);h.a.light?.();}{const s=2.58*Math.sin(-ko);ogn.position.set(ob.x+kx+Math.sin(a)*.215+Math.cos(a)*s,ob.y+2.59,ob.z+kz+Math.cos(a)*.215-Math.sin(a)*s);}
   h.do=st==='idzie'?32:13;
   X.str=d<11?1:0;if(X.str)G.fearMin=(los?.75:.45)*(1-d/11)+.05;if(sw&&los&&d<9)L.q=Math.max(0,L.q-dt*[.015,.03,.045][lat]);
   if(los&&Math.abs(ob.y-p.y)<2&&d<(sw||wid?1.4:p.sp>.3?.95:.66)){X.str=0;G.fearMin=0;G.caught('count',h.a);}
   return false;});}
  finally{X.str=0;h.koniec();W.kill(lt);ogn.koniec();if(q.hr===h){q.hr=null;q.wyjdz=null;}}}
 // ---------- wejście i wyjście: Turoń do ogrodu nie wchodzi ----------
 bg(()=>{let byl=0;return G.until(()=>{const tu=W.cur==='gar';if(tu&&!byl){byl=1;o.hz();const T=A.turon,g=T&&T.hot;if(T)A.kill();const D=W.D.gar;if(D.open>.05&&p.z>-32&&(g||!f.ogr)){D.slam=1;W.shut('gar');S.at('trzask',{x:0,y:3,z:-25.8},{vol:1,ref:5,occ:0});if(g)for(let i=0;i<3;i++)S.at('stuk',{x:0,y:2.8,z:-25.8},{vol:1.1,rate:.5,ref:5,occ:0,delay:.7+.8*i});}f.ogr=1;}else if(!tu&&byl&&!G.loading){byl=0;o.tr([16,12,9][lat]);}return false;});});
 W.D.ball.pom=()=>!f.lis||W.cur==='hall'&&H(p.x,p.z+6.3)>9;X.zk.push(()=>{W.D.ball.pom=null;});
 // na końcu, bo po powrocie do zapisanej gry ogród jest już wczytany i wszystko dzieje się od razu
 X.przy('gar',Z=>{let ok=1;X.zap(()=>{ok=0;});slady(Z);klapa();
  if(!f.buty){X.kartka('filce',.16,1.926,-97.86,{w:.20,h:.155,rx:-PI/2,rz:.4});
   X.rzecz('buty',-.03,1.922,-98.02,{label:'Weź buty',ry:.35,r:2.2,cos:.4,blysk:{y:.16,r:14,s:1.2},cb:()=>{f.buty=1;E.daj('buty');X.zapis();bg(powrot);}});}
  bg(()=>straz(Z,()=>ok));});
 return q;}
