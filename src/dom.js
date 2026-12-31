// Dom po północy: wszystko, co powtarza się każdej nocy ze swobodnym chodzeniem. Turoń, który wraca, Hrabia, który przychodzi do światła,
// niedźwiedź, nafta, podłogi, kryjówki, kieliszki i boczne skrzydła. Zagadki należą do nocy (noc.js, pon.js), a tu jest to, czego się w niej boisz.
// o.ogrod: czy działa sala balowa z tancerzami i ogród; o.pokojeHr(): gdzie Hrabia nie przychodzi; o.zajete(): trwa scena i nikt nie ma prawa wejść
import {S} from './audio.js';
import {PKT,droga} from './drogi.js';
import {pokoj} from './drzwi.js';
import {hrabia} from './hrabia.js';
import {strych} from './strych.js';
import {zachod} from './zachod.js';
import {wschod} from './wschod.js';
import {ogrod} from './ogrod.js';
import {mis as mis_} from './mis.js';
import {nafta} from './nafta.js';
import {podlogi} from './podlogi.js';
import {FS} from './szatnia.js';
const R=Math.random;
// emaliowana tabliczka: biała, z granatową obwódką i odpryskami
const emalia=()=>{const W=1024,H=512,c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');let z=37;const r=()=>{z=(z*16807)%2147483647;return z/2147483647;};x.fillStyle='#16203c';x.fillRect(0,0,W,H);for(let i=0;i<500;i++){x.globalAlpha=.03+.05*r();x.fillStyle=r()<.5?'#000':'#8fa0c8';x.fillRect(r()*W,r()*H,2+r()*60,1+r()*3);}x.globalAlpha=1;x.strokeStyle='#ddd9ca';x.lineWidth=12;x.strokeRect(26,26,W-52,H-52);x.lineWidth=4;x.strokeRect(46,46,W-92,H-92);x.fillStyle='#e6e2d2';x.textAlign='center';x.font='700 150px Cinzel, serif';x.fillText('SZATNIA',W/2,238,W-150);x.font='italic 600 52px Corm, serif';x.fillText('Za rzeczy pozostawione w kieszeniach',W/2,334,W-130);x.fillText('pałac nie odpowiada.',W/2,398);
 for(const[a,b,q]of[[40,470,60],[985,52,46],[70,60,26],[930,455,38],[512,488,30]]){x.fillStyle='#2a1509';x.beginPath();for(let i=0;i<=16;i++){const t=i/16*6.283,k=q*(.6+.5*r());x[i?'lineTo':'moveTo'](a+Math.cos(t)*k,b+Math.sin(t)*k*.8);}x.fill();x.strokeStyle='#5c3216';x.lineWidth=5;x.stroke();}for(const X_ of[70,W-70]){x.fillStyle='#3a2a16';x.beginPath();x.arc(X_,H/2,11,0,7);x.fill();}return c;};
