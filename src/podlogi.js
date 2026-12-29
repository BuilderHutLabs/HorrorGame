// Podłogi: obluzowane deski, które skrzypią pod krokiem (leżą zawsze w tych samych miejscach, można je obejść albo przejść po nich
// w kucki), i rysy po pazurach przed kryjówkami, które Turoń już zna.
import {pismo} from './kreda.js';
// [sala, x, z, podłoga, obrót, długość]
const DESKI=[['hall',8.12,1.7,7.6,1.57,1.3],['hall',-8.3,2.3,7.6,1.57,1.3],['hall',.6,7.7,7.6,.03,1.3],['dining',15.2,1.75,1.6,.04,1.2],['nurs',14.2,2.35,7.6,.06,1.2],['mir',28.9,5.5,1.6,1.57,1.3],['mir',37.2,6.2,1.6,1.57,1.3],['lib',-12.2,1.2,1.6,1.57,1.1],['lib',-18.8,2.7,1.6,1.57,1.2],['lib',-16.6,-3.75,1.6,.1,1.2]];
export function podlogi(X){const{G,A,L,bg,PI}=X,f=G.f;if(!f.lat)return;const zn=new Set(),SZ=['hall','dining','kit','nurs','lib','por','cha','mir','ora'];
 G.skrz=DESKI.map(d=>[d[1],d[2],d[3],.46]);X.zk.push(()=>{G.skrz=null;});
 for(const s of new Set(DESKI.map(d=>d[0])))X.przy(s,()=>{for(const[z,x,k,y,ry,w]of DESKI)if(z===s)pismo(X,'deska',x,y+.012,k,w,w*.333,ry,{rx:-PI/2});});
 const rysy=e=>{const s=Math.sin(e[4]),c=Math.cos(e[4]);pismo(X,'szpony',e[1]+s*1.05+c*.1,e[2]+.012,e[3]+c*1.05-s*.1,.62,.41,e[4]+.5,{rx:-PI/2});};
 for(const s of SZ)X.przy(s,Z=>{for(const e of Z.J.extra)if(e[0]==='hide'&&A.pam(e)>1){zn.add(e);rysy(e);}X.zap(()=>zn.clear());});
 // świeże rysy: gracz wychodzi i widzi, że ktoś tu był
 let h=null;bg(()=>G.until(()=>{const e=G.hid?.e||null;if(h&&!e&&A.pam(h)>1&&!zn.has(h)){zn.add(h);rysy(h);}h=e;return false;}));}
