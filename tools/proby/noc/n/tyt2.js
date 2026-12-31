// ekran tytułowy w różnych stanach zapisu i wybór nocy
const sh=async n=>{await shot((process.env.PRE||'x')+process.argv[3]+'_'+n);};
const st=()=>ev(()=>{const q=s=>document.querySelector(s),w=e=>e&&!e.hidden&&e.offsetParent!==null;return{lead:q('#title .lead')?.textContent,cont:!!w(q('#cont')),who:!!w(q('#who')),ktn:!!w(q('#ktn')),lat:!!w(q('#lat')),on:q('#title')?.classList.contains('on'),end:q('#end')?.classList.contains('on')};});
const nocka={lat:1,who:'m',kla:0,pyt:1,imb:1,rek:1,zyc:3,naf:.6,eq:['knak']};
const ST={
 a:[['noc1',null],['noc2',null],['save',null]],
 b:[['noc1',3],['noc2',null],['save',null]],
 c:[['noc1',3],['noc2',nocka],['save',null]],
 d:[['noc1',3],['noc2',null],['save',{v:3,ch:5,who:'f',masks:[],log:[],f:{lat:1,zyc:2,eq:[],zm:1,list2:1,naf:.5}}]],
 e:[['noc1',0],['noc2',null],['save',{v:3,ch:2,who:'f',masks:[],log:[],f:{lat:1,zyc:3,eq:[]}}]]};
const u=p.url().split('#')[0];
for(const k of (process.env.KT||'a,b,c,d,e').split(',')){
 await ev(L=>{for(const[n,v]of L){if(v===null)localStorage.removeItem('ostatki3.'+n);else localStorage.setItem('ostatki3.'+n,JSON.stringify(v));}},ST[k]);
 await p.goto('about:blank');await p.goto(u);await p.waitForFunction(()=>{const g=document.querySelector('#title');return g&&g.classList.contains('on')&&(document.querySelector('#who')&&!document.querySelector('#who').hidden||document.querySelector('#cont')&&!document.querySelector('#cont').hidden);},null,{timeout:40000}).catch(e=>console.log('czekam za długo',k));
 await sleep(2600);console.log(k,JSON.stringify(await st()));await sh('ty_'+k);
 if(k==='a'){await ev(()=>document.querySelector('#who button').click());await sleep(300);await sh('ty_a2');await ev(()=>document.querySelector('#ktn button[data-n="5"]').click());await sleep(300);await sh('ty_a3');await ev(()=>document.querySelector('#lat button[data-l="1"]').click());await sleep(12000);console.log(' poniedziałek bez niedzieli',JSON.stringify(await st()),JSON.stringify(await ev(()=>({ch:window.G.ch,who:window.G.who,f:JSON.stringify(window.G.f).slice(0,300)}))));await sh('ty_a4');}
 if(k==='b'){await ev(()=>document.querySelector('#who button').click());await sleep(300);console.log(' po wyborze postaci',JSON.stringify(await st()));await sh('ty_b2');await ev(()=>document.querySelector('#ktn button[data-n="5"]').click());await sleep(300);console.log(' po wyborze nocy',JSON.stringify(await st()));}
 if(k==='d'){await ev(()=>document.querySelector('#go').click());await sleep(9000);console.log(' po powrocie',JSON.stringify(await st()),JSON.stringify(await ev(()=>({ch:window.G.ch,who:window.G.who,p:[window.G.p.x,window.G.p.y,window.G.p.z].map(v=>+v.toFixed(1)),zyc:window.G.f.zyc}))));await sh('ty_d2');}
}
