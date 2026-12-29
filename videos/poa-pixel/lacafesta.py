"""Ficção: o Laçador desce do pedestal pra curtir a virada."""
from kit import *
from lacador import est_
from virada import palco
from bairros import fogo, noite
def lac(oc=0,ped=False):
    s=est_(ped).copy()
    if oc: d=ImageDraw.Draw(s); d.rectangle((33,8,58,10),fill=PT); d.rectangle((34,8,44,15),fill=(255,70,170)); d.rectangle((47,8,57,15),fill=(255,70,170)); d.rectangle((36,9,38,11),fill=BR); d.rectangle((49,9,51,11),fill=BR)
    return s
def pede(im,x,y): s=novo(96,30); d=ImageDraw.Draw(s); d.rectangle((4,4,92,26),fill=(206,196,206)); d.rectangle((4,4,92,8),fill=BR); cola(im,contorno(s,2),x,y,anc='b')
def x1(t):
    im=noite(t,340); lua(im,220,150); im=grama(im,340) or im; cola(im,lac(0,True),135,360,1.65,int(math.sin(t*8)*2) if t>1.2 else 0,'b'); placa(im,'E SE...',58,168,t-.3,BR,PT,26,5); fig(im,querochero(t),222,300,t,0,.8); return im
def x2(t):
    im=noite(t,340); lua(im,220,150); im=grama(im,340) or im; placa(im,'23:00',52,150,t-.1,PT,VM,28,-3); pede(im,104,366); p=ease(t,3.3,3.9); x=104+p*66; y=340+p*56-math.sin(p*3.14)*46; b=lac(); 
    if 1.2<t<2.3: b=b.transpose(Image.FLIP_LEFT_RIGHT)
    cola(im,b,x,y,1.45,0,'b'); 
    if 1.0<t<3.3: placa(im,'NINGUÉM OLHANDO?',135,412,t-1.0,BR,PT,16,-3)
    if t>3.9 and t<4.3: d=ImageDraw.Draw(im); [d.rectangle((x+q*22-3,392-abs(q)*3,x+q*22+3,398),fill=BR) for q in range(-3,4)]
    fig(im,querochero(t),236,250,t,0,.8); return im
def x3(t):
    im=noite(t,300); cidade(im,300,t,((70,60,120),(90,70,130),(60,70,130))); asfalto(im,300,t,130,180); p=ease(t,1.6,2.2); s=novo(300,260); b=onibus(t,(40,110,200),'HARMONIA'); s.paste(b,(30,140),b); l=lac().resize((96,120),0); s.paste(l,(18,28),l); s2=s
    a=p*20+(math.sin(t*20) if p<1 else 0)*1; cola(im,s2,146,206+p*6,1,a); placa(im,'OPA!',226,142,t-1.9,AM,PT,26,6); placa(im,'3,8 TONELADAS',150,416,t-2.6,VM,BR,24,-3); return im
def x4(t):
    im=palco(t,[(255,90,140),(110,240,255),(255,200,46)],None); im=im if isinstance(im,Image.Image) else noite(t); a=np.array(im).astype(float); an=np.abs(XX-135-(YY-110)*math.sin(t*3)*.4)<20+(YY-110)*.15; a[an]=np.clip(a[an]*.8+60,0,255); im=Image.fromarray(a.astype('uint8')); f=int(t*4)%2; b=lac(1); b=b.transpose(Image.FLIP_LEFT_RIGHT) if f else b
    cola(im,b,135,350-abs(math.sin(t*7))*12,1.42,math.sin(t*7)*8,'b'); povo(im,t); placa(im,'DÁ-LHE!',52,150,t-.9,AM,PT,24,6); placa(im,'AÍ, GIGANTE!',206,134,t-1.5,BR,PT,18,-4); return im
