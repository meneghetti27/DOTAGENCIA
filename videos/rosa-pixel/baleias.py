"""A última caçada (Imbituba, 1973) e a volta das francas (90 em ago/2026)."""
from rosa import *
def cz(t,y=236): im=degrade([(60,70,110),(110,118,150),(170,172,190)],0,y); return agua(im,y,t,(50,76,120),(90,120,160))
def x1(t):
    im=cz(t); placa(im,'1973',135,152,t-.1,BR,PT,36,-3); cola(im,barco((110,60,50)),70,240+int(math.sin(t*2)*3),.9); cola(im,baleia(t*.5),180,296+int(math.sin(t*2)*3),.95); fig(im,DOR(t,0,1),135,376,t*.5); return im
def x2(t):
    im=cz(t); placa(im,'A ÚLTIMA',135,170,t-.3,VM,BR,32,-3); s=novo(60,60); d=ImageDraw.Draw(s); d.polygon([(30,54),(22,30),(4,16),(24,16),(30,24),(36,16),(56,16),(38,30)],fill=(58,66,104)); cola(im,contorno(s,2),135,250+min(int(t*10),30),1.5); d=ImageDraw.Draw(im); d.rectangle((0,300,L,A),fill=(50,76,120)); fig(im,DOR(t,0,0),70,376,t*.4); fig(im,MI(t,0,0),200,376,t*.4,1); return im
def x3(t):
    im=mar(t); placa(im,'CADÊ?',135,170,t-1.0,BR,PT,30,-3); [fig(im,g(t,0,1),(44,135,226)[k],376,t*.5,k) for k,g in enumerate((TU,MI,JO))]; return im
def x4(t):
    im=mar(t,200); d=ImageDraw.Draw(im); [d.rectangle((30+k*26,300-int(math.sin(k*.9)*22),42+k*26,305-int(math.sin(k*.9)*22)),fill=AM) for k in range(9)]; cola(im,baleia(t),40+min(t,3)*50,262+int(math.sin(t*3)*4),.95); placa(im,'EU LEMBRO!',150,160,t-1.0,AM,PT,22,3); fig(im,MI(t,2,2),135,376,t); return im
def x5(t):
    im=mar(t,190,y2=344); d=ImageDraw.Draw(im); d.rectangle((0,344,L,A),fill=AR); aviao(im,(t*60)%(L+100)-50,146); n=int(min(1,max(0,(t-2.4)/1.2))*90)
    for k in range(min(12,int(t*2.6))): cola(im,baleia(t+k,.42),30+k%5*52,214+k//5*44+int(math.sin(t*3+k)*2))
    placa(im,f'{n} BALEIAS',150,306,t-2.4,AM,PT,24,-2); trio(im,t,1,2,382); return im
def x6(t):
    im=mar(t,220); cola(im,baleia(t),96,262+int(math.sin(t*2)*4),1.1 if 0 else 1); cola(im,baleia(t+1,.55),206,290+int(math.sin(t*3)*4)); jato(im,60,212,t); placa(im,'45 MÃES',84,150,t-.2,RO1,PT,24,-3); placa(im,'+ 45 FILHOTES',180,190,t-1.6,CI,PT,17,3); trio(im,t,2,1); return im
def x7(t):
    im=tarde(t); cola(im,baleia(t),164,272+int(math.sin(t*2)*4),1); jato(im,126,220,t); placa(im,'EM CASA!',90,150,t-.8,AM,PT,26,-4); trio(im,t,2,1,br=1); return im
def x8(t):
    im=mar(t,200); cola(im,baleia(t).resize((230,170),0),150,262+int(math.sin(t*2)*4)); placa(im,'OI!',210,150,t-.8,BR,PT,26,5); fig(im,TU(t,1,2),50,376,t); fig(im,MI(t,1,2),220,376,t,1); return im
NARRA=('triste',[(x1,'A ÚLTIMA BALEIA','CAÇADA','*1973.=6 Em *Imbituba, bem pertinho do *Rosa, caçaram uma *baleia-franca.'),(x2,'FOI EM','IMBITUBA','Foi a *última caçada no *Brasil.'),(x3,'O MAR','FICOU VAZIO','Durante muito tempo, quase não se via *mais baleia por ali.'),(x4,'MAS ELAS','LEMBRARAM','Mas elas *não esqueceram o *caminho.'),(x5,'AGOSTO','DE 2026','Em *agosto de *2026,=6 um *avião passou contando: *noventa baleias, só em Imbituba!'),(x6,'MÃES','E FILHOTES','*45=3 *mães, cada uma com o seu *filhote.'),(x7,'ELAS','VOLTARAM','Elas *voltaram pra *casa.'),(x8,'JÁ VIU UMA','DE PERTO?','E tu, já viu uma de *pertinho?')])
