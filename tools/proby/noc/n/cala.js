// cała noc jednym ciągiem: od pierwszej lampy do świtu (bot, G.god)
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const T0=Date.now();globalThis.ZL=0;globalThis.STOP_=0;
await ev(()=>{G.god=true;{const c0=G.caught.bind(G);window.__zla=[];G.caught=(k,m)=>{if(!G.god)return c0(k,m);if(G.dead||G.ai.grace>0)return;window.__zla.push(k+(m?.n||m?.c?.n?':'+(m.n||m.c.n):'')+' '+G.W.cur+' t='+G.t.toFixed(0)+' '+[G.p.x,G.p.z].map(v=>v.toFixed(1))+(G.lamp.up?' lampa':'')+' rozdz '+G.ch);G.ai.grace=8;};}window.K=async(n,L,o={})=>{const r=[];for(const q of L){const S1=q[0]===0&&q[1]===-4.2,S2=q[0]===0&&q[1]===3.4;if(S1&&G.p.y<3||S2&&G.p.y>4)await LA(true);const w=await B.go(q[0],q[1],{y:q[2],r:q[3]||.4,max:o.max||24,run:o.run?1:0,...(q[4]?{line:1}:{})});if(S2||S1&&G.p.y>4&&!(L[L.indexOf(q)+1]&&L[L.indexOf(q)+1][1]===3.4))await LA(!!o.lampa);if(w!=='ok'){r.push(w+'@'+q.join(','));}}const T=G.X.A.turon,h=G.X.hrS&&G.X.hrS();return n+' '+(r.length?'!! '+r.join(' '):'ok')+' t='+B.t.toFixed(0)+' p='+[G.p.x,G.p.y,G.p.z].map(v=>v.toFixed(1))+(T?' T:'+T.mode+' '+Math.hypot(T.x-G.p.x,T.z-G.p.z).toFixed(0):'')+(h?' H'+h.ak:'')+' '+G.W.cur;};
 window.U=async(l,x,z,n,pt)=>{if(x!=null)B.face(x,z);G.p.pitch=pt||0;await B.tick(4);const r=await B.use(l,{n:n||40});await B.tick(20);G.p.pitch=0;return'['+l+' '+r+']';};window.LA=async v=>{if(v)G.lamp.q=1;await B.lamp(v);await B.tick(16);};});
