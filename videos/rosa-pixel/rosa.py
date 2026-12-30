"""Peças da Praia do Rosa em cima do kit do POA: baía em meia-lua, morro, BR, casa, bichos, objetos e personagens."""
import sys,os; A_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,A_+'/../poa-pixel')
from pecas import *
from freeway import dentro
from virada import palco
from functools import lru_cache
RO1,RO2=(255,120,170),(230,70,130); PLV=(40,140,80)
def chuva(im,t,n=70,c=(170,210,250)):
    d=ImageDraw.Draw(im); r=random.Random(4)
    for k in range(n): x=r.randrange(L+30)-15; y=(r.randrange(A)+t*330)%A; d.line((x,y,x-4,y+12),fill=c,width=1+k%2)
    return im
@lru_cache(8)
def _baia(n,y):
    s=novo(); d=ImageDraw.Draw(s); m,m2=((30,60,130),(70,120,190)) if n else ((40,120,190),(96,190,230)); v,v1,v3=((22,60,70),(30,80,84),(40,98,94)) if n else ((36,108,72),(60,150,84),(104,190,96)); ar=(150,136,160) if n else (250,222,164); br=(200,206,236) if n else BR
    d.rectangle((0,y,L,A),fill=m); d.polygon([(108,y+4),(126,y-12),(150,y-18),(170,y-16),(190,y-32),(214,y-42),(234,y-32),(252,y-12),(272,y+4)],fill=v); d.polygon([(126,y-11),(150,y-17),(170,y-15),(190,y-31),(212,y-41),(200,y-20),(176,y-7),(146,y-5)],fill=v1)
    for x in (222,240,256): d.rectangle((x,y-3,x+16,y+6),fill=(84,72,92)); d.rectangle((x,y-3,x+10,y-1),fill=(170,152,164))
    r=random.Random(4)
    for _ in range(18): x=r.randrange(120,250); yy=r.randrange(y+14,y+74); d.rectangle((x,yy,x+r.randrange(8,26),yy+1),fill=m2)
    q=lambda f:[(108,y+4),(64-f,y+13),(46-f,y+33),(56-f,y+55+f),(98,y+76+f),(170,y+90+f),(272,y+96+f),(272,A),(0,A),(0,y+4)]
    d.polygon(q(-6),fill=br); d.polygon(q(0),fill=ar); d.polygon([(0,y-28),(30,y-19),(68,y-2),(78,y+5),(40,y+16),(24,y+38),(32,y+66),(36,y+94),(0,y+106)],fill=v1); d.polygon([(0,y-28),(30,y-19),(68,y-2),(44,y+4),(12,y+4),(0,y+18)],fill=v3); return contorno(s,2)
def baia(t,n=0,y=236,ceu=None):
    im=ceu or (noite(t,y) if n else dia(t,y)); s=_baia(n,y); im.paste(s,(0,0),s); return im
def tarde(t,y=236): im=degrade([(84,60,170),(226,84,150),(255,140,120),(255,214,130)],0,y); sol(im,176,y-34,t,20); return baia(t,0,y,im)
def cinza(t,y=236): im=degrade([(70,84,130),(110,124,166),(160,170,196)],0,y); nuv(im,t,[(40,130,100,10),(170,110,120,8),(250,160,90,12)],(120,126,156),(86,92,126)); return baia(t,0,y,im)
def ry(x): return int(326-x*.42)
def morro(t,n=0):
    """Ladeira do morro do Rosa: a rua sobe da esquerda pra direita. ry(x) = altura da rua."""
    im=noite(t,330) if n else dia(t,330); d=ImageDraw.Draw(im); g=(30,80,84) if n else (96,176,92); d.polygon([(-2,ry(-2)-16),(272,ry(272)-16),(272,A),(-2,A)],fill=PT); d.polygon([(-2,ry(-2)-14),(272,ry(272)-14),(272,A),(-2,A)],fill=g); d.polygon([(-2,ry(-2)-6),(272,ry(272)-6),(272,ry(272)+30),(-2,ry(-2)+30)],fill=(190,150,112)); [d.rectangle((x,ry(x)+k%3*8+4,x+7,ry(x)+k%3*8+7),fill=(158,120,90)) for k,x in enumerate(range(4,L,19))]
    for x,y in ((36,ry(36)-12),(150,ry(150)-12),(232,ry(232)-12)): arv(x,y,im,t)
    return im
