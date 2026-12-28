// bańki z naftą: widok każdej w obu epokach
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
const L=[['kuch','kit',20.55,-2.6,-7,-1.2,1],['spiz','kit',36.5,-2.6,-9.55,-.4,1.5],['jad','dining',21.45,1.6,6.75,-1,-1.2],['gal','hall',9.05,7.6,8.2,-1,-1.2]];
for(const[n,z,x,y,zz,dx,dz]of L){console.log(n,await ev(async([z,x,y,zz,dx,dz])=>{G.god=true;await G.place(x+dx,y,zz+dz,0,[z]);await B.tick(8);B.face(x,zz);G.p.pitch=-.55;await B.tick(12);const c=G.cur;return[(c&&(typeof c.label==='function'?c.label():c.label))||'-',G.W.cur,G.W.ground(x,zz,y+.3).toFixed(2),G.W.blocked(x,zz,y,.12,3),[G.p.x-x,G.p.z-zz].map(v=>v.toFixed(2)).join()].join(' ');},[z,x,y,zz,dx,dz]));await sh(n);}
