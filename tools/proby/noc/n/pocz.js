// początek gry z pakietu: brama → sień
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const e=async(f,a)=>console.log(await ev(f,a));
await e(async()=>{G.god=true;for(let i=0;i<40;i++){await B.tick(4);await new Promise(r=>setTimeout(r,25));}return G.ch+' '+G.W.cur+' '+[G.p.x,G.p.y,G.p.z].map(v=>v.toFixed(1));});await sh('p1');
await e(async()=>{const w=[];w.push(await B.go(7,40,{r:.8,max:40}));w.push(await B.go(8,30,{r:.8,max:40}));w.push(await B.go(4,20,{r:.8,max:40}));w.push(await B.go(0,14,{r:.8,max:40}));w.push(await B.go(0,9.6,{r:.7,max:20}));for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,25));}return w+' '+G.ch+' '+G.W.cur+' '+[G.p.x,G.p.y,G.p.z].map(v=>v.toFixed(1))+' '+(window.__err||'')+' '+B.out();});await sh('p2');
