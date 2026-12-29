import sys, numpy as np
from PIL import Image, ImageOps, ImageFilter
S=sys.argv[1]; B='/Users/aydemirs/Desktop/b1/bt7/'
def ac(p): return ImageOps.exif_transpose(Image.open(B+p)).convert('RGB')
on, cap = ac('20261101_151600.jpg'), ac('20261101_151635.jpg')
ko, kc = on.width/1125, cap.width/1123
def duzelt(im, k, q, w, h, ad):   # q: sol-ust, sag-ust, sag-alt, sol-alt
    q=[(x*k,y*k) for x,y in q]; h_=[(0,0),(w,0),(w,h),(0,h)]
    A=[];b=[]
    for (X,Y),(x,y) in zip(h_,q):
        A+= [[X,Y,1,0,0,0,-x*X,-x*Y],[0,0,0,X,Y,1,-y*X,-y*Y]]; b+=[x,y]
    c=np.linalg.solve(np.array(A,float),np.array(b,float))
    im.transform((w,h),Image.PERSPECTIVE,c,Image.BICUBIC).save(f'{S}/doku/{ad}.png')
def dik(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
duzelt(on,ko,dik(385,447,797,546),1100,392,'kolon_ust')
duzelt(on,ko,dik(385,662,797,1072),1100,1450,'kolon_alt')
duzelt(on,ko,dik(348,337,836,386),1300,150,'kapak_on')
duzelt(on,ko,dik(357,1263,816,1312),1230,150,'taban_on')
duzelt(cap,kc,[(214,275),(564,302),(564,355),(214,325)],1000,150,'kapak_yan')
duzelt(cap,kc,[(217,328),(250,330),(268,1112),(234,1118)],120,2000,'kolon_yan')
duzelt(cap,kc,[(235,1133),(562,1264),(562,1311),(235,1170)],1000,130,'taban_yan')
duzelt(cap,kc,[(230,272),(520,255),(860,284),(566,298)],900,900,'kapak_yuz')
# pencere: mavi alacakaranlik, karli agaclar, yumusak kar taneleri
r=np.random.default_rng(4); W,H=900,1200
y=np.linspace(0,1,H)[:,None,None]; a=np.array([28,52,104])*(1-y)+np.array([122,150,190])*y
a=np.broadcast_to(a,(H,W,3)).copy()
im=Image.fromarray(a.astype('uint8'))
from PIL import ImageDraw
for kat,(renk,taban,boy,bul) in enumerate([((70,95,140),760,330,9),((44,66,104),860,470,6),((24,40,66),1010,640,4)]):
    k=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(k); x=-60
    while x<W+80:
        b=boy*r.uniform(.65,1.1); g=b*r.uniform(.2,.27); t=taban+r.uniform(-20,20)
        for s in range(7):
            u=s/7; yy=t-b*(1-u)*1.0; ww=g*(u+.12)
            d.polygon([(x,yy-b*.1),(x-ww,yy+b*.17),(x+ww,yy+b*.17)],fill=renk+(255,))
            d.polygon([(x,yy-b*.1),(x-ww,yy+b*.17),(x-ww*.45,yy+b*.115),(x,yy+b*.02)],fill=tuple(int(c*.45+150) for c in renk)+(190,))
        x+=g*r.uniform(1.3,2.6)
    im.paste(k.filter(ImageFilter.GaussianBlur(bul)),(0,0),k.filter(ImageFilter.GaussianBlur(bul)))
d=ImageDraw.Draw(im); d.rectangle([0,1010,W,H],fill=(176,194,222))
im=im.filter(ImageFilter.GaussianBlur(5)); k=Image.new('L',(W,H),0); d=ImageDraw.Draw(k)
for _ in range(330):
    x,yy,q=r.uniform(0,W),r.uniform(0,H),r.uniform(1.5,6); d.ellipse([x-q,yy-q,x+q,yy+q],fill=int(r.uniform(70,210)))
im.paste((235,242,255),(0,0),k.filter(ImageFilter.GaussianBlur(1.6))); im.save(f'{S}/doku/pencere.png')
fs=['kolon_ust','kolon_alt','kapak_on','taban_on','kapak_yan','kolon_yan','taban_yan','kapak_yuz','pencere']; o=Image.new('RGB',(1500,760),'white'); x=yy=0; m=0
for f in fs:
    i=Image.open(f'{S}/doku/{f}.png').convert('RGB'); i.thumbnail((480,360))
    if x+i.width>1500: x=0; yy+=m+8; m=0
    o.paste(i,(x,yy)); x+=i.width+8; m=max(m,i.height)
o.save(S+'/doku.jpg')
