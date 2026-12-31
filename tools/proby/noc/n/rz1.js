// rzeczy w dłoni: RZ='id:arg,arg:s|...' (s: strona 0 przód, 1 tył; t: chwila)
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{window.TRZYMAJ=1;for(let i=0;i<12;i++){await B.tick(3);await new Promise(r=>setTimeout(r,20));}});
let n=0;for(const w of (process.env.RZ||'knak').split('|')){const[id,a,s,t]=w.split(':');
 console.log(w,await ev(async([id,a,s,t])=>{const R=window.G.rece,A=a?a.split(',').map(v=>/^\d+$/.test(v)?+v:v):[window.G.who];const q=R.wez(id,...A);for(let i=0;i<120&&!R.on;i++)await new Promise(r=>setTimeout(r,25));if(!R.on)return'NIE';if(+s){R.ya=Math.PI;R.ty=Math.PI;}else{R.ya=0;R.ty=0;}R.pi=0;R.a=1;for(let i=0;i<(+t||1)*30;i++)R.tick(1/30);return'ok '+R.id;},[id,a,s,t]));
 await sh('rz'+(n++));await zamknij();}
