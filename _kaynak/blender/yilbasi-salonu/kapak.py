"""Son rotus (hafif isik parlamasi) + webp/jpg ciktilari: kapak.py <genis.png> <dikey.png>"""
import sys
from PIL import Image, ImageFilter, ImageChops, ImageEnhance
SITE='/Users/aydemirs/Desktop/BEYZA Aİ/Tankled.github.io/'
def rotus(yol):
    im=Image.open(yol).convert('RGB'); k=im.width/1920 if im.width>im.height else im.width/1300
    pr=im.point(lambda v:max(0,v-205)*4)
    for r,g in ((7,.45),(28,.30)): im=ImageChops.screen(im,ImageEnhance.Brightness(pr.filter(ImageFilter.GaussianBlur(r*k))).enhance(g))
    return ImageEnhance.Contrast(im).enhance(1.03)
g=rotus(sys.argv[1]); ad=SITE+'assets/blog/yilbasi-kosesi-isikli-betta-akvaryumu'
g.resize((1600,900),Image.LANCZOS).save(ad+'.webp',quality=82,method=6); g.resize((640,360),Image.LANCZOS).save(ad+'-640.webp',quality=80,method=6)
rotus(sys.argv[2]).resize((1080,1350),Image.LANCZOS).save(SITE+'_kaynak/gorsel/yilbasi-kosesi-dikey.jpg',quality=93)
