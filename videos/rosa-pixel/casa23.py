"""Humor: casa pra 8, chegaram 23."""
from rosa import *
BV=lambda t,b=2,br=0: gente(t,2,(40,26,26),VD,b,1,.2,braco=br,aces=('oculos','barba'))
def x1(t):
    im=baia(t); cola(im,casa((250,230,200),(210,90,80),1),135,334,1.75,0,'b'); placa(im,'PRA 8',60,146,t-2.2,BR,PT,22,-4); placa(im,'CHEGARAM 23!',176,176,t-3.3,VM,BR,22,3); n=min(8,int(t*2)); G=[TU,MI,JO,SOG]; [cola(im,G[k%4](t,2,1,k%2),20+k*33,390+k%2*14+int(abs(math.sin(t*6+k))*-5),.8,0,'t') for k in range(n)]; return im
def x2(t):
    im=sala(t,jan=0); 
    for k,(s,x,y,i) in enumerate((('2 QUARTOS',90,146,.1),('1 CHUVEIRO',176,210,1.2),('1 ROLO',86,288,2.4))): placa(im,s,x,y,t-i,[BR,CI,VM][k],BR if k==2 else PT,22,(-1)**k*3)
    if t>2.4: cola(im,papel(),196,280,1.1*pop(t-2.4,.3),math.sin(t*5)*6)
    trio(im,t,1,2); return im
def x3(t):
    im=sala(t,jan=0); cola(im,rede(TU(t,0,0)),82,190,1); cola(im,geladeira(),212,332,.98,0,'b'); 
    if t>2: z=JO(t,0,0).crop((0,0,76,72)); cola(im,z,212,210,.9,0,'b')
    cola(im,banheira(MI(t,2,1)),84,440,1.15) if t>1.1 else 0; placa(im,'ZZZ',160,140,t-.6,BR,PT,18,6); return im
def x4(t):
    im=sala(t,(190,226,240),(120,170,196),0); chuveiro(im,226,150,t); G=[TU,MI,JO,SOG,TU,MI]; [cola(im,G[k](t*.4+k,0,0),16+k*44,330,.72,0,'b') for k in range(5)]; placa(im,'DESDE TERÇA!',110,166,t-1.2,VM,BR,22,-3); fig(im,MI(t,1,2),70,376,t); fig(im,JO(t,0,1),200,376,t,1); return im
def x5(t):
    im=baia(t); cola(im,churras(t),66,332,1.15,0,'b'); cola(im,BV(t,2,1),176,330,1.4,0,'b'); placa(im,'QUEM É ESSE?',96,140,t-.3,AM,PT,20,-4); placa(im,'NINGUÉM SABE',180,306,t-2.0,BR,PT,18,2); trio(im,t,1,2); return im
def x6(t):
    im=sala(t,jan=0); s=novo(90,130); d=ImageDraw.Draw(s); d.rectangle((8,6,82,122),fill=BR); [d.rectangle((16,y,60,y+3),fill=(170,176,196)) for y in range(20,90,12)]; d.rectangle((16,98,74,112),fill=VM); cola(im,contorno(s,2),190,236,1,4); placa(im,'SUMIRAM 15!',92,200,t-1.9,VM,BR,22,-4) 
    G=[TU,MI,JO]
    for k in range(3):
        if t<1.9 or k==1: fig(im,G[k](t,1,2),(44,135,226)[k],376,t,k)
        else: cola(im,nuvem(50,(230,230,240)),(44,135,226)[k],420,max(.1,1.3-(t-1.9)*.7))
    return im
def x7(t):
    im=raios(RO1,RO2,t); placa(im,'CABE MAIS UM!',135,150,t-1.6,AM,PT,26,-3); cola(im,casa((250,230,200),(210,90,80),1),135,330,1.4,math.sin(t*12)*2,'b'); trio(im,t,2,1,br=1); return im
NARRA=('festa',[(x1,'VIRADA NO ROSA','CASA PRA OITO','*Virada no *Rosa: alugaram uma casa pra *oito, e chegaram *23!=3'),(x2,'A CASA','TINHA:','*Dois quartos, *um chuveiro, e *um rolo de *papel higiênico.'),(x3,'CADA UM','NUM CANTO','Tem gente dormindo na *rede, na *banheira, e um em cima da *geladeira!'),(x4,'A FILA','DO BANHO','A fila do *banho começou na *terça.'),(x5,'O CARA','DE VERDE','Quem é aquele de bermuda *verde? *Ninguém sabe. Mas ele já fez até o *churrasco!'),(x6,'HORA DE','DIVIDIR','E na hora de dividir a *conta? *Sumiram *quinze!'),(x7,'MARCA','ESSA TURMA','Marca a turma que sempre diz: cabe *mais *um!')])
