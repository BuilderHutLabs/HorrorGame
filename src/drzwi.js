// Drzwi w rękach gracza: otwiera je i zamyka, w biegu trzaska, w kuckach domyka prawie bezgłośnie.
// d.key: zamek, który puszcza po włożeniu klucza; d.bolt: strona (−1/1), po której widać rygiel; 0 = nie ma.
// Zamknięte drzwi tłumią hałas: dźwięk idzie przez pokoje, a każde zamknięte skrzydło kosztuje kilka metrów.
import {S} from './audio.js';
import {zoneAt} from './world.js';
const H=Math.hypot,rnd=Math.random;
export const strona=(d,x,z)=>(d.ax==='x'?x-d.x:z-d.zz)<0?-1:1;
// pokój dokładniej niż strefa: kredens, sypialnia i gabinet mają własne drzwi
export const pokoj=(x,y,z)=>{const n=zoneAt(x,y+.4,z);return n==='dining'?z<-.9?'kredens':n:n==='nurs'?z<-.9?'sypialnia':n:n==='lib'?z<-1.5?'gabinet':n:n==='tow'?y>12?'strych':n:n;};
export const LACZY={din:['hall','dining'],pan:['dining','kredens'],stair:['kredens','kit'],nurs:['hall','nurs'],bed:['hall','sypialnia'],nb:['nurs','sypialnia'],lib:['hall','lib'],up:['hall','lib'],stu:['lib','gabinet'],tow:['hall','tow'],front:['hall','front'],mir:['dining','mir'],ora:['mir','ora'],ball:['hall','ball'],gar:['ball','gar'],kor:['kit','ora'],por:['lib','por'],cha:['por','cha'],cry:['cha','cry'],szat:['hall','szat']};
const MUR=4.6,CHOD={bieg:{o:2.3,z:5,n:8,nz:9},normal:{o:1,z:1.15,n:5,nz:4},cicho:{o:.62,z:.62,n:1.5,nz:1.2}};
export class Drzwi{
 constructor(G){this.G=G;this.prz={};this.st={};}
 chod(){const p=this.G.p;return p.cr?'cicho':p.run&&p.sp>2.6?'bieg':'normal';}
 ma(k){return!!k&&!!this.G.f.eq?.includes(k);}
 // najlepsze drzwi do otwarcia albo zamknięcia w zasięgu ręki
 find(p,cx,cz){const G=this.G,W=G.W;let b=null,bm=1e9;for(const k in W.D){const d=W.D[k];if(!d.g||d.cicho||d.lock===2&&!d.kl||d.free&&!d.gra||d.czeka)continue;const dx=d.x-p.x,dz=d.zz-p.z,q=H(dx,dz);if(q>2.4||Math.abs(p.y-d.y)>1.5)continue;const c=q<.4?1:(dx*cx+dz*cz)/q;let m,label;
   if(d.to<.5&&d.open<.5){if(q>1.9||c<.6)continue;m=q*(1.5-c);if(d.bolt)label=strona(d,p.x,p.z)===d.bolt?'Odsuń rygiel':d.tr?'Zaryglowane z drugiej strony':'Otwórz';else if(d.sztaba)label='Zaryglowane';else if(d.lock)label=this.ma(d.key)?'Otwórz kluczem':d.tr?d.key?'Zamknięte na klucz':'Zamknięte':'Otwórz';else label='Otwórz';}
   else if(d.to===1&&d.open>.75&&!d.stoi){const n=Math.abs(d.ax==='x'?dx:dz),l=Math.abs(d.ax==='x'?dz:dx),po=G.t-(this.prz[k]??-9)<2.8&&q<2.2;if(n<.5&&l<d.w/2+.25||l>d.w/2+.8||!po&&(c<.62||q>2.1))continue;m=q*(1.5-Math.max(c,po?.45:-1))+.6;label='Zamknij';}
   else continue;if(m<bm){bm=m;b={k,d,m,label};}}return b;}
 use(b){const{k,d,label}=b,G=this.G;if(label==='Zamknij')return this.zamknij(k);if(d.bolt)return strona(d,G.p.x,G.p.z)===d.bolt?this.rygiel(k):this.szarp(k);if(d.lock)return this.ma(d.key)?this.klucz(k):this.szarp(k);return this.otworz(k);}
 at(d,h=1.2){return{x:d.x,y:d.y+h,z:d.zz};}
 // zamknięte: klamka stuka i trochę to słychać
 szarp(k){const d=this.G.W.D[k];d.tr=1;S.at('locked',this.at(d,1),{vol:.85,occ:0});this.G.shake=Math.max(this.G.shake,.05);this.G.noise(d.x,d.zz,3,'drzwi',d.y);this.G.onlocked?.(k);}
 async otworz(k,c=this.chod()){const G=this.G,W=G.W,d=W.D[k],q=CHOD[c];if(d.czeka)return;d.czeka=1;d.gt=G.t;try{S.at('door',this.at(d),{vol:c==='cicho'?.26:c==='bieg'?1:.75,rate:c==='cicho'?.84:c==='bieg'?1.22:1,occ:0});G.noise(d.x,d.zz,q.n,'drzwi',d.y);G.ondoor?.(k);await W.open(k);d.slow=q.o;d.slam=0;this.st[k]='o';if(c==='bieg')S.at('stuk',this.at(d),{vol:.4,rate:.6,occ:0,delay:.35});}finally{d.czeka=0;}G.X?.zapis?.();}
 zamknij(k,c=this.chod()){const G=this.G,W=G.W,d=W.D[k],q=CHOD[c];d.gt=G.t;d.slow=c==='bieg'?1:q.z;d.slam=c==='bieg'?1:0;d.stoi=0;W.shut(k,d.lock);this.st[k]='z';if(c!=='bieg')S.at('skrzyp',this.at(d),{vol:c==='cicho'?.14:.34,rate:1.05,occ:0});G.onshut?.(k);
  d.shutcb=()=>{d.shutcb=null;d.slam=0;d.slow=1;if(c==='bieg'){S.at('trzask',this.at(d),{vol:.9,rate:1.12,ref:3.4,occ:0});G.shake=Math.max(G.shake,.14);}else S.at('stuk',this.at(d,1),{vol:c==='cicho'?.12:.5,rate:.62,occ:0});G.noise(d.x,d.zz,q.nz,'drzwi',d.y);G.X?.zapis?.();};}
 // klucz zostaje w zamku
 klucz(k){const G=this.G,d=G.W.D[k],id=d.key;if(d.czeka)return;d.czeka=1;S.at('klucz',this.at(d,1),{vol:1,occ:0});G.noise(d.x,d.zz,2.2,'drzwi',d.y);G.X.bg(async()=>{try{await G.wait(.85);}finally{d.czeka=0;}d.lock=0;d.key=null;d.tr=0;(G.f.dr=G.f.dr||{})[k]=1;if(id!=='knak')G.X.eq?.zabierz(id);G.onklucz?.(k);await this.otworz(k);});}
 rygiel(k){const G=this.G,d=G.W.D[k];if(d.czeka)return;d.czeka=1;S.at('rygiel',this.at(d,1),{vol:1,occ:0});G.noise(d.x,d.zz,3.4,'drzwi',d.y);G.X.bg(async()=>{let t=0;try{await G.until(dt=>{t=Math.min(1,t+dt/.62);d.ryg=t;return t>=1;});}finally{d.czeka=0;}d.bolt=0;d.tr=0;(G.f.dr=G.f.dr||{})[k]=1;G.onklucz?.(k);G.X?.zapis?.();});}
 tick(dt){const G=this.G,W=G.W,p=G.p,T=G.ai.turon;for(const k in W.D){const d=W.D[k];if(!d.g)continue;const dx=p.x-d.x,dz=p.z-d.zz,n=d.ax==='x'?dx:dz,l=Math.abs(d.ax==='x'?dz:dx),tu=Math.abs(p.y-d.y)<1.6&&l<d.w/2+.3&&Math.abs(n)<2.4;
   // kto przeszedł przez próg, może zamknąć drzwi za sobą bez odwracania się
   if(tu){const s=n<0?-1:1;if(d.str&&d.str!==s&&d.open>.35)this.prz[k]=G.t;d.str=s;}else d.str=0;
   if(d.to===0&&d.open>.03){
    // zamykane skrzydła odsuwają gracza, a na Turoniu się odbijają
    if(tu&&Math.abs(n)<.80&&d.open<.9&&!(G.lockMove>0)&&!G.hid){const s=n<0?-1:1,m=Math.min(.80-Math.abs(n),dt*2.4);if(d.ax==='x')p.x+=s*m;else p.z+=s*m;}
    if(T&&!T.off&&Math.abs(T.y-d.y)<1.6&&H(T.x-d.x,T.z-d.zz)<.85){d.to=1;d.slam=0;d.slow=2;d.shutcb=null;S.at('thud',this.at(d),{vol:1.1,occ:0});G.shake=Math.max(G.shake,.2);T.uderzony?.();}}}}
 // długość drogi dźwięku z a do b: przez pokoje i drzwi
 droga(ax,ay,az,bx,by,bz){const A=pokoj(ax,ay,az),B=pokoj(bx,by,bz),wp=H(ax-bx,(ay-by)*1.4,az-bz);if(A===B)return wp;const D=this.G.W.D,K=[],c=[],m=k=>D[k].open>.25?0:MUR,o=(k,x,y,z)=>H(D[k].x-x,(D[k].y+1-y)*1.4,D[k].zz-z);for(const k in LACZY)if(D[k]&&D[k].lock!==2){K.push(k);c.push(LACZY[k].includes(A)?o(k,ax,ay+1,az)+m(k):1e9);}
  for(let it=0;it<4;it++){let zm=0;for(let i=0;i<K.length;i++)if(c[i]<1e8)for(let j=0;j<K.length;j++){if(i===j||!LACZY[K[i]].some(r=>LACZY[K[j]].includes(r)))continue;const e=c[i]+o(K[j],D[K[i]].x,D[K[i]].y+1,D[K[i]].zz)+m(K[j]);if(e<c[j]-.01){c[j]=e;zm=1;}}if(!zm)break;}
  let b=1e9;for(let i=0;i<K.length;i++)if(LACZY[K[i]].includes(B))b=Math.min(b,c[i]+o(K[i],bx,by+1,bz));return b;}
}
