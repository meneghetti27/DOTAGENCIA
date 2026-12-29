"""Reel: o Laçador existiu e já se mudou. Dados: Prefeitura de POA (1958, 2007, ~600 m, 4,45 m, 3,8 t, Caringi, Paixão Côrtes)."""
from kit import *
import sys as _s
_s.path.insert(0,AQ+'/logos')
import logos3 as _g
_BG=None
def est_(ped=True,cara=0,t=0):
    s=_g.lacador(ped).copy(); return s
BZ,BZ2=(74,98,92),(120,150,134)
PAIX=lambda t,b=1,o=1,f=0,br=0:gente(t,0,(62,38,32),(240,236,224),b,o,f,aces=('lenco','bigode'),braco=br)
def fundo(t,y=330,sx=42): im=degrade([(250,150,90),(255,196,120),(255,230,170)],0,y); sol(im,sx,160,t,18); return grama(im,y) or im
def x1(t):
    im=raios((250,170,70),(255,196,96),t,135,250); d=ImageDraw.Draw(im); d.rectangle((0,372,L,A),fill=(70,130,80)); d.rectangle((0,372,L,374),fill=PT)
    p=ease(t,.9,1.5); cola(im,est_(),82,372,1.55,anc='b'); 
    if p>.05: cola(im,PAIX(t,2,1,br=int(t*4)%2),206,268,1.15*p,anc='t'); placa(im,'EU EXISTI!',206,214,t-1.4,BR,PT,20,-5)
    if t>.9 and t<1.4: d.rectangle((0,0,L,A),outline=BR,width=8)
    return im
def x2(t):
    im=fundo(t,350); cola(im,est_(),135,360-int(abs(math.sin(t*7))*8),1.6,anc='b'); s=novo(60,54); d=ImageDraw.Draw(s); d.rectangle((6,14,54,48),fill=MR); d.rectangle((22,6,38,14),outline=(90,54,40),width=3); d.rectangle((14,14,18,48),fill=AM); d.rectangle((42,14,46,48),fill=AM); s=contorno(s,2)
    for x in (48,224): cola(im,s,x,352-int(abs(math.sin(t*7+x))*6),1,anc='b')
    placa(im,'PARTIU!',214,176,t-.5,AM,PT,24,-6); fig(im,querochero(t),226,226,t,0,.8); return im
def x3(t):
    im=raios((60,80,150),(72,96,172),t,135,260); grande(im,PAIX(t,1,1),135,206,1.75); s=novo(64,50); d=ImageDraw.Draw(s); placa(im,'PAIXÃO CÔRTES',135,170,t-1.0,AM,PT,26,-3); placa(im,'FOLCLORISTA',206,392,t-2.4,BR,PT,18,4); d=ImageDraw.Draw(im)
    for k in range(4): q=(t*.5+k/4)%1; x=40 if k%2 else 236; cola(im,txt('♪' if False else '*',24,CI),x+math.sin(t*3+k)*8,330-q*130)
    return im
def x4(t):
    im=Image.new('RGB',(L,A),(236,222,200)); d=ImageDraw.Draw(im); d.rectangle((0,346,L,A),fill=(160,110,80)); d.rectangle((0,346,L,348),fill=PT); d.rectangle((20,136,110,206),fill=(150,210,240)); d.rectangle((20,136,110,206),outline=BR,width=4); d.line((65,136,65,206),fill=BR,width=3)
    cola(im,PAIX(t,0,1,br=1),62,234,1,anc='t'); a=np.array(est_().convert('RGBA')); m=a[...,3]>0; a[m,:3]=np.clip(a[m,:3].mean(1,keepdims=True)*.5+np.array((110,84,66)),0,255).astype('uint8'); cola(im,Image.fromarray(a),140,346,1.05,anc='b')
    b=gente(t,2,(200,200,206),(110,120,170),0,1,.4,aces=('boina',),olhar=(-3,-1),braco=int(t*6)%2); cola(im,b,220,234,1,anc='t')
    for k in range(5): q=(t*2+k/5)%1; d=ImageDraw.Draw(im); d.rectangle((176+q*20,250+q*50+k*4,180+q*20,254+q*50+k*4),fill=(170,130,100))
    placa(im,'ANTÔNIO CARINGI',180,392,t-1.1,AM,PT,20,-3); placa(im,'NÃO TE MEXE!',196,204,t-.5,BR,PT,18,4); return im
def x5(t):
    im=fundo(t,352); cola(im,est_(),110,362,1.72,anc='b'); d=ImageDraw.Draw(im); h=int(ease(t,.3,1.5)*200); d.rectangle((212,360-h,217,360),fill=PT)
    for y in range(360-h,360,20): d.rectangle((206,y,217,y+2),fill=PT)
    placa(im,'4,45 M',226,190,t-1.4,AM,PT,22,5); fig(im,gente(t,1,(30,22,24),VM,1,2,olhar=(-3,-4)),238,302,t,0,.55)
    if t>3.0: placa(im,'3,8 TONELADAS',135,404,t-3.0,VM,BR,28,-3)
    return im
