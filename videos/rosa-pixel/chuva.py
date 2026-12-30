"""Previsão da virada 2026/2027 no Rosa (Defesa Civil SC, 30/12)."""
from rosa import *
BRA=(240,240,248)
def x1(t):
    im=chuva(cinza(t),t); placa(im,'CHOVE?',135,160,t-.6,CI,PT,34,-4); [fig(im,g(t,1,2,r=BRA),(44,135,226)[k],376,t,k) for k,g in enumerate((TU,MI,JO))]; return im
def x2(t):
    im=raios((250,150,60),(255,180,80),t); sol(im,135,220,t,26); s=novo(40,150); d=ImageDraw.Draw(s); d.rounded_rectangle((12,6,28,120),8,fill=BR); d.ellipse((5,108,35,138),fill=VM); h=int(90*ease(t,.3,1.6)); d.rectangle((17,112-h,23,120),fill=VM); cola(im,contorno(s,2),40,220); placa(im,'QUASE 40°',178,146,t-1.0,VM,BR,24,4); fig(im,camarao(t),135,376,t); return im
def x3(t):
    im=chuva(cinza(t),t,110); d=ImageDraw.Draw(im)
    if int(t*3)%3==0: d.line((200,120,184,160,202,164,182,214),fill=AM,width=4)
    placa(im,'TEMPORAL',110,160,t-1.2,AZ,BR,28,-4); fig(im,capa(t,AM,1,2),70,376,t); fig(im,capa(t,VD,0,2,1),200,376,t,1); return im
def x4(t):
    im=chuva(cinza(t),t,50); cola(im,casa((250,230,200),(210,90,80),1),190,326,1.2,0,'b'); placa(im,'JÁ PAGUEI!',90,150,t-1.2,BR,PT,22,-4); fig(im,TU(t,0,2,r=BRA,olhar=(0,-4)),70,376,t*.5); fig(im,MI(t,0,2,r=BRA,olhar=(0,-4)),200,376,t*.5,1); return im
def x5(t):
    im=chuva(baia(t,1),t,int(max(0,60-t*14))); s=novo(110,110); d=ImageDraw.Draw(s); d.ellipse((5,5,105,105),fill=AM); d.ellipse((13,13,97,97),fill=(255,252,240)); d.line((55,55,55,24),fill=PT,width=5); a=-math.pi/2+t*1.4; d.line((55,55,55+math.cos(a)*36,55+math.sin(a)*36),fill=VM,width=4); cola(im,contorno(s,2),76,190); placa(im,'PARA DE NOITE?',176,140,t-2.0,CI,PT,16,3); fig(im,gente(t,0,(62,38,32),(250,130,40),1,1,0,aces=('quepe',),braco=1),135,376,t); return im
def x6(t):
    im=raios((90,80,170),(110,100,190),t); sol(im,80,210,t,22) if int(t*2)%2 else cola(im,nuvem(90,(150,160,190),(110,120,150)),80,210); placa(im,'PODE MUDAR!',150,150,t-.6,AM,PT,24,-4); [placa(im,'?',x,y,t-1-k*.2,BR,PT,30,(-1)**k*8) for k,(x,y) in enumerate(((180,220),(230,260),(140,280)))]; trio(im,t,0,2); return im
def x7(t):
    im=chuva(cinza(t),t,40); placa(im,'CAPA: OK',84,150,t-.3,AM,PT,22,-3); placa(im,'FÉ: OK',196,200,t-1.0,CI,PT,22,4); [fig(im,capa(t,c,2,1,k),(44,135,226)[k],376,t,k) for k,c in enumerate((AM,RO1,CI))]; return im
def x8(t):
    im=baia(t,1); fogos(im,t,[(70,170,40),(200,150,44),(130,210,30)]); chuva(im,t,40); placa(im,'VOU!',60,270,t-.5,VD,BR,26,-4); placa(im,'FICO...',206,270,t-1.2,VM,BR,22,4); fig(im,capa(t,AM,2,1),70,376,t); fig(im,MI(t,0,0),200,376,t*.5,1); return im
NARRA=('misterio',[(x1,'VIRADA NO ROSA','VAI CHOVER?','Vai *chover na *virada do *Rosa? Olha a novela!'),(x2,'QUARTA','CALORÃO','*Quarta: calor de quase *40 graus.'),(x3,'QUINTA','FRENTE FRIA','*Quinta: frente fria, *chuva e *temporal.'),(x4,'ROUPA BRANCA','E CASA PAGA','Tu comprou roupa *branca, pagou a *casa, e agora tá olhando pro *céu.'),(x5,'MAS','CALMA','Mas *calma! A *Defesa *Civil prevê que a chuva *pare até a metade da *noite.'),(x6,'MAS OLHA','O AVISO','Só que ela mesma avisa: isso ainda pode *mudar.'),(x7,'LEVA','OS DOIS','Então leva a *capa, e leva a *fé.'),(x8,'E TU:','VAI OU FICA?','E tu: vai com *chuva, ou fica em *casa?')])
