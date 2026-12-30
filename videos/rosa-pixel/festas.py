"""As festas da virada no Rosa, com lugar e horário (páginas dos eventos, 30/12/2026)."""
from rosa import *
CO=[(40,30,90),(200,60,140),(70,150,240),(250,190,70)]; CO2=[(30,70,120),(60,180,190),(240,150,70),(250,220,120)]
def info(im,nome,lugar,hora,t,c=VM,y=150,tn=26):
    placa(im,nome,135,y,t-.15,c,BR if sum(c)<460 else PT,tn,-3); placa(im,lugar,135,y+46,t-.7,BR,PT,18,2); placa(im,hora,135,y+100,t-1.3,AM,PT,32,-3)
def x1(t):
    im=baia(t,1); fogos(im,t,[(60,150,44),(206,150,44),(130,196,34)]); placa(im,'CADÊ A FESTA?',135,274,t-1.2,VM,BR,24,-4); trio(im,t,1,2); return im
def x2(t): im=palco(t,CO); info(im,'VIRADA MÁGICA','FAZENDA DO ROSA','21H ÀS 6H',t); trio(im,t,2,1,br=1); return im
def x3(t):
    im=baia(t,1); info(im,'SOLARIS','BELEZINHA BISTRÔ','21H',t,(240,130,50)); placa(im,'SÓ 150 PESSOAS',135,300,t-3.6,CI,PT,18,2); trio(im,t,2,1); return im
def x4(t):
    im=baia(t,1); fogos(im,t,[(40,150,30),(230,150,30)]); info(im,'OMAR','ROSA NORTE','20H30',t,VD,150,30); trio(im,t,2,1,br=1); return im
def x5(t): im=morro(t,1); info(im,'ALOHA BAR','CENTRINHO','22H',t,(150,80,170)); trio(im,t,2,1,br=1); return im
def x6(t): im=palco(t,CO2); info(im,'GREECE','MAR DEL ROSA','22H',t,AZ,150,30); trio(im,t,2,1,br=1); return im
def x7(t):
    im=raios((90,80,170),(110,100,190),t,135,210); s=novo(170,110); d=ImageDraw.Draw(s); d.rounded_rectangle((6,6,164,104),8,fill=BR); d.rectangle((6,6,164,28),fill=VD); d.fontmode='1'; d.text((85-F(16).getlength('DOCUMENTO')/2,8),'DOCUMENTO',font=F(16),fill=BR); d.rectangle((16,38,58,92),fill=(150,206,240)); d.rectangle((26,46,48,68),fill=(240,190,160)); d.rectangle((26,44,48,50),fill=(62,38,32)); d.rectangle((22,70,52,92),fill=VM); [d.rectangle((70,y,x,y+5),fill=(170,176,196)) for y,x in ((42,150),(56,136),(70,146),(84,120))]; cola(im,contorno(s,2),135,206,pop(t-1.6)if t>1.6 else .01,-4); placa(im,'TEM INGRESSO?',135,146,t-.3,AM,PT,22,3) if t<1.9 else placa(im,'COM FOTO!',135,290,t-2.4,VM,BR,22,3); trio(im,t,0,1); return im
def x8(t):
    im=baia(t,1); fogos(im,t,[(60,150,46),(206,140,50),(130,190,40)]); placa(im,'SALVA!',135,270,t-.2,AM,PT,34,-4); trio(im,t,2,1,br=1); return im
NARRA=('festa',[(x1,'VIRADA NO ROSA','ONDE VAI SER?','Vai passar a *virada no *Rosa, e ainda não sabe *onde? *Anota aí!'),
(x2,'VIRADA NO ROSA','FESTA 1','*Virada *Mágica, na Fazenda do Rosa: das *9 da noite às *6 da manhã.'),
(x3,'VIRADA NO ROSA','FESTA 2','*Solaris, no Belezinha Bistrô: também começa às *9, e é só pra *150=3 pessoas.'),
(x4,'VIRADA NO ROSA','FESTA 3','No *Rosa *Norte tem o *Omar, às *8h30,=3 com vista pro mar.'),
(x5,'VIRADA NO ROSA','FESTA 4','No *Centrinho, o *Aloha abre às *10.'),
(x6,'VIRADA NO ROSA','FESTA 5','E o *Greece, no Mar Del Rosa, também às *10, com música *eletrônica.'),
(x7,'ANTES DE IR,','CONFERE','Antes de ir, confere se ainda tem *ingresso, e leva *documento com *foto.'),
(x8,'SALVA E MANDA','NO GRUPO','*Salva esse vídeo, e manda no *grupo!')])
