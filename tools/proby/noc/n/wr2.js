// naturalne podejście do wrony: stoi w głębi sali, gracz podnosi lampę i idzie; kiedy da się powiedzieć imię i ile na to czasu
// CM=1 cień już widziany; CE=ile sekund gracz czeka z odpowiedzią na liście; DL=odległość
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const CE=+(process.env.CE||2),DL=+(process.env.DL||8.5),OP=+(process.env.OP||0);
await ev(async()=>{for(let i=0;i<14;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}G.god=true;window.addEventListener('unhandledrejection',e=>{window.__err=String(e.reason?.stack||e.reason).slice(0,400);});});
console.log(await ev(async([CE,DL,OP])=>{const X=G.X,O=[];X.ms.jest();X.wr.cd(999);await G.place(0,1.6,7.4,0);G.lamp.up=false;await B.tick(20);X.wr.stan([0+.6,7.4-DL,1.6]);await B.tick(30);const t0=B.t;let ost='',n=0,wyb=0,mow=0;
 for(let i=0;i<30*40;i++){const k=X.wr.jest(),p=G.p;if(!k){O.push((B.t-t0).toFixed(1)+' zniknęła imw='+(G.f.imw||0)+' cmw='+(G.f.cmw||0));if(G.f.imw||i>60)break;}
  else{p.yaw=Math.atan2(-(k.x-p.x),-(k.z-p.z));p.pitch=-.03;const d=Math.hypot(k.x-p.x,k.z-p.z);G.lamp.up=!(G.lamp.lock>0);G.lamp.q=1;{const I=window.__ui.inp;I.tick=null;I.keys={};I.mx=0;I.my=d>3.9&&!wyb?-1:0;}const s=[k.lit?'światło':'ciemno',k.slucha?'słucha':'',G.hr?'HRABIA':'',G.drugi?.if()?'PRZYCISK':'',k.kr?'KRACZE':'',k.trzym?'imię':''].filter(Boolean).join(' ');if(s!==ost){O.push((B.t-t0).toFixed(1)+' d='+d.toFixed(1)+' wl='+(k.wl||0).toFixed(1)+' '+s);ost=s;}
   if(G.drugi?.if()&&!mow&&(OP?!G.hr&&G.f.cmw:1)){mow=1;window.__ui.inp.toss=true;wyb=B.t+CE;}
   if(wyb&&B.t>wyb&&wyb>0){const b=[...document.querySelectorAll('#liL button')].find(b=>/Aniela/.test(b.textContent));if(b){b.click();O.push((B.t-t0).toFixed(1)+' kliknięte');}else O.push((B.t-t0).toFixed(1)+' BRAK listy');wyb=-1;}}
  await B.tick(1);}
 window.__ui.inp.my=0;return O.join('\n')+(window.__err?'\nBŁĄD '+window.__err:'');},[CE,DL,OP]));
