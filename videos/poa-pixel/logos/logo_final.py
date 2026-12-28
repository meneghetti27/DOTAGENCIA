"""Logo 26 com POA EM PIXELS escrito. Uso: python3 logo_final.py"""
from logos3 import *
def f26(cor=BR,cor2=AM):
    grade(160); im=fundo(POR); sol(im,60,52,46); cola(im,usina_real(),108,62); agua(im,114); cola(im,busto(),60,80); d=ImageDraw.Draw(im); d.rectangle((0,136,115,160),fill=B1); d.rectangle((0,136,18,160),fill=B2); d.rectangle((116,136,118,160),fill=PT)
    cola(im,letra('POA',40,cor,3,2),80,119); cola(im,letra('EM PIXELS',cabe('EM PIXELS',30,84),cor2,2,2),80,140); return im
L=[f26(),f26(AM,BR)]
for n,im in zip('ab',L): im.convert('RGB').resize((1120,1120),0).save(f'logo-26{n}-poa-em-pixels.png')
g=Image.new('RGB',(1100,700),(250,248,252))
for i,im in enumerate(L):
    for t,dx,dy in ((500,0,0),(64,130,540),(40,240,552)):
        k=im.convert('RGB').resize((1120,1120),0).resize((t,t),Image.LANCZOS); m=Image.new('L',(t*4,t*4),0); ImageDraw.Draw(m).ellipse((0,0,t*4-1,t*4-1),fill=255); g.paste(k,(30+i*540+dx,20+dy),m.resize((t,t),Image.LANCZOS))
g.save('/tmp/claude-0/s/472350061825/scratchpad/f26.png')
