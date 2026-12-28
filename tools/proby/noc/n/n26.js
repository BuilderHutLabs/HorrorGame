// prawdziwe klikanie od tytułu + liczba trójkątów i wywołań w najcięższych miejscach
const url=p.url().split('#')[0];const m=process.argv[3];
await p.goto('about:blank');await p.goto(url+'#x');await p.waitForFunction(()=>{const c=document.getElementById('who');return c&&!c.hidden;},null,{timeout:40000});await shot('kl'+m+'_1');
await p.click('#who button[data-w="t"]');await sleep(300);await shot('kl'+m+'_2');await p.click('#lat button[data-l="1"]');
for(let i=0;i<8;i++){await sleep(2500);const r=await ev(()=>JSON.stringify([G.ch,G.loading,G.rece.on&&G.rece.id,document.getElementById('veil').style.opacity,G.t.toFixed(1),G.who]));console.log(r);if(/ogloszenie/.test(r))break;}
await sleep(2500);await shot('kl'+m+'_3');await ev(()=>history.back());await sleep(2500);console.log('po geście wstecz',await ev(()=>JSON.stringify([G.rece.on,window.__ui.ui.paused,G.lockMove])));await shot('kl'+m+'_4');
