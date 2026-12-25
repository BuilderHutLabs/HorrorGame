# arkusz: python am.py out skala nazwa...  (kolor + wysokość)
import sys,numpy as np
from PIL import Image
o,k=sys.argv[1],float(sys.argv[2]);L=[]
for n in sys.argv[3:]:
    z=np.load('/home/user/w/mask/'+n+'.npz');a=Image.fromarray((np.clip(z['a'],0,1)*255).astype('u1'));L.append(a.resize((int(a.width*k),int(a.height*k)),Image.LANCZOS))
c=4;W=max(i.width for i in L);H=max(i.height for i in L);r=(len(L)+c-1)//c;S=Image.new('RGB',(W*min(c,len(L)),H*r))
for i,x in enumerate(L): S.paste(x,(i%c*W,i//c*H))
S.save('/home/user/w/sh/'+o+'.png')
