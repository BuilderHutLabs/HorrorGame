// Czytanie plików z danymi: JSON z polem "dane" (gzip zapisany jako base64) i rozwijanie tekstur.
// Ten sam kod działa w wątku w tle (watek.js) i, gdy wątków brak, w głównym.
const D=new Uint8Array(256);[...'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/'].forEach((c,i)=>{D[c.charCodeAt(0)]=i;});
function b64(t,a,z){while(z>a&&t[z-1]===61)z--;const n=z-a,o=new Uint8Array(n*3>>2),e=a+(n&~3);let j=0,i=a;for(;i<e;i+=4){const v=D[t[i]]<<18|D[t[i+1]]<<12|D[t[i+2]]<<6|D[t[i+3]];o[j++]=v>>16;o[j++]=v>>8;o[j++]=v;}
 if(z-i>1){const v=D[t[i]]<<18|D[t[i+1]]<<12|(z-i>2?D[t[i+2]]<<6:0);o[j++]=v>>16;if(z-i>2)o[j++]=v>>8;}return o;}
// pobieranie z powtórkami: przy zerwanym połączeniu próbuje do skutku, każdy inny błąd zgłasza po czterech próbach
export const siec={slabo:null};
export async function uparcie(f){for(let i=0;;i++)try{return await f();}catch(e){const s=/ (408|429|5\d\d)$|fetch|network|load failed/i.test(String(e&&e.message||e));if(i>2&&!s)throw e;if(i>1&&s)siec.slabo?.();await new Promise(r=>setTimeout(r,Math.min(3000,500*(i+1))));}}
const KEY=[...'"dane":"'].map(c=>c.charCodeAt(0));
export async function read(u){const r=await fetch(u);if(!r.ok)throw Error(u.split('/').pop()+' '+r.status);const t=new Uint8Array(await r.arrayBuffer());let a=0;const m=Math.min(2000,t.length);find:for(;a<m;a++){for(let k=0;k<8;k++)if(t[a+k]!==KEY[k])continue find;break;}
 if(a>=m)throw Error(u.split('/').pop()+' uszkodzony');const b=b64(t,a+8,t.lastIndexOf(34));return new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());}
// tekstura: słownik kolorów i wzorów bloków 4×4 → bloki ETC1 dla telefonu albo zwykłe piksele
const MODT=[[2,8],[5,17],[9,29],[13,42],[18,60],[24,80],[33,106],[47,183]];
export function etk(b,etc){const dv=new DataView(b.buffer,b.byteOffset),w=dv.getUint16(4,true),h=dv.getUint16(6,true),nl=dv.getUint16(8,true),nc=dv.getUint16(10,true),ns=dv.getUint32(12,true);let o=16;const pal=n=>{const p=new Uint8Array(n*4);for(let k=0;k<4;k++)for(let i=0;i<n;i++)p[i*4+k]=b[o++];return p;},C=pal(nc),S=pal(ns);let N=0;const lv=[];for(let i=0,x=w,y=h;i<nl;i++){const bx=Math.max(1,x+3>>2),by=Math.max(1,y+3>>2);lv.push([x,y,bx,by,N]);N+=bx*by;x=Math.max(1,x>>1);y=Math.max(1,y>>1);}
 const lo=o,hi=o+N,sl=o+2*N,sh=o+3*N;let c=0;const M=[];
 if(etc){const E=new Uint8Array(N*8);for(let i=0;i<N;i++){c=c+b[lo+i]+(b[hi+i]<<8)&0xffff;const a=c*4,s=(b[sl+i]|b[sh+i]<<8)*4,q=i*8;E[q]=C[a];E[q+1]=C[a+1];E[q+2]=C[a+2];E[q+3]=C[a+3];E[q+4]=S[s];E[q+5]=S[s+1];E[q+6]=S[s+2];E[q+7]=S[s+3];}
  for(const[x,y,bx,by,n]of lv)M.push({data:E.subarray(n*8,(n+bx*by)*8),width:x,height:y});return{w,h,etc:true,M,own:[E.buffer]};}
 for(const[x,y,bx,by,n]of lv){const E=new Uint8Array(x*y*4);for(let j=0;j<by;j++)for(let i=0;i<bx;i++){const z=n+j*bx+i;c=c+b[lo+z]+(b[hi+z]<<8)&0xffff;const a=c*4,s=(b[sl+z]|b[sh+z]<<8)*4;let r=C[a]>>3,g=C[a+1]>>3,l=C[a+2]>>3;r=r<<3|r>>2;g=g<<3|g>>2;l=l<<3|l>>2;const T=MODT[C[a+3]>>5],ms=S[s]<<8|S[s+1],ls=S[s+2]<<8|S[s+3];
   for(let k=0;k<16;k++){const px=i*4+(k>>2),py=j*4+(k&3);if(px>=x||py>=y)continue;const m=ms>>k&1,u=ls>>k&1,d=(m?-1:1)*T[u],q=(py*x+px)*4;E[q]=Math.max(0,Math.min(255,r+d));E[q+1]=Math.max(0,Math.min(255,g+d));E[q+2]=Math.max(0,Math.min(255,l+d));E[q+3]=255;}}
  M.push({data:E,width:x,height:y});}
 return{w,h,etc:false,M,own:M.map(m=>m.data.buffer)};}
// zadanie: {u: adres, k: 't' tekstura | 'b' bajty, etc}
export async function run(m){const b=await read(m.u);if(m.k==='t')return etk(b,m.etc);return{b,own:[b.buffer]};}
