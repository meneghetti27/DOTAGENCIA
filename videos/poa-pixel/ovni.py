"""Reel: 'Iam falar que eu tô louco' (luzes vistas por pilotos em POA, nov/2022)."""
import sys, subprocess
from pixel import *
NOITE=[(24,38,120),(44,62,170),(92,78,190),(170,92,182),(246,136,140)]
def est(im,t,ym=230):
    r=random.Random(4); d=ImageDraw.Draw(im)
    for _ in range(60):
        x,y,f=r.randrange(L),r.randrange(ym),r.random()*6
        if math.sin(t*3+f)>-.5: d.point((x,y),fill=BR); 
        if f>5.2: d.line((x-1,y,x+1,y),fill=(220,226,255)); d.line((x,y-1,x,y+1),fill=(220,226,255))
def nuv(im,t,l,c=(150,130,214),c2=(112,98,186)):
    for x,y,w,v in l: cola(im,nuvem(w,c,c2),(x-t*v+60)%(L+120)-60,y)
def lua(im,x,y):
    s=novo(44,44); d=ImageDraw.Draw(s); d.ellipse((4,4,38,38),fill=(255,244,200)); d.ellipse((11,12,17,18),fill=(232,214,160)); d.ellipse((23,22,31,30),fill=(232,214,160)); d.ellipse((25,9,29,13),fill=(232,214,160)); cola(im,contorno(s,2),x,y)
def fig(im,b,x,y,t,f=0,esc=1): cola(im,b,x,y+int(abs(math.sin(t*5+f))*-3),esc,anc='t')
def pisc(t,f=0): return (t+f)%2.3<.11

# --- cenário de POA ---
def _sk():
    s=novo(L+60,190); r=random.Random(21); jan=[]
    fun=novo(L+60,190); d=ImageDraw.Draw(fun); x=-6
    while x<L+60:
        w=r.randrange(18,32); h=r.randrange(60,118)
        if 78<x<205: h=min(h,78)
        c=r.choice([(74,66,150),(86,74,164),(64,60,140)]); d.rectangle((x,176-h,x+w,190),fill=c); d.rectangle((x+w-4,176-h,x+w,190),fill=tuple(v-18 for v in c))
        if r.random()<.4: d.rectangle((x+5,170-h,x+13,176-h),fill=c)
        for yy in range(176-h+7,166,9):
            for xx in range(x+4,x+w-7,7):
                if r.random()<.55: d.rectangle((xx,yy,xx+3,yy+4),fill=r.choice([(255,214,110),(255,236,170),(120,190,240)]))
        x+=w+r.randrange(1,5)
    s=contorno(fun,1,(30,26,72))
    g=novo(L+60,190); d=ImageDraw.Draw(g); T,T1,T2=(214,122,86),(240,160,112),(160,82,72)
    d.rectangle((88,118,190,178),fill=T); d.rectangle((88,118,190,122),fill=T1); d.rectangle((182,122,190,178),fill=T2); d.rectangle((108,98,170,118),fill=T); d.rectangle((108,98,170,101),fill=T1)
    for q in range(95,180,13): d.rectangle((q,129,q+7,166),fill=PT); d.rectangle((q+1,130,q+6,165),fill=(255,214,110)); d.rectangle((q+1,146,q+6,147),fill=T2)
    for q in range(114,166,13): d.rectangle((q,105,q+6,112),fill=(255,214,110))
    d.polygon([(196,178),(201,20),(217,20),(222,178)],fill=T); d.polygon([(196,178),(201,20),(205,20),(203,178)],fill=T1); d.polygon([(215,178),(212,20),(217,20),(222,178)],fill=T2); d.rectangle((198,16,220,23),fill=BR); d.rectangle((198,34,219,42),fill=(230,60,62)); d.rectangle((198,16,220,18),fill=T2)
    g=contorno(g,2); s.paste(g,(0,0),g); return s
