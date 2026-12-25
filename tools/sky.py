# panorama nieba -> assets/t/niebo.jpg (góra +90°, dół −2°); kodowanie: pierwiastek z jasności liniowej/0.72
import numpy as np,sys,subprocess,os
from PIL import Image
W,H=4096,1024;raw='/home/user/w/sky/out.raw'
subprocess.run(['/home/user/w/sky/sky',raw,str(W),str(H)],check=True);a=np.fromfile(raw,np.float32).reshape(H,W,3)
d=lambda i,j:np.abs(a[:,i]-a[:,j]).mean(-1);print('szew',d(0,W-1)[560:760].mean(),'obok',d(0,1)[560:760].mean(),d(W-1,W-2)[560:760].mean())
q=np.random.default_rng(1).random(a.shape)-.5;im=np.clip(np.sqrt(np.clip(a/.72,0,1))*255+q,0,255).astype(np.uint8);o='/home/user/ostatki/assets/t/niebo.jpg';Image.fromarray(im).save(o,quality=86,subsampling=1,optimize=True,progressive=True);print(os.path.getsize(o)//1024,'kB',np.percentile(a,[50,90,99,99.9]))
