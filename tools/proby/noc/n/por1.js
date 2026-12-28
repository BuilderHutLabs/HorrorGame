require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);
console.log(await ev(async()=>{G.god=true;const o=[];await B.tick(10);const W=G.W;for(const zs of[['por'],['por','lib']]){await G.place(-31.4,1.6,6.5,0,zs);o.push('po place '+[G.p.x,G.p.y,G.p.z,W.cur,[...W.vis].join('+')].join());for(let i=0;i<10;i++){await B.tick(1);}o.push([G.p.x.toFixed(2),G.p.y.toFixed(2),G.p.z.toFixed(2),W.cur,[...W.vis].join('+'),W.ground(-30.6,7.9,1.9)].join(' '));}
o.push(JSON.stringify(W.Z.por.J.floors));
const wolne=(z,x0,x1,z0,z1,y)=>{const r=[];for(let x=x0;x<=x1;x+=.25){let s='';for(let q=z0;q<=z1;q+=.25)s+=W.ground(x,q,y+.3)<y-.3?' ':W.blocked(x,q,y,.14,3)?'#':'.';r.push(x.toFixed(2)+' |'+s+'|');}return z+' z od '+z0+'\n'+r.join('\n');};
o.push(wolne('por',-32,-28,7,8.5,1.6));await G.place(16,1.6,6.8,0,['dining']);await B.tick(5);o.push(wolne('dining',10.5,22,6,8.5,1.6));await G.place(36,-2.6,-9.2,0,['kit']);await B.tick(5);o.push(wolne('kit',34,38,-10.6,-8,-2.6));return o.join('\n');}));
