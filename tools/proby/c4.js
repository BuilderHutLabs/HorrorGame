const sn=async n=>{await ev(()=>B.draw());await shot(n);console.log(await ev(()=>B.out()+' ['+G.W.cur+' '+G.calls+' wywołań, '+G.tris+' tr, stref '+Object.keys(G.W.Z).length+']'));};
await ev(()=>{G.god=true;});await ev(()=>B.tick(30));
await ev(async()=>{await B.go(-8.4,4);await B.use('Otwórz drzwi',{x:-9.7,z:4});await B.tick(40);await B.go(-11.2,4,{line:1});await B.tick(20);});await sn('a1');
await ev(async()=>{await B.go(-15.6,6.6);await B.use('Otwórz księgę',{x:-15.7,z:7.3});await B.tick(15);await B.go(-12.6,.2);});await ev(()=>B.face(-15.7,-6));await sn('a2');
await ev(async()=>{await B.go(-17.2,2.2);await B.until(()=>G.ai.mobs.some(m=>m.n==='owl'&&m.pi>=5)||!G.ai.mobs.some(m=>m.n==='owl'&&m.path),30);B.log.push('sowa '+JSON.stringify(G.ai.mobs.filter(m=>m.n==='owl').map(m=>[m.x.toFixed(1),m.z.toFixed(1),m.pi])));B.face(-20.2,4.6);await B.tick(10);});await sn('a3');
await ev(async()=>{await B.go(-19.6,5.9);await B.use('Pociągnij książkę',{x:-21,z:6.3});await B.tick(130);});await ev(()=>B.face(-21.5,5.7));await sn('a4');
await ev(async()=>{await B.go(-23.4,5.7,{line:1});await B.tick(30);});await ev(()=>B.face(-32,5.7));await sn('a5');
await ev(async()=>{await B.go(-29.6,5.7,{line:1});await B.until(()=>G.lamp.q>.95,20);await B.lamp();await B.tick(15);});await sn('a6');await ev(async()=>{await B.go(-34.6,5.7,{line:1});await B.lamp(false);await B.go(-39.8,5.,{line:1});await B.until(()=>G.lamp.q>.7,20);await B.lamp();await B.tick(10);await B.use('Przyjrzyj się',{x:-41.1,z:3.85});await B.tick(60);});await sn('a7');await ev(()=>B.tick(60));await sn('a8');
