// Start: wczytanie, ekran tytułowy, zapis
import {Game} from './game.js';
import {ui,bind,store,inp} from './ui.js';
import {S} from './audio.js';
import {Q} from './gl.js';
import {siec} from './pliki.js';
import {story} from './story.js';
const cv=document.getElementById('c');
(async()=>{
 const t=document.createElement('canvas').getContext('webgl2');if(!t){ui.bar(0,'Ta przeglądarka nie ma WebGL 2, a gra go potrzebuje. Spróbuj w Chrome albo Firefoksie.');return;}
 const G=window.G=new Game(cv);window.__ui={ui,inp,S,store};let m=0;Q.prog=(a,b)=>{const v=Math.min(.98,Math.max(m,a/Math.max(b,60)));m=v;ui.bar(v,'Wczytywanie');};
 siec.slabo=()=>{if(G.st)ui.tip('Słabe połączenie. Wczytuję dalej.',3);else ui.bar(m,'Słabe połączenie. Wczytuję dalej.');};
 try{S.load();await G.init(()=>{});try{sessionStorage.removeItem('ostatki3.nw');}catch{}bind(cv);G.st=story(G);if(location.hash.includes('dev'))return G.st.dev(location.hash);{const m=location.hash.match(/ch=(\d)/);if(m)return G.st.from(+m[1],/tata/.test(location.hash)?'t':'m',+(location.hash.match(/b=(\d)/)||[])[1]||0);}await G.st.title();}catch(e){console.error(e);ui.bar(0,'Nie udało się wczytać gry. Odśwież stronę, żeby spróbować jeszcze raz. ('+(e.message||e)+')');}
})();
