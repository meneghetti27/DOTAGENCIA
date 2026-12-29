"""Reel: o Guaíba é rio ou lago? Dados: Jornal do Comércio 24/5/2018, IHU/Sul21 2024. Sem consenso: mostrar os dois lados."""
from kit import *
RI,LG=(40,120,230),(30,160,130)
def lut(t,q,b=1,o=1,br=0):
    b=gente(t,0 if q else 1,(120,84,50) if q else (30,22,24),LG if q else RI,b,o,q,olhar=(-3 if q else 3,-1),braco=br); d=ImageDraw.Draw(b); c=esc_(VM,1); d.rectangle((14,24,62,30),fill=LG if q else RI)
    for x,y in ((12,96),(64,96 if not br else 40)): d.ellipse((x-11,y-11,x+11,y+11),fill=PT); d.ellipse((x-9,y-9,x+9,y+9),fill=c); d.rectangle((x-6,y-6,x-3,y-3),fill=(255,150,150))
    return b
def ringue(t):
    im=raios((66,40,120),(84,54,146),t,135,200); d=ImageDraw.Draw(im); r=random.Random(8)
    for k in range(60): x,y=r.randrange(L),r.randrange(210,290); h=int(abs(math.sin(t*6+k))*5); d.rectangle((x,y-h,x+9,y-h+10),fill=PELE[k%4][0]); d.rectangle((x,y-h-3,x+9,y-h),fill=(40,26,30))
    d.rectangle((0,370,L,A),fill=(226,222,236)); d.rectangle((0,370,L,373),fill=PT); 
    for y,c in ((286,VM),(312,BR),(340,AZ)): d.rectangle((0,y,L,y+4),fill=PT); d.rectangle((0,y,L,y+2),fill=c)
    [d.rectangle((x,272,x+9,378),fill=c) for x,c in ((4,RI),(257,LG))]; return im
def x1(t):
    im=ringue(t); p=abs(math.sin(t*5))
    cola(im,querochero(t),135,316+int(math.sin(t*6)*3),.8); cola(im,lut(t,0,1,1,int(t*4)%2),62+int(p*10),366,1.05,anc='t'); cola(im,lut(t,1,1,1,int(t*4+1)%2),208-int(p*10),366,1.05,anc='t')
    placa(im,'RIO',58,170,t-.7,RI,BR,30,5); placa(im,'LAGO',212,170,t-1.3,LG,BR,30,-5); placa(im,'X',135,172,t-1.0,AM,PT,26,0); return im
def x2(t):
    im=orla(t); a=np.array(im); m=XX<135+np.sin(YY/14+t*4)*6; b=a.astype(float); b[m]=b[m]*.6+np.array(RI)*.4; b[~m]=b[~m]*.6+np.array(LG)*.4; im=Image.fromarray(b.astype('uint8'))
    for k,x in enumerate((36,88,182,234)): fig(im,gente(t,k,[(62,38,32),(30,22,24),(190,140,70),(110,60,40)][k],RI if k<2 else LG,1 if int(t*7+k)%2 else 0,1,k*.4,olhar=(3 if k<2 else -3,-1),braco=int(t*5+k)%2),x,376,t*2,k)
    placa(im,'É RIO!',64,170,t-.2,BR,RI,24,6); placa(im,'É LAGO!',206,204,t-.7,BR,LG,24,-6); return im
def x3(t):
    im=degrade([(90,180,240),(200,236,250)],0,250); agua(im,250,t,RI,(130,190,250),372,120); d=ImageDraw.Draw(im); d.rectangle((0,372,L,A),fill=(60,150,80)); d.rectangle((0,372,L,374),fill=PT)
    for k in range(4): seta(im,(k*80+t*70)%340-30,280+k%2*46,0,BR,.9)
    s=novo(80,40); e=ImageDraw.Draw(s); e.polygon([(6,18),(74,18),(62,36),(18,36)],fill=(150,92,58)); cola(im,contorno(s,2),(t*66)%330-30,262,1.1); n=1+int(ease(t,1.9,3.9)*8)
    s=novo(84,84); e=ImageDraw.Draw(s); e.rectangle((4,8,80,80),fill=BR); e.rectangle((4,8,80,26),fill=VM); e.fontmode='1'; e.text((42-F(16).getlength('DIAS')/2,5),'DIAS',font=F(16),fill=BR); e.text((42-F(46).getlength(str(n))/2,21),str(n),font=F(46),fill=PT); cola(im,contorno(s,2),206,170,pop(t-1.5),-4)
    placa(im,'TIME DO RIO',72,150,t-.2,RI,BR,20,5); fig(im,lut(t,0,1,1,1),60,380,t); return im