def br(t,vel=0,cheia=1,cz=0):
    im=cinza(t) if cz else dia(t,262); d=ImageDraw.Draw(im); [d.ellipse((k*90-40,206,k*90+100,320),fill=(84,164,104)) for k in range(4)]; d.rectangle((0,250,L,266),fill=(90,170,100)); asfalto(im,262,t,vel,A-262)
    if cheia: [cola(im,carro([AM,AZ,BR,RO1,VD,VM][k%6],'',t*vel/90),((k*92-t*vel*.35)%370)-50,314+int(math.sin(t*20+k)*.7),.66,anc='b') for k in range(4)]
    return im
def verde(im,s,x,y,t,tam=20,rot=0): placa(im,s,x,y,t,PLV,BR,tam,rot)
def sala(t,c=(250,206,150),c2=(170,110,80),jan=1):
    im=Image.new('RGB',(L,A),c); d=ImageDraw.Draw(im); [d.rectangle((x,0,x+1,330),fill=esc_(c,.93)) for x in range(0,L,18)]; d.rectangle((0,330,L,A),fill=c2); d.rectangle((0,328,L,331),fill=PT); [d.rectangle((0,y,L,y+1),fill=esc_(c2,.84)) for y in range(346,A,18)]
    if jan: d.rectangle((24,172,92,228),fill=PT); d.rectangle((27,175,89,225),fill=(120,204,250)); d.rectangle((27,204,89,225),fill=(40,120,190)); d.rectangle((57,175,59,225),fill=PT)
    return im
def olhos(d,x,y,b=1,e=1):
    """Cara simples em qualquer objeto. e: 2 = assustado"""
    for q in (0,16): d.rectangle((x+q,y,x+q+10,y+11+e),fill=PT); d.rectangle((x+q+1,y+1,x+q+9,y+10+e),fill=BR); d.rectangle((x+q+4,y+4,x+q+7,y+8),fill=PT)
    if b==1: d.rectangle((x+8,y+17,x+18,y+22),fill=(96,24,40))
    elif b==2: d.rectangle((x+4,y+16,x+22,y+22),fill=(96,24,40)); d.rectangle((x+5,y+16,x+21,y+18),fill=BR)
    else: d.rectangle((x+7,y+18,x+19,y+20),fill=PT)
def caixa(t,c=(40,40,60),b=1,preso=0,cor=VM):
    s=novo(84,110); d=ImageDraw.Draw(s); k=int(abs(math.sin(t*8))*3) if not preso else 0; d.rounded_rectangle((8,6,76,100),7,fill=c); d.rectangle((8,6,76,12),fill=cor); olhos(d,29,20,b,2 if preso else 1); d.ellipse((22-k,50-k,62+k,90+k),fill=(110,110,140)); d.ellipse((34,62,50,78),fill=PT)
    if preso: d.ellipse((2,72,20,90),outline=(210,216,230),width=4); d.ellipse((64,72,82,90),outline=(210,216,230),width=4); d.rectangle((18,79,66,83),fill=(210,216,230))
    return contorno(s,2)
def grade(im,t=1,c=(120,128,150)):
    d=ImageDraw.Draw(im); h=int(190*min(1,max(0,t/.3)))
    for x in range(20,L,30): d.rectangle((x-1,136,x+8,136+h),fill=PT); d.rectangle((x+1,136,x+6,136+h),fill=c); d.rectangle((x+1,136,x+2,136+h),fill=(190,198,216))
    d.rectangle((0,134,L,146),fill=PT); d.rectangle((0,136,L,144),fill=c)