export const dom=(X,o={})=>{const{G,W,A,L,p,H,PI,bg}=X,iz=X.iz,f=G.f,lat=f.lat,gdzie=()=>pokoj(p.x,p.y,p.z);
 // tr: za ile Turoń znów wejdzie do domu; bs: scena sama pilnuje strachu
 const q={gdzie,tr:0,bs:0};const zaj=()=>!!o.zajete?.();
 // ---------- Turoń ----------
 const daleko=q.daleko=()=>{const D=droga([[A.blisko(p.x,p.z,p.y),0]],null,e=>e.l);let b='r2',m=0;for(const n in D)if(D[n]<9e8&&D[n]>m&&!'tuls'.includes(n[0])&&(W.D.por.open>.5||!'oae'.includes(n[0]))&&(n[0]!=='q'||!W.D.ball.lock)&&(n[0]!=='f'||!W.D.szat.lock)){m=D[n];b=n;}return b;};
 // miejsce w połowie drogi: na tyle blisko, żeby zaraz tu był, i na tyle daleko, żeby nikt nie widział, skąd wyszedł
 const srednio=q.srednio=(d0,d1)=>{const D=droga([[A.blisko(p.x,p.z,p.y),0]],null,e=>e.l),L=[];for(const n in D){const a=PKT[n];if(D[n]<d0||D[n]>d1||'tuls'.includes(n[0])||n[0]==='q'&&W.D.ball.lock||n[0]==='f'&&W.D.szat.lock||Math.abs(a[2]-p.y)<2.2&&W.los(p.x,p.z,a[0],a[1],p.y+1.4,2))continue;L.push(n);}return L.length?L[R()*L.length|0]:null;};
 const tur=q.tur=async n=>{const a=PKT[n],T=await A.spawn(a[0],a[1],a[2],null,{prac:0});T.na=n;return T;};
 const idz=q.idz=(x,z,y,why,dl)=>{const T=A.turon;if(!T||T.hot||T.mode==='bite'||T.mode==='rwie')return;T.why=why;T.tx=x;T.tz=z;T.ty=y;T.srch=2;T.pk=0;T.F=null;T.L=[];T.mode='idzie';T.t=0;T.dl=dl;};
 // coś w domu wrzasnęło: idzie prosto tam, skądkolwiek jest
 q.wolaj=async(x,z,y,why,n)=>{f.tur=1;q.tr=9;if(!A.turon||A.turon.off)await tur(n||srednio(...[[28,42],[19,31],[14,25]][lat])||daleko());const T=A.turon;if(T&&T.mode!=='bite')idz(x,z,y,why,90);};
 iz.poSmierci=()=>{q.tr=[24,16,12][lat];hz();X.nf.wstan();q.poSmierci?.();};X.pj.onkoniec=v=>{q.tr=v;};X.pj.start();bg(()=>G.until(dt=>{if(!f.tur||A.turon||W.cur==='gar'||X.pj.gon()||G.dead||G.falling||G.loading||G.wv||zaj())return false;if((q.tr-=dt)>0)return false;q.tr=6;bg(()=>tur(daleko()));return false;}));
 // ---------- Hrabia: przychodzi do światła. Rusza się, kiedy nikt na niego nie patrzy; zgaszonej lampy nie widzi ----------
 let h=null,lt=0,cd=10,ak=0,nw=0,wy=0,mis=0;const T0=[16,9.5,7.5][lat],hz=q.hz=()=>{ak=0;lt=0;cd=10;if(h){h.do=0;h.k=0;h.a.vis=false;if(G.hr===h)G.hr=null;}};
 q.hr=()=>ak?h:null;q.jestHr=()=>h;q.blok=v=>{mis=v;};
 const wolnoHr=()=>f.bal1&&L.up&&L.r>2&&!G.full&&!G.wv&&!G.dead&&!G.hid&&!G.camF&&G.lockMove<=0&&!iz.wPrac()&&!f.ucz&&!mis&&!zaj()&&!(A.turon&&(A.turon.hot||A.turon.nd<9));
 // ile jest za punktem do ściany, patrząc od gracza: prawdziwy cień potrzebuje ściany
 q.sciana=(x,z,y)=>{const D=H(x-p.x,z-p.z)||1,ux=(x-p.x)/D,uz=(z-p.z)/D;let w=0;while(w<9&&W.los(x+ux*w,z+uz*w,x+ux*(w+.4),z+uz*(w+.4),y+1.7,2))w+=.4;return w;};
 const miejsce=q.miejsce=(d0=4.8,d1=14,ok)=>{const r=gdzie();let b=null,bs=-1e9;for(const n of A.trasy.PO[r]||[]){if('tu'.includes(n[0]))continue;const a=PKT[n];if(Math.abs(a[2]-p.y)>1.2)continue;const x=a[0]-p.x,z=a[1]-p.z,d=H(x,z);if(d<d0||d>d1||!W.los(p.x,p.z,a[0],a[1],p.y+1.3,2)||ok&&!ok(a))continue;const s=Math.min(d,8)+4*(-Math.sin(p.yaw)*x-Math.cos(p.yaw)*z)/d+R();if(s>bs){bs=s;b=a;}}return b;};
 // Hrabia staje w punkcie m=[x,z,y] twarzą do gracza
 const stan=q.stanHr=(m,mu=1)=>{const o=h.o.position;ak=1;wy=0;nw=.6;o.set(m[0],m[2],m[1]);h.a.o.rotation.y=Math.atan2(p.x-o.x,p.z-o.z);const Z=W.Z[W.cur];if(Z)h.a.at?.(o.x,o.y,o.z,h.a.o.rotation.y,Z);h.a.vis=true;h.do=34;h.k=8;G.hr=h;if(mu)S.music('walc',{vol:.20,fade:1.2});S.at('silk',{x:o.x,y:o.y+1,z:o.z},{vol:1,ref:5,occ:0,rate:.7});};
 X.hrS=()=>({ak,lt,cd,w:wolnoHr(),m:miejsce(),h:!!h});
 bg(async()=>{await G.until(()=>f.bal1&&f.tab&&gdzie());h=await hrabia(G,X,{x:0,y:-30,z:0,ry:0,pek:o.pek??.42,era:3});h.a.vis=false;h.a.play('idle');G.hr=null;
  await G.until(dt=>{cd-=dt;const o=h.o.position;
   if(!ak){lt=wolnoHr()?lt+dt:Math.max(0,lt-dt*1.5);if(lt>T0&&cd<0){const m=miejsce();if(!m){lt-=1.5;return false;}stan(m);}return false;}
   const d=H(o.x-p.x,o.z-p.z),wid=A.seen({x:o.x,y:o.y,z:o.z});
   if(!L.up||L.r<1||G.dead||G.hid||d>17||Math.abs(o.y-p.y)>2.6){h.do=0;wy+=dt;if(wy>.75||G.dead){hz();cd=[9,6,4.5][lat];if(!G.dead){S.music('groza',{vol:.24,fade:4});S.at('blow',{x:o.x,y:o.y+1.6,z:o.z},{vol:.5,ref:4,occ:0});}}return false;}
   wy=0;h.do=34;h.zwroc(p.x,p.z,wid?0:1);if(h.cel)return false;L.q=Math.max(0,L.q-dt*[.02,.035,.05][lat]);G.fearMin=Math.max(.2,.75*(1-d/8));
   // krok w stronę światła, dopóki nikt nie patrzy
   if(!wid){nw-=dt;if(nw<0){nw=[1.5,1.05,.85][lat];const s=Math.min(d-.9,1.7),v={x:o.x+(p.x-o.x)/d*s,y:o.y,z:o.z+(p.z-o.z)/d*s};W.push(v,.3,2);const g=W.ground(v.x,v.z,o.y,2,.6,1);if(g>-50)o.set(v.x,g,v.z);S.at('silk',{x:o.x,y:o.y+.6,z:o.z},{vol:.8,ref:3,occ:0,rate:.75+.1*R()});}}else nw=Math.max(nw,.45);
   if(d<1.25){G.fearMin=0;G.caught('count',h.a);if(!G.dead)hz();}return false;});});
 bg(()=>G.until(()=>{if(!ak&&!f.ucz&&G.fearMin>0&&!G.wv&&!q.bs&&!X.str&&!zaj())G.fearMin=0;return false;}));
 // ---------- niedźwiedź i nafta ----------
 X.ms=mis_(X,{gdzie:()=>{const r=gdzie();return r==='ball'?'':r;},miejsce,zajety:()=>ak>0||zaj(),blok:v=>{mis=v;},cd:0,...o.mis});X.nf=nafta(X);
 // ---------- kryjówki, które należą do sali, i kieliszki: brzęk szkła odciąga Turonia ----------
 const kryj=q.kryj=(Z,L)=>{Z.J.extra.push(...L);X.zap(()=>{for(const e of L){const i=Z.J.extra.indexOf(e);if(i>=0)Z.J.extra.splice(i,1);}});},szklo=q.szklo=(id,x,y,z)=>{if(f.kie?.[id])return;const u=X.rz.put(x,y,z);u.cb0=()=>{(f.kie=f.kie||{})[id]=1;X.zapis();};};
 const tr=v=>{if(!A.turon)q.tr=Math.min(q.tr,v);};strych(X);zachod(X,{szklo,idz,tr});X.ws=wschod(X,{szklo,kryj,idz,tr});if(o.ogrod)X.og=ogrod(X,{szklo,idz,hz,tr:v=>{if(!A.turon)q.tr=v;}});
 X.przy('dining',Z=>kryj(Z,[['hide',14.05,1.6,3.75,0,'obrus',.62]]));
 X.przy('lib',Z=>{kryj(Z,[X.pj.kryjowka,['hide',-15.6,1.6,-5.72,0,'blat',.60],['hide',-15.7,1.6,3.72,0,'blat',.58]]);szklo('b1',-14.62,2.38,3.62);szklo('b2',-15.05,2.40,-5.05);szklo('b3',-14.72,2.40,-5.22);});
 // ---------- szatnia: tabliczka w sieni, kryjówka między płaszczami, dzwonek na ladzie, który słychać w całym domu ----------
 X.przy('hall',()=>X.plansza(emalia(),4.05,3.3,-5.93,1.16,.58,{N:[.72,.74,.76],T:[1,1,1],pN:[1,.42,.25,0],pT:[1,.25,.35,0]}));
 X.przy('szat',Z=>{kryj(Z,[['hide',-3.4,FS,7.25,PI,'pranie']]);let c=-9;G.on('Zadzwoń',6.05,FS+1.10,1.95,1.9,()=>{if(G.t<c)return;c=G.t+1.1;S.at('dzwonek',{x:6.05,y:FS+1.15,z:1.95},{vol:1,ref:3.4,occ:0,rate:1.5});G.noise(6.05,1.95,14,'dzwonek',FS);},{cos:.72,w:.9,if:()=>!G.camF});});
 podlogi(X);
 return q;};
