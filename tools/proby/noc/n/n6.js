// jadalnia
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
console.log(JSON.stringify(await ev(async()=>{G.god=true;await G.place(10.6,1.6,4.2,-1.5708,['dining','hall']);await B.tick(30);return [G.X.A.mobs.length,B.out()];})));await sh('a');
await ev(async()=>{window.__ui.inp.lamp=true;await B.tick(26);});await sh('b');
console.log(JSON.stringify(await ev(async()=>{const r=[await B.go(20.75,3.5,{y:1.6,r:.35,max:14})];B.face(19.6,4.0);G.p.pitch=-.5;await B.tick(8);const c=G.cur;r.push(c&&(typeof c.label==='function'?c.label():c.label),G.lamp.up,+G.lamp.q.toFixed(2));return r.concat(B.out());})));await sh('c');
console.log(JSON.stringify(await ev(async()=>{const r=[await B.use('Podnieś',{n:30})];await B.tick(26);return r.concat(B.out());})));await sh('d');
console.log(JSON.stringify(await ev(async()=>{await B.tick(50);const c=G.cur;return [c&&(typeof c.label==='function'?c.label():c.label),G.lamp.up,+G.lamp.q.toFixed(2)];})));await sh('e');await ev(async()=>{G.p.yaw=1.45;G.p.pitch=-.12;await B.tick(4);});await sh('f');
console.log(JSON.stringify(await ev(async()=>{B.face(19.6,4.0);G.p.pitch=-.5;const r=[await B.use('Weź klucz',{n:30})];await B.tick(10);r.push(JSON.stringify(G.f.eq),G.f.kol);return r.concat(B.out());})));
console.log(JSON.stringify(await ev(async()=>{await B.lamp(false);const r=[await B.go(14.05,2.4,{y:1.6,r:.35,max:14})];B.face(14.05,3.75);G.p.pitch=-.4;await B.tick(8);const c=G.cur;r.push(c&&(typeof c.label==='function'?c.label():c.label));if(c){window.__ui.inp.use=true;await B.tick(50);r.push(!!G.hid,G.hid?.kind);}return r.concat(B.out());})));await sh('g');