const e=async(f,a)=>{if(globalThis.STOP_)return;const r=await ev(f,a);if(/!!|false\]/.test(r)&&++globalThis.ZL>3)globalThis.STOP_=1;console.log(((Date.now()-T0)/1000).toFixed(0)+'s',typeof r==='string'?r:JSON.stringify(r));};
await ev(()=>B.tick(30));
await e(async()=>{await LA(true);for(let i=0;i<30*14&&!G.f.bal1;i++)await B.tick(1);await B.tick(30);return'pierwsza lampa '+G.f.bal1;});
await e(()=>K('do jadalni',[[8.6,4,1.6]]));await e(async()=>await U('Otwórz',9.7,4)+await K('jadalnia',[[11,4,1.6],[12.4,6.8,1.6],[20.3,6.6,1.6],[20.3,1.6,1.6],[19.6,.4,1.6]]));
await e(async()=>await U('Otwórz',19.6,-.9)+await K('kredens i schody',[[19.6,-2.2,1.6],[17.6,-3.05,1.6],[11.0,-3.05,-2.6],[14,2,-2.6],[23.6,-4.6,-2.6],[24.6,-4.55,-2.6]]));
await e(async()=>await U('Weź klucz',24.625,-5.53)+' eq='+JSON.stringify(G.f.eq)+' tab='+G.f.tab);
await e(()=>K('powrót',[[14,2,-2.6],[11.0,-3.05,-2.6],[17.6,-3.05,1.6],[19.6,-2.2,1.6],[19.6,.6,1.6],[20.3,6.6,1.6],[12.4,6.8,1.6],[11,4,1.6],[8.4,4,1.6],[0,3.4,1.6],[0,-4.2,4.6]]));
await e(async()=>{await LA(true);const r=await K('schody zachodnie',[[-3.2,-4.7,4.9],[-8.3,-4.75,7.6]]);await LA(false);return r;});
await e(async()=>await U('Otwórz kluczem',-9.7,-4.8,60)+await K('pracownia',[[-11.2,-4.8,7.6],[-12,-7.7,7.6]])+await U('Przyłóż',-12,-8.6));
await e(async()=>{let i=0;for(;i<30*40&&!G.f.rura;i++)await B.tick(1);return'rozmowa '+(i/30).toFixed(0)+' s '+await K('',[[-11.5,-7.6,7.6,.25]])+await U('Weź plan',-11.36,-8.74,40,-.1);});
await e(async()=>{let r=await K('zejście',[[-11.2,-4.8,7.6]]);await LA(true);r+=await K('',[[-8.3,-4.75,7.6],[-3.2,-4.7,4.9],[0,-4.2,4.6],[0,3.4,1.6]]);await LA(false);return r+await K('do stołu',[[8.4,4,1.6],[11,4,1.6],[12.4,6.8,1.6],[20.6,6.5,1.6],[20.75,3.5,1.6,.35]]);});
await e(async()=>{await LA(true);let r=await U('Podnieś',19.6,4.0,40,-.5);r+=await U('Weź klucz',19.6,4.1,40,-.5);await LA(false);return r+JSON.stringify(G.f.eq);});
await e(()=>K('na piętro wschodnie',[[20.6,6.5,1.6],[12.4,6.8,1.6],[11,4,1.6],[8.4,4,1.6],[0,3.4,1.6],[0,-4.2,4.6],[8.3,-4.7,7.6]]));
await e(async()=>await U('Otwórz',9.7,-4.8)+await K('sypialnia',[[11,-4.8,7.6],[17.2,-3.4,7.6,.35]])+await U('Weź lalkę',18.55,-2.75,40,-.45)+JSON.stringify(G.f.eq));
await e(()=>K('galeria',[[11,-4.8,7.6],[8.3,-4.8,7.6],[8.3,-.8,7.6],[8.4,4,7.6]]));
await e(async()=>await U('Otwórz kluczem',11,4,60)+await K('pokój',[[11.2,4,7.6],[12.3,5.6,7.6]])+await U('Posadź',11.86,8.15,40,-.35)+JSON.stringify(G.f.eq));
await e(async()=>{let i=0;for(;i<30*20&&!G.f.kbk;i++)await B.tick(1);return'konik '+(i/30).toFixed(0)+' s '+await K('',[[17.5,4.6,7.6]])+await U('Weź klucz',18.28,4.62,40,-.8)+JSON.stringify(G.f.eq);});
await e(async()=>{let r=await K('wyjście',[[11.2,4,7.6],[8.4,4,7.6]]);await LA(true);await B.tick(240);r+=' niedźwiedź '+G.f.nies+' mobs '+G.X.A.mobs.some(m=>m.n==='bear');await LA(false);return r+await K('do biblioteki',[[8.3,-4.7,7.6],[0,-4.2,4.6],[0,3.4,1.6],[-8.4,4,1.6]],{max:40});});
await e(async()=>await U('Otwórz kluczem',-9.7,4,60)+await K('biblioteka',[[-11,4,1.6],[-12.2,-.4,1.6]])+await U('Otwórz',-12.2,-1.5)+await K('gabinet',[[-12.2,-2.8,1.6],[-19.9,-3.93,1.6,.3]]));
await e(async()=>{if(G.X.A.turon?.hot)G.X.A.kill();let r=await U('Obejrzyj zegar',-21,-3.93,40,.15);await B.tick(30);const z=G.X.zegS;z.T[1]=57;z.T[0]=11.95;return r+' tarcza '+document.body.className+' '+JSON.stringify(z.T);});
{const ob=await ev(()=>{const c=G.cam;G.draw();const v=y=>{const q=c.position.clone().set(-20.9,y,-3.93).project(c);return[(q.x*.5+.5)*innerWidth,(.5-q.y*.5)*innerHeight];};return{m:v(3.22),g:v(3.418)};});const R=ob.m[1]-ob.g[1];await p.mouse.move(ob.m[0]+Math.sin(5.9)*R*.85,ob.m[1]-Math.cos(5.9)*R*.85);await p.mouse.down();for(let i=0;i<=6;i++){const a=5.9+(5.969-5.9)*i/6;await p.mouse.move(ob.m[0]+Math.sin(a)*R*.85,ob.m[1]-Math.cos(a)*R*.85);}await p.mouse.up();}
await e(async()=>{for(let i=0;i<30*8&&!G.f.zeg;i++){await B.tick(1);if(i%5===0)G.draw();}await B.tick(130);return'zegar '+G.f.zeg+' '+JSON.stringify(G.X.zegS.T);});
await e(async()=>await U('Weź wskazówkę',-21,-3.93,40,-.3)+JSON.stringify(G.f.eq)+' ucz '+G.f.ucz);
await e(()=>K('ucieczka',[[-12.2,-2.6,1.6],[-12.2,-.6,1.6],[-12.3,1.16,1.6,.35],[-20.2,1.16,7,.4,1],[-20.3,-.2,7],[-11.2,-.2,7],[-11,3.7,7.02]],{run:1}));
await e(async()=>{let r=await U('Odsuń',-9.7,4)+await U('Otwórz',-9.7,4);await LA(true);r+=await K('',[[-8.4,3.9,7.6,.4,1],[-8.3,.6,7.6,.4,1],[-8.3,-4.7,7.6,.4,1]],{run:1});B.face(-9.7,-4.8);await B.tick(4);const c=G.cur;const l=c&&(typeof c.label==='function'?c.label():c.label);r+=' drzwi: '+l;if(l==='Otwórz')r+=await U('Otwórz',-9.7,-4.8);r+=await K('',[[-11.4,-4.8,7.6,.35,1]],{run:1})+await U('Zamknij',-9.7,-4.8,40);await B.tick(60);return r+' rozdział '+G.ch;});

await e(async()=>{const r=[];let h=-1,la='',i=0;for(;i<30*220&&G.ch===3;i++){await B.tick(1);const I=G.X.iz.I;if(!I)continue;const a=I.at;if(a&&a.t>2.2&&(a.q==='drzwi'?!I.s:I.s)&&Math.abs(I.a-I.s)<.05)G.X.iz.dzwignia(a.q==='drzwi'?1:0);if(G.f.godz!==h){h=G.f.godz;r.push(h+':'+(i/30).toFixed(0)+'s');}if(a&&a.w&&la!==a.q){la=a.q;r.push(a.q);}if(!a)la='';}return'dyżur '+r.join(' ')+' → rozdział '+G.ch+' po '+(i/30).toFixed(0)+' s';});
console.log(await ev(()=>B.out().slice(-900)+' czas gry '+(B.t/60).toFixed(1)+' min'));

console.log('ZŁAPAŁBY',JSON.stringify(await ev(()=>window.__zla)));
