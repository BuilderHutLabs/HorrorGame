const D=()=>ev(()=>{G.px=2;G.resize();G.exT=0;G.draw();G.exT=0;G.ad=30;G.draw();G.ad=30;G.draw();});
await ev(d=>B.tick(d),240);await D();await shot('lotA');await ev(d=>B.tick(d),140);await D();await shot('lotB');
