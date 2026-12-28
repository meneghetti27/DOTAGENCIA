"""Desenha o topo da Central POA (pôr do sol largo com o Gasômetro e os bonecos)."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ovni import *
W,H=720,216
c=np.array([(66,54,150),(196,84,150),(250,130,96),(255,206,110)],float); Y,X=np.mgrid[0:H,0:W]; p=np.clip(Y/166,0,.9999)*3; i=np.floor(p).astype(int); b=np.tile(BAY,(H//4+1,W//4+1))[:H,:W]; i=np.minimum(i+((p-i)>b),3)
im=Image.fromarray(c[i].astype('uint8'))
def disco(x,y,r,cor):
    s=novo(r*2+8,r*2+8); ImageDraw.Draw(s).ellipse((4,4,r*2+4,r*2+4),fill=cor); cola(im,contorno(s,2,(230,100,70)),x,y)
disco(250,144,44,(255,232,140))
for x,y,w in ((60,34,70),(210,52,60),(470,30,80),(640,56,64)): cola(im,nuvem(w,(255,176,160),(220,120,150)),x,y)
esq=SK.crop((0,0,86,190)); dire=SK.crop((226,0,330,190)); by=172-178
for x in (-20,): im.paste(esq,(x,by),esq)
im.paste(dire,(62,by),dire); im.paste(SK,(330,by),SK); im.paste(esq,(656,by),esq)
d=ImageDraw.Draw(im); d.rectangle((0,172,W,H),fill=(44,130,78)); d.rectangle((0,172,W,174),fill=PT); a=np.array(im); m=(Y>176)&(((Y-172)/60+b*.5)>.7); a[m]=(32,100,66); im=Image.fromarray(a)
G=GAU(.5,2,1); 
for k,x in ((0,300),(1,362),(2,424)): cola(im,G[k],x,H+52,1,anc='b')
cola(im,querochero(0),500,H-6,1,anc='b'); im.resize((W*2,H*2),0).save(sys.argv[1])
