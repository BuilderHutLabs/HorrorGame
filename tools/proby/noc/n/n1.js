// pierwszy raz w świetle
const m=process.argv[3],pre='q'+m;const sh=async n=>{await ev(()=>{const G=window.G;G.exT=0;for(let i=0;i<3;i++){G.ad=.4;B.draw();}});await shot(pre+'_'+n);};
const st=(s,j='')=>ev(async([s,j])=>{for(let i=0;i<s*30;i++){await B.tick(1);await 0;}return j?eval(j):[+G.p.x.toFixed(1),+G.p.z.toFixed(1),G.ch,G.X.A.mobs.length,!!G.hr,G.lockMove,document.getElementById('tip').textContent];},[s,j]);
console.log('start',JSON.stringify(await st(2)));await sh('a');
await ev(()=>{G.p.yaw=0;G.p.pitch=.08;window.__ui.inp.lamp=true;});console.log('lampa',JSON.stringify(await st(.9)));await sh('b');console.log(JSON.stringify(await st(1.1)));await sh('c');console.log(JSON.stringify(await st(1.6)));await sh('d');
await ev(()=>{G.p.yaw=1.5;G.p.pitch=0;});await st(.3);await sh('d2');
console.log(JSON.stringify(await st(1.9)));await sh('e');console.log(JSON.stringify(await st(.7)));await sh('f');console.log(JSON.stringify(await st(2)));await sh('g');console.log(JSON.stringify(await st(8,'[G.f.bal1,G.quiet,G.lockMove,G.X.A.mobs.length,!!G.hr,G.full,B.out()]')));
