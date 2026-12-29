"""História: o jacaré no Menino Deus na enchente de 2024. Tom sério. Fontes na legenda."""
import pecas
from pecas import *
JC=pecas.jacare; AG=(134,100,70); AG2=(166,130,96)
def rua(t,y=262):
    im=degrade([(120,136,166),(176,190,208)],0,y); [cola(im,predio(60,120+k%3*26,((196,150,130),(210,186,140),(150,160,190))[k%3],seed=k),28+k*70,y+14,anc='b') for k in range(4)]; d=ImageDraw.Draw(im); d.rectangle((0,y,L,A),fill=AG); [d.line((x:=(k*53+int(t*14)*(1+k%2))%(L+60)-40,yy:=y+8+k*13,x+34,yy),fill=AG2,width=2) for k in range(16)]; return im
def ondas(im,x,y,t,w=70): d=ImageDraw.Draw(im); [d.arc((x-w-k*12,y-8-k*3,x+w+k*12,y+12+k*3),20,160,fill=AG2,width=2) for k in range(3)]
def placar(im): d=ImageDraw.Draw(im); d.rectangle((40,214,44,300),fill=(70,76,96)); d.rectangle((10,206,76,228),fill=AZ); d.fontmode='1'; d.text((43-F(12).getlength('MENINO DEUS')/2,210),'MENINO DEUS',font=F(12),fill=BR)
def cola_j(im,x,y,e,t): cola(im,JC(t),x,y+math.sin(t*3)*3,e); ondas(im,x,y+22*e,t,int(76*e))
def x1(t): im=rua(t); placar(im); cola_j(im,140,300,1.3,t); placa(im,'JACARÉ?!',150,180,t-.5,AM,PT,34,-4); return im
def x2(t): im=rua(t); placar(im); placa(im,'MAIO DE 2024',135,176,t-.4,PT,AM,28,-2); d=ImageDraw.Draw(im); cola(im,carro((90,110,160),'',0).crop((0,0,200,34)) if False else carro((90,110,160),'',0),180,306,1.0,anc='b'); d=ImageDraw.Draw(im); d.rectangle((110,292,260,320),fill=AG); [d.line((116+k*24,300+k%2*8,136+k*24,300+k%2*8),fill=AG2,width=2) for k in range(6)]; r=random.Random(3); [d.line((x:=r.randrange(L),(y:=(r.randrange(A)+t*380)%A),x-3,y+10),fill=(190,206,230),width=1) for _ in range(40)]; return im
def x3(t):
    im=rua(t); cola_j(im,250-t*34,300,1.15,t); s=novo(230,150); d=ImageDraw.Draw(im); g=8; [d.line(z,fill=BR,width=3) for z in ((20,170,44,170),(20,170,20,194),(250,170,226,170),(250,170,250,194),(20,336,44,336),(20,336,20,312),(250,336,226,336),(250,336,250,312))]; d.ellipse((30,180,42,192),fill=VM if int(t*2)%2 else (120,40,40)); d.fontmode='1'; d.text((48,178),'REC',font=F(16),fill=BR); placa(im,'NA RUA!',190,206,t-3.0,VM,BR,24,-4); return im
def x4(t):
    im=raios((40,60,110),(48,70,126),t); 
    for k in range(5):
        if t<k*.25: continue
        x,y=((52,190),(218,186),(135,226),(52,284),(218,284))[k]; s=novo(80,64); d=ImageDraw.Draw(s); d.rounded_rectangle((4,4,76,60),6,fill=PT); d.rectangle((9,9,71,55),fill=AG); s.alpha_composite(contorno(JC(t+k),1).resize((60,22),0),(10,26)); d.polygon([(34,12),(34,26),(46,19)],fill=BR); cola(im,contorno(s,2),x,y,1.1*pop(t-k*.25),(-1)**k*3)
    placa(im,'VIRALIZOU',135,318,t-1.2,AM,PT,22,-3); [fig(im,b,(44,135,226)[k],384,t*3,k) for k,b in enumerate(GAU(t,1,2))]; return im
def x5(t):
    im=rua(t); cola_j(im,70+t*8,296,.8,t); placa(im,'BICHO PEQUENO',150,170,t-.3,BR,PT,24,-3); placa(im,'NÃO CHEGUE PERTO',135,226,t-3.0,VM,BR,21,2); fig(im,gente(t,2,(62,38,32),(240,130,40),1,1,0,aces=('quepe',),braco=1),200,376,t*2); return im
def x6(t): im=rua(t); cola_j(im,135,300,1.3,t); placa(im,'NÃO É AGRESSIVO',135,168,t-1.2,(40,150,90),BR,24,-3); placa(im,'SÓ SE DEFENDE',135,212,t-3.0,AM,PT,22,3); return im
def x7(t):
    im=rua(t); s=novo(170,60); d=ImageDraw.Draw(s); d.polygon([(6,14),(164,14),(146,54),(26,54)],fill=(230,120,50)); d.rectangle((14,20,156,26),fill=BR); cola(im,gente(t,0,(62,38,32),(240,130,40),0,1),100,298,.8,0,'b'); cola(im,gente(t,3,(40,26,26),(60,120,200),0,1,.5,longo=True),166,298,.8,0,'b'); cola(im,contorno(s,2),135,304+math.sin(t*3)*2,1.2); [cola(im,gente(t,k,[(62,38,32),(30,22,24),(150,90,50)][k],[VD,CI,VM][k],0,1,k*.3),44+k*91,384,.9,0,'t') for k in range(3)]; placa(im,'UM AJUDANDO O OUTRO',135,180,t-.8,BR,PT,18,-2); return im
def x8(t): im=rua(t); cola_j(im,135,292,1.0,t); placa(im,'TU VIU?',135,196,t-.2,AM,PT,40,-4); [fig(im,b,(44,135,226)[k],384,t*2,k) for k,b in enumerate(GAU(t,1,1))]; return im
NARRA=('misterio',[(x1,'JACARÉ NO','MENINO DEUS?','Teve *jacaré no *Menino *Deus?'),(x2,'ENCHENTE','DE 2024','Maio de *2024.=6 A *enchente tinha tomado o bairro.'),(x3,'MORADORES','FILMARAM','E no meio da rua alagada, moradores *filmaram um *jacaré *nadando!'),(x4,'O VÍDEO','VIRALIZOU','O vídeo correu a cidade *inteira.'),(x5,'O QUE A','PREFEITURA DISSE','Era um bicho *pequeno. A prefeitura recebeu os relatos, e pediu *distância.'),(x6,'O RECADO','ERA CLARO','O recado era: ele *não é agressivo, e só ataca pra se *defender.'),
(x7,'DIAS QUE','NINGUÉM ESQUECE','No meio de tanta coisa *difícil, essa é a cena que *ninguém esquece.'),(x8,'E TU,','LEMBRA?','Tu *viu esse vídeo na época? *Conta aí!')])
