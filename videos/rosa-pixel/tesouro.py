"""Lenda do tesouro do Caminho do Rei."""
from rosa import *
AMG=lambda t,b=1,o=2,br=0: gente(t,0,(150,90,50),(230,120,60),b,o,.4,braco=br,aces=('oculos',))
def x1(t):
    im=baia(t,1); cola(im,bau(1),135,324,1.15,0,'b'); [estrela_luz(im,x,y,5,1+math.sin(t*5+x)*.2,(255,226,130)) for x,y in ((90,220),(180,230),(135,200))]; placa(im,'LENDA!',135,150,t-1.2,AM,PT,28,-4); trio(im,t,1,2); return im
def x2(t):
    im=tarde(t); d=ImageDraw.Draw(im); [d.rectangle((8+k%2*12,320-k*14,16+k%2*12,325-k*14),fill=BR) for k in range(min(7,int(t*3)))]; placa(im,'CAMINHO DO REI',135,150,t-1.0,MR,BR,20,-2); s=novo(60,40); q=ImageDraw.Draw(s); q.polygon([(6,34),(4,8),(18,20),(30,4),(42,20),(56,8),(54,34)],fill=AM); cola(im,contorno(s,2),70,200,1,math.sin(t*3)*5); trio(im,t,1,2); return im
def x3(t):
    im=raios((60,50,110),(74,62,130),t,135,230); cola(im,bau(0),135,300,1,0,'b'); placa(im,'PROVA: ZERO',84,150,t-2.4,VM,BR,20,-4); placa(im,'MAPA: ZERO',190,190,t-3.6,VM,BR,20,4); [placa(im,'?',x,240,t-1.0,AM,PT,26,r) for x,r in ((40,-6),(230,6))]; trio(im,t,0,2); return im
def x4(t):
    im=baia(t); cola(im,AMG(t,2,2,1),120,334,1.4,0,'b'); cola(im,pa(),196,330,1.2,-8,'b'); placa(im,'É HOJE!',90,142,t-1.0,AM,PT,26,-4); trio(im,t,0,1); return im
def x5(t):
    im=baia(t); d=ImageDraw.Draw(im); [(d.ellipse((x-26,320,x+26,336),fill=PT),d.polygon([(x+18,326),(x+34,306),(x+50,326)],fill=AR2)) for x,i in ((50,0),(130,1)) if t>i]; x=50 if t<1 else 130 if t<1.9 else 205; cola(im,AMG(t,2 if t>1.9 else 1,2,1),x,326,1,0,'b'); cola(im,pa(),x+38,300+int(math.sin(t*12)*8),.8,12); placa(im,'ACHEI!',100,160,t-2.0,AM,PT,32,-5); trio(im,t,1,2); return im
def x6(t):
    im=raios(RO1,RO2,t); cola(im,chinelo(),135,224,1.5,math.sin(t*3)*8); placa(im,'SÓ O ESQUERDO',135,316,t-1.0,AM,PT,18,-2); fig(im,AMG(t,0,2),70,376,t*.4); fig(im,MI(t,2,1),200,376,t,1); return im
def x7(t):
    im=tarde(t); cola(im,pa(),50,320,1,0,'b'); xis(im,50,266,t-1.6,34); placa(im,'O TESOURO É ELA',150,140,t-3.8,AM,PT,20,-2); [estrela_luz(im,x,y,5,1+math.sin(t*5+x)*.2,(255,240,170)) for x,y in ((150,250),(210,280),(110,290))] if t>3.6 else 0; [fig(im,g(t,2,1),(44,135,226)[k],376,t,k) for k,g in enumerate((AMG,MI,JO))]; return im
def x8(t):
    im=baia(t,1); cola(im,DOR(t,1 if int(t*6)%2 else 0,1,1),135,332,1.4,0,'b'); placa(im,'NO MEU TEMPO...',135,140,t-.6,BR,PT,18,-2); fig(im,TU(t,0,1),60,376,t); fig(im,JO(t,0,1),210,376,t,1); return im
NARRA=('misterio',[(x1,'O TESOURO','DO ROSA','Dizem que tem um *tesouro escondido no *Rosa.'),(x2,'A','LENDA','A *lenda fala do *Caminho do *Rei, aquela trilha pelo *costão.'),(x3,'OURO','ENTERRADO','*Ouro enterrado, e ninguém sabe *onde! *Prova? Nenhuma. *Mapa? Também não.'),(x4,'O AMIGO QUE','LEVA A SÉRIO','Mas sempre tem aquele *amigo que leva a *sério.'),(x5,'CAVA,','CAVA, CAVA','Ele cavou *aqui, cavou *ali, e *achou!'),(x6,'UM','CHINELO','Um *chinelo, só o pé *esquerdo.'),(x7,'É LENDA,','GENTE','É *lenda, gente: deixa a *pá em casa, e aproveita a *vista. O *tesouro é *ela!'),(x8,'E O TEU','AVÔ?','Teu *avô conta essa história *diferente?')])
