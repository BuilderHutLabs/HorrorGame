# pobieranie skanów z Poly Haven (CC0): tekstury do w/t, modele do w/m
import json,sys,os,time,urllib.request as U
from concurrent.futures import ThreadPoolExecutor as P
UA={'User-Agent':'game-asset-fetch/1.0'};W='/home/user/w/'
def get(u,t=60):
    for i in range(5):
        try:return U.urlopen(U.Request(u,headers=UA),timeout=t).read()
        except Exception as e: err=e;time.sleep(1+2*i)
    raise err
def tex(n,maps=('Diffuse','nor_gl','arm'),res='1k'):
    f=json.loads(get('https://api.polyhaven.com/files/'+n));s=dict(Diffuse='d',nor_gl='n',arm='a',Rough='r',Displacement='h')
    for m in maps:
        o=f'{W}t/{n}_{s[m]}.jpg'
        if os.path.exists(o) or m not in f: continue
        open(o,'wb').write(get(f[m][res]['jpg']['url']))
def model(n,res='1k'):
    d=f'{W}m/{n}/';
    if os.path.exists(d+n+'.gltf'): return
    f=json.loads(get('https://api.polyhaven.com/files/'+n))['gltf'][res]['gltf'];os.makedirs(d,exist_ok=True)
    for p,q in f['include'].items(): os.makedirs(os.path.dirname(d+p),exist_ok=True);open(d+p,'wb').write(get(q['url']))
    open(d+n+'.gltf','wb').write(get(f['url']))
if __name__=='__main__':
    k=sys.argv[1];L=sys.argv[2:]
    def job(n):
        try: (tex if k=='t' else (lambda q:tex(q,('Diffuse',))) if k=='d' else model)(n);return ''
        except Exception as e: return f'{n}: {e}'
    with P(8) as p: print([r for r in p.map(job,L) if r])
