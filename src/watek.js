// Wątek w tle: pobiera i rozpakowuje dane, żeby obraz się przy tym nie zacinał.
import {run} from './pliki.js';
onmessage=async({data:m})=>{try{const r=await run(m);postMessage({id:m.id,r},r.own);}catch(e){postMessage({id:m.id,x:String(e.message||e)});}};
