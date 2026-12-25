// długi spacer: zdarzenia losowe w naturalnym tempie
const R=await ev(async()=>{G.god=true;const W=G.W,p=G.p,out=[];await B.tick(20);for(const n of['dining','lib','nurs'])await W.need(n);
 const P={hall:[[-4,1.6,4],[5,1.6,4.5],[-6.5,1.6,-2],[6.5,1.6,-2]],dining:[[11,1.6,1],[14,1.6,1.2],[19,1.6,1]],lib:[[-12,1.6,2],[-15,1.6,1],[-18.5,1.6,6]]};let last=0,cur='hall',t0=B.t,q=0;const seen={};
 for(let i=0;i<70;i++){const nx=i%5===4?(cur==='hall'?(Math.random()<.5?'dining':'lib'):'hall'):cur;if(nx!==cur){const d=nx==='hall'?(cur==='dining'?W.D.din:W.D.lib):nx==='dining'?W.D.din:W.D.lib;d.to=1;d.lock=0;await B.tick(25);cur=nx;}
  const L=P[cur],q=L[Math.random()*L.length|0];const r=await B.go(q[0],q[2],{y:q[1],max:9,r:.6});if(Math.random()<.35){await B.lamp(true);await B.tick(60);await B.lamp(false);}await B.tick(20+Math.random()*90|0);p.yaw+=Math.random()*6;await B.tick(30);
  for(;last<__du.log.length;last++)out.push((B.t-t0).toFixed(0)+'s '+__du.log[last]+' ['+W.cur+']');if(G.lockMove>0||G.sit)out.push('blokada '+G.lockMove+' '+G.sit);}
 return out.concat(['czas '+(B.t-t0).toFixed(0)+' s','ghost '+!!G.ghost,'fxs '+G.fxs.length,'mobs '+G.ai.mobs.length,'uses '+G.uses.length]);});
console.log(R.join('\n'));console.log((await ev(()=>B.out())).split('\n').filter(l=>/!!|utkn/.test(l)).slice(0,10).join('\n'));
