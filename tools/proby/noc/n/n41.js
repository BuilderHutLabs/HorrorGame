require('/home/user/w/n/lib.js');const{sh,st}=mk(ev,shot);
const lab='(()=>{const c=G.cur;return c?(typeof c.label==="function"?c.label():c.label):"-"})()';
console.log(await ev(async lab=>{G.god=true;const o=[];await G.place(-18,1.6,-3.93,1.5708,['lib']);await B.tick(30);
 for(const x of[-18,-18.4,-18.8,-19,-19.2,-19.6,-20,-20.4,-20.6]){G.p.x=x;G.p.z=-3.93;await B.tick(3);o.push(x+':'+eval(lab)+'@'+G.p.x.toFixed(2));}
 o.push('lock',G.lockMove,!!G.camF);return o.join(' ');},lab));
// po domku: odejście przyciskiem, chodzeniem, i po wstrząsie
console.log(await ev(async lab=>{const o=[];await G.place(-16.6,7.6,-3.0,0.1,['tow']);await B.tick(20);o.push('dom '+eval(lab));const inp=window.__ui.inp;await B.use('Pochyl się nad domkiem',{n:20});await B.tick(30);o.push('lock po pochyleniu',G.lockMove,!!G.camF);inp.my=1;await B.tick(10);inp.my=0;await B.tick(10);o.push('po odejściu',G.lockMove,!!G.camF);await G.place(-19.7,1.6,-3.93,1.5708,['lib']);await B.tick(30);o.push(eval(lab),G.lockMove);return o.join(' | ');},lab));
