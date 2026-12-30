"""O Rosa sem luz e sem água encanada (NSC; data da luz é 'dizem')."""
from rosa import *
TT=lambda t,b=1,o=2,br=0: gente(t,0,(200,150,60),CI,b,o,0,braco=br,aces=('oculos',))
def cs(t,y=332,luz=0): im=baia(t,1); cola(im,casa((190,170,170),(120,70,90),luz),196,y,1.3,0,'b'); return im
def x1(t):
    im=cs(t); placa(im,'SEM LUZ',84,150,t-1.0,VM,BR,26,-4); placa(im,'SEM ÁGUA',90,204,t-2.6,AZ,BR,22,3); vela(im,70,326,t,34); fig(im,DOR(t,1,1),70,376,t); fig(im,MI(t,1,2),200,376,t,1); return im
def x2(t):
    im=cs(t,332,t>2.0); d=ImageDraw.Draw(im); d.rectangle((60,190,67,330),fill=MR); d.rectangle((38,204,90,210),fill=MR); d.line((90,206,170,250),fill=PT,width=2); placa(im,'1980?',90,150,t-1.7,AM,PT,32,-4); trio(im,t,1,2); return im
def x3(t):
    im=raios((44,60,120),(56,74,140),t,135,220); placa(im,'BANHO GELADO',90,140,t-.5,CI,PT,18,-3); chuveiro(im,226,150,t); [vela(im,40+k*34,250,t,30,k) for k in range(3)] if t>1.4 else 0; cola(im,peixe(t),180,280,.7) if t>2.6 else 0; placa(im,'É HOJE!',76,300,t-4.0,VM,BR,20,-4); trio(im,t,0,2); return im
def x4(t):
    im=baia(t); s=novo(60,80); d=ImageDraw.Draw(s); d.rounded_rectangle((8,18,52,72),6,fill=RO2); d.rectangle((20,6,24,18),fill=PT); d.rectangle((36,6,40,18),fill=PT); d.rectangle((20,6,40,10),fill=PT); s=contorno(s,2); cola(im,TT(t,2,1,1),120,334,1.35,0,'b'); cola(im,s,204,334,1,0,'b'); placa(im,'CHEGUEI!',90,146,t-1.0,AM,PT,24,-4); fig(im,DOR(t,0,1),135,376,t); return im
def x5(t):
    im=raios((90,80,170),(110,100,190),t,135,220)
    for k,(s,x,y,i) in enumerate(((tomada(),60,176,.1),(wifi(CI),206,180,1.3),(arcond(),135,266,2.8))):
        if t>i: cola(im,s,x,y,pop(t-i,.25)); placa(im,'?',x+34,y-26,t-i-.2,VM,BR,22,8)
    fig(im,TT(t,1,2,1),135,376,t*2); return im
def x6(t):
    im=cs(t); placa(im,'DESISTO!',90,160,t-.6,VM,BR,26,-5); cola(im,TT(t,0,2),90+int(t*26),332,1,0,'b'); fig(im,DOR(t,2,1),70,376,t); fig(im,MI(t,2,1),200,376,t,1); return im
def x7(t):
    im=noite(t,A); a=np.array(im).astype(float)*.72; im=Image.fromarray(a.astype('uint8')); r=random.Random(9); 
    for k in range(120): x,y=r.randrange(L),r.randrange(116,330); y2=int(210+math.sin(x/50)*30+(y-220)*.5); f=math.sin(t*3+k)>-.3; ImageDraw.Draw(im).rectangle((x,y if k%2 else y2,x+(k%5==0),(y if k%2 else y2)+(k%5==0)),fill=BR if f else (150,160,220))
    for x,y,rr in ((60,160,5),(200,190,6),(120,250,4),(226,280,4)): estrela_luz(im,x,y,rr,1+math.sin(t*4+x)*.15)
    [fig(im,boneco(p,c,rp,costas=True,longo=l),(44,135,226)[k],376,t*.4,k) for k,(p,c,rp,l) in enumerate(((0,(62,38,32),VM,0),(1,(30,22,24),AM,1),(2,(196,150,80),VD,0)))]; return im
def x8(t):
    im=baia(t,1); placa(im,'1 DIA',70,150,t-.4,BR,PT,24,-4); placa(im,'1 SEMANA',180,196,t-.9,AM,PT,22,3); placa(im,'1 HORA',90,250,t-1.4,VM,BR,24,-3); trio(im,t,1,1); return im
NARRA=('liso',[(x1,'O ROSA','NÃO TINHA LUZ','O *Rosa já foi uma praia *sem *luz! E sem *água encanada também.'),(x2,'A LUZ','CHEGOU QUANDO?','Dizem que a *energia só foi chegar por *1980.=4'),(x3,'COMO','ERA?','Ou seja: banho *gelado, *vela acesa, e o *peixe tinha que ser comido no *dia!'),(x4,'AGORA PÕE','UM TURISTA','Agora coloca um *turista de *hoje lá dentro.'),(x5,'MOÇO,','CADÊ?','Cadê a *tomada? Qual é a senha do *wi-fi? Moço, tem *ar-condicionado?'),(x6,'NÃO DURAVA','NADA','Ele não durava até a *novela!'),(x7,'MAS OLHA','PRA CIMA','Mas olha pra *cima: o céu era *assim.'),(x8,'TU','AGUENTAVA?','E tu, aguentava *quantos dias?')])
