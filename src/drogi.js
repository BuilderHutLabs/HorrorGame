// Drogi po domu: punkty i proste odcinki między nimi. Chodzi po nich Turoń, a Hrabia staje na nich w głębi sali.
// Każdy odcinek sprawdza próba tools/proby/drogi.js: da się nim przejść bez ocierania o meble.
const H=Math.hypot;
export const PKT={
 h1:[0,3.5,1.6],h2:[0,7.2,1.6],h3:[5.2,4,1.6],h4:[-5.2,4,1.6],h5:[8.5,4,1.6],h6:[-8.5,4,1.6],h7:[5.2,-1.4,1.6],h8:[-5.2,-1.4,1.6],
 p1:[0,-4.6,4.6],g1:[-8.2,-4.7,7.6],g2:[-8.3,.6,7.6],g3:[-8.3,4,7.6],g4:[-8.3,7.7,7.6],g5:[0,7.7,7.6],g6:[8.3,7.7,7.6],g7:[8.3,4,7.6],g8:[8.3,-.8,7.6],g9:[8.2,-4.7,7.6],
 d1:[10.9,4,1.6],d2:[11.3,2.2,1.6],d3:[15.8,1.7,1.6],d4:[20.4,2.2,1.6],d5:[20.6,5.8,1.6],d6:[15.8,6.8,1.6],d7:[11.8,6.7,1.6],d8:[11.6,5.1,1.6],k0:[19.6,.4,1.6],k1:[19.6,-2.2,1.6],k2:[18.2,-3.05,1.6],k3:[16.9,-3.05,1.6],
 c0:[10.65,-3.05,-2.6],cA:[10.7,-1.75,-2.6],c1:[11.6,-.8,-2.6],c2:[14,-.7,-2.6],c3:[18.6,-.7,-2.6],c4:[18.9,-4.9,-2.6],c5:[14.5,-6,-2.6],c6:[19.2,2.6,-2.6],c7:[15.4,2.6,-2.6],c8:[11.7,2.7,-2.6],c9:[11.7,6,-2.6],c10:[15.2,6.3,-2.6],c11:[19.4,6,-2.6],c12:[19.8,-6.8,-2.6],
 r0:[22.6,-4.8,-2.6],r1:[30.3,-4.7,-2.6],r2:[36,-4.7,-2.6],r3:[41.4,-4.7,-2.6],r4:[30.3,-2.4,-2.6],r5:[30.9,-.6,-2.6],r6:[36,-7,-2.6],r7:[36,-9.2,-2.6],
 n1:[11.2,4,7.6],n2:[12.6,3,7.6],n3:[14.6,2.4,7.6],n4:[17.3,3.2,7.6],n5:[17.3,6.6,7.6],n6:[12.2,.9,7.6],n7:[15.6,.4,7.6],b1:[12.2,-2.4,7.6],b2:[12.2,-4.8,7.6],b3:[16.4,-4.6,7.6],b4:[11,-4.8,7.6],
 l1:[-11,4,1.6],l2:[-12.2,4.1,1.6],l3:[-11.7,6.55,1.6],l5:[-18.9,6.55,1.6],l6:[-18.7,3.6,1.6],l7:[-18.9,1.7,1.6],l8:[-12.2,2.2,1.6],l9:[-12.2,-.4,1.6],lA:[-18.9,-.4,1.6],
 u0:[-12.4,1.16,1.6],u1:[-20.2,1.16,7],u2:[-20.3,-.2,7],u3:[-11,-.2,7],u4:[-11,3.9,7.02],
 s1:[-12.2,-2.6,1.6],s2:[-13.4,-3.4,1.6],s3:[-18.6,-3.9,1.6],s4:[-19.2,-6.2,1.6],s5:[-15.6,-7.7,1.6],s6:[-12.3,-6.6,1.6],
 t1:[-11.2,-4.8,7.6],t2:[-13.2,-4.6,7.6],t3:[-17.4,-5.4,7.6]};
export const ODC='h1-h2 h1-h3 h1-h4 h3-h5 h4-h6 h3-h7 h4-h8 h1-p1 p1-g1 p1-g9 g1-g2 g2-g3 g3-g4 g4-g5 g5-g6 g6-g7 g7-g8 g8-g9 h5-d1:din d1-d2 d2-d3 d3-d4 d5-d6 d6-d7 d7-d8 d8-d1 d4-k0 k0-k1:pan k1-k2 k2-k3 k3-c0 c0-cA cA-c1 c1-c2 c2-c3 c3-c4 c4-c12 c4-c5 c3-c6 c6-c7 c7-c8 c8-c1 c8-c9 c9-c10 c10-c11 c11-c6 c4-r0 r0-r1 r1-r2 r2-r3 r1-r4 r4-r5 r2-r6 r6-r7 g7-n1:nurs n1-n2 n2-n3 n3-n4 n4-n5 n2-n6 n6-n7 n7-n3 n6-b1:nb b1-b2 b2-b3 b2-b4 b4-g9:bed h6-l1:lib l1-l2 l2-l3 l3-l5 l5-l6 l6-l7 l7-lA lA-l9 l2-l8 l8-u0 u0-l9 u0-u1 u1-u2 u2-u3 u3-u4 u4-g3:up l9-s1:stu s1-s2 s2-s3 s3-s4 s4-s5 s5-s6 s6-s1 g1-t1:tow t1-t2 t2-t3'.split(' ').map(q=>{const[e,d]=q.split(':'),[a,b]=e.split('-');return{a,b,d:d||null,l:H(PKT[a][0]-PKT[b][0],PKT[a][1]-PKT[b][1],PKT[a][2]-PKT[b][2])};});
const SAS={};for(const e of ODC){(SAS[e.a]=SAS[e.a]||[]).push([e.b,e]);(SAS[e.b]=SAS[e.b]||[]).push([e.a,e]);}
export const sasiedzi=n=>SAS[n]||[];
// najkrótsza droga od punktów startowych [[nazwa, koszt]] do celu; koszt(e) może zamknąć odcinek (Infinity)
export function droga(od,cel,koszt=e=>e.l){const D={},P={},Q=[];for(const[n,k]of od)if(!(D[n]<=k)){D[n]=k;P[n]=null;Q.push(n);}const got=new Set();for(;;){let b=null,bd=1e9;for(const n of Q)if(!got.has(n)&&D[n]<bd){bd=D[n];b=n;}if(!b||bd>9e8)break;if(b===cel)break;got.add(b);for(const[m,e]of SAS[b]||[]){const k=bd+koszt(e,b,m);if(k<(D[m]??1e9)){D[m]=k;P[m]=b;Q.push(m);}}}
 if(cel==null)return D;if(!(D[cel]<9e8))return null;const L=[];for(let n=cel;n;n=P[n])L.unshift(n);return{L,d:D[cel]};}
