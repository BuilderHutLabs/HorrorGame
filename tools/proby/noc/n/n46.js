require('/home/user/w/n/lib.js');const{sh,st}=mk(ev,shot);
// na strych: dźwignia, brama, kręcone schody w górę i z powrotem
const poz=()=>ev(()=>{const p=G.p;return[p.x,p.y,p.z].map(v=>+v.toFixed(2)).join(' ')+' '+G.W.cur+' dz='+G.X.iz.I?.s;});
await ev(async()=>{G.god=true;await G.place(-13.6,7.6,-4.9,Math.PI,['tow','hall']);await B.tick(20);});
// przy zamkniętej bramie nie da się wejść
const krok=(kx,kz,n)=>ev(async([kx,kz,n])=>{const p=G.p;for(let i=0;i<n;i++){p.yaw=Math.atan2(-(kx-p.x),-(kz-p.z));if(Math.hypot(kx-p.x,kz-p.z)<.12)break;inpM(1);await B.tick(1);}inpM(0);await B.tick(2);},[kx,kz,n]);
await ev(async()=>{window.inpM=v=>{const u=window.__ui;u.inp.tick=null;u.inp.keys={};u.inp.my=-v;u.inp.mx=0;};});
const idz=(x,z,r=.3)=>ev(async([x,z,r])=>{const w=await B.go(x,z,{y:7.6,r,max:9});window.inpM(0);return w;},[x,z,r]);
await idz(-17.95,-4.75);await krok(-17.9,-3.55,60);await krok(-19.6,-3.5,60);console.log('zamknięta',await poz());
await idz(-17.95,-4.75);console.log(await idz(-13.6,-4.75));console.log(await ev(async()=>{B.face(-13.6,-3.72);return JSON.stringify(await B.use('Zarygluj drzwi',{x:-13.6,z:-3.72}))}));await st(1);
await idz(-17.95,-4.75);await ev(()=>{B.face(-19.6,-3.5);});await sh('brama');await krok(-17.9,-3.55,60);await krok(-18.9,-3.5,120);console.log('w środku',await poz());await krok(-19.3,-2.75,60);console.log('przy stopniu',await poz());
if(await ev(()=>Math.hypot(G.p.x+19.6,G.p.z+3.5)>1.2)){console.log('STOP');return;}
const kreci=(kier,n)=>ev(async([kier,n])=>{const p=G.p;let m=0;for(let i=0;i<n;i++){const a=Math.atan2(-(p.z+3.5),p.x+19.6),b=a-kier*.55;const tx=-19.6+.68*Math.cos(b),tz=-3.5-.68*Math.sin(b);p.yaw=Math.atan2(-(tx-p.x),-(tz-p.z));inpM(1);await B.tick(1);if(kier>0&&p.y>14.12||kier<0&&p.y<7.63)break;m=i;}inpM(0);await B.tick(3);return m;},[kier,n]);
console.log('w górę, klatek',await kreci(1,900),await poz());await sh('gora');
if(await ev(()=>G.p.y<13)){console.log('STOP 2');return;}
await krok(-18.0,-3.2,90);console.log('strych',await poz());await krok(-17.2,-1.2,90);await krok(-15.4,1.2,90);await ev(()=>{G.p.yaw=-1.15;G.p.pitch=-.2;});await st(.6);await sh('rzad');
await krok(-10.6,.55,260);await ev(()=>{G.p.yaw=.15;G.p.pitch=-.55;});await st(.8);await sh('walizka');console.log(await poz(),await ev(()=>document.querySelector('#use')?.textContent||G.cur&&(typeof G.cur.label==='function'?G.cur.label():G.cur.label)));
await ev(()=>B.use('Otwórz walizkę'));await st(2.4);await sh('otwarta');
console.log(await ev(()=>JSON.stringify(G.uses.filter(u=>Math.abs(u.y-14.2)<1).map(u=>typeof u.label==='function'?u.label():u.label))));
await ev(()=>B.lamp(true));await st(1.5);await sh('lampa');await ev(()=>B.lamp(false));await st(1.2);
console.log(await ev(async()=>JSON.stringify(await B.use('Weź świecę'))),await ev(()=>JSON.stringify(G.f.eq)));
console.log(await ev(async()=>JSON.stringify(await B.use('Obejrzyj ogłoszenie'))));await st(9);console.log('zat',await ev(()=>[G.f.zat,G.f.fot]));await ev(()=>{G.p.yaw=-.2;G.p.pitch=-.3;});await st(.4);await sh('fotel');
await krok(-15.4,1.2,260);await krok(-17.2,-1.2,120);await krok(-18.0,-3.2,120);await krok(-18.75,-3.45,60);console.log('przy zejściu',await poz());console.log('w dół',await kreci(-1,900),await poz());await krok(-18.95,-3.2,60);await krok(-17,-3.5,120);console.log('wyjście',await poz());
