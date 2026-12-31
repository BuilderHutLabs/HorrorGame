globalThis.PRE=(process.env.PRE||'x')+process.argv[3];
globalThis.mk=(ev,shot)=>({sh:async n=>{await ev(l=>{const G=window.G;G.exT=0;for(let i=0;i<(l?1:3);i++){G.ad=.4;B.draw();}},+(process.env.LK||0));await shot(PRE+'_'+n);},
 st:(s,j='')=>ev(async([s,j])=>{for(let i=0;i<s*30;i++){await B.tick(1);await 0;}return j?eval(j):'';},[s,j]),
 zamknij:()=>ev(async()=>{const R=window.G.rece;for(let i=0;i<40&&R.on;i++)R.tick(1/30);if(R.on)R.odloz(1);await new Promise(r=>setTimeout(r,60));})});
