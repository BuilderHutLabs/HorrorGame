// poniedziałek: kieszenie, głos z rury, wrona przy małym płaszczyku
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
await ev(async()=>{window.G.god=true;for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}});
const na=(x,y,z,yaw,pit,l,n)=>ev(async([x,y,z,yaw,pit,l,n])=>{const G=window.G;await G.place(x,y,z,yaw);G.p.pitch=pit;G.lamp.up=!!l;G.lamp.q=1;for(let i=0;i<(n||50);i++){G.p.yaw=yaw;G.p.pitch=pit;await B.tick(1);if(i%3===0)await new Promise(r=>setTimeout(r,8));}return{cur:G.W.cur,use:G.cur?(typeof G.cur.label==='function'?G.cur.label():G.cur.label):null,eq:G.f.eq,ks:G.f.ks,fh:G.f.fh};},[x,y,z,yaw,pit,l,n]);
const uz=()=>ev(async()=>{const G=window.G;window.__ui.inp.use=true;for(let i=0;i<20;i++){await B.tick(1);await new Promise(r=>setTimeout(r,25));}return{rece:G.rece.on&&G.rece.id,eq:G.f.eq,ks:G.f.ks};});
await ev(()=>{window.TRZYMAJ=1;});
const O={7:[-3.05,1.41,1],12:[-6.35,5.72,-1],3:[2.75,-2.91,-1],5:[-1.15,4.28,1]};
for(const nr of (process.env.K||'7,12').split(',')){const[x,z]=O[nr],s=(process.env['S'+nr]||0);const M=await ev(n=>{const Z=window.G.W.Z.szat;return Z?Z.J.marks['ok'+{7:0,12:1,3:2,5:5}[n]]:null;},+nr);console.log(nr,JSON.stringify(M));const ry=M?M[3]:0,zz=(M?M[2]:z)+Math.cos(ry)*1.05;console.log(JSON.stringify(await na(M?M[0]:x,-1.87,zz,ry,-.12,1)));await sh('p3k'+nr);console.log(JSON.stringify(await uz()));await sh('p3r'+nr);await zamknij();}
