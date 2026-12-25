// start gry jak u gracza: ekran tytułowy, czas, pobrane pliki, wątki
const R={n:0,b:0,bad:[]};p.on('response',r=>{R.n++;if(r.status()>=400)R.bad.push(r.url());});
await p.waitForFunction(()=>!document.getElementById('who').hidden||!document.getElementById('cont').hidden,null,{timeout:110000}).catch(()=>console.log('brak tytułu'));console.log('tytuł po',Date.now()-t0,'ms, wątki',p.workers().length,'odpowiedzi',R.n,'złe',R.bad.length,R.bad.slice(0,3).join(' '));await sleep(2500);await shot('st1');
