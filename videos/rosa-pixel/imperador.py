"""Dom Pedro I passou a cavalo pela região em dezembro de 1826."""
from rosa import *
def x1(t):
    im=br(t,0); placa(im,'AAAAAFF!',190,146,t-.9,AM,PT,24,4); cola(im,dentro(t,[TU(t,1,1),MI(t,0,0)],(110,206,222),'ROSA'),135,332,.86,0,'b'); fig(im,JO(t,0,0),135,376,t*.4); return im
def x2(t):
    im=tarde(t); cola(im,cavalo(t,imperador(t,0)),40+t*34,342+int(abs(math.sin(t*9))*-5),1,0,'b'); placa(im,'200 ANOS ATRÁS',135,132,t-.1,BR,PT,18,-2); fig(im,DOR(t,1,2),200,376,t); return im
def x3(t):
    im=raios((190,140,60),(206,156,76),t,135,220); cola(im,imperador(t,2,1,1),135,318,1.5,0,'b'); placa(im,'1826',50,250,t-1.7,VM,BR,28,-5); placa(im,'RUMO À GUERRA',135,312,t-3.4,BR,PT,18,2); fig(im,TU(t,1,2),50,376,t); fig(im,MI(t,1,2),220,376,t,1); return im
def x4(t):
    im=tarde(t); d=ImageDraw.Draw(im); P=[(50,166),(200,206),(70,256)]; 
    d.line(P,fill=PT,width=6); d.line(P,fill=AM,width=2)
    for k,(n,c,i) in enumerate((('GAROPABA',PLV,.2),('IMBITUBA',PLV,1.3),('LAGUNA',VM,2.9))): placa(im,n,(76,190,82)[k],P[k][1]-16,t-i,c,BR,20,0)
    cola(im,cavalo(t,imperador(t,1)),200 if t>2.6 else 90,344,.62,0,'b'); fig(im,DOR(t),135,376,t); return im
def x5(t):
    im=raios((230,140,60),(240,160,76),t)
    for k,(s,x,y,i) in enumerate(((arcond(),70,170,.2),(None,200,196,1.1),(pastel(),100,270,2.0))):
        if s is None: s=novo(70,90); d=ImageDraw.Draw(s); d.rounded_rectangle((8,8,50,84),5,fill=VM); d.rectangle((14,16,44,36),fill=BR); d.line((50,30,62,40,62,64),fill=PT,width=4); s=contorno(s,2)
        if t>i: cola(im,s,x,y,pop(t-i,.25)); xis(im,x,y,t-i-.35,30)
    fig(im,imperador(t,1,2),135,366,t); return im
def x6(t):
    im=br(t,0); cola(im,cavalo(t*.2,imperador(t,2 if int(t*6)%2 else 1,1,1)),110,342,.98,0,'b'); placa(im,'ABRAM CAMINHO!',158,128,t-1.4,AM,PT,18,3); fig(im,TU(t,0,2),50,376,t); fig(im,MI(t,0,2),220,376,t,1); return im
def x7(t):
    im=br(t,0); cola(im,cavalo(t*.2,imperador(t,0,2)),190,342,.9,0,'b'); placa(im,'ENTRA NA FILA!',100,142,t-1.0,VM,BR,18,-4); fig(im,gente(t,2,(40,26,26),(60,150,220),2,1,0,braco=1,aces=('oculos','barba')),80,376,t*2); fig(im,MI(t,2,1),200,376,t,1); return im
NARRA=('liso',[(x1,'VIRADA NO ROSA','E TU RECLAMANDO','Tu tá reclamando da *estrada pra *virada no *Rosa?'),(x2,'UM IMPERADOR','PASSOU AQUI','*Duzentos anos atrás, um *imperador passou por essa região a *cavalo!'),(x3,'DOM PEDRO','PRIMEIRO','Era *Dom *Pedro *Primeiro, em dezembro de *1826,=6 indo pra *guerra lá no *sul.'),(x4,'O CAMINHO','DELE','Ele passou por *Garopaba, passou por *Imbituba, e só parou em *Laguna, no fim da tarde.'),(x5,'SEM NADA','DISSO','Sem *ar-condicionado, sem *posto, e sem *pastel!'),(x6,'E SE FOSSE','HOJE?','Agora imagina ele na *fila de hoje: abram caminho, eu sou o *imperador!'),(x7,'E O CARA','DO LADO','E o cara do lado: entra na *fila, *campeão!')])
