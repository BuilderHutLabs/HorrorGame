const sn=async n=>{await ev(()=>B.draw());await shot(n);console.log(await ev(()=>B.out()+' ['+G.W.cur+' '+G.calls+' wywołań, '+G.tris+' tr, stref '+Object.keys(G.W.Z).length+']'));};
await ev(()=>{G.god=true;});await ev(()=>B.tick(40));await sn('e1');
await ev(async()=>{await B.go(-3.1,-1);await B.go(-3,-4.7);await B.go(0,-5.3);await B.tick(3);await B.use('Otwórz drzwi',{x:0,z:-6.3});await B.tick(40);await B.go(0,-8.3);await B.use('Otwórz drzwi',{x:0,z:-9.6});await B.tick(40);await B.go(0,-11.);B.face(0,-18);await B.tick(50);});await sn('e2');
await ev(async()=>{await B.lamp(true);await B.tick(30);});await sn('e3');await ev(async()=>{await B.lamp(false);await B.tick(90);await B.lamp(true);await B.tick(25);});await sn('e4');
await ev(async()=>{await B.lamp(false);await B.go(1.9,-14.4);await B.go(1.8,-20);await B.go(0,-24.4);await B.use('Otwórz drzwi',{x:0,z:-25.75});await B.tick(40);await B.go(0,-27.6);await B.tick(30);B.face(0,-60);});await sn('e5');
await ev(async()=>{await B.go(0,-34);await B.go(0,-38.2);await B.go(1.75,-41.);await B.tick(30);B.face(3.6,-42);});await sn('e6');
