"""Reel: o táxi que entrou no Plaza São Rafael (1994). Dados: Jornal do Comércio, 8/4/2025. Tom sério: teve morte."""
from kit import *
def fachada(im,t,quebra=0):
    d=ImageDraw.Draw(im); d.rectangle((14,120,256,360),fill=(196,176,150)); d.rectangle((14,120,256,124),fill=(236,220,196)); d.rectangle((248,120,256,360),fill=(150,130,112))
    for y in (166,192,218):
        for x in range(26,240,26): d.rectangle((x,y,x+16,y+16),fill=(90,130,180)); d.rectangle((x,y,x+16,y+2),fill=(130,176,220))
    d.rectangle((40,132,230,156),fill=(60,40,50)); d.fontmode='1'; f=F(20); d.text((135-f.getlength('HOTEL PLAZA')/2,131),'HOTEL PLAZA',font=f,fill=AM)
    d.rectangle((58,254,212,360),fill=(60,40,50)); d.rectangle((64,260,206,360),fill=(255,226,160) if quebra else (150,220,250))
    if not quebra: [d.line((x,260,x,360),fill=(60,40,50),width=3) for x in (99,135,171)]; [d.line((x,272,x+20,300),fill=BR,width=2) for x in (70,106,142,178)]
def x1(t):
    im=degrade([(40,60,150),(90,120,200),(180,190,230)],0,300); q=t>.75; fachada(im,t,q); im=calcada(im,360); p=ease(t,.1,.8)
    if t<.8: cola(im,carro(VI,'taxi',t,0),-70+190*p,372-10*p,1.1,8*math.sin(p*3.1),anc='b')
    else: cola(im,carro(VI,'taxi',0,0),135+int(math.sin(t*40)*4*max(0,1.6-t)),352,1.15,-7,anc='b')
    if q:
        r=random.Random(4); d=ImageDraw.Draw(im); u=t-.75
        for k in range(40):
            a=r.random()*6.28; v=r.randrange(60,210); x=135+math.cos(a)*v*u; y=min(400,300+math.sin(a)*v*u*.8+90*u*u); w=r.randrange(3,9); d.polygon([(x,y),(x+w,y+2),(x+w//2,y+w)],fill=[BR,(150,220,250),(200,240,255)][k%3])
        placa(im,'CRASH!',206,236,u,AM,PT,28,-8)
    for k,(x,f) in enumerate(((36,0),(236,1))): fig(im,gente(t,k+1,(30,22,24),[VD,(230,150,60)][k],1,2,f,olhar=(3-6*k,-2)),x,374,t*2,f)
    return im
def x2(t):
    im=degrade([(30,28,60),(70,50,90),(150,80,90)],0,340); est(im,t,200); d=ImageDraw.Draw(im); k=int(t*5)%2
    if k: a=np.array(im); m=(np.abs(np.arctan2(YY-190,XX-216)-math.pi*.5-math.sin(t*2)*1.2)<.22)&(YY>190); a[m]=np.clip(a[m]*1.4+30,0,255); im=Image.fromarray(a.astype('uint8')); d=ImageDraw.Draw(im)
    d.rectangle((0,236,L,372),fill=(130,126,140)); d.rectangle((0,236,L,240),fill=(180,176,190))
    for y in range(256,372,18): d.line((0,y,L,y),fill=(104,100,116)); [d.line((x+(y//18%2)*14,y,x+(y//18%2)*14,y+18),fill=(104,100,116)) for x in range(0,L,28)]
    for x in range(0,L,12): d.line((x,236,x+8,224),fill=(210,210,220)); d.line((x+8,236,x,224),fill=(210,210,220))
    d.rectangle((92,262,178,372),fill=(60,58,74)); [d.rectangle((x,262,x+4,372),fill=(24,22,34)) for x in range(98,178,12)]
    d.rectangle((196,190,238,372),fill=(104,100,116)); d.rectangle((188,164,246,196),fill=(80,76,96)); d.rectangle((194,170,240,188),fill=(255,226,130)); d.rectangle((210,154,224,164),fill=VM if k else (120,20,30))
    d.rectangle((0,372,L,A),fill=(60,54,78)); placa(im,'PRESÍDIO CENTRAL',104,212,t-.9,BR,PT,18,0); placa(im,'JULHO DE 94',74,148,t-.1,AM,PT,20,-5)
    for k,x in enumerate((56,214)): fig(im,pm(t,1,2,k,k,(3-6*k,-2)),x,382,t*2,k)
    return im
def x3(t):
    im=degrade([(26,24,52),(54,40,80)],0,480); d=ImageDraw.Draw(im); n=int(ease(t,.05,1.0)*27)
    for i in range(27):
        x,y=34+i%9*25,232+i//9*42; c=(200,190,220) if i<n else (58,50,84); d.ellipse((x-7,y-14,x+7,y),fill=c); d.rounded_rectangle((x-10,y+1,x+10,y+18),4,fill=c)
    cola(im,txt(str(max(1,n)),64,AM),135,170); return im
def x4(t):
    im=dia(t,270); cidade(im,276,t); asfalto(im,276,t,260,204); d=ImageDraw.Draw(im)
    for k,(x,y,c) in enumerate(((212,304,(90,96,120)),(140,320,(40,90,80)),(70,304,(120,60,60)))): cola(im,carro(c,'',t),x+int(math.sin(t*5+k)*5),y+int(math.sin(t*22+k)*1.5),.62,anc='b')
    for k,(x,y) in enumerate(((66,452),(200,438))): cola(im,carro(BR,'policia',t+k*.1),x+int(math.sin(t*4+k)*8),y+int(math.sin(t*20+k)*1.5),.95,anc='b')
    placa(im,'3 CARROS',60,150,t-.9,BR,PT,20,4); placa(im,'UÓÓÓÓ!',206,176,t-1.6,VM,BR,24,-7); return im
def x5(t):
    im=degrade([(70,60,140),(170,100,160),(240,150,130)],0,270); cidade(im,276,t,((90,70,130),(120,80,140))); asfalto(im,276,t,220 if t<2.9 else 0,204)
    p=ease(t,1.7,2.4); cola(im,carro(AZ,'tv',t),135-260*p,322,1.25,anc='b'); cola(im,carro(VI,'taxi',t,0),400-265*p,446,1.2,anc='b')
    placa(im,'1º: CARRO DE TV',98,160,t-.9,BR,PT,18,3); placa(im,'2º: UM TÁXI',190,196,t-2.0,AM,PT,20,-4); return im
def x6(t):
    im=raios((110,34,44),(142,46,52),t,135,260); s=novo(270,250); d=ImageDraw.Draw(s); d.rounded_rectangle((10,20,260,250),26,fill=VI); d.rounded_rectangle((26,36,244,170),18,fill=(130,190,226)); d.rectangle((0,170,270,250),fill=esc_(VI,.7)); cola(im,contorno(s,2),135,262)
    k=int(math.sin(t*30)*1.5); grande(im,gente(t,0,(120,110,104),(236,226,200),1,2,olhar=(0,-1),aces=('bigode',)),135+k,166,1.7); d=ImageDraw.Draw(im)
    d.arc((84,322,186,424),0,360,fill=PT,width=11); d.arc((87,325,183,421),0,360,fill=(80,80,104),width=5); d.rectangle((0,392,L,A),fill=(70,30,34)); d.rectangle((0,392,L,395),fill=PT)
    for j in range(3): y=(t*70+j*40)%90; d.ellipse((88+j*44,186+y*.5,93+j*44,194+y*.5),fill=CI)
    placa(im,'PLAZA SÃO RAFAEL',135,420,t-1.9,AM,PT,22,-3); placa(im,'O TAXISTA',62,140,t-.5,BR,PT,18,5); return im
def x7(t):
    im=Image.new('RGB',(L,A),(236,220,190)); d=ImageDraw.Draw(im); [d.rectangle((x,0,x+14,372),fill=(228,208,174)) for x in range(0,L,28)]; d.rectangle((0,330,L,A),fill=(150,60,70)); d.rectangle((0,330,L,333),fill=PT)
    s=novo(230,86); e=ImageDraw.Draw(s); e.rectangle((4,4,226,82),fill=(50,110,100)); e.fontmode='1'
    for i,(q,f) in enumerate((('CONGRESSO DE',22),('PSIQUIATRIA',30))): e.text((115-F(f).getlength(q)/2,6+i*28),q,font=F(f),fill=[BR,AM][i])
    cola(im,contorno(s,2),135,180); u=t>1.0
    for k,x in enumerate((46,135,224)): b=gente(t,k,[(190,190,200),(40,26,26),(120,84,50)][k],(240,244,250),1 if u else 0,2 if u else 1,k*.6,aces=(('barba',) if k==0 else ()),olhar=(0,-2),longo=k==1); fig(im,b,x,374-(6 if u else 0),t*2,k)
    cola(im,carro(VI,'taxi',0,0),135+int(math.sin(t*36)*2),334,.8,-5,anc='b'); placa(im,'?!',214,254,t-1.0,VM,BR,30,8); return im
def x8(t):
    im=degrade([(14,16,46),(30,30,80),(70,50,110)],0,480); est(im,t,220); cola(im,predio(118,196,(150,136,124),'PLAZA',seed=6,cn=(110,40,50)),135,352,anc='b'); d=ImageDraw.Draw(im); d.rectangle((0,350,L,A),fill=(44,42,70))
    a=np.array(im).astype(float); k=int(t*4)%2; m=np.hypot(XX-40,YY-340)<110; a[m]+=np.array((60,0,0) if k else (0,14,70)); m=np.hypot(XX-230,YY-340)<110; a[m]+=np.array((0,14,70) if k else (60,0,0)); im=Image.fromarray(np.clip(a,0,255).astype('uint8'))
    cola(im,carro(BR,'policia',t),36,372,.72,anc='b'); c=carro(BR,'policia',t+.13); cola(im,c.transpose(Image.FLIP_LEFT_RIGHT),236,372,.72,anc='b')
    s=novo(60,60); d=ImageDraw.Draw(s); d.ellipse((4,4,56,56),fill=BR); h=t*7; d.line((30,30,30+math.cos(h)*20,30+math.sin(h)*20),fill=PT,width=3); d.line((30,30,30+math.cos(h/12)*13,30+math.sin(h/12)*13),fill=VM,width=4); cola(im,contorno(s,2),228,150,pop(t-.2))
    for k,x in enumerate((70,200)): fig(im,pm(t,0,1,k*2,k,(3-6*k,-4)),x,392,t,k)
    return im
def x9(t):
    im=Image.new('RGB',(L,A),(96,70,110)); d=ImageDraw.Draw(im); [d.rectangle((x,0,x+10,372),fill=(106,80,122)) for x in range(0,L,24)]; d.rectangle((0,368,L,A),fill=(80,50,60)); d.rectangle((0,368,L,371),fill=PT)
    g=Image.new('RGB',(120,80),(50,150,70)); e=ImageDraw.Draw(g); [e.rectangle((x,0,x+14,80),fill=(60,166,80)) for x in range(0,120,30)]; e.rectangle((59,0,60,80),fill=BR); e.ellipse((42,22,78,58),outline=BR)
    for k in range(5): x=(k*29+t*18*(1 if k%2 else -1))%120; e.rectangle((x,12+k*13,x+5,20+k*13),fill=AM if k%2 else (255,130,40))
    e.rectangle((58+math.sin(t*4)*40,38+math.cos(t*3)*18,61+math.sin(t*4)*40,41+math.cos(t*3)*18),fill=BR); cola(im,tv(128,84,g),135,212)
    f=t>3.6; b=gente(t,0,(170,170,180),(28,28,40),2 if f else 1,1,olhar=(3,-3),braco=1); fig(im,b,72,374,t); b=gente(t,2,(40,26,26),(110,110,130),0,1,.5,olhar=(-3,-1),braco=int(f)); fig(im,b,204,374,t,1)
    placa(im,'BRASIL X HOLANDA',135,148,t-1.4,AM,PT,20,-3); placa(im,'EU QUERO VER O JOGO!',135,300,t-2.0,BR,PT,18,3)
    if f: d=ImageDraw.Draw(im); w=int(math.sin(t*8)*4); d.line((238,398,238,318),fill=MR,width=3); d.polygon([(238,318),(262,324+w),(238,344)],fill=BR)
    return im
def x10(t):
    im=degrade([(16,14,34),(36,28,60),(64,44,80)],0,480); d=ImageDraw.Draw(im); d.rectangle((0,330,L,A),fill=(30,24,46)); d.rectangle((0,330,L,332),fill=PT)
    for k in range(5):
        x=47+k*44; q=ease(t,k*.12,k*.12+.3); y=318-(k%2)*6; d.rectangle((x-6,y-44,x+6,y+12),fill=(236,230,214)); d.rectangle((x-6,y-44,x-3,y+12),fill=BR)
        if q>.5: f=math.sin(t*9+k)*2; d.ellipse((x-18,y-76,x+18,y-40),fill=(70,50,70)); d.polygon([(x-6,y-50),(x+f,y-72),(x+6,y-50)],fill=(255,150,50)); d.polygon([(x-3,y-50),(x+f/2,y-62),(x+3,y-50)],fill=(255,236,150))
    for k,(p,x) in enumerate(zip(GAU(t,0,1),(40,135,231))): fig(im,p,x,388,t*.3,k*2)
    return im
NARRA=('misterio',[(x1,'O TÁXI QUE','ENTROU NO HOTEL','Um *táxi entrou *voando dentro de um *hotel em Porto Alegre!'),
(x2,'MOTIM NO','PRESÍDIO','Julho de *1994.=3 Estourou um *motim no *Presídio Central.'),
(x3,'PESSOAS VIRARAM','REFÉNS','*27=3 pessoas viraram *reféns.'),
(x4,'E COMEÇOU A','PERSEGUIÇÃO','*10 presos saíram em *3 carros, e a *polícia foi atrás.'),
(x5,'TROCARAM','DE CARRO','Encurralados, eles roubaram um carro de *TV, e depois um *táxi.'),
(x6,'ARREBENTA','A PORTA!','E mandaram o *taxista arrebentar a porta do *Plaza *São *Rafael!'),
(x7,'E LÁ DENTRO...','PSIQUIATRAS','Lá dentro, rolava um congresso de *psiquiatria.'),
(x8,'FORAM HORAS','DE CERCO','Foram *horas de *cerco.'),
(x9,'O ARGUMENTO','FOI O JOGO','Até que um *desembargador argumentou que queria ver o *jogo do *Brasil. E eles se *renderam!'),
(x10,'5 MORTES','NESSA HISTÓRIA','*Cinco pessoas *morreram nessa história. Tu *lembrava disso?')])