def prancha(h=110,c=BR,f=RO1): s=novo(36,h+4); d=ImageDraw.Draw(s); d.ellipse((4,2,31,h),fill=c); d.rectangle((16,4,19,h-2),fill=f); d.rectangle((6,int(h*.32),29,int(h*.42)),fill=f); d.rectangle((6,int(h*.46),29,int(h*.5)),fill=AM); return contorno(s,2)
def fusca(c=(110,206,222),t=0):
    s=novo(124,108); d=ImageDraw.Draw(s); E=esc_(c,.76); y=22; d.rounded_rectangle((10,42+y,110,66+y),11,fill=c); d.pieslice((26,16+y,94,76+y),180,360,fill=c); d.rectangle((26,44+y,94,50+y),fill=c); d.pieslice((33,23+y,87,70+y),180,360,fill=(36,56,96)); d.rectangle((57,22+y,62,47+y),fill=c); d.rectangle((24,45+y,96,48+y),fill=E); d.polygon([(40,34+y),(46,29+y),(50,29+y),(42,42+y),(38,42+y)],fill=(150,214,240))
    for x in (30,90): d.ellipse((x-16,46+y,x+16,78+y),fill=E); d.ellipse((x-12,54+y,x+12,78+y),fill=PT); d.ellipse((x-6,60+y,x+6,72+y),fill=(226,230,240)); a=t*12; d.line((x-math.cos(a)*5,66+y-math.sin(a)*5,x+math.cos(a)*5,66+y+math.sin(a)*5),fill=PT,width=2)
    d.rectangle((102,48+y,110,55+y),fill=(255,236,150)); d.rectangle((8,48+y,12,55+y),fill=VM); [d.rectangle((x,26,x+4,42),fill=PT) for x in (42,76)]; d.polygon([(14,24),(26,16),(90,16),(110,10),(102,20),(90,27),(26,28)],fill=BR); d.rectangle((50,16,64,27),fill=RO1); d.rectangle((70,16,74,26),fill=AM); return contorno(s,2)
def guincho(t,c=None):
    s=novo(170,96); d=ImageDraw.Draw(s); d.rounded_rectangle((118,26,162,72),6,fill=AM); d.rectangle((136,32,156,48),fill=(150,220,250)); d.rectangle((8,58,162,72),fill=(220,160,40)); k=int(t*8)%2; d.rectangle((128,16,146,26),fill=VM if k else (255,170,60)); d.line((112,60,112,14,70,30),fill=(90,96,120),width=5); [d.ellipse((x-12,64,x+12,88),fill=PT) or d.ellipse((x-6,70,x+6,82),fill=(190,196,214)) for x in (30,140)]; s=contorno(s,2)
    if c: z=novo(190,150); q=carro(c); q=q.resize((116,66),0).rotate(9,Image.NEAREST,expand=True); z.paste(s,(10,50),s); z.paste(q,(2,26),q); return z
    return s
def baleia(t,k=1):
    """Baleia-franca (sem nadadeira nas costas, calos brancos). k=.5 fica filhote."""
    s=novo(136,100); d=ImageDraw.Draw(s); r=int(math.sin(t*4)*3); C,C1,C2=(58,66,104),(92,104,150),(40,44,76); d.polygon([(100,54),(114,30+r),(106,14+r),(120,21+r),(128,12+r),(127,34+r),(118,54),(104,72)],fill=C); d.polygon([(6,54),(10,36),(26,24),(56,20),(84,28),(104,48),(108,66),(92,84),(20,86),(8,74)],fill=C); d.polygon([(10,40),(26,25),(56,21),(82,28),(60,28),(30,32),(16,44)],fill=C1); d.polygon([(9,74),(26,72),(44,66),(74,78),(66,86),(20,86)],fill=(214,220,236))
    for x,y,a,b in ((8,40,9,6),(20,28,9,6),(33,24,8,5),(12,64,6,4)): d.rectangle((x,y,x+a,y+b),fill=(240,232,214))
    d.rectangle((50,44,60,55),fill=BR); d.rectangle((52,47,57,55),fill=PT); d.rectangle((62,56,68,59),fill=RO1); d.polygon([(62,70),(84,68),(74,90+r),(62,86)],fill=C2); s=contorno(s,2); return s if k==1 else s.resize((int(136*k),int(100*k)),0)
