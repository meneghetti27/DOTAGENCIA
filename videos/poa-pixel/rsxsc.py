"""Treta/humor: praia gaúcha x catarinense (opinião, sem dado)."""
from pecas import *
from qualpraia import lutp
SCM=((40,180,206),(150,232,232)); RS_=lambda t,b=1,br=0,o=1,f=0: lutp(t,2,(62,38,32),VD,b,o,br,0,aces=('chapeu','bigode')); SC_=lambda t,b=1,br=0,o=1: lutp(t,0,(230,190,90),VM,b,o,br,.6,aces=('oculos',))
def x1(t):
    a=np.array(praia(t,mar=MA2)); b=np.array(praia(t,mar=SCM)); m=XX>135+np.sin(YY/18+t*4)*5; a[m]=b[m]; im=Image.fromarray(a); p=int(abs(math.sin(t*6))*9); cola(im,RS_(t,1,1),66+p,372,1.05,anc='t'); cola(im,SC_(t,1,1),204-p,372,1.05,anc='t'); placa(im,'RS',62,180,t-.3,VD,BR,38,5); placa(im,'SC',208,180,t-1.2,VM,BR,38,-5); placa(im,'X',135,240,t-2.3,AM,PT,34,0); return im
def x2(t): im=praia(t,mar=SCM); sol(im,214,156,t,20); r=random.Random(int(t*5)); [estrela_luz(im,r.randrange(20,250),r.randrange(246,300),3) for _ in range(5)]; placa(im,'ÁGUA CLARINHA',124,196,t-1.0,CI,PT,26,-3); fig(im,SC_(t,2,1),135,374,t*2); return im
def x3(t): im=praia(t,206,250,mar=MA2); placa(im,'AREIA INFINITA',135,176,t-1.5,AM,PT,26,-3); [cola(im,gsol([VM,AZ,VD,AM][k%4]),20+k*46,330+k%2*10,.36+k%2*.08,0,'b') for k in range(6)]; fig(im,RS_(t,2,1),135,376,t*2); return im
def x4(t):
    im=praia(t,240,320,mar=SCM); d=ImageDraw.Draw(im); [d.ellipse((x,y,x+w,y+140),fill=c) for x,y,w,c in ((-50,170,170,(50,130,80)),(150,150,190,(40,116,72)))]; d.rectangle((0,250,L,318),fill=SCM[0]); im=np.array(im); im[250:252]=PT; im=Image.fromarray(im); d=ImageDraw.Draw(im); [d.rectangle((0,264+k*16,L,265+k*16),fill=SCM[1]) for k in range(3)]; d.line([(200+k*7,246-k*9+(k%2)*8) for k in range(8)],fill=(226,190,130),width=3); placa(im,'MORRO',62,206,t-.9,VD,BR,22,4); placa(im,'TRILHA',204,196,t-1.5,VD,BR,22,-4); placa(im,'PAISAGEM',120,286,t-2.1,CI,PT,24,3); fig(im,SC_(t,2,1),135,374,t*2); return im
def x5(t):
    im=praia(t,mar=MA2); d=ImageDraw.Draw(im); 
    for k in range(12): v=(t*1.8+k/7.3)%1; y=136+k*17; d.line((L+40-v*380,y,L+100-v*380,y),fill=BR,width=2)
    cola(im,gsol(),(300-t*95)%380-50,220+math.sin(t*5)*14,.6,t*150%360); placa(im,'PENTEADO GRÁTIS',135,300,t-1.8,AM,PT,22,-3); cola(im,RS_(t,2,1),135,374,1.05,-8+math.sin(t*9)*4,'t'); return im
def x6(t):
    im=praia(t,mar=SCM) if t<2.0 else praia(t,mar=MA2)
    if t<2.0: d=ImageDraw.Draw(im); d.rectangle((0,250,L,300),fill=(110,114,140)); d.rectangle((0,250,L,252),fill=PT); [d.rectangle((x,300,x+10,340),fill=(90,94,120)) for x in range(20,L,60)]; [cola(im,carro([AM,VM,AZ,BR][k%4],'',0),20+k*70,296+int(math.sin(t*20+k)),.6,anc='b') for k in range(4)]; placa(im,'FILA NA PONTE',135,190,t-.3,VM,BR,24,-3); fig(im,SC_(t,0,1),135,374,t)
    else: cola(im,gsol(),135,330,1.0,math.sin(t*9)*12,'b'); placa(im,'SEGURA!',206,180,t-2.4,AM,PT,26,-5); [cola(im,gente(t,k,[(62,38,32),(30,22,24),(200,150,60)][k],[VM,VD,AZ][k],1,2,k*.3,braco=1),66+k*68,374,.95,-6,'t') for k in range(3)]
    return im
def x7(t):
    im=degrade([(110,200,250),(210,240,255)],0,260); asfalto(im,250,t,0,230)
    for r in range(2):
        for k in range(2): x,y=74+k*122,300+r*0+(-r*58); 
    for k,(x,y) in enumerate(((70,296),(200,296))): cola(im,carro([VD,VM][k],'',0),x,y,1.05,anc='b')
    s=novo(170,64); d=ImageDraw.Draw(s); d.rounded_rectangle((4,4,166,60),6,fill=BR); d.rectangle((4,4,166,20),fill=AZ); d.fontmode='1'; d.text((85-F(13).getlength('RIO GRANDE DO SUL')/2,5),'RIO GRANDE DO SUL',font=F(13),fill=BR); d.text((85-F(32).getlength('BAH 1835')/2,22),'BAH 1835',font=F(32),fill=PT); cola(im,contorno(s,2),135,178,1.3*max(.01,pop(t-1.2)),math.sin(t*3)*2); placa(im,'SÓ GAÚCHO!',135,322,t-3.4,AM,PT,26,-4); [fig(im,b,(44,135,226)[k],378,t*3,k) for k,b in enumerate(GAU(t,2,1))]; return im
def x8(t):
    im=x1(t+9); return im
NARRA=('bola',[(x1,'PRAIA GAÚCHA','OU CATARINENSE?','Praia *gaúcha, ou praia *catarinense? Começou a *briga!'),(x2,'SC COMEÇA','ATACANDO','*Santa *Catarina chega com água *clarinha.'),(x3,'O RS','RESPONDE','O Rio Grande do Sul *responde: aqui tem *areia que não acaba mais!'),(x4,'SC MOSTRA','AS ARMAS','Santa Catarina mostra *morro, *trilha, e *paisagem.'),
(x5,'O GAÚCHO','RETRUCA','O gaúcho *retruca: aqui o *vento já te penteia de *graça!'),(x6,'GUERRA','DE FILA','*Lá, tem fila pra entrar na *ilha. *Aqui, tem fila pra segurar o *guarda-sol.'),(x7,'SÓ TEM','UM DETALHE...','Só que tem um *detalhe: olha a *placa dos carros lá em Santa Catarina. É tudo *gaúcho!'),(x8,'E TU, QUAL','É O TEU TIME?','*Empate técnico. E tu: time *chocolatão, ou time água *clara?')])
