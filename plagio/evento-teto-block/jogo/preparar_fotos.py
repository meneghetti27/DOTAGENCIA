"""Recorta as fotos do Teto (rembg) e pixeliza na rampa de cores do flyer."""
from PIL import Image, ImageOps, ImageFilter
import numpy as np
from rembg import remove, new_session
from preparar import RAMPA, BAYER
ses=new_session('u2net_human_seg')
def pixel(im,w,gama=1.0,dither=0.55,blur=1.2):
    rgb=im.convert('RGB'); a=im.split()[3]
    h=round(w*im.height/im.width)
    g=rgb.convert('L').filter(ImageFilter.GaussianBlur(blur)).resize((w,h),Image.LANCZOS)
    g=ImageOps.autocontrast(g,cutoff=1,mask=a.resize((w,h)).point(lambda v:255 if v>128 else 0))
    v=(np.asarray(g)/255.0)**gama; n=len(RAMPA)-1
    by=np.tile(BAYER,(h//4+1,w//4+1))[:h,:w]
    out=Image.fromarray(RAMPA[np.clip(np.round(v*n+by*dither),0,n).astype(int)]).convert('RGBA')
    out.putalpha(a.resize((w,h),Image.LANCZOS).point(lambda v:255 if v>120 else 0)); return out
import sys
# outro artista: python3 preparar_fotos.py fotos/szigo-bone.jpg s-bone  -> assets/s-bone-{40,64,96,128}.png
pares=[(sys.argv[i],sys.argv[i+1]) for i in range(1,len(sys.argv)-1,2)] or \
      [(f'fotos/teto-{n}.jpg',f't-{n}') for n in ('bandana','gorro','jaqueta','corpo')]
for arq,pref in pares:
    im=Image.open(arq).convert('RGB')
    cut=remove(im,session=ses); cut=cut.crop(cut.getbbox()); cut.save(f'fotos/recorte-{pref}.png')
    for w in (40,64,96,128): pixel(cut,w,gama=1.05).save(f'assets/{pref}-{w}.png')
print('ok')
