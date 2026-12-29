"""Serviço: balneabilidade do Guaíba. Prefeitura/Dmae, 4º boletim (25/12/2026): Lami postos 1 e 2 próprios; posto 3 impróprio; Belém Novo nenhum."""
from praia import *
GU=((90,140,150),(150,190,190))
def guarita(): s=novo(80,110); d=ImageDraw.Draw(s); [d.line(z,fill=(150,92,58),width=5) for z in ((18,56,10,106),(62,56,70,106),(14,84,66,84))]; d.rectangle((10,30,70,60),fill=VM); d.rectangle((18,34,62,50),fill=(190,230,250)); d.polygon([(2,32),(40,6),(78,32)],fill=AM); return contorno(s,2)
def farol(im,x,y,ok,t,e=1.):
    s=novo(50,96); d=ImageDraw.Draw(s); d.rounded_rectangle((6,4,44,76),8,fill=(50,50,70)); d.rectangle((22,76,28,94),fill=(50,50,70)); d.ellipse((13,10,37,34),fill=(90,40,46) if ok else (255,60,50)); d.ellipse((13,44,37,68),fill=(70,240,110) if ok else (36,80,50)); cola(im,contorno(s,2),x,y,e*max(.01,pop(t)))
def x1(t):
    im=praia(t,mar=GU); fig(im,gente(t,0,(62,38,32),(255,150,60),1,1,aces=('oculos',),olhar=(3,0)),70,374,t*2); fig(im,gente(t,3,(40,26,26),VD,0,2,.5,longo=True),204,374,t*2,1); placa(im,'?',135,196,t-.3,AM,PT,70,-6)
    if t>1.8: placa(im,'DÁ!',206,190,t-1.9,VD,BR,40,5)
    return im
def x2(t):
    im=praia(t,mar=GU); fig(im,gente(t,2,(30,22,24),BR,1,1,aces=('oculos',),olhar=(2,2)),70,372,t); s=novo(60,110); d=ImageDraw.Draw(s); d.rectangle((18,10,42,100),fill=(220,240,250)); h=int(ease(t,.4,1.8)*60); d.rectangle((20,98-h,40,98),fill=GU[0]); d.rectangle((12,4,48,14),fill=BR); cola(im,contorno(s,2),196,284,1.05,math.sin(t*4)*4)
    placa(im,'LAMI: 3',76,178,t-2.4,AZ,BR,26,4); placa(im,'BELÉM NOVO: 3',178,222,t-3.4,(150,90,200),BR,20,-3); return im
def x3(t):
    im=raios((40,100,130),(48,116,146),t); [farol(im,(48,106,164,222)[k%4] if k<0 else 54+k%3*81,192+k//3*102,k<2,t-.2-k*.1,1.0) for k in range(6)]; d=ImageDraw.Draw(im); placa(im,'SÓ 2 DE 6',135,398,t-1.3,AM,PT,34,-3); return im
def x4(t):
    im=praia(t,mar=GU); [cola(im,guarita(),x,342,1.05,0,'b') for x in (60,212)]; [farol(im,x,196,True,t-.6-k*.6,.95) for k,x in enumerate((60,212))]; placa(im,'POSTO 1',60,312,t-.5,VD,BR,20,3); placa(im,'POSTO 2',212,312,t-1.2,VD,BR,20,-3); fig(im,gente(t,1,(30,22,24),VM,2,1,braco=1),135,380,t*2,0,.95); placa(im,'LAMI',135,176,t-.1,AZ,BR,26,0); return im
def x5(t):
    im=praia(t,mar=((120,120,100),(160,160,130))); farol(im,60,214,False,t-.2,1.2); farol(im,206,214,False,t-1.4,1.2); placa(im,'LAMI: POSTO 3',84,292,t-.3,VM,BR,17,3); placa(im,'BELÉM NOVO',192,324,t-1.5,VM,BR,18,-3); fig(im,gente(t,0,(62,38,32),(255,150,60),0,1),135,378,t); return im
def x6(t):
    im=raios((24,90,170),(30,104,190),t); s=novo(110,170); d=ImageDraw.Draw(s); d.rounded_rectangle((4,4,106,166),12,fill=(36,38,58)); d.rectangle((12,18,98,150),fill=BR); d.rectangle((12,18,98,40),fill=AZ); d.fontmode='1'; d.text((55-F(17).getlength('DMAE')/2,19),'DMAE',font=F(17),fill=BR); ok=int(t*1.4)%2
    for k in range(4): d.rectangle((18,52+k*24,66,56+k*24),fill=(160,164,184)); d.ellipse((76,46+k*24,92,62+k*24),fill=(60,200,90) if (k+ok)%2 else (240,70,60))
    cola(im,contorno(s,2),135,254,1.05,math.sin(t*2)*3); placa(im,'MUDA!',54,196,t-.6,AM,PT,26,5); placa(im,'CONFERE ANTES',150,404,t-2.0,VD,BR,23,-3); return im
def x7(t):
    im=praia(t,mar=GU); placa(im,'SIM!',66,190,t-.9,VD,BR,32,5); placa(im,'NEM PENSAR!',188,226,t-1.8,VM,BR,21,-4); fig(im,gente(t,0,(62,38,32),VD,2,1,braco=1),70,374,t*3); fig(im,gente(t,3,(40,26,26),VM,1,2,.5,longo=True),204,374,t*.5,1); return im
NARRA=('festa',[(x1,'DÁ PRA NADAR','NO GUAÍBA?','Dá pra tomar *banho no *Guaíba? *Dá! Mas não em *qualquer lugar.'),(x2,'A ÁGUA','É TESTADA','A prefeitura *testa a água em *seis pontos: *três no *Lami, e *três em *Belém *Novo.'),(x3,'SÓ DOIS','LIBERADOS','No último *boletim, só *dois foram *liberados.'),
(x4,'OS DOIS','NO LAMI','E os dois ficam no *Lami. *Posto *um, e *posto *dois, pertinho das *guaritas dos salva-vidas.'),(x5,'ESSES','NÃO!','O posto *três, *não. E em *Belém *Novo, *nenhum passou.'),(x6,'E ISSO','MUDA!','E esse resultado *muda! Antes de ir, confere o boletim do *Dmae.'),(x7,'TU ENTRARIA','NO GUAÍBA?','Tu *entraria no Guaíba: *sim, ou *nem *pensar?')])
