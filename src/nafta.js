// Nafta: lampa ma zbiornik, a w domu stoją blaszane bańki. Bez nafty płomień starcza ledwie na kilka kroków,
// więc zawsze da się wejść po schodach, które istnieją tylko w świetle. Poziom widać w kropli na przycisku lampy.
// Flagi: naf ile zostało (0..1), nk które bańki są już puste.
import {S} from './audio.js';
// [znak, sala, x, y, z, obrót, od którego poziomu już jej nie ma]
const BANKI=[['kuch','kit',20.55,-2.6,-7.0,.5,9],['spiz','kit',31.7,-2.6,.3,-.4,2],['jad','dining',13.4,1.6,8.2,2.2,2],['gal','hall',9.05,7.6,8.2,-2.4,9],['syp','nurs',17.1,7.6,-5.3,.9,2],['gab','lib',-14.75,1.6,-8.3,.3,9],['port','por',-29.4,1.6,7.95,2.8,2],['oran','ora',55.6,2.5,4.45,.8,9],['alt','gar',1.55,.905,-97.3,.6,9],['kryj','taj',-40.15,-3.4,-6.35,-.9,9],['szat','szat',8.72,-1.425,2.72,.6,9]];
export function nafta(X){const{G,L,bg}=X,f=G.f,lat=f.lat,ile=[.8,.55,.5][lat],q={};f.nk=f.nk||{};
 L.naf=f.naf??.75;L.zap=[230,130,95][lat];X.zk.push(()=>{L.naf=null;});bg(()=>G.until(()=>{f.naf=L.naf;return false;}));
 q.dolej=(v=ile)=>{L.naf=Math.min(1,L.naf+v);f.naf=L.naf;S.play('nafta',{vol:.8});bg(async()=>{await G.wait(1.1);S.play('zapal',{vol:.35,rate:1.3});});};
 q.banka=(id,x,y,z,ry,o={})=>{if(f.nk[id])return;const pel=()=>L.naf>.93;X.rzecz('banka',x,y,z,{ry,label:()=>pel()?'Lampa jest pełna':'Dolej nafty',r:2.1,cos:.5,blysk:{y:.14,s:.8},if:()=>!pel()&&!G.camF&&!(G.lockMove>0),cb:()=>{f.nk[id]=1;q.dolej();X.zapis();},...o});};
 for(const[id,s,x,y,z,ry,l]of BANKI)if(lat<l)X.przy(s,()=>q.banka(id,x,y,z,ry));
 // po złapaniu lampa stoi przy łóżku, dolana na tyle, żeby dojść do następnej bańki
 q.wstan=()=>{L.naf=Math.max(L.naf??0,.45);f.naf=L.naf;};
 return q;}