def jato(im,x,y,t):
    d=ImageDraw.Draw(im); q=min(1,(t%1.8)/.4)
    if t%1.8<1.2: P=[(0,0,3),(0,-8*q,3),(-6*q,-15*q,4),(6*q,-15*q,4),(-13*q,-13*q,3),(13*q,-13*q,3)]; [d.rectangle((x+a-w-1,y+b-w-1,x+a+w+1,y+b+w+1),fill=PT) for a,b,w in P]; [d.rectangle((x+a-w+1,y+b-w+1,x+a+w-1,y+b+w-1),fill=(190,236,255)) for a,b,w in P]
def mar(t,y=250,n=0,ceu=None,y2=A): im=ceu or (noite(t,y) if n else dia(t,y)); return agua(im,y,t,*(((30,60,130),(70,120,190)) if n else MA),y2)
def peixe(t,c=(90,170,110),b=1):
    s=novo(170,110); d=ImageDraw.Draw(s); r=int(math.sin(t*6)*6); e=esc_(c,.76); d.polygon([(8,24+r),(40,52),(8,86-r),(16,54)],fill=e); d.ellipse((28,18,150,92),fill=c); d.pieslice((28,18,150,92),20,160,fill=esc_(c,1.3)); d.polygon([(66,22),(88,4),(108,20)],fill=e); [d.arc((x,36,x+18,72),270,90,fill=e,width=3) for x in (52,68,84)]; d.ellipse((112,34,132,56),fill=PT); d.ellipse((114,36,130,54),fill=BR); d.rectangle((121,42,127,50),fill=PT)
    if b: d.polygon([(126,64),(150,58),(150,76),(130,74)],fill=(96,24,40)); [d.polygon([(x,62),(x+3,68),(x+6,61)],fill=BR) for x in (130,138)]
    return contorno(s,2)
def barco(c=VM): s=novo(130,50); d=ImageDraw.Draw(s); d.polygon([(4,12),(126,8),(108,42),(22,42)],fill=c); d.rectangle((8,14,122,19),fill=BR); return contorno(s,2)
def saco(t,b=1,o=1):
    s=novo(84,100); d=ImageDraw.Draw(s); d.rounded_rectangle((10,22,74,94),9,fill=(190,232,252)); d.polygon([(28,22),(24,6),(60,6),(56,22)],fill=(150,206,240)); d.rectangle((28,18,56,24),fill=VM); [d.rectangle((x,y,x+10,y+10),fill=BR) for x,y in ((16,30),(56,34),(18,74),(54,72),(36,80))]; d.fontmode='1'; olhos(d,29,40,b,o); return contorno(s,2)
def martelo(t): s=novo(70,70); d=ImageDraw.Draw(s); d.rectangle((30,28,37,66),fill=(196,140,90)); d.rectangle((12,8,56,30),fill=(120,70,46)); d.rectangle((18,8,22,30),fill=AM); d.rectangle((46,8,50,30),fill=AM); return contorno(s,2).rotate(18+math.sin(t*9)*28,Image.NEAREST)
def geladeira(): s=novo(70,130); d=ImageDraw.Draw(s); d.rounded_rectangle((6,6,64,124),6,fill=(232,238,246)); d.rectangle((6,46,64,49),fill=PT); d.rectangle((52,20,56,40),fill=(150,156,176)); d.rectangle((52,56,56,86),fill=(150,156,176)); d.rectangle((14,60,26,70),fill=RO1); d.rectangle((30,66,40,76),fill=AM); return contorno(s,2)
def rede(b):
    s=novo(150,90); z=b.crop((0,0,76,72)); s.paste(z,(37,-14),z); d=ImageDraw.Draw(s); d.pieslice((14,14,136,86),0,180,fill=VM); [d.line((x,50,x-4,80),fill=AM,width=4) for x in (50,76,102)]; d.rectangle((14,48,136,52),fill=RO1); d.line((14,50,0,8),fill=(230,214,180),width=3); d.line((136,50,149,8),fill=(230,214,180),width=3); return contorno(s,2)
