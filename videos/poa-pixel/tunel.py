"""Reel: o túnel pra roubar Banrisul e Caixa (2006). Dados: Diário do Nordeste, 2006 e Folha/arquivo; nada de metragem (não confirmada)."""
from kit import *
from ovni import MAPA, PO, prj
TE,TE2=(122,78,54),(98,60,44)
def terra(im,y):
    a=np.array(im); m=YY>=y; a[m]=TE; a[m&(BT>.8)]=TE2; a[(YY>=y)&(YY<y+3)]=PT; im=Image.fromarray(a); d=ImageDraw.Draw(im); r=random.Random(2)
    for k in range(26): x,z=r.randrange(L),r.randrange(y+8,A); w=r.randrange(5,13); d.ellipse((x,z,x+w,z+w*.7),fill=(150,104,74) if k%2 else (80,50,40))
    return im
def lad(t,k,pe=0,b=0,o=1): 
    s=gente(t,pe,(40,30,30),(120,110,60),b,o,k*.7,olhar=(3,0),braco=int(t*5+k)%2); d=ImageDraw.Draw(s); d.rectangle((12,14,64,28),fill=AM); d.rectangle((8,26,68,31),fill=esc_(AM,.8)); d.ellipse((32,14,44,26),fill=BR); return s
def banco(nome,c): return predio(108,120,(214,206,196),nome,luz=(150,200,240),cn=c)
def cofre(t,ab=0):
    s=novo(130,130); d=ImageDraw.Draw(s); d.rounded_rectangle((6,6,124,124),8,fill=(120,128,150)); d.rounded_rectangle((16,16,114,114),6,fill=(160,168,190)); d.ellipse((38,38,92,92),fill=(90,98,120)); a=t*2
    for k in range(4): d.line((65,65,65+math.cos(a+k*1.57)*34,65+math.sin(a+k*1.57)*34),fill=(220,226,240),width=6)
    d.ellipse((56,56,74,74),fill=AM); return contorno(s,2)
def x1(t):
    im=dia(t,196); cola(im,banco('BANCO 1',(30,90,170)),76,238,.95,anc='b'); cola(im,banco('BANCO 2',(40,130,90)),200,238,.95,anc='b'); im=terra(im,238); d=ImageDraw.Draw(im); w=int(ease(t,0,2.6)*190)+60
    d.rounded_rectangle((-20,292,w,440),20,fill=(44,28,30)); 
    for x in range(10,w-10,44): d.rectangle((x,296,x+5,440),fill=MR); d.rectangle((x-6,296,x+11,301),fill=MR)
    for k in range(3): fig(im,lad(t,k,k),w-46-k*66,366,t*2,k)
    r=random.Random(int(t*10)); [d.rectangle((w+r.randrange(-6,16),r.randrange(310,430),w+r.randrange(16,24),r.randrange(430,436)),fill=(170,120,84)) for _ in range(1)]
    placa(im,'TOC TOC TOC',200,268,t-.9,AM,PT,19,-4); return im
def x2(t):
    im=raios((40,60,120),(50,74,140),t,135,240); placa(im,'2006',135,138,t-.1,AM,PT,30,-3)
    cola(im,predio(116,150,(60,120,190),'BANRISUL',luz=(200,230,255),cn=(20,60,130)),72,344,pop(t-2.2),anc='b'); cola(im,predio(116,150,(240,240,240),'CAIXA',luz=(255,190,110),cn=(20,90,160)),200,344,pop(t-2.8),anc='b'); d=ImageDraw.Draw(im); d.rectangle((0,344,L,A),fill=(60,60,90)); d.rectangle((0,344,L,346),fill=PT)
    if t>1.4:
        for x in (72,200): r=28+int(math.sin(t*6)*3); d.ellipse((x-r,266-r,x+r,266+r),outline=VM,width=4); d.line((x-r-8,266,x+r+8,266),fill=VM,width=3); d.line((x,266-r-8,x,266+r+8),fill=VM,width=3)
    fig(im,lad(t,0,0,1),70,378,t*2); fig(im,lad(t,1,2,1),200,378,t*2,1); return im
