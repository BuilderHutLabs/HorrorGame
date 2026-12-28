// zapis w gabinecie (albo na strychu), powrót przez prawdziwy tytuł i od razu zegar
require('/home/user/w/n/lib.js');const{sh,st,zamknij}=mk(ev,shot);const url=p.url().split('#')[0],STR=process.env.STRYCH;
await ev(async s=>{G.god=true;if(s)await G.place(-12,14.2,.8,0,['tow','hall']);else await G.place(-18.2,1.6,-5.2,Math.PI/2,['lib','hall']);await B.tick(60);},STR);
await ev(()=>{Object.defineProperty(document,'visibilityState',{value:'hidden',configurable:true});document.dispatchEvent(new Event('visibilitychange'));window.dispatchEvent(new Event('pagehide'));});
await p.goto('about:blank');await p.goto(url+'#x');await sleep(2500);
await p.waitForFunction(()=>{const c=document.getElementById('cont');return c&&!c.hidden;},null,{timeout:30000}).catch(e=>console.log('brak przycisku powrotu'));
await p.click('#go');for(let i=0;i<14;i++){await sleep(3000);if(await ev(()=>!G.loading&&G.t>1&&+document.getElementById('veil').style.opacity<.1)){console.log('wrócono po',i*3+3);break;}}await sleep(1200);
console.log(await ev(()=>JSON.stringify([[G.p.x,G.p.y,G.p.z].map(v=>+v.toFixed(1)),'blokada',G.lockMove,G.ch,G.W.cur])));await shot(PRE+'_po');
if(!STR){for(const x of[-18.0,-18.6,-19.2]){console.log(x,await ev(async x=>{G.god=true;G.p.x=x;G.p.z=-5.4;G.p.yaw=Math.PI/2;G.p.pitch=0;await new Promise(r=>setTimeout(r,500));const c=G.cur;return JSON.stringify([c&&(typeof c.label==='function'?c.label():c.label)]);},x));}
 console.log(await ev(()=>{const c=G.cur;const l=c&&(typeof c.label==='function'?c.label():c.label);if(l==='Obejrzyj zegar'){c.cb(c);return'otwieram';}return'NIE';}));await sleep(3000);await shot(PRE+'_zegar');console.log(await ev(()=>JSON.stringify([!!G.camF,G.lockMove])));}
