"""Reel: o Viaduto Otávio Rocha e o 'morrinho' cortado pra abrir a Borges. Prefeitura (2026) e Jornal do Comércio (2026)."""
from kit import *
TR,TR2=(150,100,66),(122,78,54); PD,PD2=(214,196,168),(176,156,132)
def corta(im,y0,ab=0,esq=True):
    """Morro com vão aberto de largura ab no meio."""
    a=np.array(im); topo=y0+((XX-135)/120.)**2*70; m=YY>topo; a[m]=TR; a[m&(BT>.8)]=TR2; a[m&(YY<topo+8)]=(84,170,90); a[m&(YY<topo+2)]=PT
    if ab: v=(np.abs(XX-135)<ab/2+4)&m; a[v]=PT; v=(np.abs(XX-135)<ab/2)&m; c=np.array(degrade([(150,210,246),(226,240,250)],0,372)); a[v]=c[v]
    return Image.fromarray(a)
def viad(t,esc=0,gx=1):
    s=novo(280,190); d=ImageDraw.Draw(s); d.rectangle((4,34,275,186),fill=PD); d.rectangle((4,34,275,44),fill=esc_(PD,1.12)); d.rectangle((4,56,275,60),fill=PD2)
    for x in range(8,272,14): d.rectangle((x,20,x+6,34),fill=PD); d.rectangle((x+4,20,x+6,34),fill=PD2)
    d.rectangle((4,16,275,21),fill=PD)
    d.ellipse((74,66,206,200),fill=PD2); d.rectangle((74,132,206,186),fill=PD2); d.ellipse((82,74,198,200),fill=(0,0,0,0)); d.rectangle((82,134,198,187),fill=(0,0,0,0))
    for x0,sg in ((10,1),(270,-1)):
        for k in range(8): x=x0+sg*k*7; d.rectangle((min(x,x+sg*7),176-k*13,max(x,x+sg*7),186),fill=(196,176,150) if k%2 else (226,210,184))
    for x in (66,214): d.rectangle((x-2,2,x+1,20),fill=PT); d.ellipse((x-6,-2,x+5,9),fill=AM)
    return contorno(s,2)
def bonde(t):
    s=novo(120,76); d=ImageDraw.Draw(s); d.rectangle((8,14,110,60),fill=(236,190,60)); d.rectangle((8,42,110,46),fill=VM); d.rectangle((4,8,114,15),fill=(120,60,50)); [d.rectangle((x,20,x+15,38),fill=(160,226,250)) for x in range(14,100,20)]; [d.ellipse((x-8,54,x+8,70),fill=PT) for x in (32,86)]; return contorno(s,2)
def cena_v(t,velho=0,y=360):
    im=dia(t,y); cidade(im,y-60,t,((180,150,150),(150,160,190),(206,180,140)),(150,220,250)); asfalto(im,y-4,t,0,130,(120,104,96) if velho else (74,76,100)); return im
def x1(t):
    im=dia(t,480); p=ease(t,.9,1.5); im=corta(im,210,int(p*84)); d=ImageDraw.Draw(im); d.rectangle((0,372,L,A),fill=(84,84,110)); y=130+min(1,max(0,(t-.6)/.4))*150 if t<1.05 else 300; s=novo(70,190); e=ImageDraw.Draw(s); e.rectangle((28,4,40,66),fill=MR); e.polygon([(8,64),(60,64),(60,150),(34,176),(8,150)],fill=(206,214,232)); e.rectangle((8,64,18,150),fill=BR)
    if t<1.5: cola(im,contorno(s,2),135,y-20)
    placa(im,'NHAC!',206,190,t-1.1,AM,PT,34,-6); fig(im,gente(t,0,(62,38,32),VM,1,2,olhar=(2,-5)),50,380,t*2); fig(im,gente(t,2,(58,38,32),VD,1,2,.5,olhar=(-2,-5),aces=('chapeu',)),220,380,t*2,1); return im
