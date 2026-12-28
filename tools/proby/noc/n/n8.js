// gabinet: zegar z tarczą zamiast zamka
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const M=process.argv[3]==='m';
console.log(JSON.stringify(await ev(async()=>{G.god=true;await G.place(-18.6,1.6,-3.93,1.5708,['lib']);await B.tick(30);return [B.out()];})));await sh('a');
console.log(JSON.stringify(await ev(async()=>{const r=[await B.go(-19.9,-3.93,{y:1.6,r:.25,max:8,line:1})];B.face(-21,-3.93);G.p.pitch=.15;await B.tick(6);const c=G.cur;r.push(c&&(typeof c.label==='function'?c.label():c.label));r.push(await B.use('Obejrzyj zegar',{n:30}));await B.tick(30);return r.concat(document.body.className,B.out());})));await ev(async()=>{for(let i=0;i<24;i++){G.draw();await B.tick(1);}});await sh('b');
// przesuwanie wskazówek: środek i promień na ekranie
const ob=await ev(()=>{const c=G.cam,v=(y)=>{const q=c.position.clone().set(-20.9,y,-3.93).project(c);return[(q.x*.5+.5)*innerWidth,(.5-q.y*.5)*innerHeight];};return{m:v(3.22),g:v(3.22+.198),T:G.X.zegS.T.slice()};});console.log(JSON.stringify(ob));
const R=ob.m[1]-ob.g[1],pt=(a,k)=>[ob.m[0]+Math.sin(a)*R*k,ob.m[1]-Math.cos(a)*R*k];
const ciag=async(a0,a1,k)=>{const n=40;let q=pt(a0,k);await p.mouse.move(...q);await p.mouse.down();for(let i=1;i<=n;i++){q=pt(a0+(a1-a0)*i/n,k);await p.mouse.move(...q);}await p.mouse.up();await ev(()=>B.tick(3));};
await ciag(ob.T[1]/60*6.283,57/60*6.283,.85);console.log('minuty',JSON.stringify(await ev(()=>[G.X.zegS.T,G.f.zeg||0])));await sh('c');
await ciag(ob.T[0]/12*6.283,11.95/12*6.283,.4);await ev(()=>B.tick(6));console.log('godziny',JSON.stringify(await ev(()=>[G.X.zegS.T,G.f.zeg||0,document.body.className])));
await ev(async()=>{for(let i=0;i<30;i++){await B.tick(1);G.draw();}});await sh('d');await ev(async()=>{for(let i=0;i<30;i++){await B.tick(1);G.draw();}});await sh('d2');console.log(JSON.stringify(await ev(async()=>{await B.tick(60);const c=G.cur;return[G.lockMove,!!G.camF,c&&(typeof c.label==='function'?c.label():c.label),G.f.zeg,B.out()];})));await sh('e');
console.log(JSON.stringify(await ev(async()=>{const r=[];G.p.pitch=-.35;await B.tick(4);const c=G.cur;r.push(c&&(typeof c.label==='function'?c.label():c.label));return r;})));await sh('f');
console.log(JSON.stringify(await ev(async()=>{const r=[await B.use('Weź wskazówkę',{n:30})];await B.tick(60);const c=G.cur;r.push(JSON.stringify(G.f.eq),c&&(typeof c.label==='function'?c.label():c.label),G.f.ucz);return r.concat(B.out());})));await sh('g');
