"""BR-101: o acesso a GAROPABA no km 264 fechou (usar o 265). Quem vai direto pro Rosa sai no trevo da SC-434, km 273/274."""
from rosa import *
def x1(t):
    im=br(t,80); cola(im,fusca((110,206,222),t),135,322+int(abs(math.sin(t*9))*-3),1,0,'b'); placa(im,'CUIDADO!',135,170,t-1.6,VM,BR,28,-4); trio(im,t,1,2); return im
def x2(t):
    im=br(t,90); verde(im,'GAROPABA',84,148,t-1.6,22); verde(im,'KM 264',196,192,t-2.6,24); cola(im,fusca((110,206,222),t),60+t*24,322,1,0,'b'); fig(im,TU(t,2,1),44,376,t); fig(im,MI(t,1,1),226,376,t,1); return im
def x3(t):
    im=br(t,0,0); verde(im,'GAROPABA KM 264',135,144,t+1,20)
    d=ImageDraw.Draw(im); [d.rectangle((x,214,x+10,300),fill=(120,126,150)) for x in (46,214)]; s=novo(230,44); d=ImageDraw.Draw(s); d.rectangle((4,4,226,40),fill=BR); [d.polygon([(x,40),(x+18,4),(x+36,4),(x+18,40)],fill=(250,120,40)) for x in range(4,200,40)]; cola(im,contorno(s,2),135,240); placa(im,'FECHOU!',135,196,t-.8,VM,BR,28,-4)
    for x in (30,240): s=novo(40,50); d=ImageDraw.Draw(s); d.polygon([(20,4),(34,44),(6,44)],fill=(250,120,40)); d.rectangle((11,24,29,31),fill=BR); cola(im,contorno(s,2),x,312)
    fig(im,gente(t,1,(30,22,24),(250,140,40),1,1,0,aces=('bigode',),braco=1),70,376,t); fig(im,TU(t,0,2),200,376,t,1); return im
def x4(t):
    im=br(t,60,0); verde(im,'264',46,152,t+1,22); xis(im,46,152,t,20); verde(im,'KM 265',190,160,t-.4,28); seta(im,118,212,0,AM,1.3); cola(im,fusca((110,206,222),t),180+min(t*12,40),330,1,0,'b'); placa(im,'+ 800 METROS',82,262,t-1.4,AM,PT,18,-2); fig(im,MI(t,2,1,1),135,376,t); return im
def x5(t):
    im=br(t,60,0); cola(im,cel(t,80,'ENTRA!',AZ),70,214,.98,-6); placa(im,'É AQUI!',196,150,t-1.4,BR,PT,18,4); cola(im,SOG(t,1,2,1),196,176,1.05,0,'t'); d=ImageDraw.Draw(im); fig(im,TU(t,0,2),135,376,t); return im
def x6(t):
    im=raios(VD,(70,180,104),t,135,230); verde(im,'PRAIA DO ROSA',135,156,t-.6,26); seta(im,135+int(math.sin(t*6)*8),222,0,AM,2); placa(im,'TREVO KM 273',135,290,t-2.2,AM,PT,24,2); trio(im,t,1,1); return im
def x7(t):
    im=br(t,90,0); cola(im,dentro(t,[TU(t,0,1),MI(t,2,1)],(110,206,222),'ROSA'),135,330,.86,math.sin(t*8),'b'); placa(im,'CARONA LÊ!',196,146,t-1.6,AM,PT,18,4); placa(im,'MOTORISTA NÃO',78,130,t-1.9,VM,BR,14,-3); fig(im,JO(t,2,1),135,376,t); return im
NARRA=('festa',[(x1,'VIRADA NO ROSA?','OLHA A ESTRADA','Vai passar a *virada no *Rosa? Então cuidado com a *estrada!'),(x2,'QUEM ENTRA','POR GAROPABA','Tem gente que vem do *norte e entra *antes, por *Garopaba, no *quilômetro *264.=5'),(x3,'A ENTRADA','FECHOU','Só que essa entrada *fechou, por causa de *obra!'),(x4,'AGORA É NO','KM 265','Agora é no *265,=5 *800 metros pra *frente.'),(x6,'VAI DIRETO','PRO ROSA?','E quem vai *direto pro *Rosa? Segue até o *trevo, lá pelo *273.=5'),(x5,'O GPS','E A SOGRA','O *GPS pode errar, a *sogra pode errar. Olha a *placa!'),(x7,'MANDA PRA QUEM','TÁ NA ESTRADA','Manda pra quem tá na *estrada. Mas só o *carona pode abrir!')])