SK=_sk()
def orla(t,y=302,agua=True):
    im=degrade(NOITE,0,300); est(im,t); lua(im,232,150); nuv(im,t,[(40,150,58,5),(180,196,46,8)])
    im.paste(SK,(-22,y-178),SK); d=ImageDraw.Draw(im)
    if int(t*2)%2: d.rectangle((185,y-166,188,y-163),fill=(255,60,60))
    d.rectangle((0,y,L,A),fill=(34,84,170)); d.rectangle((0,y,L,y+2),fill=PT)
    a=np.array(im); m=(YY>y+3)&(((YY-y)/170+BT*.35)>.55); a[m]=(26,62,138); im.paste(Image.fromarray(a)); d=ImageDraw.Draw(im); r=random.Random(3)
    for i in range(34): yy=y+8+r.randrange(150); xx=(r.randrange(L+40)+int(t*9*(1 if i%2 else -1)))%(L+40)-20; w=r.randrange(8,24); d.rectangle((xx,yy,xx+w,yy+1),fill=r.choice([(92,150,226),(246,170,130),(92,150,226)]))
    for i in range(12): w=8+int(abs(math.sin(t*3+i))*9); d.rectangle((187-w//2,y+7+i*5,187+w//2,y+8+i*5),fill=(226,138,104))
    return im
def grama(im,y,c=(44,130,78),c2=(32,100,66)):
    d=ImageDraw.Draw(im); d.rectangle((0,y,L,A),fill=c); d.rectangle((0,y,L,y+2),fill=PT)
    a=np.array(im); m=(YY>y+3)&(((YY-y)/90+BT*.5)>.7); a[m]=c2; im.paste(Image.fromarray(a))
GAU=lambda t,b=1,o=2:(boneco(0,(92,56,36),VD,b,o,pisc(t),('boina','lenco','cuia')),boneco(1,(40,26,26),VM,b,o,pisc(t,.7),longo=True),boneco(2,(58,38,32),(238,176,52),b,o,pisc(t,1.4),('chapeu','lenco','bigode')))
def plateia(im,t,y=382,b=1,o=2,d=0):
    for k,(p,x) in enumerate(zip(GAU(t,b if int(t*6)%3 else 0,o),(40,135,231))): fig(im,p,x,y-(4 if k==1 else 0),t,k*2)

# --- cabine de frente (nariz do avião) ---
def nariz(t,p1,p2,cx=135,cy=250):
    s=novo(L,250); d=ImageDraw.Draw(s); W,W2=(240,243,250),(188,198,224)
    d.polygon([(0,176),(80,150),(80,190),(0,206)],fill=W2); d.polygon([(L,176),(190,150),(190,190),(L,206)],fill=W2)
    for x in (22,228): d.ellipse((x-14,186,x+34,234),fill=(90,102,150)); d.ellipse((x-6,194,x+26,226),fill=PT); a=t*14; d.line((x+10-math.cos(a)*14,210-math.sin(a)*14,x+10+math.cos(a)*14,210+math.sin(a)*14),fill=(170,180,216),width=3)
    d.ellipse((38,8,232,236),fill=W); d.pieslice((38,8,232,236),20,160,fill=W2); d.polygon([(44,142),(226,142),(222,158),(48,158)],fill=AZ)
    q=[(54,122),(66,52),(204,52),(216,122)]; d.polygon(q,fill=(38,52,104)); d.polygon([(66,52),(204,52),(207,68),(63,68)],fill=(58,78,146))
    s=contorno(s,2); 
    v=novo(L,250)
    for p,x in ((p1,98),(p2,172)): v.paste(p,(x-38,44+int(abs(math.sin(t*6+x))*-3)),p)
    m=Image.new('L',(L,250),0); ImageDraw.Draw(m).polygon([(56,120),(68,54),(202,54),(214,120)],fill=255); k=np.minimum(np.array(m),np.array(v)[...,3]); s.paste(v,(0,0),Image.fromarray(k))
    d=ImageDraw.Draw(s); d.line(q+[q[0]],fill=PT,width=3); d.rectangle((133,52,137,122),fill=PT); d.line((70,60,60,116),fill=(150,200,250)); d.rectangle((126,176,144,194),fill=(255,236,160)); d.rectangle((126,176,144,178),fill=PT); d.rectangle((126,192,144,194),fill=PT)
    return s
def pil(t,pe=0,b=1,o=2,ol=(0,-2),q=True,f=0): return boneco(pe,(60,38,34) if pe!=1 else (30,22,24),(238,242,250),b,o,pisc(t,f),('piloto','fone')+(('quepe',) if q else ()),olhar=ol)

def c1(t):
    im=degrade(NOITE,0,400); est(im,t,200); nuv(im,t,[(30,330,80,40),(150,362,96,60),(240,410,80,52),(80,436,100,70)],(232,190,226),(190,146,206))
    tres(im,135,158,86,t,7,.36); ol=(int(math.cos(t*2.8)*3),-3)
    s=nariz(t,pil(t,0,1,2,ol),pil(t,1,1 if t>.7 else 0,2,ol,f=1)); cola(im,s,135+math.sin(t*2)*2,318+math.sin(t*3)*3); return im
def c2(t):
    im=orla(t); cola(im,aviaozinho(),-60+t*82,150+math.sin(t*4)*2)
    if int(t*3)%2: estrela_luz(im,-60+t*82+58,152,3,1,(255,240,180))
    grama(im,398); plateia(im,t,372,2,1); placa(im,'NOVEMBRO DE 2022',135,210,t-1.0,AM); return im
def balao(im,ls,x,y,t,rabo=-1):
    q=pop(t,.25)
    if q<=.05: return
    w=max(int(F(17).getlength(l)) for l in ls)+22; h=len(ls)*20+14; s=novo(w+6,h+20); d=ImageDraw.Draw(s); d.rectangle((3,3,w,h),fill=BR); cx=w//2+rabo*w//4; d.polygon([(cx-7,h),(cx+7,h),(cx+rabo*8,h+13)],fill=BR); d.fontmode='1'
    for i,l in enumerate(ls): d.text((3+(w-F(17).getlength(l))//2,7+i*20),l,font=F(17),fill=PT)
    cola(im,contorno(s,2),x,y,q)
def c3(t):
    im=degrade(NOITE,0,420); est(im,t,240); nuv(im,t,[(30,300,70,26),(200,322,80,34)],(232,190,226),(190,146,206))
    estrela_luz(im,218,150+math.sin(t*3)*4,6+int(t*5)%2); d=ImageDraw.Draw(im)
    # interior: janela lateral grande com o piloto
    s=novo(L,260); d=ImageDraw.Draw(s); d.rectangle((0,150,L,260),fill=(58,70,124)); d.rectangle((0,150,L,156),fill=(98,114,178))
    for k in range(9): d.rectangle((12+k*29,170,30+k*29,186),fill=(20,28,60)); c=[VD,AM,VM,CI][(k+int(t*4))%4]; d.rectangle((15+k*29,173,15+k*29+4+(k*5+int(t*8))%9,176),fill=c); d.rectangle((15+k*29,179,20+k*29,182),fill=[AM,CI][k%2])
    p=pil(t,2,1 if int(t*8)%2 and t<2.7 else 0,1,(3,-3)); im.paste(p.resize((114,210),0),(30,236),p.resize((114,210),0)); s=contorno(s,2); im.paste(s,(0,236),s)
    balao(im,['TEM ALGUM','OBJETO AÍ?'],150,196,t-.7); return im
def radar(s,cx,cy,r,t,pts=()):
    d=ImageDraw.Draw(s); d.ellipse((cx-r-6,cy-r-6,cx+r+6,cy+r+6),fill=(120,132,184)); d.ellipse((cx-r-2,cy-r-2,cx+r+2,cy+r+2),fill=PT); d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(12,64,52)); a=math.degrees(t*2.6)%360
    d.pieslice((cx-r,cy-r,cx+r,cy+r),a-70,a,fill=(24,112,78)); d.pieslice((cx-r,cy-r,cx+r,cy+r),a-28,a,fill=(52,176,104))
    for k in (.36,.68,1): d.ellipse((cx-r*k,cy-r*k,cx+r*k,cy+r*k),outline=(60,190,116))
    d.line((cx-r,cy,cx+r,cy),fill=(40,140,90)); d.line((cx,cy-r,cx,cy+r),fill=(40,140,90)); b=math.radians(a); d.line((cx,cy,cx+math.cos(b)*r,cy+math.sin(b)*r),fill=(180,255,190),width=3)
    for x,y in pts: d.rectangle((cx+x-2,cy+y-2,cx+x+2,cy+y+2),fill=(180,255,190))
def c4(t):
    im=degrade(NOITE,0,300); est(im,t,240); d=ImageDraw.Draw(im); d.rectangle((0,264,L,A),fill=(38,46,84))
    d.polygon([(110,264),(160,264),(250,340),(20,340)],fill=(60,66,104))
    for i in range(7): k=(i/7)**1.6; y=266+k*70; w=26+k*92; [d.rectangle((135+e*w-1,y,135+e*w+2,y+2),fill=AM if (i+int(t*6))%3 else BR) for e in (-1,1)]
    for x in (60,210): d.rectangle((x-3,120,x+3,340),fill=(70,80,134)); d.line((x-4,120,x-4,340),fill=PT); d.line((x+4,120,x+4,340),fill=PT)
    b=boneco(1,(44,26,30),(66,150,214),1 if .6<t<1.5 and int(t*8)%2 else 0,1,pisc(t),('fone',),olhar=(2,1),longo=True); b=b.resize((152,280),0); im.paste(b,(18,178+int(math.sin(t*3)*2)),b)
    s=novo(); d=ImageDraw.Draw(s); d.rectangle((0,372,L,A),fill=(92,104,164)); d.rectangle((0,372,L,378),fill=(136,150,210)); radar(s,208,346,42,t,((-14,10),(16,-18)))
    for k in range(6): d.rectangle((16+k*22,392,30+k*22,402),fill=[VM,AM,VD,CI][(k+int(t*3))%4])
    s=contorno(s,2); im.paste(s,(0,0),s); placa(im,'NEGATIVO!',150,182,t-.6,VM,BR,26,-5); return im
def c5(t):
    im=Image.new('RGB',(L,A),(60,44,132)); d=ImageDraw.Draw(im)
    for k in range(16):
        a=k*math.pi/8+t*.35
        if k%2: d.polygon([(135,300),(135+math.cos(a)*420,300+math.sin(a)*420),(135+math.cos(a+math.pi/8)*420,300+math.sin(a+math.pi/8)*420)],fill=(84,60,164))
    z=1.0+min(t,3.4)*.035; f=t>1.7; tr=random.Random(int(t*15)); sh=(tr.randrange(-2,3),tr.randrange(-2,3)) if 1.9<t<2.5 else (0,0)
    b=pil(t,2,(1 if int(t*7)%2 else 0) if t<3 else 0,2,(int(math.sin(t*5)*3),-1)); b=b.resize((int(190*z),int(350*z)),0); cola(im,b,135+sh[0],136+sh[1],anc='t')
    d=ImageDraw.Draw(im)
    for k,(x,v) in enumerate(((66,46),(208,58),(196,40))):
        y=205+(t*v+k*40)%110; s=novo(16,22); q=ImageDraw.Draw(s); q.polygon([(8,3),(13,12),(8,18),(3,12)],fill=(130,214,255)); q.rectangle((6,11,7,13),fill=BR); cola(im,contorno(s,2),x,y)
    if f:
        placa(im,'LOUCO?!',135,414,t-1.75,VM,BR,32,-6)
    return im
def c6(t):
    im=degrade(NOITE,0,440); est(im,t,330); nuv(im,t,[(40,386,90,30),(170,408,100,44),(250,370,70,24)],(232,190,226),(190,146,206))
    tres(im,135,205,78,t,9+int(t*6)%2,.72,3.4); d=ImageDraw.Draw(im)
    nuv(im,t+4,[(20,438,110,60),(140,452,120,72),(230,444,100,60)],BR,(214,196,232)); cola(im,aviaozinho(),135+math.sin(t*1.6)*12,372+math.sin(t*3)*4)
    placa(im,'BEM FORTE!',194,302,t-1.9,CI,PT,17,5); return im
BRA=json.load(open(f'{AQ}/dados/brasil.json')); prj=lambda lo,la:(10+(lo+74)*6.2,106+(5.5-la)*6.2); CN,PO=prj(-43.97,-19.63),prj(-51.17,-29.99)
def _mapa():
    im=degrade([(30,104,196),(26,84,170)],0,A); d=ImageDraw.Draw(im); r=random.Random(6)
    for _ in range(50): x,y=r.randrange(L),r.randrange(A); d.rectangle((x,y,x+r.randrange(6,16),y),fill=(74,150,226))
    p=[prj(*c[:2]) for c in BRA]; s=novo(); d=ImageDraw.Draw(s); d.polygon(p,fill=(64,176,88)); s2=novo(); ImageDraw.Draw(s2).polygon([(x,y+6) for x,y in p],fill=(214,188,120)); s2=contorno(s2,2); im.paste(s2,(0,0),s2)
    a=np.array(s); m=(a[...,3]>0)&(((XX+YY)/420+BT*.25)>.72); a[m]=(46,146,78,255); s=Image.fromarray(a); d=ImageDraw.Draw(s)
    for x,y in ((60,150),(92,170),(120,140),(74,190),(150,200),(130,170),(110,196)): d.ellipse((x-9,y-7,x+9,y+7),fill=(34,112,64)); d.ellipse((x-6,y-7,x+3,y),fill=(72,160,86))
    s=contorno(s,2); im.paste(s,(0,0),s); return im
MAPA=_mapa()
def c7(t):
    im=MAPA.copy(); p=min(1,max(0,(t-.55)/1.9)); p=p*p*(3-2*p); q=lambda u:(CN[0]+(PO[0]-CN[0])*u+math.sin(u*3.14)*20,CN[1]+(PO[1]-CN[1])*u+math.sin(u*3.14)*8); d=ImageDraw.Draw(im)
    for i in range(int(p*16)): a,b=q(i/16),q((i+.55)/16); d.line((*a,*b),fill=PT,width=6); d.line((*a,*b),fill=AM,width=3)
    for (x,y),c in ((CN,VM),(PO,VM)): d.ellipse((x-7,y-7,x+7,y+7),fill=PT); d.ellipse((x-5,y-5,x+5,y+5),fill=c); d.rectangle((x-1,y-1,x+1,y+1),fill=BR)
    placa(im,'CONFINS',214,CN[1]-26,t-.25,BR,PT,15,4); placa(im,'POA',PO[0]-44,PO[1]+8,t-.45,BR,PT,15,-4)
    x,y=q(p); tres(im,x+16,y-18,15,t,3,.7,4); a=aviaozinho(lado=-1).resize((66,37),0); cola(im,a,x,y,1,28)
    placa(im,'+ DE 1.000 KM!',178,408,t-2.2,AM,PT,20,-4); return im
def c8(t):
    im=Image.new('RGB',(L,A),(22,60,72)); d=ImageDraw.Draw(im)
    for y in range(0,A,16): d.rectangle((0,y,L,y+7),fill=(26,70,82))
    s=novo(); radar(s,135,232,88,t); s=contorno(s,2); im.paste(s,(0,0),s); d=ImageDraw.Draw(im); d.rectangle((0,392,L,A),fill=(60,74,110)); d.rectangle((0,392,L,394),fill=PT)
    M=(88,120,84); 
    for k,(x,pe) in enumerate(((44,0),(226,1))): fig(im,boneco(pe,(50,34,30),(64,96,150),0 if t<1.4 else 1,1 if t<1.4 else 2,pisc(t,k),('quepe',),olhar=(3-6*k,-3)),x,374,t,k)
    placa(im,'NADA!',135,232,t-1.35,VM,BR,40,-6); return im
def c9(t):
    im=orla(t); 
    for k,(x,y,l) in enumerate(((58,146,1),(212,166,-1),(66,218,1),(206,238,-1))):
        q=pop(t-.25-k*.38,.25)
        if q>.05:
            w=aviaozinho(lado=l).resize((84,47),0); X=x+math.sin(t*2+k)*5; cola(im,w,X,y,q)
            if t>1.9: tres(im,X,y-26,17,t+k,3,.5,4)
    grama(im,398); plateia(im,t,372,1,2); placa(im,'DE NOVO!',135,300,t-2.0,VM,BR,22,5); return im
def c10(t):
    im=degrade([(20,16,64),(34,28,104),(28,54,150)],0,A); est(im,t,330)
    s=novo(100,100); d=ImageDraw.Draw(s)
    for k in range(12): a=k*math.pi/6+t*.6; d.polygon([(50+math.cos(a)*44,50+math.sin(a)*44),(50+math.cos(a+.24)*30,50+math.sin(a+.24)*30),(50+math.cos(a-.24)*30,50+math.sin(a-.24)*30)],fill=(255,170,40))
    d.ellipse((18,18,82,82),fill=(255,214,60)); 
    for x in (37,57): d.rectangle((x,40,x+6,50),fill=PT); d.rectangle((x+1,41,x+2,43),fill=BR)
    d.rectangle((40,58,60,61),fill=PT); d.rectangle((37,55,40,58),fill=PT); d.rectangle((60,55,63,58),fill=PT); d.rectangle((27,54,33,57),fill=(255,150,60)); d.rectangle((67,54,73,57),fill=(255,150,60)); cola(im,contorno(s,2),52,176)
    d=ImageDraw.Draw(im); d.ellipse((-110,392,380,900),fill=PT); d.ellipse((-108,395,378,898),fill=(48,130,220)); 
    for x,y,w,h in ((20,414,80,26),(120,404,70,34),(190,430,60,20)): d.ellipse((x,y,x+w,y+h),fill=(70,176,96))
    sx,sy=182,250+math.sin(t*2)*4
    if t>.9:
        q=min(1,(t-.9)*4); a=np.array(im)
        def fx(x0,y0,x1,y1,w0,w1,c,f):
            k=((XX-x0)*(x1-x0)+(YY-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2); D=np.hypot(XX-(x0+(x1-x0)*k),YY-(y0+(y1-y0)*k)); m=(k>0)&(k<f)&(D<w0+(w1-w0)*k); o=.5; a[m]=a[m]*(1-o)+np.array(c)*o
        fx(88,192,sx,sy,5,9,(255,220,90),q)
        if t>1.3: fx(sx,sy,120,410,7,40,CI,min(1,(t-1.3)*4))
        im=Image.fromarray(a.astype('uint8'))
    s=novo(150,70); d=ImageDraw.Draw(s)
    for e in (0,1): x=4 if e==0 else 98; d.rectangle((x,20,x+46,48),fill=(48,104,212)); [d.line((x+k,20,x+k,48),fill=(140,190,255)) for k in (11,23,35)]; d.line((x,34,x+46,34),fill=(140,190,255))
    d.rectangle((50,30,98,37),fill=(150,160,196)); d.rectangle((56,14,94,54),fill=(232,236,246)); d.rectangle((56,14,62,54),fill=(184,194,220)); [d.rectangle((x,26,x+4,33),fill=PT) for x in (67,81)]; d.rectangle((71,40,81,43),fill=(200,60,80)); d.rectangle((73,4,77,14),fill=(184,194,220)); d.rectangle((71,2,79,6),fill=VM)
    cola(im,contorno(s,2),sx,sy,1,-8)
    if t>1.1: estrela_luz(im,sx-22,sy-16,8+int(t*8)%3,1,(255,240,170))
    placa(im,'REFLEXO DO SOL',135,318,t-1.7,AM,PT,20,4); return im
def c11(t):
    im=orla(t,288); tres(im,135,150,50,t,5,.4); grama(im,392)
    placa(im,'A) AVISAVA',78,216,t-.9,VD,BR,19,-3); placa(im,'B) FICAVA QUIETO',160,258,t-1.6,VM,BR,19,3)
    q=pop(t-2.1,.3); q>.05 and cola(im,querochero(t),222,246+int(math.sin(t*4)*1.5)-abs(int(math.sin(t*6)*4)),q,anc='b')
    for k,(p,x) in enumerate(zip(GAU(t,2 if int(t*3)%2 else 1,1),(40,135,231))): fig(im,p,x,378,t,k*2)
    return im
CENAS=[(c1,3.4,'"IAM FALAR QUE','EU TÔ LOUCO"','Um *piloto viu isso chegando em *Porto *Alegre.'),
(c2,3.3,'SÁBADO À NOITE','EM PORTO ALEGRE','Era *novembro de *2022. Tudo normal.'),
(c3,3.5,'UM PILOTO','CHAMA A TORRE','Tem algum *objeto perto de *Porto *Alegre?'),
(c4,2.7,'A TORRE','RESPONDE:','*Negativo. Nada ali.'),
(c5,3.7,'AÍ OUTRO PILOTO','ABRE O JOGO','Eu ia informar, mas iam falar que eu tô *louco.'),
(c6,3.7,'TRÊS LUZES','EM ESPIRAL','São *três *luzes, *girando entre elas.'),
(c7,3.9,'E VINHA DESDE','MINAS GERAIS!','Ele via aquilo desde *Confins, a mais de *mil *km.'),
(c8,3.0,'E O RADAR','DA FAB?','A *Força *Aérea olhou. *Nada.'),
(c9,3.7,'3 NOITES DEPOIS','4 AVIÕES VIRAM','Pilotos de *quatro *aviões viram *luzes de novo.'),
(c10,3.9,'O MAIS PROVÁVEL?','SATÉLITE!','Pra astrônomos, era o *sol batendo em *satélites.'),
(c11,4.2,'E TU, LÁ EM CIMA?','FALAVA OU NÃO?','E tu? *Avisava a torre ou ficava *quieto?')]
def pal(s,dur):
    w=s.split(); i0,i1=.25,dur-.75; tot=sum(len(x)+2 for x in w); o=[];t=i0
    for x in w: d=(len(x)+2)/tot*(i1-i0); o.append((x.replace('*',''),t,t+d,'*' in x)); t+=d
    return o
PAL=[pal(c[4],c[1]) for c in CENAS]; DUR=sum(c[1] for c in CENAS); TR=.22
def quadro(T):
    t=T%DUR; i=0
    while t>=CENAS[i][1]: t-=CENAS[i][1]; i+=1
    f,dur,a,b,_=CENAS[i]; im=f(t).convert('RGB'); titulo(im,a,b,t); legenda(im,PAL[i],t); d=ImageDraw.Draw(im); d.fontmode='1'
    
    if t>dur-TR: cortina(im,(t-dur+TR)/TR,[AM,VM,CI][i%3])
    elif t<TR and T>.3: descortina(im,None,t/TR,[AM,VM,CI][(i-1)%3])
    return acaba(im)
NARRA=('misterio',[(c1,'"IAM FALAR QUE','EU TÔ LOUCO"','Um *piloto viu isso aqui chegando em *Porto *Alegre.'),
(c2,'SÁBADO À NOITE','EM PORTO ALEGRE','Era um *sábado à noite, *novembro de *2022.=6'),
(c3,'UM PILOTO','CHAMA A TORRE','Tem algum reporte de algum *objeto, praticamente sobre *Porto *Alegre, um pouquinho ao sul?',dict(voz='p1',de=5,radio=1)),
(c4,'A TORRE','RESPONDE:','*Negativo.',dict(voz='c1',radio=1,pre=.7,min=2.4)),
(c5,'AÍ OUTRO PILOTO','ABRE O JOGO','Ah, ia informar vocês... mas iam falar que eu tô *louco.',dict(voz='p2',radio=1)),
(c6,'TRÊS LUZES','EM ESPIRAL','São *três *luzes, girando em *espiral entre elas. Bem *forte.',dict(voz='p3',de=12,radio=1)),
(c7,'E VINHA DESDE','MINAS GERAIS!','Ele vinha vendo aquilo desde *Confins, em *Minas. São mais de *mil *quilômetros!'),
(c8,'E O RADAR','DA FAB?','A *Força *Aérea olhou os radares. *Nada.'),
(c9,'3 NOITES DEPOIS','4 AVIÕES VIRAM','Três noites depois, pilotos de *quatro *aviões viram *luzes de novo.'),
(c10,'O MAIS PROVÁVEL?','SATÉLITE!','Pra *astrônomos, o mais provável era o *sol batendo em *satélites.'),
(c11,'E TU, LÁ EM CIMA?','FALAVA OU NÃO?','E tu? *Avisava a torre, ou ficava *quieto?')])
if __name__=='__main__':
    if sys.argv[1]=='folha':
        q=float(sys.argv[2]) if len(sys.argv)>2 else .72; T=0; fs=[]
        for c in CENAS: fs.append(quadro(T+c[1]*q)); T+=c[1]
        fs.append(quadro(CENAS[0][1]-.1)); g=Image.new('RGB',(L*6,A*2)); [g.paste(Image.fromarray(x),(i%6*L,i//6*A)) for i,x in enumerate(fs)]; g.save(sys.argv[3])
    else:
        from multiprocessing import Pool
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {L}x{A} -r 30 -i - -vf scale=1080:1920:flags=neighbor -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -movflags +faststart {sys.argv[2]}'.split(),stdin=subprocess.PIPE)
        with Pool(4) as po:
            for q in po.imap(quadro,[n/30 for n in range(int(DUR*30))],8): p.stdin.write(q.tobytes())
        p.stdin.close(); p.wait(); print(DUR)
