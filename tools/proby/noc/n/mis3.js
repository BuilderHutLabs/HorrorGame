// niedźwiedź: pojawia się w sali, idzie do światła; lampa gaśnie przy nim → świeca
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
console.log(await ev(async()=>{const o=[];await B.tick(20);const A=G.X.A,L=G.lamp;let zl=0;G.caught=(k,m)=>{if(!zl)o.push('ZŁAPANY '+k+' t='+B.t.toFixed(1)+' q='+L.q.toFixed(2)+' d='+Math.hypot(G.p.x-(m?.x??0),G.p.z-(m?.z??0)).toFixed(2));zl=1;};
 await G.place(-5.2,1.6,3.6,-Math.PI/2,['hall']);await B.tick(4);const t0=B.t;const opis=()=>{const m=G.X.ms.jest();return m?`d=${Math.hypot(G.p.x-m.x,G.p.z-m.z).toFixed(1)} lit=${!!m.lit} w=${m.w.toFixed(1)}`:'brak';};
 for(let i=0;i<40&&!G.X.ms.jest();i++){if(!G.f.nies){await B.lamp(true);}await B.tick(20);await new Promise(r=>setTimeout(r,30));}o.push('po '+(B.t-t0).toFixed(1)+' s: '+opis());const m0=G.X.ms.jest();if(m0)B.face(m0.x,m0.z);await B.tick(10);
 for(let i=0;i<3;i++){await B.tick(60);o.push('ciemno '+opis());}await B.lamp(true);for(let i=0;i<16&&!zl;i++){const m=G.X.ms.jest();if(m)B.face(m.x,m.z);await B.tick(50);o.push('lampa q='+L.q.toFixed(2)+' naf='+L.naf.toFixed(2)+' '+opis());await new Promise(r=>setTimeout(r,20));}
 await G.place(14,1.6,6.8,0,['dining']);await B.tick(120);o.push('inna sala '+opis()+' misn='+G.f.misn);return o.join('\n');}));
