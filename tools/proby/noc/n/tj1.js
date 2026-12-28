// tajne przejście: szafa → schody → haczyk → pracownia → z powrotem → tunel → krypta
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
const poz=()=>ev(()=>[G.W.cur,...[G.p.x,G.p.y,G.p.z].map(v=>+v.toFixed(2)),G.hid?'hid':'','U:'+(document.getElementById('bU').classList.contains('on')?document.getElementById('bU').textContent:'-'),'V:'+(document.getElementById('bV').classList.contains('on')?document.getElementById('bV').textContent:'-')].join(' '));
await ev(async()=>{G.god=true;await B.tick(20);await G.place(-18.8,1.6,-7.9,Math.PI/2,['lib']);await B.tick(20);});console.log('gabinet',await poz());
await ev(async()=>{await B.go(-19.6,-7.9);B.face(-21,-7.9);await B.tick(4);await B.use('Schowaj się');await B.tick(30);});console.log('szafa',await poz());await sh('1szafa');
await ev(async()=>{const{inp}=await import('./src/ui.js');inp.toss=true;for(let i=0;i<60;i++){await B.tick(1);await new Promise(r=>setTimeout(r,20));}});console.log('w murze',await poz());await sh('2mur');
await ev(async()=>{await B.lamp(true);G.p.yaw=Math.PI/2+.5;await B.tick(20);});await sh('3lampa');
const R=await ev(async()=>{const o=[];for(const[x,z]of[[-22.7,-7.2],[-27.4,-7.2],[-27.4,-8.35],[-22.6,-8.3],[-22.5,-7.25]]){const r=await B.go(x,z,{r:.35});o.push([x,z,r,G.p.y.toFixed(2)].join(' '));}return o;});console.log('w górę',R.join(' | '));console.log(await poz());
await ev(async()=>{G.p.yaw=-Math.PI/2;await B.tick(4);});console.log(await poz());await ev(async()=>{await B.use('Odsuń haczyk');await B.tick(10);});console.log(await poz());await sh('4haczyk');
await ev(async()=>{await B.use('Wyjdź przez zegar');for(let i=0;i<60;i++){await B.tick(1);await new Promise(r=>setTimeout(r,20));}});console.log('pracownia',await poz(),await ev(()=>JSON.stringify([G.f.tajz,G.f.tajb])));
await ev(async()=>{G.p.yaw=Math.PI/2-.25;await B.go(-18.6,-6.4,{r:.3});B.face(-21.3,-6.9);await B.tick(6);});await sh('5zegar');
