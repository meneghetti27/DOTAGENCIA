"""Sprites das 3 versões em game: retrato pixel do Teto (do flyer), logo Block, flyer pixelado."""
from PIL import Image, ImageOps, ImageFilter
import numpy as np
A='assets/'
RAMPA=np.array([(18,12,10),(64,20,14),(138,32,20),(212,58,30),(240,128,40),(248,196,90),(246,232,196)],np.uint8)
BAYER=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-0.5
def rampa(im,w,gama=1.0,dither=0.6):
    h=round(w*im.height/im.width)
    g=im.convert('L').filter(ImageFilter.GaussianBlur(3)).resize((w,h),Image.LANCZOS)
    g=ImageOps.autocontrast(g,cutoff=2)
    a=(np.asarray(g)/255.0)**gama
    n=len(RAMPA)-1
    by=np.tile(BAYER,(h//4+1,w//4+1))[:h,:w]
    idx=np.clip(np.round(a*n+by*dither),0,n).astype(int)
    return Image.fromarray(RAMPA[idx])
fl=Image.open(A+'flyer.jpg').convert('RGB')
rosto=fl.crop((330,170,740,800))
for w in (48,72,96,128): rampa(rosto,w,gama=1.1).save(A+f'teto-{w}.png')
lg=Image.open('/home/user/DOTAGENCIA/block-office/arcade/marca/block-logo.webp').convert('RGBA')
for w in (32,48,80):
    h=round(w*lg.height/lg.width); a=lg.resize((w,h),Image.LANCZOS).split()[3].point(lambda v:255 if v>100 else 0)
    for cor,nome in [((246,232,196),'creme'),((18,12,10),'preto'),((248,196,90),'amarelo')]:
        im=Image.new('RGBA',(w,h),cor+(255,)); im.putalpha(a); im.save(A+f'block-{nome}-{w}.png')
def pix(im,w):
    h=round(w*im.height/im.width); p=Image.new('P',(1,1)); p.putpalette(RAMPA.flatten().tolist()+[0]*(768-21))
    return im.filter(ImageFilter.GaussianBlur(1.5)).resize((w,h),Image.LANCZOS).quantize(palette=p,dither=Image.Dither.NONE).convert('RGB')
for w in (135,216): pix(fl,w).save(A+f'flyer-{w}.png')
print('ok')
