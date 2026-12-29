"""Humor: a virada em cada bairro (sem dado; piada leve com todos)."""
from kit import *
def noite(t,y=340): im=degrade(NOITE,0,y); est(im,t,240); return im
def fogo(im,t,ps):
    d=ImageDraw.Draw(im)
    for j,(x,y) in enumerate(ps):
        q=(t*.8+j/3)%1
        for m in range(16): g=m*math.pi/8; R=q*46; w=3-q*2; d.rectangle((x+math.cos(g)*R-w,y+math.sin(g)*R-w,x+math.cos(g)*R+w,y+math.sin(g)*R+w),fill=[AM,VM,CI,BR][j%4])
def nome(im,n,t,c=AM,cc=PT): placa(im,n,135,140,t-.05,c,cc,24,-3)
def x1(t):
    im=noite(t,480); fogo(im,t,[(50,170),(220,160),(135,190)]); cidade(im,350,t,((70,60,120),(90,70,130),(60,70,130))); d=ImageDraw.Draw(im); d.rectangle((0,350,L,A),fill=(50,44,90)); d.rectangle((0,350,L,352),fill=PT); placa(im,'00:00',135,236,t-.2,PT,VM,44,-3)
    for k,(p,x) in enumerate(zip(GAU(t,2,1),(40,135,231))): fig(im,p,x,376,t*2,k*2)
    return im
def x2(t):
    im=noite(t); fogo(im,t,[(40,196),(236,190)]); d=ImageDraw.Draw(im); [d.rectangle((x,216,x+30,372),fill=c) for x,c in ((0,(150,150,176)),(240,(150,150,176)))]; d.rectangle((0,340,L,A),fill=(200,190,206)); d.rectangle((0,340,L,342),fill=PT); [d.line((x,300,x,340),fill=BR,width=2) for x in range(0,L,14)]; d.rectangle((0,298,L,302),fill=BR)
    s=novo(50,120); e=ImageDraw.Draw(s); e.rectangle((18,6,32,40),fill=AM); e.rounded_rectangle((8,36,42,114),8,fill=(30,96,66)); e.rectangle((10,62,40,90),fill=BR); cola(im,contorno(s,2),135,250+int(math.sin(t*12)*(t<1.4)*3),1.1,8)
    if t>1.4:
        d=ImageDraw.Draw(im); r=random.Random(3)
        for k in range(22): q=(t*1.3+k/22)%1; x=146+(k-8)*q*8; y=186-q*34+q*q*80; d.ellipse((x-2,y-2,x+2,y+2),fill=BR)
    fig(im,gente(t,0,(200,150,60),(244,236,218),1,1,aces=('oculos',),braco=1),58,362,t); fig(im,gente(t,2,(60,40,34),(244,236,218),1,1,.4,longo=True),212,362,t,1); nome(im,'MOINHOS DE VENTO',t); return im
def x3(t):
    im=noite(t,300); cidade(im,300,t,((130,60,110),(90,60,130),(60,80,140)),(255,120,190)); im=calcada(im,300); nome(im,'CIDADE BAIXA',t,(230,70,150),BR); d=ImageDraw.Draw(im); d.rectangle((92,322,178,330),fill=VM); d.rectangle((132,330,138,372),fill=PT)
    for x in (112,136,160): s=novo(24,56); e=ImageDraw.Draw(s); e.rectangle((9,4,15,18),fill=(140,80,40)); e.rounded_rectangle((5,16,19,52),3,fill=(140,80,40)); e.rectangle((5,28,19,40),fill=AM); cola(im,contorno(s,2),x,324,1,0,'b')
    for k,x in enumerate((34,86,184,236)): fig(im,gente(t,k,[(230,70,150),(30,22,24),(60,160,200),(62,38,32)][k],[PT,AM,VD,(150,90,200)][k],2 if int(t*6+k)%2 else 1,1,k*.4,longo=k%2==0,braco=int(t*4+k)%2),x,378+k%2*8,t*2.4,k)
    placa(im,'TU CONHECE O DONO?',82,196,t-2.0,BR,PT,15,4); placa(im,'NEM EU!',214,232,t-2.8,AM,PT,20,-5); return im
