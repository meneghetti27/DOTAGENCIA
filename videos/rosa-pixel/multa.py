"""Multas de estacionamento no Rosa Norte (ND+, dez/2026)."""
from rosa import *
def rua(t):
    im=baia(t); d=ImageDraw.Draw(im); d.rectangle((0,268,L,340),fill=(74,76,100)); d.rectangle((0,266,L,268),fill=PT); d.rectangle((0,340,L,342),fill=PT); [d.rectangle((x,272,x+3,336),fill=BR) for x in (6,132,262)]; return im
def x1(t):
    im=rua(t); placa(im,'VAGA?!',200,200,t-.8,AM,PT,28,4); cola(im,fusca((110,206,222),t),70,334,1,0,'b'); placa(im,'DESCONFIA!',135,146,t-1.8,VM,BR,24,-3); fig(im,TU(t,2,2,1),70,376,t); fig(im,MI(t,0,1),200,376,t,1); return im
def x2(t):
    im=rua(t); [cola(im,carro([AM,AZ,BR,RO1,VD][k],'',0),20+k*58,316+k%2*16,.62,0,'b') for k in range(5)]; [multa_(im,20+k*58,250+k%2*16,8) for k in range(5) if t>1.6+k*.4]; placa(im,'5 MULTADOS',135,150,t-2.8,VM,BR,26,-3); fig(im,pm(t,1,1,br=1),135,376,t); return im
def x3(t):
    im=rua(t); cola(im,proib(),50,334,1.2,0,'b'); cola(im,carro(AZ,'',0),176,334,1,0,'b'); placa(im,'R$ 130,16',168,170,t-1.6,VM,BR,32,-4); fig(im,pm(t,1,1,1),70,376,t); fig(im,TU(t,1,2),200,376,t,1); return im
def x4(t):
    im=rua(t)
    if t<4.2: s=proib('IDOSO'); d=ImageDraw.Draw(im); cola(im,carro(RO1,'',0),180,334,1,0,'b'); placa(im,'IDOSO',54,212,t+1,AZ,BR,22,0); d.rectangle((51,232,57,334),fill=(150,156,176)); placa(im,'R$ 293,47',170,160,t-2.4,VM,BR,32,-4)
    else: cola(im,guincho(t,RO1),90+(t-4.2)*60,336,1.15,0,'b'); placa(im,'TCHAU!',90,160,t-4.5,AM,PT,28,-4)
    fig(im,SOG(t,1,1,1),70,376,t); fig(im,TU(t,0,2),200,376,t,1); return im
def x5(t):
    im=rua(t); placa(im,'CADÊ?',135,160,t-2.0,AM,PT,34,-4); s=novo(130,50); d=ImageDraw.Draw(s); [d.rectangle((x,4,x+10,8),fill=BR) for x in range(6,120,20)]; [d.rectangle((x,42,x+10,46),fill=BR) for x in range(6,120,20)]; [d.rectangle((x,8,x+4,42),fill=BR) for x in (6,118)]; cola(im,s,198,304); cola(im,prancha(),60,292,.8,10); trio(im,t,1,2); return im
def x6(t):
    im=raios((230,140,60),(240,160,76),t); r=random.Random(3); n=min(16,int(t*7)); [cola(im,pastel(1),40+k%4*62+r.randrange(-6,6),296-k//4*44+int(math.sin(t*5+k)*2),.72,r.randrange(-14,14)) for k in range(n)]; trio(im,t,1,2); return im
def x7(t):
    im=rua(t); cola(im,carro(AM,'',0),135,334,1.1,0,'b'); placa(im,'RAPIDINHO...',100,146,t-1.4,BR,PT,22,-3); placa(im,'MULTADO!',180,206,t-2.6,VM,BR,24,4); fig(im,JO(t,2,1,1),70,376,t); fig(im,pm(t,0,1),200,376,t,1); return im
NARRA=('misterio',[(x1,'ACHOU VAGA','NO ROSA NORTE?','Achou uma *vaga no *Rosa *Norte? *Desconfia!'),(x2,'A POLÍCIA','PASSOU','Agora em *dezembro, a *polícia passou por lá e multou *cinco carros.'),(x3,'PLACA DE','PROIBIDO','Parou onde tem *placa de proibido? *R$130=4'),(x4,'VAGA DE','IDOSO','Parou na vaga de *idoso, sem *credencial? *R$293!=5 E ainda pode ir de *guincho.'),(x5,'E O','CARRO?','Aí tu volta da praia, cheio de *areia, e cadê o *carro?'),(x6,'QUANTO','PASTEL DAVA?','Dava pra pagar muito *pastel com esse dinheiro.'),(x7,'MANDA PRA','ESSE AMIGO','Manda pra quem sempre diz: é *rapidinho, ninguém vai ver!')])
