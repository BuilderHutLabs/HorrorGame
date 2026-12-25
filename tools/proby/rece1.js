// zdjęcia rzeczy w dłoniach: ID="a,b,c" ; przód i tył
const L=(process.env.ID||'teatrzyk').split(',');await ev(async()=>{await B.tick(6);window.__msk=1;G.px=+1;G.resize();if(!G.lamp.have){G.lamp.have=true;}G.lamp.up=true;for(let i=0;i<4;i++)await B.tick(10);G.exT=0;G.draw();});
for(const q of L){const[id,arg]=q.split(':');const r=await ev(async([id,arg])=>{const t=performance.now();window.PR=G.rece.wez(id,...(arg?[arg]:[]));for(let i=0;i<300&&!G.rece.on;i++)await new Promise(r=>setTimeout(r,20));if(!G.rece.on)return'nie';G.px=window.DP||2;G.resize();G.rece.cap=0;return Math.round(performance.now()-t);},[id,arg]).catch(e=>e.message);console.log(id,r);
 if(process.env.SW)await ev(()=>{G.rece.n=9;G.draw();});for(const s of['a','b']){await ev(async s=>{const R=G.rece;if(!R.on)return;if(s==='b')R.odwroc();for(let i=0;i<50;i++)R.tick(1/30);R.draw();R.draw();},s);await shot('rk_'+id+(arg||'')+s);}
 await ev(async()=>{G.rece.odloz(1);await window.PR;});}
console.log(await ev(()=>B.out()));