def banheira(b): s=novo(130,110); z=b.crop((0,0,76,72)); s.paste(z,(28,0),z); d=ImageDraw.Draw(s); d.rounded_rectangle((6,58,124,98),16,fill=BR); d.rectangle((6,58,124,66),fill=(196,210,230)); [d.ellipse((x,48+k%2*4,x+16,64+k%2*4),fill=(214,240,255)) for k,x in enumerate(range(14,106,15))]; return contorno(s,2)
def papel(): s=novo(60,70); d=ImageDraw.Draw(s); d.rectangle((8,12,46,52),fill=BR); d.ellipse((38,12,54,52),fill=(222,226,238)); d.ellipse((43,24,49,40),fill=(170,120,80)); d.rectangle((8,44,20,66),fill=BR); return contorno(s,2)
def chuveiro(im,x,y,t): s=novo(60,50); d=ImageDraw.Draw(s); d.rectangle((26,0,32,24),fill=(170,178,200)); d.polygon([(12,40),(20,22),(40,22),(48,40)],fill=(200,206,224)); cola(im,contorno(s,2),x,y); d=ImageDraw.Draw(im); [d.rectangle((x-16+k*7,y+22+((t*90+k*17)%56),x-15+k*7,y+30+((t*90+k*17)%56)),fill=(90,190,250)) for k in range(5)]
def cavalo(t,b=None):
    s=novo(170,190); d=ImageDraw.Draw(s); c,c2,cr=(236,232,226),(196,188,190),(210,170,96); p=int(math.sin(t*9)*6); [d.rectangle((x+q,140,x+11+q,176),fill=c2) for x,q in ((44,p),(58,-p),(100,p),(114,-p))]; d.rectangle((36,96,126,146),fill=c); d.polygon([(108,104),(120,60),(142,60),(134,112)],fill=c); d.rectangle((118,48,160,74),fill=c); d.rectangle((146,56,164,74),fill=c2); d.rectangle((134,54,139,60),fill=PT); d.polygon([(122,50),(126,36),(134,50)],fill=c); [d.rectangle((108+k*3,50+k*-1+j*12,118,60+j*12),fill=cr) for k,j in ((0,0),(0,1),(0,2),(0,3))]; d.polygon([(38,100),(18,110+p),(16,146+p),(30,128)],fill=cr); d.rectangle((60,90,98,122),fill=VM); s=contorno(s,2)
    if b: z=b.crop((0,0,76,104)); s.paste(z,(42,0),z)
    return s
def imperador(t,b=1,o=1,br=0):
    s=novo(76,140); g=boneco(0,(70,44,34),(36,50,110),b,o,pisc(t),('bigode',),braco=br); s.paste(g,(0,0),g); d=ImageDraw.Draw(s); d.polygon([(16,20),(14,4),(25,12),(37,0),(49,12),(60,4),(58,20)],fill=AM); [d.rectangle((x,14,x+3,17),fill=c) for x,c in ((22,VM),(36,CI),(50,VM))]; d.rectangle((18,62,26,66),fill=AM); d.rectangle((49,62,57,66),fill=AM); d.polygon([(20,66),(28,64),(56,98),(56,106)],fill=VD); return contorno(s,2)
