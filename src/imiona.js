// Imiona gości z szatni: numer okrycia jest numerem miejsca przy stole, a na odwrocie wizytówki stoi nazwisko.
// Pierwsze jest prawdziwe. Drugie widać tylko w świetle Hrabiego: te same litery, ułożone tak, jak mu wygodniej.
export const IM={3:['Tekla Wolska','Tekla Lowska'],5:['Ignacy Morwicz','Ignacy Wormicz'],7:['Leon Bartnik','Noel Bartnik'],9:['Klara Zaleska','Klara Lazeska'],11:['Feliks Gorzan','Feliks Zorgan'],12:['Aniela Dunin','Daniela Unin'],15:['Adam Rawicz','Adam Waricz']};
// numer → [gdzie wisi okrycie: znak w szatni, rząd]
export const OKR={7:[0,3],12:[1,6],3:[2,0],9:[3,1],15:[4,4],5:[5,5],11:[6,2],19:[7,7]};
export const RZYM=['I','II','III','IV','V','VI','VII','VIII'];
// kto jest kim: b – niedźwiedź, w – wrona; na szalonych dniach za każdym razem inaczej
export const losuj=lat=>lat===2?{b:[7,11,15][Math.random()*3|0],w:[12,3,9][Math.random()*3|0]}:{b:7,w:12};
// co jest w kieszeni okrycia o danym numerze: rola → rzecz do obejrzenia
export const kieszen=(nr,q)=>{if(nr===19)return'swieca';if(nr===5)return'lekarz';if(nr===q.b)return'recepta';if(nr===q.w)return'rekp';const M=[15,11,7].filter(n=>n!==q.b),K=[9,3,12].filter(n=>n!==q.w);return M[0]===nr?'cukier':M[1]===nr?'brama':K[0]===nr?'lekcje':'bilet';};
// miejsce przy stole: gdzie leży wizytówka [x, y, z, obrót] i gdzie stoi krzesło
export const miejsce=n=>{if(n===19)return null;const i=(n-1)%8,pn=n<9,x=12.62+.965*i;return{x,k:[x+(pn?.31:-.31),2.414,pn?3.52:4.68,pn?Math.PI:0],s:[x,pn?2.98:5.22,pn?0:Math.PI]};};
