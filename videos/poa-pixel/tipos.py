"""Reel de humor: 5 tipos de gaúcho na virada (sem dado)."""
from kit import *
from virada import fogos, FG
def num(im,n,t): placa(im,str(n),34,140,t-.05,VM,BR,38,-5)
def noite(t,y=340): im=degrade(NOITE,0,y); est(im,t,240); return im
def x1(t):
    im=noite(t,480); fogos(im,t,[(60,170,34,FG[0],.2),(210,190,38,FG[1],.6),(135,150,30,FG[2],1.1)]) if False else None; placa(im,'5',135,200,t-.1,AM,PT,100,-4)
    for k,x in enumerate((36,86,135,184,234)): fig(im,gente(t,k%4,[(62,38,32),(200,150,60),(30,22,24),(190,190,196),(110,60,40)][k],[VM,VD,(238,176,52),BR,AZ][k],2 if int(t*6+k)%2 else 1,1,k*.4,aces=[('boina','lenco'),('oculos',),('chapeu','bigode'),(),('barba',)][k],braco=int(t*4+k)%2,longo=k==3),x,330+k%2*50,t*2,k)
    return im
def x2(t):
    im=degrade([(250,170,110),(255,214,150)],0,350); d=ImageDraw.Draw(im); d.rectangle((0,350,L,A),fill=(150,96,70)); d.rectangle((0,350,L,352),fill=PT); d.rectangle((112,176,262,372),fill=(180,90,66)); [d.rectangle((112,y,262,y+1),fill=(140,64,50)) for y in range(188,372,14)]; d.rectangle((108,172,266,182),fill=(120,60,48)); d.rectangle((128,218,248,330),fill=(40,22,26))
    for k in range(9): h=16+abs(math.sin(t*9+k*1.7))*26; x=132+k*13; d.polygon([(x-7,330),(x,330-h),(x+7,330)],fill=(255,130,40)); d.polygon([(x-4,330),(x,330-h*.55),(x+4,330)],fill=(255,230,120))
    for j in range(2):
        y=242+j*30; d.line((120,y,262,y),fill=(210,214,226),width=2)
        for k in range(5): x=136+k*23; d.rounded_rectangle((x,y-6,x+19,y+6),5,fill=PT); d.rounded_rectangle((x+1,y-5,x+18,y+5),4,fill=(196,70,50)); d.rectangle((x+4,y-3,x+9,y-2),fill=(250,160,120))
    for k in range(4): q=(t*.4+k/4)%1; r=8+q*14; d.ellipse((190+math.sin(q*6+k)*14-r,170-q*60-r,190+math.sin(q*6+k)*14+r,170-q*60+r),fill=(226,214,214))
    num(im,1,t); fig(im,gente(t,0,(62,38,32),BR,2 if int(t*6)%2 else 0,1,aces=('chapeu','bigode','lenco'),braco=1),58,360,t*2); placa(im,'SALSICHÃO Nº 5',176,398,t-3.6,AM,PT,20,-3); placa(im,'15H00',68,196,t-1.9,BR,PT,22,4); return im
def x3(t):
    im=noite(t,480); s=novo(50,130); d=ImageDraw.Draw(s); d.rounded_rectangle((14,4,36,96),11,fill=BR); d.ellipse((4,84,46,126),fill=VM); h=int(ease(t,1.6,2.6)*60); d.rectangle((20,88-h,30,96),fill=VM); [d.rectangle((30,y,36,y+1),fill=PT) for y in range(16,84,10)]; cola(im,contorno(s,2),226,220,1.1)
    b=gente(t,1,(30,22,24),VD,1,2 if t>2 else 1,aces=('boina','lenco','cuia')); grande(im,b,122,184,1.65); d=ImageDraw.Draw(im)
    for k in range(5): q=(t*1.1+k/5)%1; d.rectangle((92+k*15,226+q*60,95+k*15,232+q*60),fill=CI)
    for k in range(3): q=(t*.6+k/3)%1; r=3+q*6; x=176+math.sin(q*7+k)*6; d.ellipse((x-r,300-q*60-r,x+r,300-q*60+r),fill=(226,226,240))
    num(im,2,t); placa(im,'00:00',212,146,t-1.7,PT,VM,26,3); placa(im,'30 °C',62,400,t-2.5,VM,BR,26,-4); placa(im,'UM MATE, VIVENTE?',182,404,t-3.4,BR,PT,17,3); return im
def x4(t):
    im=noite(t,300); asfalto(im,276,t,0,204)
    for r,y in ((0,312),(1,356)): 
        for k in range(3): cola(im,carro([AM,(180,70,140),AZ,(90,150,100),VM,BR][r*3+k],'',0),30+k*112-r*30,y+int(math.sin(t*20+k+r)*.8),.78,anc='b')
    a=ease(t,2.8,3.6); fig(im,gente(t,0,(62,38,32),(255,150,60),2 if a>.5 else 0,1,olhar=(3,-1),braco=int(a>.5)),84+a*24,374,t*2); fig(im,gente(t,3,(30,22,24),(90,120,200),1 if a>.5 else 0,2 if a>.5 else 1,.5,olhar=(-3,-1)),190-a*8,374,t*2,1)
    k=1+int(t*2)%3; 
    for j,(x,y) in enumerate(((70,190),(200,170),(140,214))):
        q=(t*.9+j/3)%1; d=ImageDraw.Draw(im)
        for m in range(12): g=m*math.pi/6; R=q*40; d.rectangle((x+math.cos(g)*R-1,y+math.sin(g)*R-1,x+math.cos(g)*R+2,y+math.sin(g)*R+2),fill=[AM,VM,CI][j])
    num(im,3,t); placa(im,'FREEWAY',206,254,t-2.0,(40,140,80),BR,22,0); placa(im,'FELIZ ANO NOVO!',135,140 if False else 148,t-3.4,AM,PT,18,-4) if t>3.4 else None; return im
