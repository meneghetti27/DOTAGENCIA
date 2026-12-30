"""Virada no Rosa sem balada: ceia, fogos, criança, cachorro, show de graça."""
from rosa import *
from virada import cachorro
CO=[(40,30,90),(200,60,140),(70,150,240),(250,190,70)]
def mesa(im,y=300): d=ImageDraw.Draw(im); d.rectangle((26,y,244,y+22),fill=PT); d.rectangle((28,y+2,242,y+20),fill=BR); [d.rectangle((x,y+12,x+12,y+20),fill=VM) for x in range(30,240,24)]
def peru(): s=novo(110,60); d=ImageDraw.Draw(s); d.ellipse((4,38,106,58),fill=(200,206,224)); d.ellipse((18,8,82,50),fill=(206,130,60)); d.ellipse((26,12,60,30),fill=(230,160,90)); d.ellipse((66,24,94,44),fill=(190,110,50)); d.rectangle((90,30,102,36),fill=BR); return contorno(s,2)
def x1(t): im=baia(t,1); d=ImageDraw.Draw(im); placa(im,'SEM BALADA',135,176,t-1.,(110,100,190),BR,28,-3); placa(im,'DÁ SIM!',135,270,t-1.9,AM,PT,30,3); trio(im,t,2,1); return im
def x2(t):
    im=sala(t); mesa(im); cola(im,peru(),135,304,1.1,0,'b'); vela(im,56,300,t,30); vela(im,214,300,t,30,1); placa(im,'COMPRA CEDO!',160,150,t-1.6,VM,BR,22,-3); placa(im,'31 LOTA',190,206,t-3.2,AM,PT,22,3); trio(im,t,2,1); return im
def x3(t): im=baia(t,1); fogos(im,t,[(40,150,30),(100,180,34),(160,150,30),(230,170,30)]); placa(im,'ROSA NORTE',135,250,t-1.8,VD,BR,28,-3); trio(im,t,2,1,br=1); return im
def x4(t):
    im=raios((90,80,170),(110,100,190),t,135,200); s=novo(130,130); d=ImageDraw.Draw(s); d.ellipse((6,6,124,124),fill=AM); d.ellipse((15,15,115,115),fill=(255,252,240)); [d.line((65,65,65+math.cos(q)*r,65+math.sin(q)*r),fill=PT,width=w) for q,r,w in ((t*2,28,6),(t*9,42,4))]; cola(im,contorno(s,2),135,196); placa(im,'SEM HORÁRIO OFICIAL',135,288,t-.8,VM,BR,18,-3); trio(im,t,0,1); return im
def x5(t):
    im=baia(t,1); s=novo(200,60); d=ImageDraw.Draw(s); d.rounded_rectangle((4,12,196,48),16,fill=CI); d.rectangle((30,18,170,42),fill=BR); d.fontmode='1'; d.text((100-F(16).getlength('MÃE: 48 9...')/2,20),'MÃE: 48 9...',font=F(16),fill=PT); cola(im,contorno(s,2),135,250,pop(t-2.8) if t>2.8 else .01,-3); placa(im,'CHEGA CEDO',86,150,t-1.1,AM,PT,20,-3); placa(im,'A PÉ',206,190,t-1.9,VD,BR,24,4); fig(im,MI(t,2,1),84,376,t); k=JO(t,2,1); k=k.resize((int(k.width*.72),int(k.height*.72)),0); cola(im,k,176,392+int(abs(math.sin(t*5))*-4),1,0,'t'); return im
def x6(t):
    im=sala(t,(196,206,236),(120,100,130)); d=ImageDraw.Draw(im); d.rectangle((27,175,89,225),fill=(80,70,140)); [d.line((27,y,89,y),fill=PT) for y in range(180,226,6)]; cola(im,cachorro(t*.3),110,330,1.5,0,'b'); cola(im,som_(t),216,330,.8,0,'b'); [nota(im,196+k*22,240-((t*26+k*14)%30),[VM,AM,VD][k]) for k in range(3)]; placa(im,'JANELA FECHADA',160,146,t-1.8,VD,BR,19,-3); fig(im,TU(t,2,1),135,380,t*.5); return im
def x7(t): im=palco(t,CO); placa(im,'GAROPABA',135,150,t-1.6,PLV,BR,26,-3); placa(im,'R$ 0',80,216,t-.5,VD,BR,34,-5); placa(im,'18H',196,226,t-3.,AM,PT,36,4); trio(im,t,2,1,br=1); return im
def x8(t):
    im=dia(t,236); sol(im,60,180,t,24); im=baia(t,0,236,im); placa(im,'1 DE JANEIRO',160,150,t-.4,AM,PT,20,-3); placa(im,'SÓ TUA!',120,270,t-2.4,VD,BR,26,3); cola(im,prancha(100),236,336,1,8,'b'); fig(im,TU(t,2,1,1),110,376,t); return im
def x9(t): im=tarde(t); placa(im,'PAZ!',135,260,t-.7,BR,PT,40,-4); trio(im,t,2,1); return im
NARRA=('festa',[(x1,'VIRADA NO ROSA','SEM BALADA','*Virada no *Rosa, *sem balada? Dá, e é bem *bom!'),(x2,'PRIMEIRO,','A CEIA','Primeiro, a *ceia: compra tudo *cedo, porque dia *31=3 o mercado *enche.'),
(x3,'DEPOIS,','OS FOGOS','Depois, os *fogos: a prefeitura anunciou queima no *Rosa *Norte.'),(x4,'QUE','HORAS?','Só *não *achamos o horário *oficial.'),
(x5,'VAI COM','CRIANÇA?','Vai com *criança? Chega *cedo, vai a *pé, e escreve o teu *telefone numa *pulseirinha.'),(x6,'TEM','CACHORRO?','Tem *cachorro? Deixa ele em *casa, num quarto *fechado, com um *som ligado.'),
(x7,'SHOW','DE GRAÇA','Quer show de *graça? Tem na Praia Central de *Garopaba, a partir das *6 da tarde.'),(x8,'E NO','DIA PRIMEIRO','E no dia *primeiro, quem dormiu *cedo ganha a *praia *vazia!'),(x9,'MANDA PRA QUEM','PREFERE PAZ','Manda pra quem prefere *paz.')])
