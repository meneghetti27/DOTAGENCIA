"""Logo 26 com POA escrito. Uso: python3 logo_final.py"""
from logos3 import *
def f26(cor=BR):
    grade(160); im=fundo(POR); sol(im,60,56,46); cola(im,usina_real(),108,66); agua(im,118); cola(im,busto(),60,88); d=ImageDraw.Draw(im); d.rectangle((0,144,115,160),fill=B1); d.rectangle((0,144,18,160),fill=B2); d.rectangle((116,144,118,160),fill=PT)
    t=letra('POA',44,cor,3,4); cola(im,t,80,134); return im
L=[f26(),f26(AM)]
for n,im in zip('ab',L): im.convert('RGB').resize((1120,1120),0).save(f'logo-26{n}-poa.png')
g=Image.new('RGB',(1100,700),(250,248,252))
for i,im in enumerate(L):
    for t,dx,dy in ((500,0,0),(64,130,540),(40,240,552)):
        k=im.convert('RGB').resize((1120,1120),0).resize((t,t),Image.LANCZOS); m=Image.new('L',(t*4,t*4),0); ImageDraw.Draw(m).ellipse((0,0,t*4-1,t*4-1),fill=255); g.paste(k,(30+i*540+dx,20+dy),m.resize((t,t),Image.LANCZOS))
g.save('/tmp/claude-0/s/472350061825/scratchpad/f26.png')
