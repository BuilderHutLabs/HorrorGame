# sheet.py wyjście.png kolumny skala plik...  (arkusz z miniatur)
import sys
from PIL import Image
o,c,s=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);I=[Image.open(f if '/' in f else f'/home/user/w/sh/{f}.png').convert('RGB') for f in sys.argv[4:]]
I=[i.resize((int(i.width*s),int(i.height*s)),Image.LANCZOS) for i in I];w,h=I[0].size;r=-(-len(I)//c);W=Image.new('RGB',(w*c,h*r))
for k,i in enumerate(I): W.paste(i,(k%c*w,k//c*h))
W.save(f'/home/user/w/sh/{o}.png');print(W.size)
