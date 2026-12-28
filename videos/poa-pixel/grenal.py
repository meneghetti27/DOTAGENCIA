"""Reel: o primeiro Grenal foi 10 a 0. Dados: Trivela, Jornal do Comércio e 90min (conferido em 28/12/2026)."""
from montar import *
from zero import dia, sol, calcada
AZG=(40,120,220); VMI=(220,40,50)
def jog(time,t,boca=1,olho=1,pele=0,cab=(62,38,32),f=0,aces=(),olhar=(0,-2),braco=0,pernas=True):
    """Jogador antigo: camisa listrada do time, sem escudo."""
    R=(1,2,3); b=np.array(boneco(pele,cab,R,boca,olho,pisc(t,f),aces,olhar=olhar,pernas=pernas,braco=braco)); R2=tuple(int(v*.72) for v in R); R3=tuple(min(255,int(v*1.18+14)) for v in R)
    X=np.broadcast_to(np.arange(b.shape[1]),b.shape[:2]); cs=np.array([AZG,PT,BR] if time=='g' else [VMI,BR]); w=5 if time=='g' else 6
    for c,k in ((R,1),(R2,.8),(R3,1.0)):
        m=(b[...,:3]==c).all(-1)&(b[...,3]>0); b[m,:3]=(cs[(X[m]//w)%len(cs)]*k).astype('uint8')
    return Image.fromarray(b)
def bola(r=12,a=0):
    s=novo(60,60); d=ImageDraw.Draw(s); d.ellipse((30-r,30-r,30+r,30+r),fill=(176,108,58)); d.ellipse((30-r+2,30-r+2,30+r*.2,30),fill=(214,150,92))
    for k in range(3): q=a+k*math.pi/3; d.line((30-math.cos(q)*r,30-math.sin(q)*r,30+math.cos(q)*r,30+math.sin(q)*r),fill=(108,62,36),width=2 if r>9 else 1)
    return contorno(s,2)
def campo(t,y=292):
    im=dia(t,y); d=ImageDraw.Draw(im); d.rectangle((0,y-54,L,y),fill=(120,78,56)); d.rectangle((0,y-54,L,y-52),fill=PT); r=random.Random(9)   # arquibancada de madeira
    for k in range(3):
        yy=y-50+k*17; d.rectangle((0,yy+13,L,yy+16),fill=(170,116,80))
        for x in range(-4,L,15): h=int(abs(math.sin(t*6+x+k*2))*-3); c=r.choice([(60,60,84),(90,70,60),(230,226,216),AZG,VMI]); X=x+k*6; d.rectangle((X,yy+5+h,X+9,yy+13),fill=c); d.rectangle((X+1,yy-3+h,X+8,yy+5+h),fill=r.choice([(250,206,170),(226,166,122),(150,96,66)])); d.rectangle((X-1,yy-4+h,X+10,yy-2+h),fill=PT); d.rectangle((X+2,yy-7+h,X+7,yy-4+h),fill=PT)
    a=np.array(im); m=YY>=y; a[m]=(70,176,88); a[m&(((XX+(YY-y)//2)//34)%2==0)]=(56,154,78); a[(YY>=y)&(YY<y+3)]=PT; a[(YY>=y+3)&(YY<y+6)]=BR; return Image.fromarray(a)
def placar(im,x,y,g,i,t,q=1):
    s=novo(190,92); d=ImageDraw.Draw(s); d.rectangle((5,5,184,86),fill=(120,78,56)); d.rectangle((10,10,179,81),fill=(38,60,54)); d.fontmode='1'; f=F(17)
    for n,cx,c in (('GRÊMIO',52,(130,190,255)),('INTER',138,(255,130,130))): d.text((cx-f.getlength(n)/2,10),n,font=f,fill=c)
    f=F(46); [d.text((cx-f.getlength(n)/2,24),n,font=f,fill=BR) for n,cx in ((str(g),52),(str(i),138))]; f=F(26); d.text((95-f.getlength('X')/2,38),'X',font=f,fill=AM); cola(im,contorno(s,2),x,y,q)
def gol(im,x,y,esc=1,bal=0):
    s=novo(170,110); d=ImageDraw.Draw(s)
    for k in range(0,150,9): d.line((12+k,14,12+k+math.sin(k/20)*bal,98),fill=(214,222,240))
    for k in range(18,98,9): d.line((12,k,158,k+bal/2),fill=(214,222,240))
    d.rectangle((8,8,14,102),fill=BR); d.rectangle((156,8,162,102),fill=BR); d.rectangle((8,8,162,14),fill=BR); cola(im,contorno(s,2),x,y,esc,anc='b')
def g1(t):
    im=campo(t); n=min(10,int(max(0,t-.5)*5.5)); placar(im,135,196+(int(math.sin(t*50)*2) if n<10 and t>.5 else 0),n,0,t,pop(t+.1,.3))
    fig(im,jog('g',t,2,1,0,braco=1),58,372,t*1.5); fig(im,jog('i',t,0 if t<1 else 1,2,1,(40,26,26),1),212,378,t*.3); cola(im,bola(12,t*6),135,404-abs(math.sin(t*4))*44)
    placa(im,'GOLEADA!',135,262,t-2.5,VM,BR,26,-4); return im
def g2(t):
    im=campo(t,300); s=novo(200,86); d=ImageDraw.Draw(s); d.rectangle((26,30,34,82),fill=(110,70,46)); d.rectangle((166,30,174,82),fill=(110,70,46)); d.rectangle((6,8,194,48),fill=(150,96,62)); d.rectangle((6,8,194,11),fill=(196,140,96)); d.fontmode='1'; f=F(26); d.text((100-f.getlength('BAIXADA')/2,13),'BAIXADA',font=f,fill=BR); cola(im,contorno(s,2),135,250,anc='b')
    placa(im,'18/07/1909',135,270,t-.5,AM,PT,24,3)
    for k,(tm,x) in enumerate((('g',34),('g',88),('i',182),('i',236))): fig(im,jog(tm,t,1 if k%2 else 0,1,k%3,[(62,38,32),(30,22,24),(150,90,50),(40,26,26)][k],k*.6,('bigode',) if k in (1,3) else (),olhar=(3 if k<2 else -3,-1)),x,370+(k%2)*6,t,k)
    cola(im,bola(9,t*3),135,452+int(math.sin(t*5)*2)); return im
def g3(t):
    im=degrade([(255,190,200),(255,220,214),(255,240,220)],0,480); a=np.array(im); a[((XX//18+YY//18)%2==0)&(YY<330)]=(255,206,206); a[YY>=330]=(200,130,96); a[(YY>=330)&(YY<333)]=PT; im=Image.fromarray(a)
    b=jog('i',t,1 if int(t*4)%2 else 0,1,0,(150,90,50),olhar=(int(math.sin(t*3)*3),-1),pernas=False); d=ImageDraw.Draw(b)
    d.rectangle((13,12,62,24),fill=VMI); d.rectangle((10,22,65,26),fill=BR); d.rectangle((34,5,41,12),fill=BR)      # touquinha
    d.ellipse((30,48,46,62),fill=PT); d.ellipse((32,50,44,60),fill=(120,200,255)); d.ellipse((35,52,41,58),fill=BR)   # bico
    cola(im,b.resize((int(b.width*1.5),int(b.height*1.5)),0),135+int(math.sin(t*3)*4),160,anc='t'); s=novo(190,110); d=ImageDraw.Draw(s)
    d.rounded_rectangle((8,10,182,70),10,fill=VMI); d.rectangle((8,10,182,20),fill=BR); [d.rectangle((x,26,x+8,64),fill=(240,90,96)) for x in range(20,176,20)]
    for x in (40,150): d.ellipse((x-20,62,x+20,102),fill=PT); d.ellipse((x-15,67,x+15,97),fill=(150,160,196)); a0=t*3; [d.line((x,82,x+math.cos(a0+k*1.57)*15,82+math.sin(a0+k*1.57)*15),fill=PT,width=2) for k in range(4)]
    cola(im,contorno(s,2),135+int(math.sin(t*3)*4),362,anc='b'); placa(im,'INTER, 1909',198,140,t-.8,VM,BR,20,5); placa(im,'GUGU DADÁ',54,196,t-1.7,BR,PT,18,-6); return im
def g4(t):
    im=campo(t,286); T=t%.62; k=int(t/.62); lado=[-38,30,-6,44,-24,12][k%6]; gol(im,135,334,1.25,8*math.sin(t*30)*max(0,1-abs(T-.36)*6))
    p=min(1,T/.34); cola(im,bola(int(16-8*p),t*20),60+(135+lado-60)*p,440-(440-268)*p-math.sin(p*3.14)*26)
    g=jog('i',t,0,2,1,(40,26,26),olhar=(0,-3)); cola(im,g,135-lado*.5,342+int(abs(math.sin(t*10))*-8),.78,12 if lado<0 else -12,anc='b')
    cola(im,jog('g',t,2,1,0,braco=int(t*4)%2),52,356+int(abs(math.sin(t*10))*-7),1,anc='t')
    for j in range(5): placa(im,'GOL!',[206,60,226,140,196][j],[196,176,250,206,300][j],t-.4-j*.55,[AM,BR,CI,VM,AM][j],BR if j==3 else PT,20+j%2*5,[5,-6,4,-3,-7][j])
    return im
def g5(t):
    im=Image.new('RGB',(L,A),(24,70,160)); a=np.array(im); an=np.arctan2(YY-300,XX-135)+t*.4; a[np.floor(an/(math.pi/9))%2==0]=(40,104,206); im=Image.fromarray(a); b=jog('g',t,2,1,0,(120,72,40),aces=('bigode',),braco=1,pernas=False); cola(im,b.resize((int(b.width*1.75),int(b.height*1.75)),0),135,232+int(abs(math.sin(t*6))*-6),anc='t')
    for k in range(5):
        q=pop(t-.25-k*.24,.25)
        if q>.05: cola(im,bola(15,t*2+k),35+k*50,190-math.sin((k+.0)/4*3.14)*34+math.sin(t*5+k)*3,q)
    placa(im,'BOOTH: 5 GOLS',135,412,t-1.3,AM,PT,24,-3); return im
def g6(t):
    im=degrade([(40,26,90),(92,50,140),(214,110,130)],0,480); est(im,t,300); d=ImageDraw.Draw(im); d.rectangle((0,398,L,A),fill=(60,44,110)); d.rectangle((0,398,L,400),fill=PT)
    s=novo(150,190); d=ImageDraw.Draw(s); d.rectangle((16,140,134,184),fill=(150,96,62)); d.rectangle((16,140,134,145),fill=(196,140,96)); d.rectangle((62,104,88,128),fill=(220,160,40)); d.rectangle((44,126,106,140),fill=AM); d.arc((10,28,50,84),80,280,fill=AM,width=8); d.arc((100,28,140,84),260,100,fill=AM,width=8); d.polygon([(32,14),(118,14),(108,86),(88,106),(62,106),(42,86)],fill=AM); d.polygon([(38,18),(52,18),(56,84),(48,80)],fill=(255,244,190)); d.rectangle((28,10,122,18),fill=(255,232,130)); d.fontmode='1'; f=F(34); d.text((76-f.getlength('10X0')/2,32),'10X0',font=f,fill=PT); f=F(22); d.text((75-f.getlength('1909')/2,150),'1909',font=f,fill=BR)
    for x,y in ((20,30),(128,26),(24,100),(118,96)): [d.line((x,y,x+dx,y+dy),fill=(214,206,236)) for dx,dy in ((0,14),(14,0),(10,10))]   # teia
    cola(im,contorno(s,2),135,412,anc='b')
    n=int(min(1,max(0,(t-.3)/1.6))*117); placa(im,str(1909+n),135,142,t-.05,BR,PT,34,0); fig(im,jog('g',t,2,1,0,pernas=False),40,372,t); fig(im,jog('i',t,0,1,1,(40,26,26),1,pernas=False,olhar=(-3,-3)),232,372,t*.3)
    placa(im,'RECORDE ATÉ HOJE',135,188,t-2.1,VM,BR,19,-3); return im
def g7(t):
    im=campo(t,330); d=ImageDraw.Draw(im); p=min(1,max(0,(t-1.0)/1.6)); p=p*p*(3-2*p)
    for x,h,c,c1 in ((78,int(88*p),AZG,(110,180,255)),(192,int(124*p),VMI,(255,120,120))):
        if h>3: d.rectangle((x-32,372-h,x+32,372),fill=PT); d.rectangle((x-29,375-h,x+29,372),fill=c); d.rectangle((x-29,375-h,x-23,372),fill=c1)
    for tm,x,h,bo in (('g',78,88,2 if t<1.6 else 0),('i',192,124,0 if t<1.6 else 2)): cola(im,jog(tm,t,bo,1 if t<1.6 or tm=='i' else 2,0 if tm=='g' else 1,(62,38,32) if tm=='g' else (40,26,26),braco=int(tm=='i' and t>2)),x,374-int(h*p)+int(abs(math.sin(t*6))*-4*(tm=='i')),.88,anc='b')
    placa(im,'VITÓRIAS',135,392,t-.8,BR,PT,18,0); placa(im,'INTER NA FRENTE!',92,142,t-3.0,VM,BR,20,-4); return im
def g8(t):
    a=np.zeros((A,L,3),'uint8'); m=XX+(YY-240)*.25<135+math.sin(t*3)*8; a[m]=AZG; a[~m]=VMI; r=((XX+YY+int(t*30))//22%2==0); a[r]=(a[r]*.88).astype('uint8'); im=Image.fromarray(a)
    for tm,x,pe,c in (('g',66,0,(62,38,32)),('i',204,1,(40,26,26))): b=jog(tm,t,2 if int(t*6)%2 else 1,1,pe,c,x,pernas=False,olhar=(3 if tm=='g' else -3,-1),braco=int(tm=='i')); cola(im,b.resize((int(b.width*1.4),int(b.height*1.4)),0),x,232+int(abs(math.sin(t*6+x))*-6),anc='t')
    placa(im,'VS',135,214,t-.2,AM,PT,42,-6); placa(im,'COMENTA!',135,408,t-1.5,BR,PT,24,3); return im
NARRA=('bola',[(g1,'O PRIMEIRO','GRENAL','O primeiro *Grenal da história terminou... *10 a *0!'),
(g2,'FOI NO CAMPO','DO GRÊMIO','Era *18 de julho de *1909,=4 no campo do Grêmio, a *Baixada.'),
(g3,'O INTER ERA','UM BEBÊ','O *Inter era um *bebê: tinha nascido naquele mesmo ano.'),
(g4,'O GRÊMIO','NÃO PERDOOU','E o *Grêmio, de *1903,=4 não teve *pena nenhuma.'),
(g5,'SÓ ELE','FEZ CINCO!','Só o *Booth fez *5 gols!'),
(g6,'A MAIOR','GOLEADA','Mais de *100 anos depois, ainda é a *maior *goleada do clássico.'),
(g7,'MAS CALMA,','GREMISTA!','Mas calma, *gremista: no total, quem mais *ganhou Grenal foi o *Inter.'),
(g8,'TU É','QUAL LADO?','E aí, *azul ou *vermelho? *Comenta!')])
