import sys
from PIL import Image
# crop.py out x0 y0 x1 y1 skala plik...
o,x0,y0,x1,y1,s=sys.argv[1],*map(float,sys.argv[2:7]);I=[]
for f in sys.argv[7:]:
    i=Image.open('sh/'+f+'.png').convert('RGB');W,H=i.size;c=i.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)));I.append(c.resize((int(c.width*s),int(c.height*s)),3))
t=Image.new('RGB',(sum(i.width for i in I)+8*len(I),max(i.height for i in I)));x=0
for i in I: t.paste(i,(x,0));x+=i.width+8
t.save('sh/'+o+'.png');print(t.size)
