// Ciche zdarzenia nocy: piłka, która wytacza się z ciemności. Niedźwiedź jest w mis.js.
import {S} from './audio.js';
export function strachy(X){const{G,W,A,L,p,H,PI,cl,sst,bg}=X,wr=a=>Math.atan2(Math.sin(a),Math.cos(a)),q={};
 // piłka toczy się od strony, w którą nikt nie patrzy, i zatrzymuje się przy nogach
 q.pilka=async(x,y,z,o={})=>{const b=X.prop('pilka',x,y+.115,z);let v=o.v||2.1,t=0,pk=0;S.at('pilka',b.position,{vol:.9,ref:3,occ:0});await G.until(dt=>{t+=dt;const dx=p.x-b.position.x,dz=p.z-b.position.z,d=H(dx,dz)||1;if(d<.55)v*=Math.exp(-dt*6);v*=Math.exp(-dt*.42);const u={x:b.position.x+dx/d*v*dt,y,z:b.position.z+dz/d*v*dt};W.push(u,.12,3);b.position.x=u.x;b.position.z=u.z;b.rotation.x+=v*dt/.115;if((pk-=dt)<0&&v>.5){pk=1.1;S.at('pilka',b.position,{vol:.35*v,ref:3,occ:0});}return v<.2||t>7;});G.on('Obejrzyj piłkę',b.position.x,b.position.y+.3,b.position.z,1.8,()=>X.note('pilka'),{cos:.4});return b;};
 return q;}
