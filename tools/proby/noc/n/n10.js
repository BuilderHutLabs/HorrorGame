// szafa zegara z księgą, potem Turoń wyważa drzwi: widok z sali biblioteki
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{G.god=true;await G.place(-19.9,1.6,-3.93,1.5708,['lib']);G.p.pitch=-.55;await B.tick(12);});await sh('a');
console.log(JSON.stringify(await ev(async()=>{window.TRZYMAJ=1;const r=[await B.use('Obejrzyj księgę',{n:20})];for(let i=0;i<50&&!G.rece.on;i++){await B.tick(1);await new Promise(q=>setTimeout(q,20));}for(let i=0;i<60;i++){await new Promise(q=>setTimeout(q,25));try{G.rece.tick(1/30);}catch(e){}}return r.concat(G.rece.on,G.rece.id);})));await sh('b');
console.log(JSON.stringify(await ev(async()=>{G.rece.odloz(1);await new Promise(q=>setTimeout(q,60));G.p.pitch=-.2;await B.tick(4);const r=[await B.use('Weź wskazówkę',{n:20})];await B.tick(30);G.p.x=-13.4;G.p.z=3.2;G.p.y=1.6;G.p.pitch=0;B.face(-9.7,4);await B.tick(100);return r.concat(B.out());})));await sh('c');
console.log(JSON.stringify(await ev(async()=>{let i=0;for(;i<30*16&&G.W.D.lib.to!==1;i++){B.face(-9.7,4);await B.tick(1);await 0;}await B.tick(9);const T=G.X.A.turon;return[(i/30).toFixed(1),T&&T.mode,G.p.x.toFixed(1),B.out()];})));await sh('d');
await ev(async()=>{for(let i=0;i<12;i++){const T=G.X.A.turon;if(T)B.face(T.x,T.z);await B.tick(1);}});await sh('e');
