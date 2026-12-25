const sn=async n=>{await ev(()=>B.draw());await shot(n);console.log(await ev(()=>B.out()+' ['+G.calls+' wywołań, '+G.tris+' tr]'));};
await ev(()=>B.tick(100));
await ev(()=>B.go(11.3,6.9));await ev(()=>B.use('rury',{x:10.3,z:6.9}));await ev(()=>B.until(()=>/domku/.test(document.getElementById('goal').textContent),70));
await ev(()=>B.go(14.9,5.9));await ev(()=>B.use('domku',{x:14.9,z:4.7}));await ev(()=>B.until(()=>/rogami/.test(document.getElementById('sub').textContent),60));
await ev(()=>B.until(()=>!G.camF,40));await ev(()=>B.until(()=>/szafie/.test(document.getElementById('goal').textContent),30));
await ev(()=>B.go(11.7,1.2,{run:1}));await ev(()=>B.use('Schowaj',{x:10.5,z:1.2}));await ev(()=>B.until(()=>G.hid&&G.hid.lock,40));
for(let i=0;i<14;i++){await ev(()=>B.until(()=>{const T=G.ai.turon;return !T||T.fl>.1&&T.fl<.2;},8));console.log(await ev(()=>((T)=>T?[T.x.toFixed(2),T.y.toFixed(2),T.z.toFixed(2),T.mode,T.fl.toFixed(2)]:'brak')(G.ai.turon)+' t '+B.t.toFixed(1)));await sn('h'+i);await ev(()=>B.tick(8));}
await ev(()=>B.until(()=>G.hid&&!G.hid.lock,60));await ev(()=>B.use('Wyjdź'));await ev(()=>B.until(()=>G.ch===3,40));console.log(await ev(()=>B.out()+'ch'+G.ch));
