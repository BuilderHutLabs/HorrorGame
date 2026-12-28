// Podjazd i sień. Nikt nic nie tłumaczy: ogłoszenie, uchylone drzwi, paląca się lampa i list, który pod nią leży.
import {S} from './audio.js';
import {ui,touch} from './ui.js';
import {hrabia} from './hrabia.js';
import {STOL,SWS} from './izba.js';
const R=Math.random;
export function poczatek(X){const{G,W,A,L,p,H,PI,cl,sst,bg}=X,iz=X.iz;
 // stolik przy schodach: lampa, list i trzy świeczki. Zostaje do końca nocy
 X.stolik=()=>X.przy('hall',Z=>{X.prop('stolik',STOL[0],1.6,STOL[1],.4);const s=[STOL[0],STOL[1],.34,-1,1.6,2.33,0];Z.xs.push(s);X.zap(()=>{const i=Z.xs.indexOf(s);if(i>=0)Z.xs.splice(i,1);});
  if(!G.f.prac){const m=X.du.wax(SWS),sp=[],n=G.f.lat?G.f.zyc:3;m.material.uniforms.n.value=3;for(let i=0;i<n;i++)sp.push(X.spark(...SWS[i]));m.material.uniforms.zy.value=sp.length;X.zap(()=>X.du.zgas(m));
   iz.zgasS=()=>{const f=sp.pop();if(!f)return;S.at('blow',f.position,{vol:1,ref:2.6,occ:0});X.unspark(f);m.material.uniforms.zy.value=sp.length;};X.zap(()=>{iz.zgasS=null;});}});
 // światło stojącej lampy
 const swieci=(k=1)=>{G.beacon={x:STOL[0]+.16,y:2.52,z:STOL[1]+.05,k};};
 // ---------- 0. Podjazd ----------
 async function brama(){X.doors([]);L.have=false;L.q=1;L.up=false;G.setFull(false);ui.veil(1,0);G.lockMove=99;ui.play(0);G.quiet=1;await G.place(0,0,57,0,['front']);X.grz('ogloszenie');
  // sanie odjeżdżają, zanim cokolwiek widać
  S.play('sanie',{vol:.8});await G.wait(.8);ui.card('Luty 1934');await G.wait(2.6);ui.veil(0,3);await G.wait(1.6);S.at('sowa',{x:-14,y:7,z:40},{vol:.8,ref:7});
  await X.note('ogloszenie');ui.play(1);G.lockMove=0;S.music('tytul',{vol:.26,fade:5});ui.tip(touch?'Lewy kciuk chodzi, prawy rozgląda się.':'WASD chodzi, mysz rozgląda się.',5);
  X.cel=()=>({t:'Drzwi są uchylone.',p:[0,1.6,10.4]});
  // ktoś chodzi ze świecą od okna do okna i gaśnie, kiedy się podejdzie
  bg(async()=>{const O=[18.2,13,5.2,0,-5.2,-13.1,-18.2],f=X.spark(18.2,10.2,9.62,1.5);let i=0,t=0,d=1;await G.until(dt=>{t+=dt;const k=sst(0,.35,t)*(1-sst(1.5,1.9,t));f.scale.setScalar(1);f.position.set(O[i]+.16*Math.sin(t*2),i>1&&i<5?10.0:9.6,9.62);f.visible=k>.25;if(t>2.4){t=0;i+=d;if(i>=O.length||i<0){d=-d;i+=2*d;}}return p.z<40;});f.visible=true;f.position.set(0,10.0,9.62);await G.until(()=>p.z<29);X.unspark(f);S.at('blow',{x:0,y:10,z:9.6},{vol:.7,ref:9,occ:0});S.play('cue_reveal',{vol:.35});});
  // drzwi uchylone, a w szparze ciepłe światło
  await W.need('hall');X.stolik();const D=W.D.front;Object.assign(D,{lock:0,gra:1,tr:0,kl:0});D.nosol=0;D.open=D.to=.30;swieci(1);
  const gh={x:.2,y:2.2,z:9.7,R:7,k:1.3,c:[1,.60,.26],st:1};G.ghost=gh;X.zk.push(()=>{if(G.ghost===gh)G.ghost=null;});
  S.loop('ogien','burn',{vol:.0,bus:'sfx'});await G.until(()=>p.z<17);S.music(null,{fade:5});await G.until(()=>D.open>.5);G.quiet=1;await G.until(dt=>{gh.k=Math.max(0,gh.k-dt*1.4);return p.z<9.2&&p.y>1.3;});}
 // ---------- 1. Sień ----------
 async function sien(fresh){const f=G.f;X.doors([]);const D=W.D.front;D.lock=0;D.open=D.to=1;L.have=false;L.up=false;L.q=1;G.setFull(false);G.quiet=1;G.nowaltz=1;if(fresh){ui.veil(1,0);await G.place(0,1.6,8.0,0,['front','hall']);ui.veil(0,1.4);}else await W.need('hall');ui.play(1);X.stolik();iz.obraz();iz.zycie();swieci(1);
  // drzwi zostają otwarte, dopóki nie wejdzie się głębiej; potem zatrzaskują się na dobre
  bg(async()=>{await G.until(()=>p.z<6.7&&p.y>1.4&&p.y<3);G.pushX=q=>{if(q.z>8.35&&q.y>1.2&&q.y<3)q.z=8.35;};D.slow=1;D.slam=1;D.nosol=0;D.gra=0;W.shut('front',1);D.lock=2;D.kl=1;D.gra=1;await G.until(()=>D.open<.03);S.at('trzask',{x:0,y:3,z:9},{vol:1.2,ref:7});G.shake=.35;G.shock=.5;});
  const lan=X.prop('lan',STOL[0]+.16,2.3235,STOL[1]+.05,.5),fl=X.spark(STOL[0]+.16,2.428,STOL[1]+.05,.34);let wz=0,li=0;
  X.kartka('list',STOL[0]-.05,2.425,STOL[1]+.145,{w:.152,h:.203,rx:-.30,ry:.08,l:'Weź list',r:2,cos:.35,bierz:1,jas:0,cb:()=>{li=1;f.list=1;}});
  X.cel=()=>({t:'Na stoliku pali się lampa.',p:[STOL[0],1.6,STOL[1]]});X.gotowe=1;
  await G.until(()=>li);await G.use('Weź lampę',STOL[0]+.16,2.45,STOL[1]+.05,2.2,{cos:.3});X.drop(lan);X.unspark(fl);G.beacon=null;S.play('locked',{vol:.3,rate:1.6});S.play('lampup',{vol:.6});L.have=true;f.lampa=1;X.cel=null;await G.until(()=>D.open<.03);}
 return[brama,sien];}
