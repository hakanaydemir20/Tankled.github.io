import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
S=sys.argv[1]; r=np.random.default_rng(9); W,H=960,1500
y=np.linspace(0,1,H)[:,None,None]; a=np.array([34,54,98])*(1-y)+np.array([150,166,196])*y; im=Image.fromarray(np.broadcast_to(a,(H,W,3)).astype('uint8'))
def tepe(taban,gen,renk,bul,t):
    k=Image.new('L',(W,H),0); x=np.arange(W); yy=taban+gen*(np.sin(x/W*3.1+t)+.45*np.sin(x/W*7.3+t*2)); ImageDraw.Draw(k).polygon([(0,H)]+list(zip(x.tolist(),yy.tolist()))+[(W,H)],fill=255); im.paste(renk,(0,0),k.filter(ImageFilter.GaussianBlur(bul))); return yy
def orman(yy,boy,sik,renk,kar,bul):
    k=Image.new('RGBA',(W,H),renk+(0,)); d=ImageDraw.Draw(k); x=-20.
    while x<W+20:
        b=boy*r.uniform(.5,1.15); t=float(yy[int(np.clip(x,0,W-1))])+6; n=int(9+b/22)
        for s in range(n):
            u=s/n; w=b*.17*(u**.85+.05)*r.uniform(.85,1.12); y0=t-b*(1-u); h=b/n*1.7
            d.polygon([(x,y0-h*.4),(x-w,y0+h*.75),(x+w,y0+h*.7)],fill=renk+(255,)); d.polygon([(x,y0-h*.35),(x-w*.95,y0+h*.66),(x-w*.3,y0+h*.3),(x+w*.55,y0+h*.36)],fill=kar+(150,))
        x+=b*r.uniform(.12,.42)
    k=k.filter(ImageFilter.GaussianBlur(bul)); im.paste(k,(0,0),k)
yy=tepe(900,45,(96,116,158),5,1); orman(yy,120,1,(66,86,128),(140,158,194),3.2)
yy=tepe(1040,38,(140,158,194),4,2.6); orman(yy,215,1,(46,64,100),(150,168,202),2.6)
yy=tepe(1210,30,(176,190,218),3,4.2); orman(yy,390,1,(28,42,70),(158,174,206),2.4)
tepe(1330,18,(196,208,230),4,.4)
k=Image.new('L',(W,H),0); d=ImageDraw.Draw(k)
for _ in range(420):
    x,z,q=r.uniform(0,W),r.uniform(0,H),r.choice([1.4,2,2.8,4.2],p=[.45,.3,.18,.07]); d.ellipse([x-q,z-q,x+q,z+q],fill=int(r.uniform(60,190)))
im=im.filter(ImageFilter.GaussianBlur(5.5)); im.paste((236,242,255),(0,0),k.filter(ImageFilter.GaussianBlur(1.3))); im.save(S+'/doku/pencere.png')
