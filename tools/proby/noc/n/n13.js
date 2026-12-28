// dźwignia z bliska i domek z figurką w różnych pokojach
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{G.god=true;await B.tick(20);G.lockMove=0;G.p.x=-13.45;G.p.z=-5.0;G.p.yaw=Math.PI;G.p.pitch=-.35;await B.tick(20);});await sh('a');
await ev(async()=>{G.X.iz.dzwignia(1);G.p.x=-13.0;G.p.z=-2.4;G.p.yaw=.4;G.p.pitch=-.35;await B.tick(30);});await sh('b');
const P=[['sien',0,1.6,2.4],['jad',13.4,1.6,6.4],['hel',13.6,7.6,2.6],['bib',-14,1.6,3.4],['strych',-14.6,14.2,-4.2],['drzwi',-8.2,7.6,-4.8],['schody',-18.4,12.4,-3.5]];
await ev(async()=>{G.p.x=-16.4;G.p.z=-4.9;B.face(-16.7,-3.7);G.p.pitch=-.4;await B.lamp(true);await B.tick(12);window.__ui.inp.use=true;for(let i=0;i<26;i++){await B.tick(1);G.draw();}});
for(const[n,...v]of P){await ev(async([v])=>{G.lamp.q=1;window.__fig=v;const T=G.actors.find(a=>a.o&&a.o.scale.x<.1);await B.tick(2);G.lamp.q=1;if(T){const D=G.W.Z.tow.J.marks.doll,k=D[3]||.0156522;T.tick=()=>{T.o.position.set(D[0]+v[0]*k,D[1]+v[1]*k,D[2]+v[2]*k);T.vis=true;T.spd=0;};}await B.tick(3);},[v]);await sh('d_'+n);}
