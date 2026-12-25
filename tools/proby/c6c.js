const sn=async n=>{await ev(()=>B.draw());await shot(n);console.log(await ev(()=>B.out()+' ['+G.W.cur+' '+G.calls+' wywołań, '+G.tris+' tr] '+[G.p.x,G.p.y,G.p.z].map(v=>v.toFixed(2))+' cp '+(G.cp||[]).map(v=>(+v).toFixed(1))));};
await ev(async()=>{G.god=true;await B.tick(40);B.face(-15,-5.5);await B.tick(3);});await sn('j1');
await ev(async()=>{await B.go(-15.6,-3.4);await B.go(-18.6,-2.3);await B.go(-19.5,-2.2);B.face(-19.6,-3.5);});await sn('j2');
await ev(async()=>{let t=0;const c=[-19.6,-3.5];while(G.p.y<14.1&&t<40){const a=Math.atan2(G.p.x-c[0],G.p.z-c[1])-.55;B.face(c[0]+Math.sin(a)*.72,c[1]+Math.cos(a)*.72);__ui.inp.my=-1;await B.tick();t+=1/30;}__ui.inp.my=0;B.log.push('wejście na strych '+t.toFixed(1)+' s, y='+G.p.y.toFixed(2));});await ev(async()=>{B.face(-10,-1.8);await B.tick(20);});await sn('j3');
await ev(async()=>{await B.go(-16,-1.8,{y:14.2});await B.go(-10,-1.8);await B.go(-5.2,-1.8);await B.tick(45);});await sn('j4');
await ev(async()=>{await B.until(()=>/Uciekaj/.test(B.g||''),20);await B.go(-2.7,-1.);await B.go(-2.3,2.4);await B.go(-2.35,4.4);await B.go(-2.35,8.4,{line:1});await B.tick(3);});await sn('j5');
await ev(async()=>{await B.go(2.3,8.5,{line:1});await B.go(2.35,4.2,{line:1});await B.go(2.35,3.8,{line:1,r:.25});await B.go(.6,3.9,{line:1,r:.3});await B.go(-.1,4.4,{line:1,r:.25});B.face(-.1,5.6);await B.tick(15);});await sn('j6');
await ev(async()=>{await B.use('Włóż klucz',{x:-.1,z:5.6});await B.tick(120);});await sn('j7');await ev(()=>B.tick(170));await sn('j8');await ev(()=>B.tick(200));await sn('j9');
