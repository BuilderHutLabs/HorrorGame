// zachodnie skrzydło: regał → galeria → kaplica → ołtarz → krypta → wieko → nisza → tunel
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
const poz=()=>ev(()=>[G.W.cur,...[G.p.x,G.p.y,G.p.z].map(v=>+v.toFixed(2)),G.hid?'hid':'','U:'+(document.getElementById('bU').classList.contains('on')?document.getElementById('bU').textContent:'-'),'T:'+(G.X.A.turon?[G.X.A.turon.mode,G.X.A.turon.x.toFixed(1),G.X.A.turon.z.toFixed(1),G.X.A.turon.nd?.toFixed(1)].join(','):'-')].join(' '));
const cz=n=>ev(async n=>{for(let i=0;i<n;i++){await B.tick(1);await new Promise(r=>setTimeout(r,8));}},n);
await ev(async()=>{G.god=true;await B.tick(20);await G.place(-19.2,1.6,6.2,Math.PI/2,['lib']);await B.tick(20);B.face(-21,6.86);G.p.pitch=-.12;await B.tick(6);});console.log('regał',await poz());await sh('1ksiazka');
await ev(async()=>{await B.use('Pociągnij książkę');});await cz(130);console.log('po',await poz(),await ev(()=>JSON.stringify([G.W.D.por.open,G.f.reg])));await sh('2regal');
await ev(async()=>{await B.go(-20.5,5.7,{r:.3});await B.go(-25,5.7,{r:.4});G.p.yaw=Math.PI/2;await B.tick(10);});console.log('galeria',await poz());await sh('3galeria');
await ev(async()=>{await B.lamp(true);await B.go(-32,5.6,{r:.5});G.p.yaw=Math.PI/2-.5;await B.tick(10);});await sh('4galerial');
await ev(async()=>{await B.go(-39.5,5.7,{r:.5});await B.go(-42.7,5.7,{r:.35});await B.go(-42.7,3,{r:.3});G.p.yaw=Math.PI/2;await B.lamp(false);await B.tick(10);});await cz(20);console.log('kaplica',await poz());await sh('5kaplica');
await ev(async()=>{await B.lamp(true);await B.tick(30);});await sh('6kaplical');
