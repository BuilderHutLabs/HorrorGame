// napis w zegarze z bliska i w ruinie
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}G.god=true;await G.place(-.1,21.4,4.75,Math.PI);G.lamp.q=1;G.lamp.up=false;});
const T=(s,o={})=>ev(async([s,o])=>{const G=window.G,p=G.p;for(let i=0;i<s*30;i++){if(o.yaw!=null){p.yaw=o.yaw;p.pitch=o.pit||0;}if(o.lamp!=null)G.lamp.up=!!o.lamp;if(o.use&&i===0)window.__ui.inp.use=true;await B.tick(1);if(i%3===0)await new Promise(r=>setTimeout(r,6));}return G.cur?(typeof G.cur.label==='function'?G.cur.label():G.cur.label):null;},[s,o]);
console.log(await T(1.2,{yaw:Math.PI,pit:-.2,lamp:0}));await sh('wn1');console.log(await T(1.2,{yaw:Math.PI,pit:-.25,lamp:1}));console.log(await T(2.4,{use:1}));await sh('wn2');console.log(await T(2.5));await sh('wn3');
