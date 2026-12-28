require('/home/user/w/n/lib.js');const{sh,st}=mk(ev,shot);
const lab=()=>ev(()=>{const c=G.cur;return c?(c.door?'drzwi '+c.door+' ':'')+(typeof c.label==='function'?c.label():c.label):null;});
await ev(async()=>{G.god=true;await G.place(-2.6,14.2,2.2,Math.PI,['tow','hall']);await B.tick(30);});console.log('drzwi wieży:',await lab());await sh('wieza');
// dziura w podłodze bez lampy
console.log('dziura',await ev(async()=>{const u=window.__ui,p=G.p;await G.place(-3.6,14.2,.5,-Math.PI/2,['tow','hall']);u.inp.tick=null;u.inp.keys={};let m=99;for(let i=0;i<150;i++){p.yaw=-Math.PI/2;u.inp.my=-1;await B.tick(1);m=Math.min(m,p.y);if(G.falling)break;}u.inp.my=0;for(let i=0;i<60;i++){await B.tick(1);await new Promise(r=>setTimeout(r,33));}return'najniżej '+m.toFixed(1)+' potem '+[p.x,p.y,p.z].map(v=>v.toFixed(1));}));
// Turoń nie słyszy strychu
console.log('słuch',await ev(async()=>{await G.place(-8,14.2,0,0,['tow','hall']);const T=await G.X.A.spawn(-6,2,7.6,null,{prac:0});await B.tick(10);const a=T.mode;const r=G.noise(-8,0,16);await B.tick(5);return JSON.stringify([a,T.mode,T.why,r]);}));
// świeca na stół
console.log(await ev(async()=>{G.X.eq.daj('swieca');await G.place(-14.6,7.6,-4.9,0,['tow']);const r=await B.use('Postaw świecę',{x:-14.96,z:-5.7});return JSON.stringify([r,G.f.zyc,G.f.eq,G.X.iz.I.sp.length]);}));await st(.4);await ev(()=>{G.p.pitch=-.55;});await sh('swiece');
// ostatnia świeca w kieszeni ratuje
console.log(await ev(async()=>{G.X.eq.daj('swieca');G.f.zyc=1;G.X.odnow('tow');await B.tick(5);G.X.A.kill();const w=G.X.iz.smierc('turon');let k=0;w.then(()=>k=1);for(let i=0;i<30*14&&!k;i++){await B.tick(1);await new Promise(r=>setTimeout(r,8));}return JSON.stringify([k,G.f.zyc,G.f.eq,G.X.iz.I?.sp.length,G.ch,G.bal]);}));