def x5(t):
    im=noite(t,480); fogo(im,t,[(50,160),(226,180),(60,280)]); cidade(im,480,t,((50,46,100),(66,54,110))); p=ease(t,1.3,3.4); y=440-p*190; d=ImageDraw.Draw(im); x=170; ry=y-150
    s=novo(40,90); e=ImageDraw.Draw(s); e.polygon([(20,2),(4,24),(36,24)],fill=VM); e.rectangle((8,24,32,66),fill=BR); e.rectangle((8,36,32,44),fill=AZ); e.polygon([(8,66),(32,66),(20,88)],fill=AM if int(t*16)%2 else (255,140,40)); cola(im,contorno(s,2),x,ry+44,1,-12); d=ImageDraw.Draw(im); d.ellipse((x-22,ry+50,x+22,ry+62),outline=AM,width=3); d.line((x-6,ry+62,112,y+34),fill=AM,width=3); cola(im,lac(1),104,y+100,1.25,-14+math.sin(t*6)*5)
    placa(im,'00:00',206,412,t-.1,PT,VM,34,3); placa(im,'BAAAH!',62,176,t-2.6,BR,PT,28,-6); return im
def x6(t):
    im=degrade([(70,70,150),(240,130,120),(255,206,120)],0,300); y=280-ease(t,0,3)*60; sol(im,212,int(y),t,24); cidade(im,300,t,((120,90,140),(150,100,130))); asfalto(im,300,t,260,180); b=lac(1).transpose(Image.FLIP_LEFT_RIGHT); cola(im,b,120+math.sin(t*3)*6,424-abs(math.sin(t*13))*14,1.4,-10,'b'); d=ImageDraw.Draw(im)
    for k in range(6): q=(t*2.2+k/6)%1; d.line((70-q*80,330+k*15,44-q*80,330+k*15),fill=BR,width=2)
    placa(im,'05:30',50,150,t-.2,PT,VM,26,-3); placa(im,'CORRE!',206,424,t-1.6,VM,BR,34,-6); return im
def x7(t):
    im=degrade([(110,200,246),(230,244,250)],0,340); sol(im,40,160,t,18); im=grama(im,340) or im; cola(im,lac(1,True),135,366,1.65,0,'b'); r=random.Random(3); d=ImageDraw.Draw(im)
    for k in range(20): x=60+r.randrange(150); y=356+r.randrange(34); d.rectangle((x,y,x+4,y+3),fill=[AM,VM,CI,BR][k%4])
    fig(im,gente(t,0,(62,38,32),VD,0 if t>1.8 else 1,2 if t>1.8 else 1,olhar=(3,-4)),44,384,t); placa(im,'UÉ?!',112,404,t-2.4,BR,PT,22,-5); placa(im,'SHHH...',216,190,t-2.8,AM,PT,20,5); return im
def x8(t):
    im=degrade([(110,200,246),(230,244,250)],0,340); sol(im,226,160,t,20); im=grama(im,340) or im; cola(im,lac(1,True),135,340,1.35,0,'b'); placa(im,'MANDA PRA ELE!',72,296,t-.6,AM,PT,18,5)
    for k,x in enumerate((44,135,226)): fig(im,gente(t,k,[(62,38,32),(30,22,24),(200,150,60)][k],[VM,(150,90,200),AZ][k],[0,1,0][k],0 if k!=1 else 1,k*.4,aces=('oculos',),longo=k==1),x,384,t,k)
    return im
NARRA=('festa',[(x1,'E SE O LAÇADOR','SAÍSSE?','E se o *Laçador saísse pra curtir a *virada?'),(x2,'ELE VAI','DESCER!','*Onze da noite. Ele olha pra um *lado, olha pro *outro, e *desce do pedestal!'),
(x3,'PEGOU','O BUSÃO','Pega um *ônibus, e o ônibus *empina. São quase *quatro *toneladas, né!'),(x4,'O DONO','DA PISTA','Chega no *Harmonia, e já é o *dono da *pista.'),
(x5,'LAÇOU','UM FOGUETE!','*Meia-noite! Ele *laça um *foguete, e vai junto pro *céu!'),(x6,'O SOL TÁ','NASCENDO!','Só que o *sol tá nascendo. *Corre, Laçador, *corre!'),
(x7,'VOLTOU','A TEMPO!','*Ufa, voltou a tempo! Só esqueceu de tirar o *óculos da festa.'),(x8,'E TU, CHEGA','QUE HORAS?','*Manda pra quem também vai chegar em casa de *manhã!')])
