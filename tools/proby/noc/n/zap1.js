// zapis i powrót przez ekran tytułowy: miejsce, rzeczy, otwarte drzwi i flagi muszą wrócić takie same
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}});
const a=await ev(async()=>{const G=window.G;G.god=true;await G.place(12.2,1.6,2.2,-1.2,['dining','hall']);await B.tick(20);await G.W.open('din',1);await G.W.open('pan',1);await B.tick(30);G.X.zapis();const s=JSON.parse(localStorage.getItem('ostatki3.save'));return{ch:s.ch,gp:s.f.gp,otw:s.f.otw,eq:s.f.eq,who:s.who,fl:Object.keys(s.f).length};});console.log('zapis',JSON.stringify(a));
const u=p.url().split('#')[0];await p.goto('about:blank');await p.goto(u);await p.waitForFunction(()=>!document.getElementById('cont').hidden,null,{timeout:60000});await sleep(600);await shot(PRE+'_zap0');
await p.click('#go');await p.waitForFunction(()=>window.G&&G.X.gotowe&&!G.loading&&!G.titleCam,null,{timeout:60000});await sleep(2500);
console.log('powrót',JSON.stringify(await ev(()=>({ch:G.ch,p:[G.p.x,G.p.y,G.p.z,G.p.yaw].map(v=>+v.toFixed(2)),otw:Object.keys(G.W.D).filter(k=>G.W.D[k].g&&!G.W.D[k].free&&G.W.D[k].open>.5),eq:G.f.eq,who:G.who,vo:getComputedStyle(document.getElementById('veil')).opacity,fl:Object.keys(G.f).length,cur:G.W.cur}))));await shot(PRE+'_zap1');
