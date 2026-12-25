# podgląd widm próbek: python spek.py nazwa…  → sh/dz.png
import sys;sys.path.insert(0,'/home/user/ostatki/tools')
from snd import *
from PIL import Image,ImageDraw
L=sys.argv[1:];T=[]
for n in L:
    x=ld(W+'snd/%s.mp3'%n,False).mean(1);k=1024;h=256;m=max(1,(len(x)-k)//h);w=np.hanning(k);S=np.abs(np.fft.rfft(np.stack([x[i*h:i*h+k]*w for i in range(m)]),axis=1)).T[:140];D=20*np.log10(S+1e-6);D=np.clip((D+20)/70,0,1);im=Image.fromarray((D[::-1]*255).astype('u1')).resize((300,180));c=Image.new('L',(300,196));c.paste(im,(0,16));ImageDraw.Draw(c).text((4,2),'%s %.2fs'%(n,len(x)/SR),fill=255);T.append(c)
    if n[:4] in('fort','orga'):
        q=x[int(.12*SR):int(.12*SR)+32768];sp=np.abs(np.fft.rfft(q*np.hanning(len(q))));f=np.fft.rfftfreq(len(q),1/SR);P=[];s2=sp.copy()
        for _ in range(8): i=int(s2.argmax());P.append((round(float(f[i]),1),round(float(s2[i]/sp.max()),2)));s2[max(0,i-20):i+20]=0
        print(n,sorted(P))
c=5;r=(len(T)+c-1)//c;o=Image.new('L',(c*304,r*200),40)
for i,t in enumerate(T): o.paste(t,(i%c*304,i//c*200))
o.save('/home/user/w/sh/dz.png')
