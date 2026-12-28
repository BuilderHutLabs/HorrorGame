require('/home/user/w/n/lib.js');const{sh,st}=mk(ev,shot);
for(let i=0;i<5;i++)await st(4);
await ev(()=>{const U=window.__ui.ui,o=U.end.bind(U);window.__KON=0;U.end=(...a)=>{window.__KON=a;G.manual=true;return o(...a);};});
await ev(async()=>{await B.go(-11.6,-4.75,{y:7.6,r:.4,max:10});B.face(-10.75,-4.75);G.p.pitch=-1.1;await B.tick(10);await B.use('Weź gazetę',{n:20});});
const kro=n=>ev(async n=>{for(let i=0;i<n&&!window.__KON;i++){G.step(1/30);await new Promise(r=>setTimeout(r,2));}return JSON.stringify([!!window.__KON,G.rece.on&&G.rece.id]);},n);
let k=0;for(let i=0;i<14;i++){const r=await kro(45);console.log(i,r);if(/true/.test(r.slice(0,6)))break;if(!/false\]/.test(r)){await ev(()=>{for(let i=0;i<50;i++)G.rece.tick(1/30);G.rece.draw();});await shot(PRE+'_rz'+k++);await ev(()=>{G.rece.odloz(1);});await sleep(200);}}
await sleep(1500);await shot(PRE+'_koniec');console.log(await ev(()=>JSON.stringify(window.__KON)));