def x4(t):
    im=noite(t,300); fogo(im,t,[(40,190),(230,186)]); d=ImageDraw.Draw(im)
    for k,x in enumerate((36,106,170,240)): cola(im,predio(72,66+k%2*14,((230,120,90),(110,180,160),(240,190,90),(130,130,210))[k],luz=(255,226,130),seed=k),x,302,anc='b')
    asfalto(im,300,t,0,180); [d.line((0,218+j*2,L,218+j*2),fill=PT) for j in range(1)]; [d.polygon([(x,219),(x+12,219),(x+6,230)],fill=[VM,AM,CI,VD,BR][x//14%5]) for x in range(0,L,14)]
    r=random.Random(5)
    for k in range(9): x=18+k*30; b=gente(t,(k*2+1)%4,[(30,22,24),(62,38,32),(90,56,40)][k%3],[AM,VM,VD,(150,90,200),AZ][k%5],2,1,k*.3,braco=int(t*5+k)%2,longo=k%3==0); cola(im,b,x,312-int(abs(math.sin(t*6+k))*7),.62,anc='t')
    for k,x in enumerate((52,135,218)):
        b=gente(t,(3,1,2)[k],(30,22,24),BR,2 if int(t*7+k)%2 else 1,1,k*.4,braco=int(t*8+k)%2); fig(im,b,x,390,t*3,k); s=novo(60,40); e=ImageDraw.Draw(s)
        if k==0: e.ellipse((4,4,44,34),fill=(230,200,150)); e.ellipse((9,8,39,30),fill=BR)
        elif k==1: e.ellipse((2,6,28,34),fill=(190,110,50)); e.rectangle((26,17,58,23),fill=(110,60,40)); e.ellipse((10,14,20,26),fill=PT)
        else: e.rectangle((8,4,40,34),fill=(200,206,220)); e.rectangle((8,4,40,8),fill=AM)
        cola(im,contorno(s,2),x,462,1,int(math.sin(t*9+k)*6))
    nome(im,'RESTINGA',t,VD,BR); placa(im,'CHEGA MAIS, VIZINHO!',135,188,t-2.0,BR,PT,17,3); return im
def x5(t):
    im=Image.new('RGB',(L,A),(120,74,70)); d=ImageDraw.Draw(im); d.rectangle((0,346,L,A),fill=(150,100,70)); d.rectangle((0,346,L,348),fill=PT); d.rectangle((14,170,116,300),fill=(80,48,44)); r=random.Random(2)
    for y in (204,246,290):
        x=18
        while x<106: w=r.randrange(6,11); h=r.randrange(20,32); d.rectangle((x,y-h,x+w,y),fill=[AM,VM,CI,VD,BR,(180,70,140)][r.randrange(6)]); x+=w+1
        d.rectangle((14,y,116,y+3),fill=PT)
    d.rectangle((140,286,256,330),fill=(90,56,44)); s=novo(100,100); e=ImageDraw.Draw(s); e.ellipse((4,4,96,96),fill=PT); [e.ellipse((q,q,100-q,100-q),outline=(60,60,80)) for q in (14,22,30)]; e.ellipse((34,34,66,66),fill=VM); e.ellipse((47,47,53,53),fill=BR); e.polygon([(50,50),(84,30),(88,40)],fill=(70,70,96)); cola(im,s,198,232,1.05,int(-t*120))
    d=ImageDraw.Draw(im); d.line((250,190,214,240),fill=BR,width=3); fig(im,gente(t,1,(62,38,32),(96,130,110),1,1,aces=('oculos','barba','cuia'),olhar=(3,1)),60,366,t); cola(im,cachorro(t),200,430,1.15); placa(im,'VEM, QUINTANA!',196,310,t-2.6,BR,PT,18,-4); nome(im,'BOM FIM',t,(150,90,200),BR); return im
def x6(t):
    im=noite(t,300); lua(im,226,180); im=grama(im,300) or im; arv(24,310,im,t); d=ImageDraw.Draw(im); d.rectangle((96,252,190,268),fill=(60,62,80)); d.rectangle((100,268,106,340),fill=PT); d.rectangle((180,268,186,340),fill=PT); d.rectangle((92,246,194,252),fill=(190,196,214))
    for k in range(5): d.rounded_rectangle((100+k*18,236,114+k*18,247),4,fill=(170,64,46)); h=6+abs(math.sin(t*9+k))*8; d.polygon([(100+k*18,266),(107+k*18,266-h),(114+k*18,266)],fill=(255,140,40))
    for k in range(3): q=(t*.4+k/3)%1; r=6+q*12; x=143+math.sin(q*6+k)*12; d.ellipse((x-r,226-q*60-r,x+r,226-q*60+r),fill=(200,196,216))
    fig(im,gente(t,0,(62,38,32),VM,2 if t>2.2 else 1,2 if t>2.2 else 1,aces=('chapeu','bigode'),olhar=(3,-2),braco=int(t*9)%2),56,368,t*2); s=novo(120,110); e=ImageDraw.Draw(s); w=int(t*30)%2*12; e.ellipse((34,8+w,66,44),fill=(210,236,255)); e.ellipse((60,8+w,92,44),fill=(210,236,255)); e.ellipse((36,36,92,72),fill=(96,84,110)); [e.rectangle((x,40,x+5,69),fill=(150,136,160)) for x in (52,66,80)]; e.ellipse((12,34,44,64),fill=(96,84,110)); e.ellipse((16,38,28,52),fill=BR); e.ellipse((19,42,25,49),fill=PT); e.line((14,58,2,86),fill=PT,width=3); [e.line((x,68,x+8,100),fill=PT,width=2) for x in (48,62,76)]; e.polygon([(24,34),(40,34),(30,14)],fill=VM)
    p=ease(t,1.6,2.4); cola(im,contorno(s,2),330-p*124+math.sin(t*7)*5,412+math.sin(t*9)*6,1); placa(im,'TEM VAGA?',206,300,t-2.6,BR,PT,20,-5); nome(im,'ZONA SUL',t,AZ,BR); return im
def x7(t):
    im=noite(t,480); s=predio(150,240,(170,120,110),seed=7); cola(im,s,100,372,anc='b'); cola(im,predio(110,180,(110,110,160),seed=4),226,372,anc='b'); d=ImageDraw.Draw(im); d.rectangle((0,372,L,A),fill=(50,44,80)); d.rectangle((0,372,L,374),fill=PT); d.rectangle((52,196,128,244),fill=(255,226,130)); b=gente(t,2,(62,38,32),VM,2,1,braco=1); cola(im,b,90,184,.62,anc='t'); d=ImageDraw.Draw(im); d.rectangle((46,234,134,240),fill=PT); [d.line((x,238,x,258),fill=PT,width=2) for x in range(48,134,9)]
    p=max(0,min(1,(t-2.0)/.8)); 
    if t>2.0 and p<1: d.line((118,220,118+p*90,220-p*46),fill=AM,width=3); d.ellipse((114+p*90,170+46-p*46,122+p*90,178+46-p*46),fill=BR)
    if p>=1: fogo(im,t,[(208,178),(180,200),(236,196)])
    placa(im,'23:57',206,232,t-.4,PT,VM,30,4); fig(im,gente(t,0,(200,200,206),(110,80,180),0 if p<1 else 2,2,longo=True,olhar=(0,-4)),64,386,t); fig(im,gente(t,3,(30,22,24),VD,0,2,.5,olhar=(0,-4)),200,386,t,1); placa(im,'AINDA NÃO, BETO!',150,280,t-2.9,BR,PT,19,-4); nome(im,'CENTRO',t,VM,BR); return im
def x8(t):
    im=raios((66,54,150),(86,70,176),t,135,240)
    for k,(n,x,y) in enumerate((('SARANDI?',66,150),('PARTENON?',198,168),('IPANEMA?',72,204),('LOMBA?',206,220),('MENINO DEUS?',98,258),('GLÓRIA?',214,276),('CRISTAL?',60,308))): placa(im,n,x,y,t-.1-k*.16,[AM,BR,CI,VM,VD][k%5],BR if k%5>2 else PT,17,(-1)**k*4)
    for k,(p,x) in enumerate(zip(GAU(t,2,1),(40,135,231))): fig(im,p,x,376,t*2.2,k*2)
    return im
NARRA=('festa',[(x1,'A VIRADA EM','CADA BAIRRO','Como é a *meia-noite em cada *bairro de *Porto *Alegre!'),(x2,'TODO MUNDO','DE LINHO','*Moinhos de *Vento: *espumante gelado, e todo mundo de *linho.'),
(x3,'DE QUEM É','ESSA FESTA?','*Cidade *Baixa: *litrão na calçada, e ninguém sabe de *quem é a festa.'),(x4,'A RUA TODA','CONVIDADA','*Restinga: *pagode no talo, e a rua *inteira convidada!'),
(x5,'MATE, VINIL','E CACHORRO','*Bom *Fim: *mate, *vinil, e o cachorro com nome de *escritor.'),(x6,'CHURRASCO','E MOSQUITO','*Zona *Sul: *churrasco no pátio, e *mosquito de penetra!'),
(x7,'SEMPRE TEM','UM APRESSADO','E no *Centro, tem sempre um vizinho que solta o *foguete *antes da hora!'),(x8,'FALTOU O','TEU BAIRRO?','Faltou o teu *bairro? *Conta aí como é!')])
