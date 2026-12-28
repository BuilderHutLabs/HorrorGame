// kryjówki: gdzie stanąć i co widać (biurko, stół, zasłona, szafa, pod schodami w sieni)
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{G.god=true;await G.place(-15.6,1.6,-3.9,0,['lib']);G.p.pitch=-.3;await B.tick(10);});await sh('biurko');
await ev(async()=>{await G.place(-15.7,1.6,5.4,0,['lib']);G.p.pitch=-.25;await B.tick(10);});await sh('stol');
await ev(async()=>{await G.place(-14.2,1.6,6.4,3.14,['lib']);G.p.pitch=-.05;await B.tick(10);});await sh('zaslona');
await ev(async()=>{await G.place(-18.9,1.6,-7.6,1.57,['lib']);G.p.pitch=-.05;await B.tick(10);});await sh('szafa');
await ev(async()=>{await G.place(-13.6,1.6,3.2,.35-3.14/2-.2,['lib']);G.p.pitch=.62;await B.tick(10);});await sh('gora');
await ev(async()=>{await G.place(0,1.6,1.2,0,['hall']);G.p.pitch=0;await B.tick(10);});await sh('sien');
await ev(async()=>{await G.place(2.6,1.6,-3.2,1.2,['hall']);G.p.pitch=0;await B.tick(10);});await sh('podsch');
