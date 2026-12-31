#!/usr/bin/env python3
"""Paczka gry do wgrania jako strona: bez generatora, prób i nieużywanych zasobów, kod w jednym pliku.
python3 tools/paczka.py <pusty katalog> [ścieżka do esbuild]
Moduły z src/ trafiają do jednego src/main.js, bo strona mieści 512 plików. Osobno powstaje src/watek.js (razem z tym,
czego sam potrzebuje), bo ładuje go wątek w tle. Biblioteka three zostaje w vendor/ i jest wskazana w index.html (importmap)."""
import os,re,shutil,subprocess,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));out=os.path.abspath(sys.argv[1]);esb=sys.argv[2] if len(sys.argv)>2 else 'esbuild'
POZA=re.compile(r'^(tools/|docs/|README|\.git|\.nojekyll|assets/c/(butterfly|death|pair\d|zosia)\.|assets/i/okladka|assets/t/(p_brass_candleholders_\d|p_mantel_clock_01_0|p_ornate_mirror_01_0|plqz|velvet|velvet_n)\.)')
# nazwy, które w kodzie padają, ale nie oznaczają pliku: tabele oczu i sukni w chars.js, głos Helenki
ZNANE={'butterfly','death','zosia'}
if os.path.isdir(out) and os.listdir(out): sys.exit('katalog nie jest pusty: '+out)
n=0;brak=[]
for p in subprocess.run(['git','ls-files'],cwd=R,capture_output=True,text=True,check=True).stdout.split('\n'):
    if p.startswith('assets/') and POZA.match(p): brak.append(p)
    if not p or POZA.match(p) or p.startswith('src/'): continue
    d=os.path.join(out,p);os.makedirs(os.path.dirname(d),exist_ok=True);shutil.copyfile(os.path.join(R,p),d);n+=1
subprocess.run([esb,'src/main.js','src/watek.js','--bundle','--format=esm','--target=es2022','--external:three','--charset=utf8','--legal-comments=none','--log-level=warning','--outdir='+os.path.join(out,'src')],cwd=R,check=True);n+=2
# pominięty plik, o który kod jednak prosi, zatrzymuje składanie
kod=open(os.path.join(out,'src/main.js'),encoding='utf8').read()
zle=[p for p in brak if (q:=os.path.basename(p).split('.')[0]) not in ZNANE and re.search(r'''["'`/]'''+re.escape(q)+r'''["'`.]''',kod)]
if zle: sys.exit('kod używa plików spoza paczki: '+', '.join(zle))
print('plików',n,'MB',round(sum(os.path.getsize(os.path.join(a,f)) for a,_,F in os.walk(out) for f in F)/1e6,1))
