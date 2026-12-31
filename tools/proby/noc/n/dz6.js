// ranek w poniedziałek: WY=0 klucz na tacy, WY=1 zatrzymać; zdjęcia tacy i końca
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const WY=+(process.env.WY||0),NM='dr'+WY,L=q=>JSON.stringify(q).slice(0,420);
await ev(async()=>{window.addEventListener('unhandledrejection',e=>{window.__err=String(e.reason?.stack||e.reason).slice(0,500);});const o=window.__ui.S.at.bind(window.__ui.S);window.__zv=[];window.TRZYMAJ=1;window.KONIEC=1;window.__ui.S.at=(n,p,q)=>{window.__zv.push(n);return o(n,p,q);};});
const S=()=>ev(()=>{const G=window.G,p=G.p,q=i=>document.getElementById(i);return{t:+G.t.toFixed(1),ch:G.ch,p:[p.x,p.y,p.z].map(v=>+v.toFixed(1)).join(','),day:+(G.day||0).toFixed(2),use:G.cur?(typeof G.cur.label==='function'?G.cur.label():G.cur.label):null,kla:G.f.kla,rece:G.rece?.on?1:0,ch_:q('choice')?.classList.contains('on')?q('cB').textContent+'|'+q('cA').textContent+'|'+q('cX').textContent:0,end:q('end')?.classList.contains('on')?q('eT').textContent+'|'+q('eB').textContent:0,sub:q('sub')?.textContent?.slice(0,60),zv:[...new Set(window.__zv.splice(0))].join(' ').slice(0,100),eq:(G.f.eq||[]).join(),err:window.__err};});
const T=(s,na,wz)=>ev(async([s,na,wz])=>{const G=window.G,p=G.p;for(let i=0;i<s*30;i++){if(wz){p.x+=(wz[0]-p.x)*.1;p.z+=(wz[1]-p.z)*.1;}if(na){const[x,y,z]=na;p.yaw=Math.atan2(-(x-p.x),-(z-p.z));p.pitch=Math.atan2(y-p.y-1.62,Math.hypot(x-p.x,z-p.z));}await B.tick(1);if(i%3===0)await new Promise(r=>setTimeout(r,5));}},[s,na,wz]);
const use=()=>ev(async()=>{window.__ui.inp.use=true;await B.tick(3);});
let k=0,zd={},n=0;const tz=Date.now();for(let i=0;i<90&&Date.now()-tz<50e3;i++){const w=await S();if(i%4===0||w.ch_||w.end||w.use||w.rece)console.log(L(w));
 if(w.end){await sh(NM+'k');const x=await ev(()=>{const s=window.__ui.store;return[s.get('noc2'),s.get('save')?1:0,s.get('maska')];});console.log(L(x));await ev(()=>document.getElementById('eG').click());await T(2);console.log('po',await ev(()=>[G.ch,!!document.getElementById('title')?.classList.contains('on'),document.querySelector('#go')?.hidden]));break;}
 if(w.ch_){if(!zd.w){zd.w=1;await sh(NM+'w');}await ev(v=>document.getElementById(v?'cX':'cA').click(),WY);await T(.5);continue;}
 if(w.rece){if(n++%3===2)await zamknij();else{if(!zd['r'+k]){zd['r'+k]=1;await sh(NM+'r'+k++);}await T(.7);}continue;}
 if(w.zv.includes('silk')&&!zd.t){zd.t=1;await sh(NM+'t');}
 if(w.day>.9)await T(.6,[-10.95,7.62,-4.62],[-12.3,-4.6]);else await T(1);
 if(w.use&&/kart|Klucz/.test(w.use)){if(!zd[w.use]){zd[w.use]=1;await sh(NM+(w.use==='Klucz'?'u':'c'));}await use();await T(.5);}}
