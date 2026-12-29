// przejście labiryntu: TRYB ostr (lampa tylko przy cierniach, staje, gdy Hrabia blisko) albo niedb (lampa cały czas, drogą dla światła)
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const e=async f=>console.log(await ev(f));const TR=process.env.TRYB||'ostr';
await ev(async()=>{for(let i=0;i<20;i++){await B.tick(4);await new Promise(r=>setTimeout(r,20));}
 await G.place(1.75,0,-40.4,0,['gar']);for(let i=0;i<80&&!G.X.og.hr;i++){await B.tick(2);await new Promise(r=>setTimeout(r,60));}});
await ev(k=>{for(let i=0;i<k*37;i++)Math.random();G.X.A.lat=G.f.lat;const c=G.X.og.hr.o.position;const S=[[8.75,-61.25],[12.25,-50.75],[-8.75,-54.25],[5.25,-61.25]][k%4];c.x=S[0];c.z=S[1];},+(process.env.SEED||0));const T0=Date.now();let kon='';
await ev(tr=>{const mm=G.W.Z.gar.J.extra.find(e=>e[0]==='maze'),c=([i,j])=>[mm[1]+mm[3]*(i+.5),mm[2]+mm[3]*(j+.5)];window.S_={P:(tr==='ostr'?mm[7]:mm[8]).map(c).concat([[-1.75,-71.4]]),i:0,t:0,zl:0,min:99,wid:0,st:0,nc0:G.f.nc||0,dn:[]};
 // przejścia widoczne tylko w świetle
 const L=[];for(const[i,j,d,v]of mm[6])if(v===1)L.push(d?[c([i,j])[0],mm[2]+mm[3]*(j+1)]:[mm[1]+mm[3]*(i+1),c([i,j])[1]]);S_.C=L;
 S_.krok=async n=>{for(let k=0;k<n;k++){const s=S_,h=G.X.og.hr;if(!h||G.dead||(G.f.nc||0)!==s.nc0){s.zl=1;return;}if(s.i>=s.P.length){s.ok=1;return;}
   const o=h.o.position,p=G.p,d=Math.hypot(o.x-p.x,o.z-p.z),los=G.W.los(o.x,o.z,p.x,p.z,1.4,2);s.min=Math.min(s.min,d);if((s.n=(s.n||0)+1)%9===0)(s.L=s.L||[]).push([s.t.toFixed(1),G.X.og.stan().st,o.x.toFixed(2)+','+o.z.toFixed(2),p.x.toFixed(2)+','+p.z.toFixed(2),d.toFixed(2),(G.lamp.up?'L':'-')+(los?'w':'')+(p.sp>.3?'r':'')].join(' '));if(G.X.og.stan().st==='idzie')s.wid++;
   const[x,z]=s.P[s.i];let v=1;
   if(tr==='ostr'){const cr=s.C.some(q=>Math.hypot(q[0]-p.x,q[1]-p.z)<2.6);const niebezp=los&&d<7.5;G.lamp.up=cr&&!niebezp&&G.lamp.q>.1&&G.lamp.lock<=0?true:false;if(niebezp){v=0;s.st++;
      // przytul się do ściany
      const ox=(p.x+17.5)%3.5-1.75,oz=(p.z+70)%3.5-1.75;if(Math.max(Math.abs(ox),Math.abs(oz))<.95&&d>2.5&&d<7.5){/* do boku prostopadle do kierunku na Hrabiego */const dx=(o.x-p.x)/d,dz=(o.z-p.z)/d;const bx=Math.abs(dx)>Math.abs(dz)?0:(ox>=0?1:-1),bz=Math.abs(dx)>Math.abs(dz)?(oz>=0?1:-1):0;G.p.yaw=Math.atan2(-bx,-bz);v=.5;}else v=0;}else G.p.yaw=Math.atan2(-(x-p.x),-(z-p.z));}
   else{if(G.lamp.q>.3&&G.lamp.lock<=0)G.lamp.up=true;G.p.yaw=Math.atan2(-(x-p.x),-(z-p.z));}
   if(Math.hypot(x-p.x,z-p.z)<.45){s.i++;continue;}
   await B.idz(v);s.t+=1/30;}};},TR);
await ev(()=>{if(!B.idz)B.idz=async v=>{const p=G.p;if(v>0){p.vx=0;const s=v*2.35/30;const q={x:p.x-Math.sin(p.yaw)*s,y:p.y,z:p.z-Math.cos(p.yaw)*s};G.W.push(q,.38,G.W.ph);p.x=q.x;p.z=q.z;}const s0=p.sp;Object.defineProperty(p,'sp',{configurable:true,get:()=>v*2.35,set:()=>{}});await B.tick(1);delete p.sp;p.sp=v*2.35;};});
while(Date.now()-T0<52000&&!kon){kon=await ev(async()=>{await S_.krok(45);return S_.ok?'przeszedł':S_.zl?'złapany':'';});}
await e(()=>'wynik: '+(S_.ok?'przeszedł':S_.zl?'ZŁAPANY':'w drodze')+' punkt '+S_.i+'/'+S_.P.length+' czas '+S_.t.toFixed(0)+' s, najbliżej '+S_.min.toFixed(2)+' m, w pościgu '+(S_.wid/30).toFixed(0)+' s, czekał '+(S_.st/30).toFixed(0)+' s, nafta '+(G.lamp.naf||0).toFixed(2)+' '+(window.__err||'')+(S_.zl||S_.st>30*60?'\n'+S_.L.filter((q,i)=>i>150&&i%14===0).slice(0,26).join('\n'):''));
