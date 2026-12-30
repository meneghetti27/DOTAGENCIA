"""Fogos no Rosa Norte (lista da Prefeitura de Imbituba)."""
from rosa import *
def x1(t):
    im=baia(t,1); fogos(im,t,[(60,150,44),(200,140,44),(130,200,34)]); placa(im,'ESCUTA!',135,270,t-1.8,VM,BR,28,-4); trio(im,t,1,2); return im
def x2(t):
    im=baia(t,1); fogos(im,t,[(40,150,30),(100,176,34),(160,146,30),(230,170,30)]); placa(im,'10 PONTOS',84,236,t-2.0,AM,PT,20,-3); placa(im,'ROSA NORTE',160,284,t-4.0,VD,BR,28,-2); trio(im,t,2,1,br=1); return im
def x3(t):
    im=raios((130,30,40),(160,40,50),t,135,220); placa(im,'ROSA SUL',135,170,t-1.0,BR,PT,34,0); xis(im,135,180,t-1.9,46); placa(im,'NÃO TÁ NA LISTA',135,270,t-1.8,AM,PT,20,-3); trio(im,t,1,2); return im
def x4(t):
    im=baia(t,1); fogos(im,t,[(40,160,38),(80,200,26)]); placa(im,'CADÊ?',200,170,t-.8,BR,PT,28,4); fig(im,TU(t,0,2,olhar=(4,-2)),70,376,t*.5); fig(im,boneco(1,(30,22,24),AM,0,1,costas=True,longo=True),200,376,t*.5,1); return im
def x5(t):
    im=raios((90,80,170),(110,100,190),t,135,200); s=novo(130,130); d=ImageDraw.Draw(s); d.ellipse((6,6,124,124),fill=AM); d.ellipse((15,15,115,115),fill=(255,252,240)); [d.line((65,65,65+math.cos(q)*r,65+math.sin(q)*r),fill=PT,width=w) for q,r,w in ((t*2,28,6),(t*9,42,4))]; cola(im,contorno(s,2),135,196); placa(im,'NÃO ACHAMOS!',135,286,t-1.5,VM,BR,24,-3); trio(im,t,0,1); return im
def x6(t):
    im=morro(t,1); [placa(im,s,x,y,t-i,c,PT if c!=VD else BR,20,r) for s,x,y,i,c,r in (('CEDO',60,146,.1,AM,-4),('A PÉ',146,176,.8,VD,3),('CAPA',62,214,1.5,CI,-3))]; [fig(im,capa(t,c,2,1,k),(44,135,226)[k],384,t*2,k) for k,c in enumerate((AM,RO1,CI))]; return im
def x7(t):
    im=baia(t,1); fogos(im,t,[(60,150,46),(206,140,50),(130,190,40),(36,220,26)]); trio(im,t,2,1,br=1); placa(im,'FELIZ 2027!',135,276,t-.6,AM,PT,26,-3); return im
NARRA=('festa',[(x1,'VIRADA NO ROSA','TEM FOGOS?','Vai virar o ano na *Praia do *Rosa? Então *escuta!'),(x2,'VAI TER','FOGOS!','A prefeitura de *Imbituba anunciou *fogos em *dez pontos da cidade, e um deles é o *Rosa *Norte!'),(x3,'AGORA,','ATENÇÃO','Agora, *atenção: o *Rosa *Sul *não tá na lista.'),(x4,'NÃO OLHA PRO','LADO ERRADO','Então não vai ficar olhando pro lado *errado!'),(x5,'QUE','HORAS?','E o *horário oficial? Até agora, a gente *não achou.'),(x6,'COMO','FAZER','Chega *cedo, vai a *pé, e leva *capa de *chuva.'),(x7,'MANDA PRA QUEM','VIRA CONTIGO','Manda pra quem vai virar *contigo!')])
