// próba: co Turoń słyszy. Każdy przypadek: gdzie stoi on, gdzie gracz, jak gracz się rusza; wynik: tryby po kolei
const P=JSON.parse(process.env.C||'null')||[
 ['stoję 2 m obok, przechodzi','d3',[15.8,3.0,1.6],[],8,['d3','d6']],
 ['kucam 3 m za nim','d3',[19.5,1.7,1.6],[[17,1.9,'c']],6],
 ['idę 3 m od niego','d3',[19.0,1.7,1.6],[[20.4,2.2,'w'],[20.4,1.4,'w']],7],
 ['idę 6 m od niego','d1',[17.5,1.7,1.6],[[19.8,1.7,'w']],6],
 ['biegnę 7 m od niego i staję','d1',[17.0,1.8,1.6],[[20.4,2,'r']],12],
 ['trzaskam drzwiami jadalni z sieni','d6',[7.6,4,1.6],[[8.2,4,'z']],10],
 ['chodzę w sypialni nad jadalnią','d3',[13,-4.8,7.6],[[16,-4.6,'w']],6],
 ['uciekam z jadalni do sieni i zatrzaskuję','d3',[12.6,2.2,1.6],[[11,3.8,'r'],[8.3,4,'r'],[0,0,'z'],[5.2,3.8,'r'],[4.2,6.0,'c']],22]];
const out=await ev(async P=>{const G=window.G,W=G.W,A=G.ai,{PKT}=await import('./src/drogi.js'),R=[];await B.tick(40);G.run++;G.wait_=[];G.uses=[];G.X.clean();A.lat=1;G.X.doors(['din','pan','nurs','bed','nb','lib','stu','tow']);G.lockMove=0;G.setFull(false);G.lamp.have=true;document.getElementById('veil').style.opacity=0;let zl=0;G.onsmierc=()=>{zl++;G.dead=false;A.grace=3;return true;};
 for(const[nm,pt,pp,ru,sek,tr]of P){A.kill();zl=0;G.p.cr=false;await G.place(pp[0],pp[2],pp[1],1.5,['hall','dining','nurs']);A.grace=0;const q=PKT[pt],T=await A.spawn(q[0],q[1],q[2]);T.sluch=99;T.rez=99;T.na=pt;if(tr){T.wyl=0;A.trasy.idz(T,tr[1]);}else T.wyl=99;let log=[],l='',md=99;const kr=()=>{const m=T.mode+(T.dz?'*':'');if(m!==l){log.push(G.t.toFixed(1)+' '+m+' d'+T.nd.toFixed(1));l=m;}md=Math.min(md,Math.hypot(T.x-G.p.x,T.z-G.p.z)+Math.abs(T.y-G.p.y));};
  const t0=G.t;(async()=>{})();let i=0,it=0;const ui=window.__ui;while(G.t-t0<sek){const c=ru[i];if(c&&G.t-t0>.6){const dx=c[0]-G.p.x,dz=c[1]-G.p.z;if(c[2]==='z'){G.dz.zamknij('din','bieg');i++;}else{ui.inp.tick=null;ui.inp.run=c[2]==='r';if(c[2]==='c')G.p.cr=true;G.p.yaw=Math.atan2(-dx,-dz);ui.inp.my=-1;ui.inp.mx=0;if(Math.hypot(dx,dz)<.35){i++;ui.inp.my=0;ui.inp.run=false;}}}else ui.inp.my=0;G.step(1/30);kr();if(++it%60===0)await new Promise(r=>setTimeout(r,0));else await 0;if((nm.startsWith('trzaskam')||nm.startsWith('uciekam'))&&it===1){W.D.din.to=1;W.D.din.open=1;}if(nm.startsWith('trzaskam')===false&&nm.startsWith('uciekam')===false&&it===1){W.D.din.to=0;W.D.din.open=0;}}
  ui.inp.my=0;ui.inp.run=false;R.push(nm+' → '+log.map(s=>s.replace(/^[\d.]+/,v=>(v-t0).toFixed(1))).join(' | ')+'  najbliżej '+md.toFixed(1)+(zl?'  ZŁAPANY '+zl:''));}
 return R;},P);console.log(out.join('\n'));
