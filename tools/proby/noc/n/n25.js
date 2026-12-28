// zapis i powrót: wychodzi z gry w środku nocy (zamknięcie karty) i wraca przyciskiem „Wróć do pałacu”
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const url=p.url().split('#')[0];
const stan=()=>ev(()=>{const s=JSON.parse(localStorage.getItem('ostatki3.save')||'null');return JSON.stringify(s).slice(0,700);});
console.log(await ev(async()=>{G.god=true;await G.place(17.2,7.6,-3.4,2.2,['nurs','hall']);await B.tick(30);B.face(18.55,-2.75);G.p.pitch=-.45;await B.tick(6);const r=await B.use('Weź lalkę',{n:30});await B.tick(30);await B.go(12.5,-4.6,{y:7.6,r:.3,max:12});await B.tick(30);return r+' '+[G.p.x,G.p.y,G.p.z].map(v=>v.toFixed(1))+' lampa '+G.lamp.up;}));
// zamknięcie karty: zdarzenie pagehide
await ev(()=>{Object.defineProperty(document,'visibilityState',{value:'hidden',configurable:true});document.dispatchEvent(new Event('visibilitychange'));window.dispatchEvent(new Event('pagehide'));});
console.log('zapis:',await stan());
await p.goto('about:blank');await p.goto(url+'#x');await sleep(3500);
await p.waitForFunction(()=>{const c=document.getElementById('cont');return c&&!c.hidden;},null,{timeout:30000}).catch(e=>console.log('brak przycisku powrotu',e.message.slice(0,60)));await shot(PRE+'_tyt');
await p.click('#go');for(let i=0;i<9;i++){await sleep(5000);console.log(i*5+5,await ev(()=>JSON.stringify([[G.p.x,G.p.y,G.p.z].map(v=>+v.toFixed(1)),G.loading,G.ch,Object.keys(G.W.L),Object.keys(G.W.Z),G.paused,G.t.toFixed(1),document.getElementById('veil').style.opacity,G.X.A.mobs.length])));if(await ev(()=>+document.getElementById('veil').style.opacity<.1))break;}await sleep(1500);await shot(PRE+'_po');
console.log(await ev(()=>window.G?JSON.stringify({ch:G.ch,p:[G.p.x,G.p.y,G.p.z].map(v=>+v.toFixed(1)),eq:G.f.eq,lal:G.f.lal,lat:G.f.lat,zyc:G.f.zyc,cur:G.W.cur,tow:G.W.D.tow.lock,nurs:G.W.D.nurs.lock,otw:G.f.otw}):'brak G').catch(e=>e.message.slice(0,200)));
