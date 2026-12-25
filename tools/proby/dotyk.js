// dotyk na telefonie: cel u góry, menu, ustawienia, marsz i obrót
await ev(()=>B.tick(40));
const st=()=>ev(()=>JSON.stringify({x:+G.p.x.toFixed(2),z:+G.p.z.toFixed(2),yaw:+G.p.yaw.toFixed(2),lock:+(+G.lockMove).toFixed(2),t0:+G.slad.t0.toFixed(1),t:+G.t.toFixed(1),widac:G.slad.m.visible,goal:document.getElementById('goal').textContent,tip:document.getElementById('tip')?.textContent,scr:[...document.querySelectorAll('.scr.on')].map(e=>e.id)}));
const bb=async s=>{const e=await p.$(s);return e?await e.boundingBox():null;};const tap=async s=>{const b=await bb(s);if(!b){console.log('brak',s);return;}await p.touchscreen.tap(b.x+b.width/2,b.y+b.height/2);};
console.log('0',await st(),JSON.stringify(await bb('#goal')));await tap('#goal');await sleep(1500);console.log('1 po dotknięciu celu',await st());await tap('#goal');await sleep(1200);console.log('2 drugi raz',await st());await shot('d1');
await tap('#bJ');await sleep(900);console.log('3 dziennik',await st());await shot('d2');
console.log(await ev(()=>[...document.querySelectorAll('.scr.on button,.scr.on input')].map(e=>(e.id||'')+':'+(e.textContent||e.type).trim().slice(0,40)).join(' | ')));
