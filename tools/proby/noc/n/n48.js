require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
// maska: do ręki, a potem do twarzy (trzy razy)
await ev(async()=>{window.TRZYMAJ=1;G.god=true;await G.place(-11.6,7.6,-3.4,0,['tow','hall']);B.face(-10.7,-2.32);G.p.pitch=-.5;await B.tick(40);});await sh('stolek');
console.log(await ev(async()=>JSON.stringify([G.cur&&G.cur.label&&(G.cur.label.call?G.cur.label():G.cur.label),await B.use('Obejrzyj maskę')])));await ev(async()=>{for(let i=0;i<60&&!G.rece.on;i++)await new Promise(r=>setTimeout(r,50));for(let i=0;i<30;i++)G.rece.tick(1/30);});await shot(PRE+'_przod');
await ev(()=>{G.rece.odwroc();for(let i=0;i<40;i++)G.rece.tick(1/30);G.rece.draw();});await shot(PRE+'_tyl');await zamknij();await st(.3);
for(let i=1;i<4;i++){console.log(i,await ev(async()=>{B.face(-10.7,-2.32);G.p.pitch=-.5;await B.tick(5);return JSON.stringify(await B.use('Przyłóż maskę'))}));await st(i<3?3.4:1.2);await sh('twarz'+i);await st(6);console.log(await ev(()=>JSON.stringify([G.f.mp,G.full,G.lockMove,G.camF&&1,document.getElementById('mask').className,G.cur&&(typeof G.cur.label==='function'?G.cur.label():G.cur.label)])));}
