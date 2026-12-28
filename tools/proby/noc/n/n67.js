// ranek: co gra i kiedy. Muzyki ma nie być
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
console.log(JSON.stringify(await ev(async()=>{const S=(await import('./src/audio.js')).S;const r=[];if(!S)return['brak S',Object.keys(G).join(' ').slice(0,900)];for(const n of['music','loop','stop','play','at']){const o=S[n].bind(S);S[n]=(...a)=>{r.push(B.t.toFixed(1)+' '+n+' '+a[0]);return o(...a);};}window.RR=r;G.X.play(4);for(let i=0;i<30*20;i++)await B.tick(1);return[S.mc&&S.mc.n,S.mw,Object.keys(S.loops||{}).join(','),r.slice(0,40),B.out()];})));await sh('a');
