# ikona gry: tarcza zegara za trzy dwunasta z rogami Turonia. python ikona.py -> assets/i/
import os,math
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','i')
def ikona(S=1024,k=1.):
    y,x=np.mgrid[0:S,0:S]/S-.5;r=np.hypot(x,y+.0)
    bg=np.zeros((S,S,3));g=np.exp(-(r/.34)**2)[...,None]
    bg[:]=np.array([5,7,11]);bg+=g*np.array([74,40,12]);bg*=(1-.35*np.clip(r/.7,0,1)[...,None])
    im=Image.fromarray(np.clip(bg,0,255).astype('uint8')).convert('RGBA')
    P=lambda a,b:(S*(.5+a*k),S*(.5+.135*k+b*k))
    # rogi: grube u nasady, wygięte na boki i w górę, ostre na końcu
    for s in(-1,1):
        B=np.array([[.085,-.175],[.40,-.215],[.415,-.405],[.262,-.530]]);L,R=[],[]
        for i in range(81):
            t=i/80;q=[(1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3];c=sum(q[j]*B[j] for j in range(4))
            v=3*((1-t)**2*(B[1]-B[0])+2*t*(1-t)*(B[2]-B[1])+t*t*(B[3]-B[2]));v/=np.hypot(*v);w=.066*(1-t)**.8
            L.append(P(s*(c[0]-v[1]*w),c[1]+v[0]*w));R.append(P(s*(c[0]+v[1]*w),c[1]-v[0]*w))
        sh=Image.new('L',(S,S),0);ImageDraw.Draw(sh).polygon(L+R[::-1],fill=255)
        yy=np.linspace(0,1,S)[:,None];col=np.zeros((S,S,4),'uint8')
        c0,c1=np.array([250,228,182]),np.array([112,70,34]);t=np.clip((yy-.5+.45*k)/(.33*k),0,1)
        col[...,:3]=(c0*(1-t)+c1*t).reshape(S,1,3);col[...,3]=np.asarray(sh)
        im.alpha_composite(Image.fromarray(col));cr=Image.new('RGBA',(S,S),(0,0,0,0));d=ImageDraw.Draw(cr)
        for i in range(12,60,6):
            e=.62;d.line([L[i],(L[i][0]*(1-e)+R[i][0]*e,L[i][1]*(1-e)+R[i][1]*e)],fill=(62,36,16,170),width=max(1,int(S*.0075*k)))
        im.alpha_composite(cr)
    # poświata i tarcza
    gl=Image.new('RGBA',(S,S),(0,0,0,0));R=.272
    ImageDraw.Draw(gl).ellipse([*P(-R-.02,-R-.02),*P(R+.02,R+.02)],fill=(255,150,50,120));im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(S*.035)))
    d=ImageDraw.Draw(im);d.ellipse([*P(-R,-R),*P(R,R)],fill=(226,184,90,255));d.ellipse([*P(-R+.016,-R+.016),*P(R-.016,R-.016)],fill=(120,78,30,255))
    q=R-.026;f=np.zeros((S,S,4),'uint8');cxp,cyp=P(0,0);rr=np.hypot(np.arange(S)[None,:]-cxp,np.arange(S)[:,None]-cyp)/(S*k)
    a=np.clip(rr/q,0,1)[...,None];f[...,:3]=np.array([252,238,200])*(1-a**2.2)+np.array([222,172,92])*a**2.2;f[...,3]=np.clip((q-rr)*S*k,0,1)*255
    im.alpha_composite(Image.fromarray(f));d=ImageDraw.Draw(im)
    def kr(a,r0,r1,w,c):
        s,co=math.sin(a),-math.cos(a);px,py=-co,s
        d.polygon([P(s*r0+px*w,co*r0+py*w),P(s*r1+px*w,co*r1+py*w),P(s*r1-px*w,co*r1-py*w),P(s*r0-px*w,co*r0-py*w)],fill=c)
    ink=(34,18,10,255)
    for i in range(12):kr(i*math.pi/6,q*.76 if i%3 else q*.66,q*.92,.0052 if i%3 else .0095,ink)
    def wsk(a,l,w):
        s,co=math.sin(a),-math.cos(a);px,py=-co,s
        d.polygon([P(-s*.04+px*w*.6,-co*.04+py*w*.6),P(s*l*.62+px*w,co*l*.62+py*w),P(s*l,co*l),P(s*l*.62-px*w,co*l*.62-py*w),P(-s*.04-px*w*.6,-co*.04-py*w*.6)],fill=ink)
    wsk(math.radians(358.5),q*.56,.0165);wsk(math.radians(342),q*.86,.0125);d.ellipse([*P(-.021,-.021),*P(.021,.021)],fill=ink);d.ellipse([*P(-.008,-.008),*P(.008,.008)],fill=(226,184,90,255))
    return im.convert('RGB')
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True);a=ikona(2048,1.06);m=ikona(2048,.80)
    for n in(64,180,192,512):a.resize((n,n),Image.LANCZOS).save(f'{OUT}/ikona-{n}.png',optimize=True)
    m.resize((512,512),Image.LANCZOS).save(f'{OUT}/ikona-m.png',optimize=True)
