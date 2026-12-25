const sn=async n=>{await ev(()=>B.draw());await shot(n);console.log(await ev(()=>B.out()+' ['+G.W.cur+' '+G.calls+' wywołań, '+G.tris+' tr] '+[G.p.x,G.p.y,G.p.z].map(v=>v.toFixed(2))));};
await ev(async()=>{B.pick=window.__pick||0;G.god=true;await B.tick(10);await G.place(-17.6,14.2,-1.9,-1.57,['tow']);await B.tick(20);await G.place(-5.2,14.2,-1.8,-1.57,['tow']);await B.until(()=>/Uciekaj/.test(B.g||''),20);await G.place(-2.3,16.6,8.5,-1.57,['tow']);await B.tick(5);await G.place(2.35,21.4,4.2,0,['tow']);await B.go(2.35,3.75,{r:.2});await B.go(0,4.2,{r:.3});B.face(-.1,5.6);await B.tick(30);});await sn('k1');
await ev(async()=>{await B.use('Włóż klucz',{x:-.1,z:5.6});await B.tick(120);});await sn('k2');await ev(()=>B.tick(200));await sn('k3');
await ev(async()=>{await B.until(()=>/Nakręć/.test(G.cur?.label||''),30);for(const l of['Nakręć','Jeszcze','Ostatni'])await B.use(l,{x:-.1,z:5.6,n:200});await B.tick(150);});await sn('k4');
await ev(()=>B.tick(420));await sn('k5');await ev(()=>B.tick(330));await sn('k6');await ev(()=>B.tick(330));await sn('k7');
await ev(()=>B.until(()=>G.day,40));await ev(()=>B.tick(200));await sn('k8');
