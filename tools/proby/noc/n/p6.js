// imiona: cień straszydła, lista imion, dobre albo złe imię. TR=b|w (kto), OK=1|0 (dobre / złe), CI=1 (najpierw cień)
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
const [MX,MZ,MY]=(process.env.MI||'1.5,7.4,.25').split(',').map(Number);const TR=process.env.TR||'b',OK=+(process.env.OK??1),CI=+(process.env.CI??1),TG=process.env.TG||'n'+TR+OK;
await ev(async()=>{window.G.god=true;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}});
const T=(s,o={})=>ev(async([s,o])=>{const G=window.G,p=G.p,X=G.X;let e='';for(let i=0;i<s*30;i++){if(o.na){const m=X.ms.jest()||X.wr.jest();if(m){p.yaw=Math.atan2(-(m.x-p.x),-(m.z-p.z));p.pitch=-.06;}}if(o.lamp!=null&&G.lockMove<=0)G.lamp.up=!!o.lamp;G.lamp.q=Math.max(G.lamp.q,.6);await B.tick(1);if(i%3===0)await new Promise(r=>setTimeout(r,6));}const m=X.ms.jest()||X.wr.jest(),h=G.hr;return{t:+G.t.toFixed(1),m:m&&[m.x,m.y,m.z,m.lit,m.slucha,m.trzym,m.wl].map(v=>typeof v==='number'?+v.toFixed(2):v),h:h&&[h.o.position.x,h.o.position.z,h.k].map(v=>+v.toFixed(1)),cm:[G.f.cmb,G.f.cmw],im:[G.f.imb,G.f.imw],p2:document.querySelector('#p2')?.textContent||G.dr2,mbp:G.f.mbp,kkn:G.f.kkn,T:G.ai.turon&&[G.ai.turon.mode,G.ai.turon.x,G.ai.turon.y,G.ai.turon.z].map(v=>typeof v==='number'?+v.toFixed(1):v),fps:G.actors.length,sub:document.getElementById('sub')?.textContent?.slice(0,60),bl:window.__err||''};},[s,o]);
const L=JSON.stringify;
await ev(async([TR,MX,MZ,MY])=>{const G=window.G,X=G.X;window.addEventListener('unhandledrejection',e=>{window.__err=String(e.reason?.stack||e.reason).slice(0,300);});await G.place(MX,1.6,MZ,MY);G.lamp.up=true;for(let i=0;i<20;i++){await B.tick(1);await new Promise(r=>setTimeout(r,12));}X.wr.cd(999);G.f.im={7:{z:0},12:{z:0},3:{z:0}};if(TR==='b')X.ms.stan(3,9);else{G.f.wab=1;X.wr.stan([MX-Math.sin(MY)*3.2,MZ-Math.cos(MY)*3.2,1.6]);}},[TR,MX,MZ,MY]);
console.log('a',L(await T(TR==='b'?+(process.env.TA||9):1.6,{na:1,lamp:1})));await sh(TG+'a');
if(CI){console.log('b',L(await T(2.4,{na:1,lamp:1})));await sh(TG+'b');console.log('c',L(await T(1.6,{na:1})));await sh(TG+'c');console.log('d',L(await T(5.2,{na:1})));}
console.log('p',L(await ev(()=>{const G=window.G;const r={dr:!!G.dr2,if:G.drugi?.if()};window.__ui.inp.toss=true;return r;})));
console.log('l',L(await T(.4)),await ev(()=>document.querySelector('#lista')?.innerText));await sh(TG+'l');
await ev(([TR,OK])=>{const nr=TR==='b'?7:12,N=[3,7,12],i=N.indexOf(OK?nr:3);document.querySelectorAll('#liL button')[i]?.click();},[TR,OK]);
const K=OK?[[1.2,'1'],[2.2,'2'],[2.2,'3'],[1.6,'4'],[1.4,'5'],[2,'6'],[3,'7'],[2,'8'],[3,'9']]:[[1.2,'1'],[.5,'2'],[.5,'3'],[2.5,'4']];
for(const[s,n]of K){console.log(n,L(await T(s)));await sh(TG+n);}
