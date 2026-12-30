"""3 caixas de som apreendidas no Rosa Norte em 29/12."""
from rosa import *
C3=[((40,40,60),VM),((60,90,170),AM),((150,60,130),CI)]
def x1(t):
    im=raios((44,50,96),(56,64,116),t,135,240); [cola(im,caixa(t,c,0,1,k),(50,135,220)[i],326,.98,0,'b') for i,(c,k) in enumerate(C3)]; placa(im,'PRESAS!',135,160,t-3.0,VM,BR,34,-4); fig(im,pm(t,1,1),70,376,t); fig(im,pm(t,0,1,1,.8),200,376,t,1); return im
def x2(t):
    im=baia(t); cola(im,carro(BR,'policia',t),200,332,.9,0,'b'); [cola(im,caixa(t,c,1,1,k),(30,84,138)[i],332,.66,0,'b') for i,(c,k) in enumerate(C3)]; placa(im,'ROSA NORTE',135,150,t-1.2,PLV,BR,24,-2); fig(im,pm(t,1,1,br=1),70,376,t); fig(im,MI(t,0,2),200,376,t,1); return im
def x3(t):
    im=baia(t); k=1+abs(math.sin(t*10))*.14; cola(im,caixa(t,(40,40,60),2),135,330,1.22*k,0,'b'); [nota(im,40+j*62,230-((t*50+j*14)%60),[VM,AM,VD,RO1][j]) for j in range(4)]; placa(im,'TUM! TUM!',135,136,t-.8,AM,PT,26,-4); trio(im,t,0,2); return im
def x4(t):
    im=raios((130,30,40),(160,40,50),t,135,210); cola(im,caixa(0,(40,40,60),0,1),135,226,1.0); placa(im,'PROIBIDO',135,130,t-.8,VM,BR,26,-3); placa(im,'APREENSÃO',70,304,t-1.7,BR,PT,18,-3); placa(im,'+ MULTA',212,304,t-2.4,AM,PT,22,3); fig(im,pm(t,1,1,br=1),135,376,t); return im
def dep(im,t): d=ImageDraw.Draw(im); d.rectangle((0,318,L,336),fill=MR); d.rectangle((0,316,L,318),fill=PT); d.line((135,112,135,150),fill=PT,width=3); d.polygon([(112,168),(122,148),(148,148),(158,168)],fill=AM)
def x5(t):
    im=Image.new('RGB',(L,A),(60,70,110)); dep(im,t); cola(im,caixa(t,(40,40,60),1 if int(t*6)%2 else 0,1),70,320,1.15,0,'b'); placa(im,'SÓ UM FUNK!',180,210,t-1.2,AM,PT,20,4); fig(im,pm(t,0,1),200,376,t); return im
def x6(t):
    im=Image.new('RGB',(L,A),(60,70,110)); dep(im,t); cola(im,caixa(t,(150,60,130),1 if int(t*6)%2 else 0,1,CI),196,320,1.15,0,'b'); placa(im,'FOI O GRAVE!',90,216,t-.6,CI,PT,20,-4); fig(im,pm(t,0,1,1),70,376,t); return im
def x7(t):
    im=sala(t); cola(im,sofa(),180,332,1.1,0,'b'); cola(im,caixa(t*.2,(60,90,170),1,0,AM),180,300,.8,0,'b'); placa(im,'EM CASA!',180,160,t-1.0,VD,BR,24,3); trio(im,t,2,1); return im
def x8(t):
    im=Image.new('RGB',(L,A),(70,74,104)); d=ImageDraw.Draw(im); d.rectangle((100,150,170,196),fill=(24,38,120)); [cola(im,caixa(t,c,0,1,k),(50,135,220)[i],328,.95,0,'b') for i,(c,k) in enumerate(C3)]; grade(im); placa(im,'FELIZ 2027...',135,170,t-1.2,AM,PT,20,-3); fig(im,pm(t,2,1),135,376,t); return im
NARRA=('misterio',[(x1,'VIRADA NO ROSA','CAIXAS PRESAS','*Atenção, *virada no *Rosa: três caixas de som foram *presas!'),(x2,'FOI DIA 29','NA AREIA','Dia *29,=3 na areia do *Rosa *Norte, a *polícia chegou e levou as *três.'),(x3,'QUAL FOI','O CRIME?','O *crime? Som *alto na praia!'),(x4,'','','Em *Imbituba isso é *proibido, e dá *apreensão e *multa.'),(x5,'O','DEPOIMENTO','Imagina o *depoimento: eu só tava tocando um *funk, doutor!'),(x6,'E A','OUTRA','E a outra: foi o *grave, eu não queria!'),(x7,'NA VIRADA','DEIXA EM CASA','Então, na *virada, deixa a tua em *casa.'),(x8,'OU ELA VIRA','ATRÁS DAS GRADES','Ou ela vai passar o *ano *novo atrás das *grades!')])
