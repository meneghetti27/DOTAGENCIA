"""Humor: ranking do que mais irrita em POA (opinião, sem dado)."""
from pecas import *
def pos(im,n,t): placa(im,f'#{n}',38,148,t-.05,AM,PT,38,-5)
def chuva(im,t,n=60): d=ImageDraw.Draw(im); r=random.Random(5); [d.line((x:=r.randrange(L),(y:=(r.randrange(A)+t*420)%A),x-3,y+11),fill=CI,width=2) for _ in range(n)]
def x1(t):
    im=raios((230,80,50),(246,104,66),t); [placa(im,z,x,y,t-.3-k*.35,c,cc,24,(-1)**k*4) for k,(z,x,y,c,cc) in enumerate((('CHUVA',70,170,CI,PT),('OBRA',204,184,AM,PT),('CALOR',80,230,VM,BR),('ÔNIBUS',200,250,AZ,BR)))]; placa(im,'TOP 5',135,306,t-1.6,PT,AM,42,-3); fig(im,gente(t,0,(62,38,32),VM,1,2),80,376,t*3); fig(im,gente(t,3,(40,26,26),VD,1,2,.5,longo=True),194,376,t*3,1); return im
def x2(t):
    m=t>2.0; im=dia(t,300) if not m else degrade([(80,90,120),(130,140,170)],0,300); cidade(im,300,t); im=calcada(im,300); b=gente(t,0,(62,38,32),(90,120,200),2 if not m else 1,1 if not m else 2); fig(im,b,135,374,t*(1 if not m else 4)); pos(im,5,t)
    if m: chuva(im,t); placa(im,'SÉRIO?!',190,200,t-2.6,VM,BR,30,-5)
    else: sol(im,214,170,t,20); placa(im,'NEM PRECISO',160,240,t-.7,BR,PT,20,3)
    return im
def x3(t):
    im=degrade([(250,140,60),(255,214,120)],0,480); d=ImageDraw.Draw(im); [d.rectangle((x,130,x+1,A),fill=(240,180,110)) for x in range(0,L,30)]; [d.rectangle((0,y,L,y+1),fill=(240,180,110)) for y in range(130,A,30)]; pos(im,4,t); m=t>2.3; s=novo(60,50); e=ImageDraw.Draw(s); e.rectangle((26,2,32,20),fill=(200,206,220)); e.rounded_rectangle((8,18,52,32),6,fill=(200,206,220)); cola(im,contorno(s,2),135,190,1.4); b=gente(t,1,(30,22,24),BR,2 if not m else 1,0 if not m else 2); grande(im,b,135,232,1.3); d=ImageDraw.Draw(im); [d.rectangle((96+k*13,220+((t*1.6+k*.37)%1)*110,99+k*13,230+((t*1.6+k*.37)%1)*110),fill=CI) for k in range(7)]; placa(im,'DE NOVO?!',190,160,t-2.6,VM,BR,24,-4) if m else None; return im
def x4(t):
    im=dia(t,290); cidade(im,290,t); asfalto(im,290,t,0,190); pos(im,3,t); d=ImageDraw.Draw(im); s=novo(220,80); e=ImageDraw.Draw(s); e.rectangle((6,10,214,38),fill=AM); [e.polygon([(x,10),(x+14,10),(x+2,38),(x-12,38)],fill=PT) for x in range(22,214,30)]; [e.rectangle((x,38,x+7,76),fill=(180,184,200)) for x in (24,190)]; cola(im,contorno(s,2),135,298,1.1*max(.01,pop(t-.6))); placa(im,'EM OBRAS',150,206,t-.9,(240,120,40),BR,30,-4); placa(im,'DESDE 1998',170,250,t-2.0,BR,PT,20,3); fig(im,gente(t,2,(150,90,50),(240,130,40),0,0,.5),60,376,t*.5); fig(im,gente(t,0,(62,38,32),VM,1,2),204,376,t*3,1); return im
def x5(t):
    im=dia(t,290); cidade(im,290,t); asfalto(im,290,t,0,190); x=130+max(0,t-1.0)*88; cola(im,onibus(t,AZ,'TCHAU'),x,330,1.0,0,'b'); pos(im,2,t); d=ImageDraw.Draw(im); d.rectangle((26,214,31,372),fill=(90,96,120)); placa(im,'PARADA',46,216,t+1,AZ,BR,15,0); [d.ellipse((x-70-k*16-6,316-k*3-6,x-70-k*16+6,316-k*3+6),fill=(200,200,210)) for k in range(4)] if t>1 else None; b=gente(t,0,(62,38,32),VM,1,2,braco=1); cola(im,b,min(170,40+t*44),374+int(abs(math.sin(t*10))*-6),1,8,'t'); placa(im,'ESPERAAA!',160,180,t-1.6,VM,BR,26,-4); return im
def x6(t):
    im=raios((240,180,50),(250,200,80),t,135,250); cola(im,trofeu(),135,232,1.5+math.sin(t*4)*.04); placa(im,'#1: ???',135,320,t-.6,PT,AM,34,-3); fig(im,gente(t,1,(30,22,24),VD,1,2),66,376,t*3); fig(im,gente(t,0,(210,210,216),(230,90,150),1,2,.5,aces=('oculos',),longo=True),204,376,t*3,1); return im
def x7(t):
    im=raios((24,90,170),(30,104,190),t); s=novo(230,110); d=ImageDraw.Draw(s); d.rounded_rectangle((4,4,226,84),14,fill=BR); d.polygon([(40,82),(66,82),(36,106)],fill=BR); d.fontmode='1'; z='O que mais irrita é'[:int(t*14)]; d.text((18,18),z,font=F(20),fill=PT); d.text((18,46),'_' if int(t*4)%2 else '',font=F(20),fill=VM); cola(im,contorno(s,2),135,216,1.05); cola(im,trofeu(),216,290,.7,math.sin(t*4)*8); placa(im,'COMENTA!',100,304,t-1.2,AM,PT,34,-4); [fig(im,b,(44,135,226)[k],378,t*3,k) for k,b in enumerate(GAU(t,2,1))]; return im
NARRA=('festa',[(x1,'O QUE MAIS','IRRITA EM POA','O *ranking do que mais *irrita em Porto Alegre!'),(x2,'A CHUVA','TRAIÇOEIRA','*Quinto lugar: a *chuva, que só começa quando tu sai *sem guarda-chuva.'),(x3,'O CALOR','ÚMIDO','*Quarto: o calor *úmido. Tu sai do *banho, e já precisa de *outro!'),(x4,'A OBRA','ETERNA','*Terceiro: a *obra que fecha a rua, *justo no teu caminho.'),
(x5,'O ÔNIBUS','QUE FOGE','*Segundo: o *ônibus que vai embora, bem quando tu chega na *parada!'),(x6,'E O','PRIMEIRO?','E o *primeiro lugar? Esse é *contigo!'),(x7,'ESCREVE','AÍ EMBAIXO','*Escreve aí embaixo. O comentário mais *curtido leva o *troféu!')])
