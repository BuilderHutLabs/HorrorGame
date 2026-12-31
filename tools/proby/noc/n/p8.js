// uwolnienie: TR=b|w; od razu dobre imię, zdjęcia co chwilę
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
const TR=process.env.TR||'b',TG=process.env.TG||'u'+TR,[MX,MZ,MY]=(process.env.MI||'1.5,7.4,.25').split(',').map(Number);
await ev(async()=>{window.G.god=true;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}});
const T=(s,o={})=>ev(async([s,o])=>{const G=window.G,p=G.p,X=G.X;for(let i=0;i<s*30;i++){const m=X.ms.jest()||X.wr.jest();if(o.na&&m){p.yaw=Math.atan2(-(m.x-p.x),-(m.z-p.z));p.pitch=-.04;}if(!G.scena){G.lamp.up=true;G.lamp.q=Math.max(G.lamp.q,.6);}await B.tick(1);if(i%3===0)await new Promise(r=>setTimeout(r,5));if(o.lit&&m?.lit)break;}const m=X.ms.jest()||X.wr.jest();return{t:+G.t.toFixed(1),m:m&&[m.n,m.x,m.z,m.lit,m.trzym].map(v=>typeof v==='number'?+v.toFixed(2):v),im:[G.f.imb,G.f.imw],sc:G.scena,ak:G.actors.length,mbp:G.f.mbp,kkn:G.f.kkn,kn:G.f.kn,sub:document.getElementById('sub')?.textContent?.slice(0,70),use:G.cur&&(typeof G.cur.label==='function'?G.cur.label():G.cur.label),err:window.__err};},[s,o]);
const L=JSON.stringify;
await ev(async([TR,MX,MZ,MY])=>{const G=window.G,X=G.X;window.addEventListener('unhandledrejection',e=>{window.__err=String(e.reason?.stack||e.reason).slice(0,300);});await G.place(MX,1.6,MZ,MY);G.lamp.up=true;for(let i=0;i<20;i++){await B.tick(1);await new Promise(r=>setTimeout(r,12));}X.wr.cd(999);G.f.im={7:{z:0},12:{z:0},3:{z:0}};if(TR==='b')X.ms.stan(3,9);else{G.f.wab=1;X.wr.stan([MX-Math.sin(MY)*3.2,MZ-Math.cos(MY)*3.2,1.6]);}},[TR,MX,MZ,MY]);
console.log('a',L(await T(9,{na:1,lit:1})));console.log('b',L(await T(1,{na:1})));
await ev(TR=>{const X=window.G.X;(TR==='b'?X.im.uwolnij(X.ms.jest()):X.wr.uwolnij(X.wr.jest())).catch(e=>{window.__err=String(e.stack).slice(0,300);});},TR);
const K=(process.env.KL||'2.6,1.8,1.4,1.2,1.6,2,2,2,3').split(',').map(Number);let i=0;for(const s of K){i++;console.log(i,L(await T(s)));await sh(TG+i);}