def x3(t):
    im=raios((24,96,70),(30,116,84),t,135,250); r=random.Random(3)
    for k in range(34):
        x=r.randrange(-10,L); y=(r.randrange(A)+t*r.randrange(60,130))%(A+40)-20; s=novo(34,20); d=ImageDraw.Draw(s); d.rectangle((2,2,31,17),fill=(110,210,140)); d.ellipse((12,5,21,14),fill=(60,150,90)); cola(im,contorno(s,1),x,y,1,int(math.sin(t*4+k)*24))
    n=int(ease(t,.3,1.7)*200); cola(im,txt(f'R$ {n}',54,AM),135,196); placa(im,'MILHÕES',135,244,t-1.5,BR,PT,30,-3); cola(im,cofre(t),135,322,.9); fig(im,lad(t,0,0,2,2),52,378,t*2); fig(im,lad(t,1,3,2,2),218,378,t*2,1); return im
def x4(t):
    im=MAPA.copy(); d=ImageDraw.Draw(im); a,b=prj(-38.5,-3.7),PO; p=ease(t,.6,2.2)
    for k in range(20):
        q=k/19
        if q<=p: x=a[0]+(b[0]-a[0])*q+math.sin(q*3.14)*34; y=a[1]+(b[1]-a[1])*q; d.rectangle((x-2,y-2,x+2,y+2),fill=AM)
    for (x,y),c in ((a,VM),(b,AM)): r=5+int(t*4)%2*2; d.ellipse((x-r-2,y-r-2,x+r+2,y+r+2),fill=PT); d.ellipse((x-r,y-r,x+r,y+r),fill=c)
    placa(im,'FORTALEZA',196,a[1]+24,t-.5,VM,BR,18,4); placa(im,'PORTO ALEGRE',78,b[1]-22,t-1.9,AM,PT,18,-4); fig(im,lad(t,0,2,1),212,378,t*2); return im
def x5(t):
    im=degrade([(10,12,34),(24,26,66)],0,480); est(im,t,240); d=ImageDraw.Draw(im); r=random.Random(3)
    for k,x in enumerate(range(6,L,44)):
        if k%2==0: arv(x+10,366,im,t*.3,(24,60,60))
    for k,x in enumerate((62,135,208)):
        b=pf(t,0,1,(0,3,2)[k],k,(int(math.sin(t*1.6)*4),0)); fig(im,b,x,236+k%2*20,t*.4,k); d=ImageDraw.Draw(im); y=236+k%2*20
        for q in (-9,9): d.ellipse((x+q-9,y+34,x+q+9,y+50),fill=PT); d.ellipse((x+q-5,y+38,x+q+5,y+46),fill=CI)
    d.rectangle((0,352,L,A),fill=(18,44,46)); d.rectangle((0,352,L,354),fill=PT); placa(im,'SHHHH!',135,170,t-.8,BR,PT,24,-4); fig(im,lad(t,0,0,2),135,384,t*2); return im
def x6(t):
    im=degrade([(250,170,110),(255,214,150)],0,320); im=calcada(im,320); s=novo(200,110); d=ImageDraw.Draw(s); d.polygon([(4,106),(60,34),(100,10),(140,36),(196,106)],fill=TE); d.polygon([(60,34),(100,10),(110,50),(70,106),(4,106)],fill=(150,100,70)); cola(im,contorno(s,2),120,326,anc='b'); d=ImageDraw.Draw(im)
    for k in range(6): q=(t*.9+k/6)%1; x=230-q*100; y=330-math.sin(q*3.14)*130-q*70; d.rectangle((x-4,y-4,x+4,y+4),fill=TE); 
    d.ellipse((206,318,262,336),fill=PT); b=pf(t,0,1,0,0,(3,1)); fig(im,b,50,372,t); s=novo(60,60); d=ImageDraw.Draw(s); d.line((38,38,54,54),fill=MR,width=7); d.ellipse((4,4,44,44),fill=(210,240,255,130)); d.ellipse((4,4,44,44),outline=(230,230,240),width=5); cola(im,contorno(s,2),104+int(math.sin(t*3)*12),300); fig(im,pf(t,1,1,3,1,(-3,-2)),214,372,t,1); placa(im,'TERRA DEMAIS...',135,166,t-1.0,BR,PT,20,-4); return im
def x7(t):
    im=terra(Image.new('RGB',(L,A),TE),0); d=ImageDraw.Draw(im); d.rounded_rectangle((-20,150,290,440),24,fill=(36,24,28))
    for x in range(14,L,62): d.rectangle((x,156,x+6,440),fill=MR); d.rectangle((x-8,156,x+14,162),fill=MR)
    cola(im,cofre(t*.2),236,280,.8); q=t>1.35
    if q: a=np.array(im); m=(np.abs(YY-240-(XX-0)*.18)<14+XX*.42); a[m]=np.clip(a[m]*.6+np.array((255,236,150))*.42,0,255); im=Image.fromarray(a.astype('uint8'))
    fig(im,lad(t,0,0,1 if q else 0,2 if q else 1),146,362,t*(3 if q else 1)); fig(im,lad(t,1,2,1 if q else 0,2 if q else 1),214,362,t*(3 if q else 1),1)
    if q: fig(im,pf(t,2,1,3,0,(3,0),1),44,362,t*2); placa(im,'POLÍCIA!',98,206,t-1.4,VM,BR,34,-6)
    return im
