import sys
from PIL import Image, ImageOps
S=sys.argv[1]
on=ImageOps.exif_transpose(Image.open('/Users/aydemirs/Desktop/b1/bt7/20261101_151600.jpg')).convert('RGB'); k=on.width/1125
def al(y0,y1): return on.crop((int(385*k),int(y0*k),int(797*k),int(y1*k)))
W=1099; t=Image.new('RGB',(W,int(625*k)))
t.paste(al(447,1072).resize((W,t.height)),(0,0))
# on cerceve bandi (612-664) ve arka cam kenari (543-560): ustten alta gecisle doldur
for a,b in ((612,665),(542,562)):
    ya,yb=int((a-447)*k),int((b-447)*k); n=yb-ya
    ust=t.crop((0,ya-n,W,ya)).transpose(Image.FLIP_TOP_BOTTOM); alt=t.crop((0,yb,W,yb+n)).transpose(Image.FLIP_TOP_BOTTOM)
    m=Image.linear_gradient('L').resize((W,n)); t.paste(Image.composite(alt,ust,m),(0,ya))
t.save(S+'/doku/kolon.png'); t.resize((330,500)).save(S+'/kolon.jpg')
