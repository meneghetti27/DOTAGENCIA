"""Humor: o gaúcho que foi pro céu (conto inventado)."""
from pecas import *
def ceu_(t,chuva=0):
    im=degrade([(250,200,140),(255,236,200)] if not chuva else [(120,130,170),(190,196,220)],0,480); [cola(im,nuvemg(k),(k*70+t*4)%360-40,196+k%2*70,.9) for k in range(5)]; d=ImageDraw.Draw(im); [d.ellipse((x-34,384+math.sin(x+t)*3,x+34,460),fill=BR) for x in range(0,L+30,34)]; d.rectangle((0,420,L,A),fill=BR); [d.ellipse((x-22,436+math.sin(x+t)*3,x+22,470),fill=(222,230,246)) for x in range(10,L+30,56)]; return im
def nuvemg(k): s=novo(110,60); d=ImageDraw.Draw(s); [d.ellipse(z,fill=(255,250,240)) for z in ((4,24,44,56),(26,8,74,54),(60,20,106,56))]; return s
def asa(b): s=novo(140,140); d=ImageDraw.Draw(s); [d.polygon([(70,76),(70+q*66,44),(70+q*60,84),(70+q*42,104)],fill=BR) for q in (-1,1)]; s.paste(b.crop((0,0,76,140)),(32,0),b.crop((0,0,76,140))); d=ImageDraw.Draw(s); d.ellipse((48,0,92,10),outline=AM,width=3); return contorno(s,2)
GU=lambda t,b=1,o=1,br=0: gente(t,1,(30,22,24),VD,b,o,0,braco=br,aces=('chapeu','lenco','bigode')); SP=lambda t,b=1,o=1,br=0: asa(gente(t,0,(236,236,244),(230,230,250),b,o,.6,aces=('barba',),braco=br)); AN=lambda t,k,b=2: asa(gente(t,k%4,[(230,190,90),(30,22,24),(150,90,50),(30,22,24)][k%4],(240,240,250),b,1,k*.4))
def fogao(t):
    s=novo(120,110); d=ImageDraw.Draw(s); [d.line(z,fill=MR,width=9) for z in ((14,100,106,86),(14,86,106,100))]
    for k in range(6): h=24+abs(math.sin(t*9+k*1.7))*30; x=24+k*14; d.polygon([(x-9,92),(x,92-h),(x+9,92)],fill=(255,130,40)); d.polygon([(x-5,92),(x,92-h*.55),(x+5,92)],fill=(255,230,120))
    for x in (30,84): d.line((x,8,x+(6 if x<50 else -6),96),fill=(170,174,190),width=3); d.rounded_rectangle((x-9,16,x+9,58),5,fill=(170,70,46)); [d.rectangle((x-9,24+q*12,x+9,26+q*12),fill=(250,226,200)) for q in range(3)]
    return contorno(s,2)
def x1(t):
    im=ceu_(t); s=novo(170,150); d=ImageDraw.Draw(s); d.pieslice((14,4,156,140),180,360,fill=AM); d.pieslice((28,18,142,130),180,360,fill=(255,246,220)); [d.rectangle((x,72,x+9,146),fill=AM) for x in range(16,154,18)]; d.rectangle((12,104,160,110),fill=(220,160,40)); cola(im,contorno(s,2),135,262,1.15); placa(im,'CÉU',135,176,t+1,BR,AZ,28,0); p=ease(t,0,1.4); cola(im,GU(t,1,2),70,480-p*108,1,0,'t'); return im
def x2(t): im=ceu_(t); placa(im,'TEM ERVA?',176,196,t-1.5,AM,PT,32,-4); fig(im,GU(t,1,1,1),84,372,t*2); cola(im,SP(t,0,1),200,366,1,0,'t'); return im
def x3(t): im=ceu_(t); placa(im,'PAZ ETERNA!',150,178,t-1.2,BR,PT,26,-3); placa(im,'TÁ, MAS E A ERVA?',118,238,t-2.7,AM,PT,20,3); placa(im,'NÃO TEM',192,294,t-3.8,VM,BR,26,-4); fig(im,GU(t,1,2 if t>3.8 else 1),78,372,t*2); cola(im,SP(t,2 if t<3.8 else 0,1),200,366,1,0,'t'); return im
def x4(t): im=ceu_(t,1); placa(im,'BAH...',74,190,t-1.2,BR,PT,28,5); placa(im,'VAI CHOVER',176,246,t-1.9,AZ,BR,27,-4); b=gente(t,1,(30,22,24),VD,0,1,0,aces=('chapeu','lenco','bigode'),olhar=(0,-5)); fig(im,b,135,372,t); return im
def x5(t): im=ceu_(t); cola(im,fogao(t),135,330,1.45*max(.01,pop(t-.4)),0,'b'); placa(im,'NO MEIO DO PARAÍSO!',135,176,t-1.8,VM,BR,18,-3); fig(im,GU(t,2,1,1),70,374,t*3); cola(im,SP(t,1,2),204,368,1,0,'t'); return im
def x6(t):
    im=ceu_(t); d=ImageDraw.Draw(im); [d.ellipse((135+math.sin(q*6+k)*50-(6+q*16),330-q*190-(6+q*16),135+math.sin(q*6+k)*50+(6+q*16),330-q*190+(6+q*16)),fill=(214,206,214)) for k in range(7) for q in [(t*.35+k/7)%1]]; [cola(im,AN(t,k,1),x,y,.62) for k,(x,y) in enumerate(((44,238),(226,238),(76,304),(196,304)))]; placa(im,'QUE CHEIRO!',135,176,t-1.5,AM,PT,25,-3); cola(im,fogao(t),135,470,.9,0,'b'); return im