def x8(t):
    im=Image.new('RGB',(L,A),(196,200,214)); d=ImageDraw.Draw(im); [d.rectangle((0,y,L,y+1),fill=(150,156,176)) for y in range(130,372,22)]; d.rectangle((0,372,L,A),fill=(90,96,120)); n=int(ease(t,.1,1.2)*26); cola(im,txt(str(max(1,n)),70,VM),135,172)
    for k in range(5): b=lad(t,k,k%4,0,1); e=ImageDraw.Draw(b); e.rectangle((22,84,54,100),fill=BR); e.fontmode='1'; e.text((27,82),f'{k+1:03d}',font=F(12),fill=PT); cola(im,b,28+k*54,216+(k%2)*6,.82,anc='t')
    fig(im,pf(t,2,1,0,0,(0,-2),1),135,376,t); return im
def x9(t):
    im=raios((70,40,96),(86,50,114),t,135,300); a=int(ease(t,.4,1.6)*16); d=ImageDraw.Draw(im); d.rectangle((131,206,139,344),fill=(200,204,220)); d.polygon([(100,350),(170,350),(135,326)],fill=(160,166,190)); s=novo(220,20); e=ImageDraw.Draw(s); e.rectangle((6,6,214,14),fill=AM); cola(im,contorno(s,2),135,210,1,a)
    for sg,tx_,c,sub in ((-1,'1 MI',VM,'CUSTOU'),(1,'ZERO',BR,'RENDEU')): x=135+sg*88; y=250-sg*math.sin(math.radians(a))*90; d.line((x,y-34,x-28,y+16),fill=PT,width=2); d.line((x,y-34,x+28,y+16),fill=PT,width=2); d.rectangle((x-36,y+16,x+36,y+22),fill=PT); cola(im,txt(tx_,30,c),x,y); cola(im,txt(sub,14,BR),x,y+36)
    fig(im,lad(t,0,0,0,1),68,384,t*.4); fig(im,lad(t,1,2,0,1),204,384,t*.4,1); return im
def x10(t):
    im=dia(t,230); cidade(im,262,t); im=calcada(im,262); im2=terra(im,318); im=im2; d=ImageDraw.Draw(im); d.rounded_rectangle((-20,364,290,470),16,fill=(44,28,30)); fig(im,lad(t,0,0,2),80,372,t*2,0,.9); fig(im,lad(t,1,2,2),190,372,t*2,1,.9)
    x=(t*62+40)%330-30; fig(im,gente(t,3,(40,26,26),(230,90,140),1,1,pernas=True,longo=True),x,196,t*2,0,.85); placa(im,'TOC TOC',62,176,t-.8,AM,PT,20,5); return im
NARRA=('misterio',[(x1,'UM TÚNEL','NO CENTRO','Cavaram um *túnel no *Centro de Porto Alegre pra roubar *dois *bancos!'),
(x2,'O ALVO:','OS COFRES','Foi em *2006.=4 O *alvo: os cofres do *Banrisul e da *Caixa.'),(x3,'O PLANO ERA','FICAR RICO','O plano era levar até *200 *milhões de reais!'),
(x4,'GENTE LIGADA','A FORTALEZA','E tinha gente ligada ao roubo do *Banco *Central, em *Fortaleza.'),(x5,'SÓ QUE A PF','JÁ SABIA','Só que a *Polícia *Federal já *sabia de tudo.'),
(x6,'VIGIAVAM','ATÉ A TERRA!','Ela vigiava até a *terra que saía do *buraco!'),(x7,'ANTES DO','COFRE...','E antes de chegarem no *cofre: *polícia!'),(x8,'PRESOS EM','PORTO ALEGRE','*26=3 presos em *Porto *Alegre.'),
(x9,'QUE BELO','NEGÓCIO','O túnel *custou cerca de *1 *milhão, e rendeu *zero.'),(x10,'TU PASSARIA','POR CIMA?','Tu passaria *ali em cima sem *desconfiar?')])
