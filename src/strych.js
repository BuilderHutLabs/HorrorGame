// Strych nad pracownią: dziewiętnaście takich samych walizek, po jednej na każdy rok, i puste miejsce obrysowane kredą.
// Walizki są tylko po zgaszeniu lampy: w 1914 roku nikt ich jeszcze nie przywiózł.
import {S} from './audio.js';
const C=[-10.83,14.2,-.62],ROW=[-15.75,-.35,.25],OTW=-1.95;
export function strych(X){const{G,W,A,L,p,H,sst,bg}=X,f=G.f,E=X.eq,ciemno=()=>!(G.full||L.r>1);
 // zamki pozostałych walizek odskakują po kolei, od najstarszej, a na końcu rusza fotel
 const zatrzaski=async()=>{f.zat=1;await G.wait(.9);for(let i=0;i<18;i++){const q={x:ROW[0]+i*ROW[2],y:14.6,z:ROW[1]+.3};for(const d of[0,.055])S.at('zatrzask',{...q,x:q.x-.08+d},{vol:.5+.028*i,rate:.86+.02*i+.05*Math.random(),ref:2.2,occ:0,delay:d});await G.wait(.30-.012*i);}
  G.shock=Math.max(G.shock,.16);await G.wait(1.5);fotel();};
 const fotel=()=>{const o=X.iz.obj('bujak');if(!o||f.fot)return;f.fot=1;o.rotation.order='YXZ';let t=0,k=-1;bg(()=>G.until(dt=>{const o=X.iz.obj('bujak');if(!o||(t+=dt)>17)return true;const a=.17*sst(0,1.2,t)*Math.exp(-t*.13),s=t*2.9;o.rotation.x=a*Math.sin(s);const n=Math.floor(s/Math.PI);if(n!==k){k=n;if(a>.01)S.at('kolys',{x:-10.7,y:14.3,z:-1.7},{vol:Math.min(1,a*7),rate:.86+.1*Math.random(),ref:2.4,occ:0});}return false;}));};
 X.przy('tow',()=>{X.prop('wald',...C,0,0,0,1,1);const w=X.prop('walg',C[0],C[1]+.1144,C[2],0,f.wal?OTW:0,0,1,1);
  const srodek=()=>{if(f.lat&&!f.wsw)X.rzecz('swiec',C[0]+.20,C[1]+.034,C[2]+.31,{rz:Math.PI/2,ry:.35,era:1,label:'Weź świecę',r:1.9,cos:.72,wg:.55,if:ciemno,blysk:{s:.7},cb:()=>{f.wsw=1;E.daj('swieca');}});
   X.kartka('ogl33',C[0]-.10,C[1]+.026,C[2]+.27,{w:.23,h:.171,rx:-Math.PI/2,ry:.16,era:1,l:'Obejrzyj ogłoszenie',r:1.9,cos:.72,wg:.9,if:ciemno,cb:()=>{if(!f.zat)bg(zatrzaski);}});};
  if(f.wal)return srodek();
  const b=X.blysk.add(C[0],C[1]+.22,C[2]+.40,{if:ciemno}),u=G.on('Otwórz walizkę',C[0],C[1]+.3,C[2]+.3,2.1,()=>{G.off(u);X.blysk.rm(b);f.wal=1;S.at('zatrzask',{x:C[0]-.2,y:14.3,z:C[2]+.45},{vol:1,ref:2,occ:0});S.at('zatrzask',{x:C[0]+.2,y:14.3,z:C[2]+.45},{vol:1,ref:2,occ:0,delay:.32});G.look(C[0],C[1]+.1,C[2]+.25,1.);let t=0;
   bg(async()=>{await G.wait(.7);S.at('szafa',{x:C[0],y:14.3,z:C[2]},{vol:.45,rate:1.5,ref:2,occ:0});srodek();await G.until(dt=>{t+=dt;w.rotation.x=OTW*sst(0,1.1,t);return t>1.1;});X.zapis();});},{cos:.5,if:ciemno});X.zap(()=>X.blysk.rm(b));});}