def prato(im,x,y): d=ImageDraw.Draw(im); d.ellipse((x-17,y-5,x+17,y+7),fill=PT); d.ellipse((x-15,y-4,x+15,y+5),fill=BR)
def x7(t):
    im=ceu_(t); [cola(im,AN(t+k,k,1),30+k*52,246+int(abs(math.sin(t*5+k))*-5),.62) for k in range(5)]; [prato(im,30+k*52,274) for k in range(5)]; placa(im,'FILA DE ANJO',135,166,t-1.2,AM,PT,28,-3); fig(im,GU(t,2,1,1),74,374,t*3); cola(im,fogao(t),196,474,.85,0,'b'); return im
def x8(t):
    im=ceu_(t); s=novo(90,60); d=ImageDraw.Draw(s); d.rounded_rectangle((8,12,82,50),10,fill=(170,70,46)); [d.rectangle((16+k*18,8,22+k*18,54),fill=(250,226,200)) for k in range(4)]; cola(im,contorno(s,2),76,226,1.3,math.sin(t*4)*5)
    if t>1.6: s=novo(70,90); d=ImageDraw.Draw(s); d.rounded_rectangle((8,8,62,84),6,fill=(40,140,70)); d.rectangle((8,28,62,58),fill=BR); d.fontmode='1'; d.text((35-F(18).getlength('ERVA')/2,32),'ERVA',font=F(18),fill=PT); cola(im,contorno(s,2),204,226,1.2*pop(t-1.7),-math.sin(t*4)*5); placa(im,'LIBERADA!',135,308,t-2.1,VD,BR,30,-4)
    fig(im,GU(t,2,1,1),74,374,t*3); cola(im,SP(t,2,1,1),200,368,1,0,'t'); return im
def x9(t):
    im=degrade([(40,40,80),(90,90,140)],0,480); cidade(im,480,t,((50,50,100),(60,56,110),(46,46,90)),y2=0) if False else None; d=ImageDraw.Draw(im); [d.ellipse((x-40,226,x+40,300),fill=(170,176,206)) for x in range(0,L+40,44)]; d.rectangle((0,180,L,262),fill=(170,176,206)) if False else None; x=60+(t*36)%150; cola(im,churras(t),x+58,240,.95,-8,'b'); b=gente(t,1,(30,22,24),VD,1,1,0,aces=('chapeu','lenco'),pernas=False); cola(im,b,x,244,.8,0,'b')
    if int(t*5)%4==0: d=ImageDraw.Draw(im); d.polygon([(190,296),(160,350),(182,350),(150,410),(214,336),(190,336),(212,296)],fill=AM)
    cidade(im,480,t,((50,50,100),(60,56,110),(46,46,90))); placa(im,'CABRUUUM!',150,304,t-1.2,AM,PT,30,-5); return im
def x10(t): im=ceu_(t); placa(im,'MARCA ELE!',135,196,t-.2,AM,PT,34,-4); cola(im,fogao(t),135,334,1.0,0,'b'); [fig(im,b,(44,135,226)[k],374,t*3,k) for k,b in enumerate((GU(t,2,1,1),AN(t,0),gente(t,2,(62,38,32),VM,2,1,braco=1,aces=('boina','lenco'))))]; return im
NARRA=('festa',[(x1,'O GAÚCHO','FOI PRO CÉU','O *gaúcho morreu, e foi pro *céu.'),(x2,'PRIMEIRA','PERGUNTA','Chegou no portão, e perguntou: tem *erva?'),(x3,'A RESPOSTA','NÃO COLOU','*São *Pedro disse: aqui tem *paz *eterna! Tá, mas tem *erva? *Não tinha.'),(x4,'COMEÇOU','A RECLAMAR','Ele olhou as *nuvens: bah, isso aí vai *chover.'),(x5,'ENTÃO ELE','DEU UM JEITO','Aí ele fez um *fogo de *chão, no meio do *paraíso!'),
(x6,'O CÉU TODO','SENTIU','Subiu a *fumaça, e o céu inteiro sentiu o *cheiro.'),(x7,'DEU','FILA!','Em *meia *hora, tinha fila de *anjo com *prato na mão!'),(x8,'SÃO PEDRO','SE RENDEU','São Pedro provou a *costela, e *liberou a *erva.'),(x9,'QUANDO','TROVEJA...','Por isso, quando *troveja em Porto Alegre, é ele *arrastando a *churrasqueira!'),(x10,'TODO MUNDO','CONHECE UM','*Marca o *gaúcho que faria isso!')])