def balsa(t): s=novo(80,40); d=ImageDraw.Draw(s); d.rectangle((4,16,76,34),fill=(120,70,46)); [d.rectangle((x,6,x+7,16),fill=VM) for x in (16,36,56)]; return contorno(s,2)
def capa(t,cor=AM,b=1,o=2,pe=0): s=boneco(pe,cor,cor,b,o,pisc(t)); d=ImageDraw.Draw(s); d.rectangle((14,16,61,26),fill=cor); d.rectangle((14,16,18,58),fill=cor); d.rectangle((57,16,61,58),fill=cor); return contorno(s,1)
def palavra(im,s,x,y,t,c=BR,tam=22,rot=-3): placa(im,s,x,y,t,c,PT if sum(c)>420 else BR,tam,rot)
# ── gente ──
TU=lambda t,b=1,o=1,br=0,**k: gente(t,0,(62,38,32),k.pop('r',VM),b,o,0,braco=br,**k)
MI=lambda t,b=1,o=1,br=0,**k: gente(t,1,(30,22,24),k.pop('r',AM),b,o,.7,braco=br,longo=True,**k)
JO=lambda t,b=1,o=1,br=0,**k: gente(t,2,(196,150,80),k.pop('r',VD),b,o,1.3,braco=br,**k)
SOG=lambda t,b=1,o=1,br=0: gente(t,0,(200,200,210),(150,80,170),b,o,.4,braco=br,aces=('oculos',),longo=True)
DOR=lambda t,b=2,o=1,br=0: gente(t,0,(214,214,220),(226,214,180),b,o,.3,braco=br,aces=('chapeu','bigode'))
HIP=lambda t,k=0,b=2,o=1,br=0: gente(t,(0,2,1)[k%3],[(150,90,50),(230,190,90),(40,26,26)][k%3],[(240,120,60),(130,90,190),(70,180,170)][k%3],b,o,k*.5,braco=br,longo=True,aces=(('barba','lenco'),('lenco',),('barba',))[k%3])
def trio(im,t,b=1,o=1,y=376,br=0): [fig(im,g(t,b if (int(t*6)+k)%3 else 1,o,br),(44,135,226)[k],y,t,k) for k,g in enumerate((TU,MI,JO))]

