# Dane binarne zapisane jako zwykły JSON (gzip + base64). Taki plik wyda każdy serwer stron, bez żadnych ustawień.
# Czyta je src/pliki.js.
import base64,json,zlib
try: import zopfli.gzip as zg
except ImportError: zg=None
def gz(raw,n=5):
    import gzip
    return zg.compress(raw,numiterations=n) if zg else gzip.compress(raw,9)
def put(fn,z,opis):
    s='{"opis":%s,"dane":"%s"}\n'%(json.dumps(opis,ensure_ascii=False),base64.b64encode(z).decode());open(fn,'w').write(s);return len(s)
def get(fn): return base64.b64decode(json.load(open(fn))['dane'])