def x2(t):
    im=dia(t,480); im=corta(im,200); d=ImageDraw.Draw(im); d.rectangle((0,384,L,A),fill=(150,130,110)); cara=novo(90,50); e=ImageDraw.Draw(cara); [e.rectangle((x,4,x+18,24),fill=BR) for x in (10,58)]; [e.rectangle((x+6+int(math.sin(t*2)*4),10,x+12+int(math.sin(t*2)*4),18),fill=PT) for x in (10,58)]; e.rectangle((26,36,60,41),fill=(80,40,34)); cola(im,contorno(cara,2),135,266); placa(im,'OI.',214,196,t-1.8,BR,PT,28,-5); placa(im,'O MORRINHO',70,176,t-1.2,AM,PT,20,4); fig(im,gente(t,0,(62,38,32),(90,100,150),0,1,olhar=(2,-5),aces=('chapeu',)),64,382,t); fig(im,gente(t,1,(30,22,24),(170,70,90),0,1,.5,olhar=(-2,-5),longo=True),206,382,t,1); return im
def x3(t):
    im=dia(t,480); im=corta(im,220); d=ImageDraw.Draw(im); d.rectangle((0,384,L,A),fill=(150,130,110)); placa(im,'CENTRO',50,180,t-.2,AM,PT,22,4); placa(im,'ZONA SUL',214,158,t-.8,CI,PT,20,-4); placa(im,'ZONA LESTE',206,198,t-1.6,VM,BR,18,4)
    for k,x in enumerate((130,180,230)): fig(im,gente(t,k,[(62,38,32),(30,22,24),(150,90,50)][k],[VD,(150,90,200),AZ][k],0,1,k,olhar=(-3,-2),longo=k==1),x,382,t,k,.9)
    fig(im,gente(t,3,(40,26,26),(230,120,40),1,1,olhar=(3,-2),braco=1),36,382,t*2,1,.9); return im
def x4(t):
    im=dia(t,480); im=corta(im,220,int(20+ease(t,.6,3.4)*110)); asfalto(im,372,t,0,A-372); placa(im,'CRAC!',60,170,t-1.0,VM,BR,30,6); placa(im,'BORGES DE MEDEIROS',135,416,t-2.6,AZ,BR,20,-2); r=random.Random(int(t*12))
    if t>.6:
        d=ImageDraw.Draw(im); [d.rectangle((x,y,x+5,y+5),fill=TR2) for x,y in ((r.randrange(70,200),r.randrange(230,370)) for _ in range(12))]
    fig(im,gente(t,3,(40,26,26),(230,120,40),2,1,braco=int(t*6)%2,pernas=True),135,284,t*3,0,.72); return im
def x5(t):
    im=dia(t,480); im=corta(im,190,130); asfalto(im,372,t,0,A-372); q=t>1.2
    if q: cola(im,viad(t),135,376,pop(t-1.2,.3)*1.0,anc='b'); placa(im,'TCHARAM!',135,416,t-1.4,AM,PT,30,-3); fig(im,gente(t,0,(62,38,32),VM,2,1,pernas=True),135,142,t*3,0,.55)
    else: fig(im,gente(t,0,(62,38,32),VM,1,2,pernas=True,olhar=(3,4)),54,122,t*2,0,.75); placa(im,'E AGORA?',196,150,t-.4,BR,PT,22,-5)
    return im
def x6(t):
    im=cena_v(t,1); cola(im,viad(t),135,360,1.02,anc='b'); x=-60+t*70; cola(im,bonde(t),x,420); a=np.array(im).astype(float); g=a.mean(2,keepdims=True); im=Image.fromarray(np.clip(a*.6+g*np.array((1.08,.96,.76))*.4,0,255).astype('uint8')); placa(im,'1932',135,150,t-.9,AM,PT,44,-4); return im