# ── extras das cenas ──
def baixo(c=VM,t=0,rot=0): s=carro(c,'',t,0); z=novo(s.width,s.height); w=s.crop((0,52,140,s.height)); z.paste(w,(0,52),w); q=s.crop((0,0,140,65)); z.paste(q,(0,9),q); d=ImageDraw.Draw(z); d.rectangle((0,0,140,8),fill=(0,0,0,0)); return z
def pastel(b=1): s=novo(110,66); d=ImageDraw.Draw(s); d.pieslice((6,6,104,110),180,360,fill=(236,176,90)); [d.rectangle((8+k*12,54,14+k*12,60),fill=(196,130,60)) for k in range(8)]; olhos(d,42,22,b); return contorno(s,2)
def proib(tx='E'): s=novo(70,120); d=ImageDraw.Draw(s); d.rectangle((32,56,38,116),fill=(150,156,176)); d.ellipse((4,4,66,66),fill=VM); d.ellipse((12,12,58,58),fill=BR); d.fontmode='1'; d.text((35-F(30).getlength(tx)/2,11),tx,font=F(30),fill=PT); d.line((16,18,54,52),fill=VM,width=6); return contorno(s,2)
def multa_(im,x,y,rot=6,e=.72): s=novo(60,74); d=ImageDraw.Draw(s); d.rectangle((6,6,54,68),fill=BR); d.rectangle((6,6,54,20),fill=VM); [d.rectangle((12,y_,48,y_+2),fill=(170,176,196)) for y_ in (28,36,44)]; d.rectangle((12,52,34,60),fill=AM); cola(im,contorno(s,2),x,y,e,rot)
def roca(im,y=300,n=7):
    d=ImageDraw.Draw(im); d.rectangle((0,y,L,A),fill=(150,100,66)); d.rectangle((0,y,L,y+2),fill=PT); [d.rectangle((0,q,L,q+3),fill=(120,78,52)) for q in range(y+14,A,16)]
    for k in range(n): x=20+k*40; d.rectangle((x-1,y-18,x+1,y+4),fill=(70,120,60)); [d.polygon([(x,y-18),(x+a,y-28+abs(a)//2),(x+a*.6,y-14)],fill=(70,170,80)) for a in (-13,13,-6,6)]
def bau(ab=0):
    s=novo(120,100); d=ImageDraw.Draw(s); d.rectangle((10,48,110,94),fill=(140,84,50)); d.pieslice((10,20,110,80) if not ab else (10,-4,110,56),180,360,fill=(170,104,62)); 
    if ab: d.rectangle((14,26,106,48),fill=(70,40,30)); [d.ellipse((x,38+k%2*4,x+16,52+k%2*4),fill=AM) for k,x in enumerate(range(14,98,12))]
    d.rectangle((10,48,110,56),fill=AM); d.rectangle((52,46,68,66),fill=AM); d.rectangle((58,52,62,60),fill=PT); return contorno(s,2)
def pa(): s=novo(40,110); d=ImageDraw.Draw(s); d.rectangle((17,8,23,74),fill=(196,140,90)); d.rectangle((8,4,32,11),fill=(120,70,46)); d.polygon([(8,70),(32,70),(32,92),(20,106),(8,92)],fill=(180,188,208)); return contorno(s,2)
def chinelo(): s=novo(60,110); d=ImageDraw.Draw(s); d.rounded_rectangle((8,6,50,104),20,fill=CI); d.rounded_rectangle((14,12,44,98),15,fill=(60,180,220)); d.line((29,26,12,54),fill=RO1,width=5); d.line((29,26,46,54),fill=RO1,width=5); return contorno(s,2)
def tomada(): s=novo(70,80); d=ImageDraw.Draw(s); d.rounded_rectangle((6,6,64,74),8,fill=BR); d.ellipse((18,22,52,58),fill=(206,212,226)); [d.ellipse((x,36,x+7,43),fill=PT) for x in (22,32,42)]; return contorno(s,2)
def wifi(c=AZ): s=novo(90,80); d=ImageDraw.Draw(s); [d.arc((45-r,50-r,45+r,50+r),225,315,fill=c,width=8) for r in (16,30,44)]; d.ellipse((38,44,52,58),fill=c); return contorno(s,2)
def arcond(): s=novo(110,60); d=ImageDraw.Draw(s); d.rounded_rectangle((6,6,104,44),6,fill=BR); d.rectangle((14,32,96,38),fill=(120,130,156)); d.rectangle((84,14,96,20),fill=VD); return contorno(s,2)
def xis(im,x,y,t,r=34):
    if t>0: s=novo(r*2+16,r*2+16); d=ImageDraw.Draw(s); d.line((8,8,r*2+8,r*2+8),fill=VM,width=10); d.line((r*2+8,8,8,r*2+8),fill=VM,width=10); cola(im,contorno(s,2),x,y,pop(t,.2))
def aviao(im,x,y): cola(im,aviaozinho(),x,y)
def caiaque(): s=novo(110,34); d=ImageDraw.Draw(s); d.polygon([(4,16),(24,6),(86,6),(106,16),(86,28),(24,28)],fill=AM); d.ellipse((42,9,68,24),fill=PT); return contorno(s,2)
def sudeste(im): return im
def lagoa(t,y=236):
    im=dia(t,y); d=ImageDraw.Draw(im); d.polygon([(0,y),(0,y-26),(60,y-44),(130,y-20),(200,y-50),(272,y-22),(272,y)],fill=(60,150,84)); d.line([(0,y-26),(60,y-44),(130,y-20),(200,y-50),(272,y-22)],fill=PT,width=2); im=agua(im,y,t,(50,140,150),(110,200,200)); d=ImageDraw.Draw(im)
    for k,x in enumerate((8,20,32,240,252,264)): d.rectangle((x,y+6-k%3*7,x+2,y+34),fill=(50,110,60)); d.rectangle((x-1,y-2-k%3*7,x+3,y+8-k%3*7),fill=(130,80,50))
    return im
def fila_(im,t,y,n=5,esc=.6,cs=None): [cola(im,(g:=[TU,MI,JO,SOG,TU][k%5])(t,0,0),30+k*52,y+int(math.sin(t*3+k)*2),esc,0,'b') for k in range(n)]
