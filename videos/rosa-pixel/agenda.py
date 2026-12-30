"""Agenda do Rosa de 30/12 a 3/1 (Pensanoevento, 30/12/2026)."""
from rosa import *
CO=[(40,30,90),(200,60,140),(70,150,240),(250,190,70)]; CO2=[(30,70,120),(60,180,190),(240,150,70),(250,220,120)]; CO3=[(90,20,60),(240,90,60),(250,190,70),(120,40,120)]
def folha(im,dia,sem,x,y,t,e=1.):
    if t<=0: return
    s=novo(104,112); d=ImageDraw.Draw(s); d.rounded_rectangle((6,10,98,106),6,fill=BR); d.rectangle((6,14,98,38),fill=VM); [d.rectangle((q,4,q+7,20),fill=(120,126,150)) for q in (24,72)]; d.fontmode='1'; d.text((52-F(18).getlength(sem)/2,16),sem,font=F(18),fill=BR); d.text((52-F(48).getlength(dia)/2,42),dia,font=F(48),fill=PT); cola(im,contorno(s,2),x,y,pop(t)*e,-4)
def itens(im,t,L_): [placa(im,s,190,y,t-i,c,PT if sum(c)>420 else BR,z,r) for s,y,i,c,z,r in L_]
def x1(t):
    im=raios((230,90,140),(240,110,160),t,135,210); [folha(im,a,b,x,190+k%2*30,t-.5-k*.35,.72) for k,(a,b,x) in enumerate((('30','QUA',46),('31','QUI',106),('1','SEX',166),('2','SÁB',226)))]; placa(im,'ATÉ DOMINGO!',135,290,t-2.4,AM,PT,24,-3); trio(im,t,2,1,br=1); return im
def x2(t): im=tarde(t); folha(im,'30','QUARTA',62,200,t+1); itens(im,t,[('CÉU',160,.9,(150,80,170),30,3),('18H30',214,1.8,AM,28,-3)]); trio(im,t,2,1); return im
def x3(t): im=palco(t,CO); folha(im,'30','QUARTA',62,180,t+1); placa(im,'22H',196,160,t-.2,AM,PT,30,3); placa(im,'2ZDINNIZ · PICO',135,250,t-.9,VM,BR,22,-2); placa(im,'PAÍS TROPICAL · BEN JOR',135,294,t-3.,VD,BR,16,2); trio(im,t,2,1,br=1); return im
def x4(t): im=baia(t,1); fogos(im,t,[(190,150,44),(236,190,30),(140,150,34)]); folha(im,'31','QUINTA',62,204,t+1); itens(im,t,[('É A VIRADA!',200,.8,VM,20,3),('20H30',262,2.8,AM,28,-3)]); trio(im,t,1,2,br=1); return im
def x5(t): im=palco(t,CO3); folha(im,'1','SEXTA',62,180,t+1); placa(im,'22H',196,160,t-.2,AM,PT,30,3); placa(im,'FELP 22 · PICO',135,250,t-.8,VM,BR,22,-2); placa(im,'SAMBA · BEN JOR',135,294,t-2.2,VD,BR,20,2); trio(im,t,2,1,br=1); return im
def x6(t): im=palco(t,CO2); folha(im,'2','SÁBADO',62,180,t+1); placa(im,'22H',196,160,t-.2,AM,PT,30,3); placa(im,'ELETRÔNICA · PICO',135,250,t-.5,AZ,BR,20,-2); placa(im,'SALVE SIMPATIA · BEN JOR',135,294,t-1.8,VD,BR,16,2); trio(im,t,2,1,br=1); return im
def x7(t): im=palco(t,CO); folha(im,'3','DOMINGO',62,180,t+1); placa(im,'ROOMBA · PICO 22H',135,250,t-.5,VM,BR,19,-2); placa(im,'ROLÊZIN · CÉU 18H30',135,294,t-2.0,(150,80,170),BR,18,2); trio(im,t,2,1,br=1); return im
def x8(t):
    im=raios((130,30,40),(160,40,50),t,135,210); s=novo(120,120); d=ImageDraw.Draw(s); d.ellipse((6,6,114,114),fill=VM); d.ellipse((18,18,102,102),fill=BR); d.fontmode='1'; d.text((60-F(48).getlength('18')/2,30),'18',font=F(48),fill=PT); cola(im,contorno(s,2),135,196,pop(t-.4) if t>.4 else .01); placa(im,'LEVA DOCUMENTO',135,286,t-1.4,AM,PT,20,-3); trio(im,t,0,1); return im
def x9(t): im=baia(t,1); placa(im,'E AÍ, QUAL?',135,266,t-.4,AM,PT,28,-4); placa(im,'SALVA!',135,170,t-.1,VM,BR,34,3); trio(im,t,2,1,br=1); return im
NARRA=('festa',[(x1,'VIRADA NO ROSA','A AGENDA','*Virada no *Rosa: a *agenda completa, do dia *30 até *domingo!'),
(x2,'QUARTA','DIA 30','Dia *30: pré-réveillon no *Céu, às *6h30.=3'),(x3,'QUARTA','DIA 30','E às *10, *2ZDinniz=3 no *Pico da Tribo, e *País *Tropical no *Ben *Jor.'),
(x4,'QUINTA','DIA 31','Dia *31=3 é a *virada, e a primeira festa abre às *8h30=3 da noite!'),(x5,'SEXTA','DIA 1','Dia *primeiro: *Felp *22=3 no Pico, e *samba no Ben Jor.'),
(x6,'SÁBADO','DIA 2','*Sábado: *eletrônica no Pico, e *Salve *Simpatia no Ben Jor.'),(x7,'DOMINGO','DIA 3','*Domingo: Festival *Roomba no Pico, e *rolêzinho no Céu.'),
(x8,'ATENÇÃO','NA PORTA','No Pico e no Ben Jor, só *maior de *18.'),(x9,'MARCA','A TURMA','*Salva aí, e marca a tua *turma!')])
