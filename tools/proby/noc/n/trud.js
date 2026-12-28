// cała noc jednym ciągiem: od pierwszej lampy do świtu (bot, G.god)
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const T0=Date.now();globalThis.ZL=0;globalThis.STOP_=0;
await ev(()=>{G.god=true;window.CN=[];{const oc=G.caught.bind(G);let la=-99;G.caught=(k,c)=>{if(B.t-la>10)CN.push(k+'@'+B.t.toFixed(0)+'s '+G.W.cur+(G.p.y>6?' góra':''));la=B.t;return oc(k,c);};}window.K=async(n,L,o={})=>{const r=[];for(const q of L){const S1=q[0]===0&&q[1]===-4.2,S2=q[0]===0&&q[1]===3.4;if(S1&&G.p.y<3||S2&&G.p.y>4)await LA(true);const w=await B.go(q[0],q[1],{y:q[2],r:q[3]||.4,max:o.max||24,run:o.run?1:0,...(q[4]?{line:1}:{})});if(S2||S1&&G.p.y>4&&!(L[L.indexOf(q)+1]&&L[L.indexOf(q)+1][1]===3.4))await LA(!!o.lampa);if(w!=='ok'){r.push(w+'@'+q.join(','));}}const T=G.X.A.turon,h=G.X.hrS&&G.X.hrS();return n+' '+(r.length?'!! '+r.join(' '):'ok')+' t='+B.t.toFixed(0)+' p='+[G.p.x,G.p.y,G.p.z].map(v=>v.toFixed(1))+(T?' T:'+T.mode+' '+Math.hypot(T.x-G.p.x,T.z-G.p.z).toFixed(0):'')+(h?' H'+h.ak:'')+' '+G.W.cur;};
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

console.log('ZŁAPANY '+await ev(()=>CN.length+': '+CN.join(', ')+' | czas '+B.t.toFixed(0)));
console.log(await ev(()=>B.out().split('\n').filter(l=>l.startsWith('!!')).join('\n')+(G.f.kb?JSON.stringify((D=>({lock:D.lock,bolt:D.bolt,open:D.open,to:D.to,czeka:D.czeka,stoi:D.stoi,key:D.key}))(G.W.D.lib)):'')+JSON.stringify([G.lockUse,G.lockMove,G.dead,G.hid,G.f.eq,G.run])));