def x6(t):
    im=dia(t,300); d=ImageDraw.Draw(im); d.rectangle((0,300,L,372),fill=(80,160,90)); d.rectangle((0,300,L,302),fill=PT); cola(im,est_(),64,346,1.3,anc='b'); asfalto(im,346,t,-120,134)
    for k in range(3): x=300-((t*70+k*130)%400); cola(im,carro([AZ,(240,180,60),(180,70,140)][k],'',t).transpose(Image.FLIP_LEFT_RIGHT),x,440,.8,anc='b')
    x=(t*46)%360-40; cola(im,aviaozinho(BR,1),x,150,.8); placa(im,'BEM-VINDO, TCHÊ!',178,214,t-1.7,BR,PT,18,4); placa(im,'1958',216,268,t-.3,AM,PT,24,-5); return im
def x7(t):
    im=fundo(t,350,230); p=ease(t,1.2,2.6); cola(im,est_(),76,360,1.35,anc='b'); d=ImageDraw.Draw(im); x=int(L-p*170)
    if p>0:
        d.rectangle((x,224,L+4,250),fill=(170,174,192)); d.rectangle((x,224,L+4,228),fill=(214,218,232)); d.rectangle((x,250,L+4,252),fill=PT); d.rectangle((x,222,L+4,224),fill=PT)
        for q in (x+34,x+112): d.rectangle((q,252,q+20,360),fill=(140,146,166)); d.rectangle((q,252,q+4,360),fill=(180,186,204))
        cola(im,carro(AM,'',t),x+90,226,.6,anc='b')
    placa(im,'2007',52,164,t-.4,AM,PT,26,-5); placa(im,'E AGORA?!',74,404,t-2.4,BR,PT,24,4); fig(im,pm(t,1,2),214,376,t); return im
def x8(t):
    im=dia(t,270); cidade(im,300,t); asfalto(im,300,t,190,180); x=128+int(math.sin(t*2)*6); s=novo(230,70); d=ImageDraw.Draw(s); d.rectangle((4,30,176,42),fill=(110,116,140)); d.rounded_rectangle((172,6,224,46),6,fill=VM); d.rectangle((196,12,220,28),fill=(150,220,250)); d.rectangle((218,34,226,40),fill=(255,240,150))
    for q in (28,60,140,200): d.ellipse((q-12,38,q+12,62),fill=PT); d.ellipse((q-6,44,q+6,56),fill=(190,196,214))
    y=430+int(math.sin(t*18)*1.5); cola(im,est_(False),x-22,y-34,1.45,anc='b'); cola(im,contorno(s,2),x,y,anc='b'); d=ImageDraw.Draw(im); d.line((x-86,y-38,x-24,y-150),fill=AM,width=3); d.line((x+42,y-38,x-20,y-150),fill=AM,width=3)
    placa(im,'CARGA PESADA',194,168,t-.7,AM,PT,18,-5); return im
def x9(t):
    im=degrade([(66,54,150),(196,84,150),(250,130,96),(255,206,110)],0,340); est(im,t,170); im=grama(im,330) or im; d=ImageDraw.Draw(im); d.ellipse((30,320,240,372),fill=(206,196,186)); d.ellipse((30,320,240,372),outline=PT,width=2); cola(im,est_(),135,356,1.6,anc='b')
    for x in (26,246): arv(x,350,im,t)
    placa(im,'600 METROS DEPOIS',135,140,t-.2,BR,PT,18,-3); placa(im,'SÍTIO DO LAÇADOR',135,404,t-1.6,AM,PT,22,3); return im
def x10(t):
    im=fundo(t,352); cola(im,est_(),135,362,1.6,anc='b'); 
    for k,(p,x) in enumerate(zip(GAU(t,2,1),(40,135,231))): fig(im,p,x,392,t*2,k*2)
    f=max(0,1-abs(t-.9)*7); im=Image.fromarray(np.clip(np.array(im)+f*200,0,255).astype('uint8')); placa(im,'CLICK!',214,190,t-.9,BR,PT,26,-6); return im
NARRA=('liso',[(x1,'O LAÇADOR','EXISTIU MESMO','O *Laçador existiu de *verdade!'),(x2,'E ELE JÁ','SE MUDOU','E já teve que se *mudar.'),(x3,'O MODELO','DA ESTÁTUA','O *modelo da estátua foi o *Paixão *Côrtes, folclorista *gaúcho.'),
(x4,'POSOU PRO','ESCULTOR','Ele posou pro *escultor Antônio *Caringi.'),(x5,'É UM','GIGANTE','O gigante tem quase *quatro *metros *e *meio, e pesa quase *4 *toneladas!'),
(x6,'A RECEPÇÃO','DA CIDADE','Desde *1958,=6 ele *recebia quem chegava na cidade.'),(x7,'AÍ VEIO','UM VIADUTO','Até que, em *2007,=4 apareceu um *viaduto no caminho.'),
(x8,'E LÁ SE FOI','DE MUDANÇA','E lá se foi o *Laçador, de *mudança!'),(x9,'GANHOU UM','SÍTIO SÓ DELE','Andou uns *600 metros, e ganhou um *sítio só dele.'),(x10,'JÁ TIROU','FOTO COM ELE?','Tu já tirou *foto com ele?')])