def x5(t):
    im=noite(t,300); lua(im,220,150); d=ImageDraw.Draw(im); d.rectangle((0,372,L,A),fill=(226,196,146)); 
    for k in range(4): y=282+k*24; o=t*30+k*40; [d.ellipse(((x*44-o%44)-4,y-7+math.sin(t*3+k)*3,(x*44-o%44)+40,y+20),fill=[(40,90,180),(50,110,200),(60,130,216),(80,150,230)][k]) for x in range(-1,8)]; d.rectangle((0,y+7,L,y+30),fill=[(40,90,180),(50,110,200),(60,130,216),(80,150,230)][k])
    d.rectangle((0,372,L,374),fill=BR); j=abs(math.sin(t*4.2))*54; n=min(7,1+int(t*4.2/math.pi)); b=gente(t,0,(210,210,216),(250,250,250),2,1,aces=('oculos',),longo=True,pernas=True,braco=1); cola(im,b,120,236-j,1.15,anc='t'); num(im,4,t); placa(im,f'{n}ª ONDA',206,216,t-1.6,CI,PT,20,4)
    for k in range(12):
        if t>2.7: q=(t*1.2+k/12)%1; x=40+k*17; y=404+q*60; d=ImageDraw.Draw(im); d.ellipse((x-6,y-6,x+6,y+6),fill=PT); d.ellipse((x-5,y-5,x+5,y+5),fill=(140,70,170)); d.rectangle((x-3,y-3,x-1,y-1),fill=BR)
    placa(im,'LENTILHA NO BOLSO',135,404,t-4.0,BR,PT,18,-3); return im
def x6(t):
    im=raios((250,196,90),(255,210,120),t,135,250); d=ImageDraw.Draw(im); d.rectangle((0,372,L,A),fill=(150,110,90)); d.rectangle((0,372,L,374),fill=PT); u=t>2.55
    if not u:
        grande(im,gente(t,2,(62,38,32),(90,110,190),1,1,braco=1),135,200,1.6); placa(im,'EU? NEM VOU BEBER',150,170,t-.9,BR,PT,18,3)
    else:
        s=novo(230,120); e=ImageDraw.Draw(s); e.rounded_rectangle((6,40,224,92),10,fill=(90,130,120)); e.rounded_rectangle((6,14,224,54),10,fill=(110,156,142)); [e.rectangle((x,92,x+10,112),fill=MR) for x in (20,200)]; cola(im,contorno(s,2),135,372,anc='b')
        b=gente(t,2,(62,38,32),(90,110,190),0,1); b=np.array(b); im2=Image.fromarray(b); a=boneco(2,(62,38,32),(90,110,190),1,1,True); cola(im,a,140,290,1.15,90)
        for k in range(3): q=(t*.6+k/3)%1; cola(im,txt('Z',18+k*6,BR),64+q*20,240-q*50)
        s=novo(80,84); e=ImageDraw.Draw(s); e.rectangle((4,6,76,80),fill=BR); e.rectangle((4,6,76,24),fill=VM); e.fontmode='1'; e.text((40-F(16).getlength('JAN')/2,3),'JAN',font=F(16),fill=BR); e.text((40-F(46).getlength('2')/2,20),'2',font=F(46),fill=PT); cola(im,contorno(s,2),208,180,pop(t-2.7),5)
    num(im,5,t); return im
def x7(t):
    im=noite(t,480)
    for j,(x,y) in enumerate(((60,170),(210,160),(135,230))):
        q=(t*.8+j/3)%1; d=ImageDraw.Draw(im)
        for m in range(16): g=m*math.pi/8; R=q*54; w=3-q*2; d.rectangle((x+math.cos(g)*R-w,y+math.sin(g)*R-w,x+math.cos(g)*R+w,y+math.sin(g)*R+w),fill=[AM,VM,CI][j])
    placa(im,'QUAL É O TEU?',135,280,t-.1,AM,PT,28,-3)
    for k,(p,x) in enumerate(zip(GAU(t,2,1),(40,135,231))): fig(im,p,x,378,t*2.4,k*2)
    return im
NARRA=('festa',[(x1,'TIPOS DE GAÚCHO','NA VIRADA','*Cinco tipos de *gaúcho na *virada!'),
(x2,'O DO','CHURRASCO','*Um: o do *churrasco. Acendeu o fogo às *três da tarde, e já tá no *quinto *salsichão.'),
(x3,'O DO','CHIMARRÃO','*Dois: o do *chimarrão. Meia-noite, *30 *graus, e ele de *cuia na mão!'),
(x4,'O QUE FOI','PRA PRAIA','*Três: o que foi pra *praia. Passou a virada na *freeway, abraçando o *motorista do lado.'),
(x5,'A TIA','DO BRANCO','*Quatro: a tia do *branco. *Sete ondas, *doze uvas, e *lentilha até no bolso!'),
(x6,'O QUE NÃO','IA BEBER','*Cinco: o que jurou que *não ia beber. Esse, a gente só acha no *dia *dois.'),
(x7,'MARCA AÍ O','TEU AMIGO!','*Marca aí o teu *amigo!')])