def x7(t):
    im=cena_v(t); cola(im,viad(t),135,360,1.02,anc='b'); d=ImageDraw.Draw(im); p=ease(t,.6,3.6); w=int((1-p)*L)
    for x in range(L-w,L,36): d.line((x,170,x,356),fill=MR,width=3)
    for y in range(180,356,34): d.line((L-w,y,L,y),fill=MR,width=3) if w>4 else None
    placa(im,'2026',52,146,t-.2,AM,PT,28,4); placa(im,'QUASE R$ 19 MI',176,140,t-1.6,VM,BR,22,-3)
    for k,x in enumerate((60,206)): b=gente(t,k*2,(40,26,26),(230,120,40),1,1,k,braco=int(t*4+k)%2); e=ImageDraw.Draw(b); e.rectangle((12,12,64,26),fill=AM); e.rectangle((8,25,68,30),fill=esc_(AM,.8)); fig(im,b,x,382,t*2,k)
    return im
def x8(t):
    im=Image.new('RGB',(L,A),(60,64,92)); d=ImageDraw.Draw(im); [d.rectangle((x+(y//20%2)*18,y,x+32+(y//20%2)*18,y+16),fill=PD if False else (150,136,120)) for y in range(110,A,20) for x in range(-18,L,36)]
    for k in range(12): y=440-k*22; d.rectangle((70+k*4,y,200-k*4,y+20),fill=(226,210,184) if k%2 else (196,176,150)); d.rectangle((70+k*4,y,200-k*4,y+1),fill=PT)
    d.rectangle((112,150,158,198),fill=(200,236,255)); q=t>1.9; p=ease(t,1.9,2.6)
    for sg in (-1,1): x=135+sg*(34+p*70); d.rectangle((x-32,220,x+32,A),fill=(110,60,50)); d.rectangle((x-26,232,x+26,A),fill=(140,80,62)); d.ellipse((x-sg*22-4,340,x-sg*22+4,348),fill=AM)
    if not q: cola(im,txt('FECHADO',24,VM),135,270); placa(im,'DESDE OS ANOS 80',135,410,t-.6,BR,PT,20,-3)
    else: placa(im,'ABRIU!',135,176,t-2.1,VD,BR,36,-4); fig(im,gente(t,3,(40,26,26),(230,90,140),2,2,longo=True,braco=1),135,380,t*3)
    return im
def x9(t):
    im=cena_v(t); cola(im,viad(t),135,360,1.02,anc='b'); fig(im,gente(t,0,(62,38,32),VM,2,1,braco=1),84,120,t*3,0,.62); cola(im,onibus(t,(40,150,110),'CENTRO'),(t*50)%420-80,404,.8); placa(im,'EM CIMA!',190,146,t-.4,AM,PT,22,-4); placa(im,'EMBAIXO!',135,452,t-1.2,CI,PT,22,3); return im
NARRA=('liso',[(x1,'CORTARAM','UM MORRO!','*Cortaram um *morro no meio de Porto Alegre!'),(x2,'TINHA UM','MORRINHO...','O Centro tinha um problema: um *morrinho no *caminho.'),(x3,'DO OUTRO','LADO','Quem vinha da *Zona *Sul e da *Zona *Leste ficava do outro *lado.'),
(x4,'A SOLUÇÃO?','RASGAR!','A solução? *Rasgar o morro, e abrir a *Borges de *Medeiros!'),(x5,'E A RUA','LÁ DE CIMA?','E a rua lá de *cima? Ganhou um *viaduto.'),(x6,'VIADUTO','OTÁVIO ROCHA','O *Otávio *Rocha ficou pronto em *1932.=6'),
(x7,'PASSOU POR','REFORMA','Este ano, terminou uma *reforma de quase *19 *milhões de reais.'),(x8,'E ABRIRAM','AS ESCADAS','E abriram as *escadarias que estavam *fechadas desde os anos *80!'),(x9,'TU JÁ','SUBIU?','Tu já *subiu, ou só passou por *baixo?')])
