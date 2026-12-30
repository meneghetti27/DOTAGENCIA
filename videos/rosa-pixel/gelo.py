"""Humor: o leilão do último saco de gelo da virada."""
from rosa import *
VO=lambda t,b=1,o=1,br=0: SOG(t,b,o,br)
def merc(t):
    im=Image.new('RGB',(L,A),(196,226,236)); d=ImageDraw.Draw(im); [d.rectangle((0,y,L,y+30),fill=(150,110,80)) or [d.rectangle((x,y+4,x+12,y+24),fill=[VM,AM,VD,AZ,RO1][(x//18+y)%5]) for x in range(6,L,18)] for y in (128,176,224)]; d.rectangle((0,300,L,A),fill=(226,226,232)); d.rectangle((0,298,L,300),fill=PT); return im
def frz(im,x=135,y=334): s=novo(150,60); d=ImageDraw.Draw(s); d.rounded_rectangle((4,10,146,56),6,fill=BR); d.rectangle((4,10,146,18),fill=CI); cola(im,contorno(s,2),x,y,1,0,'b')
def x1(t):
    im=merc(t); cola(im,saco(t,1,2),135,296,1.15,0,'b'); frz(im); placa(im,'O ÚLTIMO!',135,146,t-2.6,VM,BR,28,-4); trio(im,t,1,2); return im
def x2(t):
    im=raios((130,30,40),(160,40,50),t,135,220); cola(im,saco(t,0,2),135,216,1.4); placa(im,'LEILÃO!',135,304,t-3.2,AM,PT,28,-3); G=[TU,MI,JO,SOG,HIP]; [cola(im,G[k](t,0,2) if k<4 else HIP(t,0,0,2),24+k*55,384+k%2*12,.94,0,'t') for k in range(5)]; return im
def x3(t):
    im=raios((230,140,60),(240,160,76),t); 
    if t>.0: placa(im,'R$ 50!',66,150,t,VD,BR,26,-4); fig(im,TU(t,2,1,1),44,376,t)
    if t>1.5: cola(im,prancha(),206,200,1.05,14); fig(im,HIP(t,1,2,1,1),226,376,t,1)
    if t>2.6: placa(im,'O CUNHADO!',100,278,t-2.6,VM,BR,22,3); fig(im,MI(t,2,1,1),135,376,t,2)
    return im
def x4(t):
    im=merc(t); placa(im,'NÃO SERVE!',135,170,t-.4,VM,BR,28,-3); fig(im,gente(t,2,(62,38,32),BR,0,1,0,aces=('bigode',),braco=1),70,376,t); fig(im,gente(t,0,(150,90,50),(130,170,90),0,1,.5,aces=('barba',)),200,376,t*.3,1); return im
def x5(t):
    im=merc(t); placa(im,'EI!',60,150,t-.6,BR,PT,24,-6)
    if t>2.3: s=novo(170,80); d=ImageDraw.Draw(s); d.ellipse((4,10,166,74),fill=BR); d.ellipse((14,17,156,66),fill=(90,200,240)); [d.rectangle((x,y,x+16,y+14),fill=(220,244,255)) for x,y in ((40,24),(70,38),(100,24),(120,40),(56,46))]; cola(im,contorno(s,2),160,230,pop(t-2.3,.3))
    fig(im,VO(t,2 if int(t*6)%2 else 1,1,1),135,376,t); return im
def x6(t):
    im=raios((90,80,170),(110,100,190),t,135,220); placa(im,'...',135,170,t-.1,BR,PT,44,0); placa(im,'MENTIRA!',135,260,t-1.0,VM,BR,30,-4); trio(im,t,0,2); return im
def x7(t):
    im=merc(t); x=60+t*42; cola(im,VO(t,2,1),x,330+int(abs(math.sin(t*14))*-8),1.1,-8,'b'); cola(im,saco(t,2,1),x+48,300+int(abs(math.sin(t*14))*-8),.8,-8,'b'); placa(im,'FUI!',70,150,t-2.4,AM,PT,34,-5); [fig(im,boneco(p,c,r,costas=True,longo=l),(44,135,226)[k],376,t,k) for k,(p,c,r,l) in enumerate(((0,(62,38,32),VM,0),(1,(30,22,24),AM,1),(2,(196,150,80),VD,0)))]; return im
def x8(t):
    im=baia(t,1); fogos(im,t,[(50,150,38),(215,150,42)]); cola(im,saco(t,2),135,320,1.25,math.sin(t*4)*4,'b'); placa(im,'CADÊ O GELO?',135,146,t-.8,AM,PT,22,-3); trio(im,t,1,2); return im
NARRA=('misterio',[(x1,'VIRADA NO ROSA','SÓ UM GELO','*Virada no *Rosa, seis da tarde, e só sobrou *um saco de *gelo no mercado!'),(x2,'TODO MUNDO','OLHOU','*Dez pessoas olharam pra ele ao mesmo *tempo. E começou o *leilão!'),(x3,'QUEM DÁ','MAIS?','Dou-lhe *cinquenta reais! Dou a minha *prancha! Dou o meu *cunhado!'),(x4,'CUNHADO','NÃO!','Cunhado *não serve, senhor.'),(x5,'AÍ UMA','VOZINHA...','Aí uma *vozinha lá no fundo falou: eu tenho uma *piscina de *gelo em casa!'),(x6,'','','*Silêncio. Era *mentira.'),(x7,'SAIU','CORRENDO!','Mas, enquanto todo mundo olhava, ela pegou o *saco e saiu *correndo!'),(x8,'MARCA QUEM','ESQUECE O GELO','Marca quem sempre *esquece o *gelo!')])
