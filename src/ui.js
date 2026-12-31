// Interfejs: napisy, cele, kartki, wybory, dziennik, sterowanie dotykiem i klawiaturą
const $=i=>document.getElementById(i),B=document.body,cl=(x,a,b)=>x<a?a:x>b?b:x;
export const touch=matchMedia('(pointer:coarse)').matches||/[?&#]touch/.test(location.href);if(touch)B.classList.add('touch');
const K='ostatki3.';export const store={get(k,d){try{return JSON.parse(localStorage.getItem(K+k))??d;}catch{return d;}},set(k,v){try{localStorage.setItem(K+k,JSON.stringify(v));}catch{}},del(k){try{localStorage.removeItem(K+k);}catch{}}};
export const opt=Object.assign({vol:.9,sen:1,bri:1,big:false,calm:false,hint:true,full:true},store.get('opt',{}));
const show=(i,v)=>$(i).classList.toggle('on',!!v);
// Telefon: pełny ekran, ekran, który nie gaśnie, i gest „wstecz" (pierwszy otwiera dziennik, drugi wychodzi z gry)
export const ekran={h:0,wl:null,can:touch&&!!document.fullscreenEnabled&&!matchMedia('(display-mode:fullscreen),(display-mode:standalone)').matches,
 play:()=>B.classList.contains('play'),
 push(){if(!this.h)try{history.pushState({ostatki:1},'');this.h=1;}catch{}},
 async wake(){if(this.wl||!touch||!navigator.wakeLock)return;try{const w=this.wl=await navigator.wakeLock.request('screen');w.addEventListener('release',()=>{if(this.wl===w)this.wl=null;});}catch{}},
 enter(){this.push();this.wake();if(this.can&&opt.full&&!document.fullscreenElement)try{document.documentElement.requestFullscreen({navigationUI:'hide'})?.catch(()=>{});}catch{}},
 stop(){ui.onstop?.();if(this.play()&&!ui.modal)ui.pause(true);},
 bind(){addEventListener('popstate',()=>{this.h=0;const re=window.G?.rece;if(re?.on){re.odloz(1);this.push();}else if(ui.rd){ui.unnote?.();this.push();}else if(ui.zg){ui.untarcza?.();this.push();}else if(window.G?.zdomku&&!ui.paused){window.G.zdomku();this.push();}else if(ui.paused)ui.pause(false);else if(ui.modal)this.push();else this.stop();});
  document.addEventListener('fullscreenchange',()=>{if(!document.fullscreenElement&&opt.full)this.stop();});
  document.addEventListener('visibilitychange',()=>{if(document.hidden)this.stop();else if(this.play())this.wake();});
  addEventListener('pagehide',()=>ui.onstop?.());
  const f=$('full');f.checked=opt.full;f.parentElement.hidden=!this.can;f.onchange=()=>{opt.full=f.checked;store.set('opt',opt);if(opt.full)this.enter();else if(document.fullscreenElement)document.exitFullscreen().catch(()=>{});};}};
export const ui={
 modal:0,log:[],
 play(v){B.classList.toggle('play',!!v);},
 title(v){show('title',v);},
 bar(p,t){$('load').firstElementChild.style.transform=`scaleX(${p})`;if(t)$('lmsg').textContent=t;},
 ready(save){$('load').hidden=$('lmsg').hidden=true;$('who').hidden=!!save;$('cont').hidden=!save;$('read').querySelector('.hint').textContent=touch?'Dotknij, żeby odłożyć':'Kliknij albo naciśnij E, żeby odłożyć';$('keys').innerHTML=touch?'Lewy kciuk chodzi, prawy rozgląda się. Gałka do samego brzegu to bieg. Najlepiej w słuchawkach i po ciemku.':'<b>WASD</b> ruch, <b>mysz</b> rozglądanie, <b>E</b> użyj, <b>F</b> lampa, <b>C</b> kucnij, <b>Shift</b> bieg, <b>Q</b> rzuć szkło, <b>1–5</b> rzeczy, <b>J</b> dziennik, <b>H</b> pomoc. Najlepiej w słuchawkach i po ciemku.';},
 sub(who,t,cls){const s=$('sub');s.innerHTML=t?(who?`<b>${who}</b>`:'')+(cls?`<i>${t}</i>`:t):'';},
 goal(t){const g=$('goal');clearTimeout(this.gt);if(!t){g.classList.remove('on');return;}g.textContent=t;g.classList.add('on');$('now').textContent=t;},
 tip(t,s=5){const e=$('tip');clearTimeout(this.tt);this.te=t?performance.now()+s*1000:0;if(!t){e.classList.remove('on');return;}e.textContent=t;e.classList.add('on');this.tt=setTimeout(()=>e.classList.remove('on'),s*1000);},
 prompt(t){const b=$('bU');if(t){if(b.textContent!==t)b.textContent=t;b.classList.add('on');$('dot').classList.add('on');}else{b.classList.remove('on');$('dot').classList.remove('on');}},
 prompt2(t){const b=$('bV');if(t&&b.textContent!==t)b.textContent=t;b.classList.toggle('on',!!t);document.body.classList.toggle('dwa',!!t);},
 lamp(have,up,q,out,ang,naf){const b=$('bL');b.classList.toggle('on',have);if(!have)return;const z=naf==null?1:Math.round(naf*40)/40;if(z!==this.nz_){this.nz_=z;for(const s of b.querySelectorAll('#gN stop'))s.setAttribute('offset',z);b.classList.toggle('sucho',z<.18);}b.classList.toggle('up',up);b.classList.toggle('out',out);b.querySelector('.ch').style.strokeDashoffset=283*(1-q);const w=b.querySelector('.way');w.style.display=ang==null?'none':'';if(ang!=null)w.style.transform=`rotate(${ang}rad)`;},
 slit(k){const s=$('slit');s.className=k||'';},
 // ucho: jak daleko niosą się kroki (−1: nie ma kto słuchać)
 ear(r){const e=$('ear'),on=r>=0;if(this.eo!==on)e.classList.toggle('on',this.eo=on);if(!on)return;const n=r>6?3:r>2.2?2:r>.5?1:0;if(n!==this.en){this.en=n;e.querySelectorAll('.a').forEach((a,i)=>a.classList.toggle('on',i<n));}},
 // usłyszał: poświata z jego strony i czerwone ucho; a to kąt względem wzroku
 heard(a){const h=$('hear'),x=50+50*Math.max(-1,Math.min(1,Math.sin(a)*1.25)),y=50-50*Math.max(-1,Math.min(1,Math.cos(a)*1.25));h.style.background=`radial-gradient(ellipse 62% 42% at ${x}% ${y}%,#ff5a2470,#ff5a2422 45%,#0000 75%)`;h.classList.add('on');$('ear').classList.add('hot');clearTimeout(this.ht);this.ht=setTimeout(()=>h.classList.remove('on'),420);clearTimeout(this.h2);this.h2=setTimeout(()=>$('ear').classList.remove('hot'),2600);},
 // płomień pulsuje: 1 = teraz! (ktoś łapie), 2 = spokojnie (tu się go używa)
 alarm(v){if(this.av===v)return;this.av=v;$('bL').classList.toggle('al',v===1);$('bL').classList.toggle('hi',v===2);},
 glass(n){const b=$('bR');b.classList.toggle('on',n>0);b.querySelector('b').textContent=n;},
 card(t){const c=$('card');c.textContent=t;c.classList.add('on');clearTimeout(this.ct);this.ct=setTimeout(()=>c.classList.remove('on'),3600);},
 crouch(v){$('bC').classList.toggle('on',v);},
 veil(o,s=.5){const v=$('veil');if(o!==this.vo||o<1)this.vt=performance.now()+s*1000+120;this.vo=o;document.body.classList.toggle('czarno',o>.7);v.style.transitionDuration=s+'s';v.style.opacity=o;if(o<1)v.classList.remove('w');},
 wait(on){$('veil').classList.toggle('w',!!on&&this.vo>=1);},
 keep(t,h,c){this.log=this.log.filter(l=>l[0]!==t);this.log.push([t,h,c]);},
 note(html,cls='',keep){return new Promise(r=>{B.classList.add('rd');const p=$('paper');p.className=cls;p.innerHTML=html;p.scrollTop=0;this.modal++;this.rd=(this.rd||0)+1;show('read',1);const t0=performance.now();let mv=0;const dn=e=>{mv=e.clientY;},f=e=>{if(performance.now()-t0<450||Math.abs(e.clientY-mv)>12)return;$('read').removeEventListener('pointerup',f);$('read').removeEventListener('pointerdown',dn);removeEventListener('keydown',k);show('read',0);this.modal--;if(!--this.rd)B.classList.remove('rd');r();},k=e=>{if(performance.now()-t0>450&&/^(Key[EJ]|Escape|Space|Enter)$/.test(e.code)){mv=0;f({clientY:0});}};$('read').addEventListener('pointerdown',dn);$('read').addEventListener('pointerup',f);addEventListener('keydown',k);this.unnote=()=>{mv=0;f({clientY:0});};if(keep)this.keep(keep,html,cls);});},
 choice(q,a,b){return new Promise(r=>{$('cB').textContent=q;$('cA').textContent=a;$('cX').textContent=b;this.modal++;show('choice',1);document.exitPointerLock?.();const f=v=>()=>{$('cA').onclick=$('cX').onclick=null;show('choice',0);this.modal--;r(v);};$('cA').onclick=f(0);$('cX').onclick=f(1);});},
 end(t,b,s,g='Do bramy'){return new Promise(r=>{$('eG').textContent=g;$('eT').textContent=t;$('eB').textContent=b;$('eS').textContent=s||'';this.modal++;this.play(0);document.exitPointerLock?.();show('end',1);$('eG').onclick=()=>{show('end',0);this.modal--;r();};});},
 // lista do wyboru: świat się nie zatrzymuje. L: napisy albo {t,c}; q.x napis na przycisku wyjścia (0: nie da się wyjść), q.stop() → numer albo −1
 lista(t,L,q={}){return new Promise(r=>{const l=$('liL'),x=$('liX');let z=1;$('liT').textContent=t;$('liT').hidden=!t;l.innerHTML='';this.modal++;this.zg=1;inp.mx=inp.my=0;show('lista',1);document.exitPointerLock?.();
  const kon=v=>{if(!z)return;z=0;clearInterval(iv);removeEventListener('keydown',kd,true);show('lista',0);this.modal--;this.zg=0;this.untarcza=null;if(!touch)try{document.querySelector('canvas').requestPointerLock?.()?.catch?.(()=>{});}catch(_){}r(v);};
  L.forEach((o,i)=>{const b=document.createElement('button');b.textContent=o.t??o;if(o.c)b.className=o.c;b.onclick=e=>{e.stopPropagation();kon(i);};l.append(b);});x.textContent=q.x||'Odejdź';x.hidden=q.x===0;x.onclick=e=>{e.stopPropagation();kon(-1);};
  const kd=e=>{const n=/^Digit([1-9])$/.exec(e.code);if(n&&L[n[1]-1]){e.preventDefault();e.stopImmediatePropagation();kon(n[1]-1);}else if(q.x!==0&&/^(Escape|KeyQ|KeyE)$/.test(e.code)&&!e.repeat){e.preventDefault();e.stopImmediatePropagation();kon(-1);}},iv=setInterval(()=>{if(q.stop?.())kon(-1);},120);addEventListener('keydown',kd,true);this.untarcza=()=>{if(q.x!==0)kon(-1);};});},
 // tarcza zegara z bliska: {cam,c:[x,y,z] środek, r promień, T:[godzina,minuta], rys(), klik(), ok(), stop()} → true, gdy ustawiono dobrą godzinę
 tarcza(q){return new Promise(r=>{const el=$('zegar'),T=q.T,H=Math.hypot;this.modal++;this.zg=1;B.classList.add('zeg');show('zegar',1);document.exitPointerLock?.();let hw=-1,la=0,lk=0,zyje=1;
  // środek i promień tarczy na ekranie (tarcza patrzy na wschód, kamera na zachód)
  const rz=(a,b)=>{const v=q.cam.position.clone().set(q.c[0],q.c[1]+b,q.c[2]-a);v.project(q.cam);return[(v.x*.5+.5)*innerWidth,(.5-v.y*.5)*innerHeight];};
  const kat=e=>{const m=rz(0,0),g=rz(0,q.r);const R0=H(g[0]-m[0],g[1]-m[1])||1,x=e.clientX-m[0],y=e.clientY-m[1];return[Math.atan2(x,-y),H(x,y)/R0];};
  const obr=(d)=>{if(hw)T[1]=(T[1]+d/6.28318*60+60)%60;else T[0]=(T[0]+d/6.28318*12+12)%12;q.rys();lk+=Math.abs(d);if(lk>(hw?.105:.26)){lk=0;q.klik();}};
  const dn=e=>{const[a,d]=kat(e);if(d>1.75)return;hw=d>.60?1:0;la=a;},mv=e=>{if(hw<0)return;const[a]=kat(e);let d=a-la;d=Math.atan2(Math.sin(d),Math.cos(d));la=a;obr(d);},up=()=>{if(hw<0)return;hw=-1;spr();};
  const spr=()=>{if(zyje&&q.ok())kon(true);};let tk=0;
  const kd=e=>{const k=e.code;if(k==='Escape'||k==='KeyE'){e.preventDefault();if(!e.repeat)kon(false);return;}const v={ArrowLeft:[1,-1],ArrowRight:[1,1],KeyA:[1,-1],KeyD:[1,1],ArrowUp:[0,1],ArrowDown:[0,-1],KeyW:[0,1],KeyS:[0,-1]}[k];if(!v)return;e.preventDefault();hw=v[0];obr(v[1]*(hw?.10472:.0873));hw=-1;clearTimeout(tk);tk=setTimeout(spr,350);};
  const iv=setInterval(()=>{if(q.stop?.())kon(false);},120);
  const kon=v=>{if(!zyje)return;zyje=0;clearInterval(iv);clearTimeout(tk);el.removeEventListener('pointerdown',dn);removeEventListener('pointermove',mv);removeEventListener('pointerup',up);removeEventListener('pointercancel',up);removeEventListener('keydown',kd);show('zegar',0);B.classList.remove('zeg');this.modal--;this.zg=0;this.untarcza=null;if(!touch)try{document.querySelector('canvas').requestPointerLock?.()?.catch?.(()=>{});}catch(_){}r(v);};
  $('zX').onclick=e=>{e.stopPropagation();kon(false);};$('zX').onpointerdown=e=>e.stopPropagation();this.untarcza=()=>kon(false);el.addEventListener('pointerdown',dn);addEventListener('pointermove',mv);addEventListener('pointerup',up);addEventListener('pointercancel',up);addEventListener('keydown',kd);});},
 pause(v){if(!!v===$('pause').classList.contains('on'))return;if(v){const l=$('log');l.innerHTML='';for(const n of[...this.log].reverse()){const b=document.createElement('button');b.textContent=n[0];b.onclick=()=>this.note(n[1],n[2]);l.append(b);}this.modal++;document.exitPointerLock?.();}else this.modal--;show('pause',v);this.paused=!!v;this.onpause?.(!!v);if(!v)ekran.enter();}
};
export const inp={mx:0,my:0,lx:0,ly:0,run:false,use:false,lamp:false,crouch:false,toss:false,keys:{}};
export function bind(cv){const st=$('stick'),kn=st.firstElementChild;let L=null,R=null,full=0;
 const dn=e=>{if(ui.modal||$('title').classList.contains('on'))return;if(e.pointerType==='mouse'&&!touch){if(document.pointerLockElement!==cv){try{const q=cv.requestPointerLock?.();q?.catch?.(()=>{});}catch(_){}R={id:e.pointerId,x:e.clientX,y:e.clientY};}return;}const lf=e.clientX<innerWidth*.46&&e.clientY>innerHeight*.30;if(lf&&!L){L={id:e.pointerId,x:e.clientX,y:e.clientY};st.style.left=e.clientX+'px';st.style.top=e.clientY+'px';st.classList.add('on');kn.style.transform='';}else if(!R)R={id:e.pointerId,x:e.clientX,y:e.clientY};};
 const mv=e=>{if(L&&e.pointerId===L.id){let dx=e.clientX-L.x,dy=e.clientY-L.y,d=Math.hypot(dx,dy),m=52;if(d>m){dx*=m/d;dy*=m/d;if(d>m*1.6){L.x+=(e.clientX-L.x)*(1-m*1.6/d);L.y+=(e.clientY-L.y)*(1-m*1.6/d);}}inp.mx=dx/m;inp.my=dy/m;kn.style.transform=`translate(${dx}px,${dy}px)`;const f=d>m*.96;if(f&&!full)full=performance.now();if(!f)full=0;}
  else if(R&&e.pointerId===R.id){inp.lx+=(e.clientX-R.x)*.0056*opt.sen;inp.ly+=(e.clientY-R.y)*.0050*opt.sen;R.x=e.clientX;R.y=e.clientY;}};
 const up=e=>{if(L&&e.pointerId===L.id){L=null;inp.mx=inp.my=0;full=0;inp.run=false;st.classList.remove('on');}if(R&&e.pointerId===R.id)R=null;};
 cv.addEventListener('pointerdown',dn);addEventListener('pointermove',mv);addEventListener('pointerup',up);addEventListener('pointercancel',up);inp.tick=()=>{if(full&&performance.now()-full>320)inp.run=true;else if(touch)inp.run=false;const k=inp.keys;if(!touch){inp.mx=(k.KeyD||k.ArrowRight?1:0)-(k.KeyA||k.ArrowLeft?1:0);inp.my=(k.KeyS||k.ArrowDown?1:0)-(k.KeyW||k.ArrowUp?1:0);const l=Math.hypot(inp.mx,inp.my);if(l>1){inp.mx/=l;inp.my/=l;}inp.run=!!k.ShiftLeft;}};
 addEventListener('blur',()=>{L=R=null;inp.mx=inp.my=0;inp.keys={};st.classList.remove('on');});
 document.addEventListener('mousemove',e=>{if(document.pointerLockElement===cv&&!ui.modal){inp.lx+=e.movementX*.0023*opt.sen;inp.ly+=e.movementY*.0021*opt.sen;}});
 const b=(i,f)=>{const e=$(i);e.addEventListener('pointerdown',v=>{v.preventDefault();v.stopPropagation();if(!ui.modal)f();});e.addEventListener('contextmenu',v=>v.preventDefault());};b('bU',()=>inp.use=true);b('bV',()=>inp.toss=true);b('bL',()=>inp.lamp=true);b('bC',()=>inp.crouch=true);b('bR',()=>inp.toss=true);b('bJ',()=>ui.pause(true));b('bH',()=>ui.ongoal?.());
 addEventListener('keydown',e=>{if(e.repeat)return;if(ui.modal){if(e.code==='Escape'&&ui.paused)ui.pause(false);return;}inp.keys[e.code]=1;if(e.code==='KeyE')inp.use=true;if(e.code==='KeyF'||e.code==='Space'){inp.lamp=true;e.preventDefault();}if(e.code==='KeyC')inp.crouch=true;if(e.code==='KeyQ')inp.toss=true;if(e.code==='KeyH')ui.ongoal?.();if(/^Digit[1-9]$/.test(e.code))ui.oneq?.(+e.code[5]-1);if((e.code==='KeyJ'||e.code==='Escape')&&B.classList.contains('play'))ui.pause(true);});addEventListener('keyup',e=>{inp.keys[e.code]=0;});
 for(const k of['vol','sen','bri']){const e=$(k);e.value=opt[k];e.oninput=()=>{opt[k]=+e.value;store.set('opt',opt);ui.onopt?.(k);};}for(const k of['big','calm','hint']){const e=$(k);e.checked=opt[k];e.onchange=()=>{opt[k]=e.checked;store.set('opt',opt);B.classList.toggle('big',opt.big);};}B.classList.toggle('big',opt.big);
 ekran.bind();$('res').onclick=()=>ui.pause(false);$('back').onclick=()=>{ui.pause(false);ui.onback?.();};document.addEventListener('contextmenu',e=>e.preventDefault());document.addEventListener('gesturestart',e=>e.preventDefault());}