def x4(t):
    im=Image.new('RGB',(L,A),(86,160,90)); a=np.array(im); a[BT>.75]=(76,146,82); m=np.hypot((XX-140)/88,(YY-300)/98)<1+np.sin(np.arctan2(YY-300,XX-140)*5)*.06; a[m]=LG; a[m&((YY+(XX//9)%2*3)%17<1)]=(90,200,176); im=Image.fromarray(a); d=ImageDraw.Draw(im)
    for k,x in enumerate((26,92,176,250)):
        pts=[(x+math.sin(y/22+k)*9+(140-x)*max(0,(y-130)/120)*.8,y) for y in range(98,236,4)]; d.line(pts,fill=RI,width=11); u=int(t*16+k*5)%len(pts); q=pts[u]; d.rectangle((q[0]-3,q[1]-3,q[0]+3,q[1]+3),fill=BR)
    for k in range(3): r=(t*14+k*20)%60; d.ellipse((140-r,304-r*.5,140+r,304+r*.5),outline=(130,220,200))
    s=novo(66,50); e=ImageDraw.Draw(s); e.ellipse((6,20,54,46),fill=AM); e.ellipse((36,4,60,28),fill=AM); e.rectangle((56,14,64,19),fill=(255,130,40)); e.rectangle((48,13,54,15),fill=PT); cola(im,contorno(s,2),140,296+int(math.sin(t*1.5)*2))
    for k in range(3): q=(t*.6+k/3)%1; cola(im,txt('Z',14+k*4,BR),186+q*22,276-q*40)
    placa(im,'DELTA',206,146,t-1.6,BR,PT,20,-5); placa(im,'TIME DO LAGO',76,190,t-.3,LG,BR,20,4); placa(im,'PARADINHA',200,388,t-3.6,AM,PT,18,-4); fig(im,lut(t,1,2,1,0),56,384,t); return im
def x5(t):
    im=raios((24,110,96),(32,130,112),t); s=novo(130,150); d=ImageDraw.Draw(s); d.rectangle((6,6,124,144),fill=BR); d.rectangle((6,6,124,12),fill=(214,210,200))
    for y in range(28,130,12): d.rectangle((18,y,18+[92,80,96,60][y//12%4],y+3),fill=(180,176,190))
    cola(im,contorno(s,2),135,226,1.1,-4); q=pop(t-.9,.2); cola(im,txt('LAGO',44,(200,30,50)),135,232,2-q if q>.1 else .01,-14)
    fig(im,lut(t,1,2,1,1),200,374,t*2); fig(im,lut(t,0,0,1,0),66,382,t*.4); return im
def margem(t,m,c,n):
    im=degrade([(90,180,240),(200,236,250)],0,226); d=ImageDraw.Draw(im); w=int(L*(.80 if n>100 else .13)*ease(t,.5,1.5)); d.rectangle((0,226,L,372),fill=(196,186,160)); agua(im,226,t,c,esc_(c,1.4),372,20); x0=54; d=ImageDraw.Draw(im)
    d.rectangle((x0,226,L,372),fill=(206,186,140)); d.rectangle((x0,226,x0+3,372),fill=(240,226,180)); d.rectangle((x0+3,226,x0+3+w,372),fill=(70,170,84)); d.rectangle((0,226,L,228),fill=PT); d.rectangle((0,372,L,A),fill=(80,70,100)); d.rectangle((0,372,L,374),fill=PT)
    for k,x in enumerate(range(x0+20,L,34)):
        if x<x0+3+w: arv(x,300+k%2*46,im,t)
        else: cola(im,casa([(240,190,120),(200,130,140),(150,170,220)][k%3]),x+6,304+k%2*50,.62,anc='b')
    if t>.5 and w>18: d=ImageDraw.Draw(im); d.rectangle((x0+3,214,x0+3+w,217),fill=PT); d.rectangle((x0+3,208,x0+5,223),fill=PT); d.rectangle((x0+1+w,208,x0+3+w,223),fill=PT)
    placa(im,m,146 if n>100 else 100,184,t-1.0,AM,PT,34 if n>100 else 28,-3); return im
def x6(t): im=margem(t-1.4,'500 METROS',RI,500); fig(im,lut(t,0,1,1,0),40,382,t); return im
def x7(t): im=margem(t+.2,'30 METROS',LG,30); fig(im,lut(t,1,1,2,0),40,382,t); return im
def x8(t):
    im=raios((90,60,120),(108,74,142),t,135,300); b=gente(t,2,(58,38,32),(238,176,52),0,1,aces=('chapeu','lenco','bigode'),olhar=(int(math.sin(t*2)*4),-1)); grande(im,b,135,186,1.7); s=novo(90,90); d=ImageDraw.Draw(s); d.line((56,56,82,82),fill=MR,width=9); d.ellipse((4,4,64,64),fill=(210,240,255,110)); d.ellipse((4,4,64,64),outline=(230,230,240),width=6); cola(im,contorno(s,2),160+int(math.sin(t*2)*16),262)
    placa(im,'HMMM...',60,170,t-.5,BR,PT,24,7); return im
def x9(t):
    im=ringue(t); cola(im,querochero(t),135,306+int(math.sin(t*6)*4),1); fig(im,lut(t,0,2,1,1),58,372,t*2); fig(im,lut(t,1,2,1,1),212,372,t*2,1); placa(im,'RIO?',62,176,t-.4,RI,BR,32,6); placa(im,'LAGO?',204,200,t-.8,LG,BR,32,-6); return im
NARRA=('festa',[(x1,'O GUAÍBA É','RIO OU LAGO?','O *Guaíba é *rio ou é *lago?'),(x2,'ESSA BRIGA','DIVIDE POA','Essa *briga divide *Porto *Alegre!'),
(x3,'DE UM LADO,','O TIME DO RIO','De um lado, o time do *rio: a água *corre, e se renova em uns *9 dias.'),
(x4,'DO OUTRO,','O TIME DO LAGO','Do outro, o time do *lago: ali os rios formam um *delta, e a maior parte da água fica um tempão *parada.'),
(x5,'NO PAPEL,','DEU LAGO','No papel, quem *ganhou foi o *lago.'),(x6,'E NÃO É','SÓ NOME!','Só que não é só *nome! Num *rio, a faixa protegida na margem pode ser de *500 *metros.'),
(x7,'NUM LAGO,','ENCOLHE!','Num *lago, de *30.'),(x8,'TEM GENTE','DESCONFIADA','Por isso, tem gente que *desconfia da mudança.'),(x9,'E TU, FALA','QUAL?','E tu, fala *rio ou *lago?')])
