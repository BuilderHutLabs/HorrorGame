# podmiana bryły zderzeń w gotowej strefie bez ponownego wypiekania: strefa 'stara' 'nowa'
import json,gzip,base64,struct,sys
z,a,b=sys.argv[1:4];K=sys.argv[4] if len(sys.argv)>4 else 'solids';p=f'/home/user/ostatki/assets/z/{z}.json';d=json.load(open(p));r=gzip.decompress(base64.b64decode(d['dane']));n=struct.unpack('<I',r[:4])[0];h=r[:8];J=r[8:8+n].decode();A=[float(x) for x in a.split(',')];L=json.loads(J)
i=[k for k,s in enumerate(L[K]) if all(abs(x-y)<.011 for x,y in zip(s,A))];print('znaleziono',i,[L[K][k] for k in i]);
if i and b!='?':
    L[K][i[0]][:6]=[float(x) for x in b.split(',')];o=json.dumps(L,separators=(',',':'),ensure_ascii=False)
    pad=n-len(o.encode());assert pad>=0,('za długie',pad);o=o.encode()+b' '*pad;r2=h+o+r[8+n:];assert len(r2)==len(r);d['dane']=base64.b64encode(gzip.compress(r2,9)).decode();open(p,'w').write(json.dumps(d,ensure_ascii=False,separators=(',',':')));print('zapisano',pad)
