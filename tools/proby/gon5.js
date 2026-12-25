// ucieczka biegiem do kryjówki: gracz zaczyna z latarnią przed Turoniem, gasi ją, biegnie i chowa się, kiedy Turoń go zgubi
for(let i=0;i<150;i++){if(await ev(()=>!G.loading&&!!G.W.Z[G.W.cur]))break;await new Promise(r=>setTimeout(r,200));}
const WAIT=!!process.env.CZEKA;
const D=(process.env.OD||'6 4.5 3.2').split(' ').map(Number);
for(const d0 of D)console.log(await ev(async([d0,process_wait])=>{const o=[];G.god=true;B.log=[];let zl='';const c0=G.__c||(G.__c=G.caught);G.caught=function(k,m,w){if(!G.god&&!(G.ai.grace>0))zl=k+' '+(w||'');return Promise.resolve();};await B.tick(5);G.run++;G.X.clean();G.lockMove=0;if(G.hid){G.hid.lock=0;G.unhide();}
 const x0=18.5,z0=-1.5;await G.place(x0,-2.6,z0,0,['kit']);G.lamp.have=true;const ui=window.__ui.ui;ui.veil(0,.1);ui.play(1);
 const T=await G.ai.spawn(x0,z0+d0,-2.6,[[x0,z0+d0],[x0,z0+d0-.8]],{});T.ry=Math.PI;B.face(T.x,T.z);await B.tick(3);G.god=false;G.ai.grace=0;G.lamp.q=1;G.lamp.ban=0;G.lamp.out=false;await B.lamp();
 const inp=window.__ui.inp;let ost='',mn=99,i0=0,hd=0;const P=[[18.5,-6.2],[19.5,-7.35]];let k=0;
 for(let i=0;i<900&&!zl;i++){await B.tick(1);const d=Math.hypot(T.x-G.p.x,T.z-G.p.z);if(!G.hid)mn=Math.min(mn,d);const st=T.mode+(G.hid?' UKRYTY':'');if(st!==ost){o.push(B.t.toFixed(1)+' lamp '+(G.lamp.up?1:0)+' r'+G.lamp.r.toFixed(1)+' '+st+' d='+d.toFixed(2)+' p('+G.p.x.toFixed(1)+','+G.p.z.toFixed(1)+') T('+T.x.toFixed(1)+','+T.z.toFixed(1)+')'+(T.los?' widzi':'')+(G.cur?' ['+G.cur.label+']':''));ost=st;}
  if(G.hid){hd++;if(hd>1&&T.mode==='walk'&&d>5&&hd>60){o.push('   poszedł, gracz bezpieczny');break;}inp.my=0;inp.run=false;continue;}
  if(T.mode!=='walk'||k){if(G.lamp.up)await B.lamp(false);
   if(k<P.length){B.face(P[k][0],P[k][1]);inp.my=-1;inp.run=true;if(Math.hypot(G.p.x-P[k][0],G.p.z-P[k][1])<.35)k++;}
   else{inp.my=0;inp.run=false;B.face(19.6,-8.35);await B.tick(2);if((process_wait?!['chase','lunge','spot'].includes(T.mode):1)&&G.cur){const r=await B.use(G.cur.label,{x:19.6,z:-8.35});}else if(i%30===0)o.push('   czeka: '+T.mode+' cur='+(G.cur?.label||'-'));}}
 }inp.mx=inp.my=0;inp.run=false;G.caught=G.__c;G.ai.kill();if(G.hid){G.hid.lock=0;G.unhide();}return '== schowek z '+d0+' m: '+(zl?'złapany ('+zl+') '+B.t.toFixed(1):'uszedł')+' najbliżej w biegu '+mn.toFixed(2)+'\n   '+o.join('\n   ');},[d0,WAIT]));
