// czy wątki w tle działają: ile ich jest, czy oddają pracę, ile trwa wczytanie sieni
const m0=await ev(()=>performance.getEntriesByType('resource').filter(e=>/watek|pliki/.test(e.name)).map(e=>e.name.split('/').pop()+' '+(e.responseStatus||'')));
console.log('wątki',p.workers().length,JSON.stringify(m0));
for(const w of p.workers())console.log(w.url().split('/').slice(3).join('/'),await w.evaluate(()=>typeof onmessage+' plików '+performance.getEntriesByType('resource').filter(e=>/json/.test(e.name)).length).catch(e=>'?'+e.message.slice(0,60)));
