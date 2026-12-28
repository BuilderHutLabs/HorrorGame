# po wypalaniu: wspólne kolory z zapisanej wersji mają pierwszeństwo, nowe materiały dochodzą
import json
p='/home/user/noce/assets/mats.json';o='/home/user/w/mats0.json'
raw=open(p).read();n=json.loads(raw);old=json.load(open(o));b={**n,**old}
json.dump(b,open(p,'w'),separators=(',',':'),ensure_ascii=False);print('mats',len(n),len(old),len(b))
