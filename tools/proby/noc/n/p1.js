// poniedziałek: pobudka o zmierzchu, list, sień
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
const S=t=>ev(async t=>{for(let i=0;i<t*30;i++){await B.tick(1);if(i%4===0)await new Promise(r=>setTimeout(r,4));}const G=window.G,p=G.p;return{t:+G.t.toFixed(1),day:+G.day.toFixed(2),p:[p.x,p.y,p.z].map(v=>+v.toFixed(2)),cur:G.W.cur,f:{zm:G.f.zm,l2:G.f.list2,nr:G.f.nr},cam:!!G.camF,lock:G.lockMove,mobs:G.ai.mobs.map(m=>m.n+(m.bli?'*':'')+'@'+m.x.toFixed(1)+','+m.y.toFixed(1)+','+m.z.toFixed(1))};},t);
await ev(async()=>{window.G.god=true;});
console.log(JSON.stringify(await S(6)));await sh('p1a');console.log(JSON.stringify(await S(3)));await sh('p1b');console.log(JSON.stringify(await S(3.5)));await sh('p1c');console.log(JSON.stringify(await S(2.5)));await sh('p1d');
