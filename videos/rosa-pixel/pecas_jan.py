"""Peças do lote de 1/1/2027: siri, chinelo falante, morro falante, piscina natural, ilha, satélite, TV, telejornal, tribunal, 2050."""
from cenas import *
from poa2050 import fut, voa, drone, cuia
def olhao(s,x,y,e=2,b=1,o=1): z=novo(50,40); olhos(ImageDraw.Draw(z),6,6,b,o); z=z.resize((50*e,40*e),0); s.paste(z,(x,y),z)
def siri(b=1,o=1,cor=(240,100,60)):
    def k(t=0):
        s=novo(130,100); d=ImageDraw.Draw(s); e=esc_(cor,.75); p=int(math.sin(t*9)*4)
        for i in range(3): d.line((36-i*4,66+i*6,14-i*3,80+i*5+(p if i%2 else -p)),fill=e,width=5); d.line((94+i*4,66+i*6,116+i*3,80+i*5+(-p if i%2 else p)),fill=e,width=5)
        d.line((34,56,18,36+p),fill=e,width=7); d.line((96,56,112,36-p),fill=e,width=7)
        for x,y in ((16,28+p),(114,28-p)): d.ellipse((x-13,y-14,x+13,y+12),fill=cor); d.polygon([(x-5,y-16),(x+5,y-16),(x,y-2)],fill=(0,0,0,0))
        d.ellipse((28,42,102,86),fill=cor); olhos(d,52,50,b,o); return contorno(s,2)
    return k
def chin(b=1,o=1): 
    def k(t=0): s=chinelo(); d=ImageDraw.Draw(s); olhos(d,20,60,b,o); return s
    return k
def BM(b=1,o=1):
    def f(t):
        im=dia(t,330); d=ImageDraw.Draw(im); q=int(math.sin(t*3)*2)
        d.ellipse((8,132+q,262,470),fill=PT); d.ellipse((11,135+q,259,470),fill=(84,170,92)); d.ellipse((30,146+q,150,250),fill=(110,196,108))
        for x,y in ((40,206),(224,206),(60,176),(208,180)): arv(x,y+q+14,im,t)
        olhao(im,75,180+q,2,b,o); return im
    return f
def PN(t):
    im=mar(t,196); d=ImageDraw.Draw(im); R=(120,112,124); d.ellipse((20,226,250,330),fill=PT); d.ellipse((24,230,246,326),fill=(70,206,214))
    for k in range(5): x=60+k*32; y=262+k%2*22+int(math.sin(t*2+k)*2); d.rectangle((x,y,x+16,y+2),fill=(190,246,246))
    for k,(x,y,r) in enumerate(((18,250,26),(40,222,22),(82,212,20),(126,206,22),(172,210,22),(216,222,24),(250,250,28),(14,296,30),(256,300,30))): d.ellipse((x-r-2,y-r*.7-2,x+r+2,y+r*.8+2),fill=PT); d.ellipse((x-r,y-r*.7,x+r,y+r*.8),fill=esc_(R,1+.12*(k%3))); d.ellipse((x-r*.6,y-r*.55,x+r*.2,y-r*.1),fill=esc_(R,1.35))
    d.rectangle((0,330,L,A),fill=(130,120,134)); d.rectangle((0,328,L,331),fill=PT); return im
def IL(t):
    im=mar(t,226); d=ImageDraw.Draw(im); d.polygon([(62,250),(82,214),(120,190),(160,184),(196,208),(214,250)],fill=PT); d.polygon([(66,248),(86,216),(122,193),(158,187),(193,211),(210,248)],fill=(70,156,88)); d.polygon([(66,248),(210,248),(220,258),(54,258)],fill=(150,130,120)); d.polygon([(88,216),(122,194),(156,188),(120,214)],fill=(110,190,104))
    d.polygon([(0,344),(110,326),(272,338),(272,A),(0,A)],fill=(250,222,164)); return im
def LUZ(t): im=baia(t); return im
def SAT(n,ano):
    f=mapa_('')
    def g(t):
        im=f(t); d=ImageDraw.Draw(im); r=random.Random(5)
        for k in range(n):
            x,y=r.randrange(4,104),r.randrange(104,318)
            if 20<x<74 and 184<y<236: continue
            if t*n*1.6>k: d.rectangle((x-1,y-1,x+8,y+7),fill=PT); d.rectangle((x,y,x+7,y+6),fill=(VM,BR,LJ,(230,220,210))[k%4])
        placa(im,ano,196,150,t+.2,AM,PT,40,3); return im
    return g
def TV(fundo,s='',c=VM):
    def k(t=0):
        z=fundo(t).crop((0,120,L,320)).copy()
        if s: d=ImageDraw.Draw(z); d.rectangle((0,150,L,200),fill=c); tt(d,s,135,146,cabe(s,44,250),BR if sum(c)<420 else PT)
        return tv(170,120,z)
    return k
def NEWS(faixa,ic=None):
    def f(t):
        im=raios((30,50,130),(40,64,154),t,135,205); d=ImageDraw.Draw(im); d.rectangle((24,136,246,262),fill=PT); d.rectangle((28,140,242,258),fill=(20,30,80)); 
        if ic: ic(im,t)
        d=ImageDraw.Draw(im); d.rectangle((0,272,L,302),fill=VM); d.rectangle((0,270,L,273),fill=PT); d.rectangle((0,301,L,304),fill=PT); d.rectangle((0,273,70,301),fill=BR); tt(d,'ROSA',35,275,22,VM); z=cabe(faixa,20,190); tt(d,faixa,170,276,z,BR); return im
    return f
def TRI(t):
    im=Image.new('RGB',(L,A),(150,96,62)); d=ImageDraw.Draw(im); [d.rectangle((x,130,x+2,330),fill=(120,74,48)) for x in range(0,L,30)]; d.rectangle((0,128,L,132),fill=PT); d.rectangle((0,0,L,128),fill=(110,66,44)); d.rectangle((60,250,210,330),fill=PT); d.rectangle((63,253,207,330),fill=(196,140,90)); d.rectangle((54,244,216,256),fill=PT); d.rectangle((56,246,214,254),fill=(224,170,110)); d.rectangle((0,330,L,A),fill=(96,58,44)); return im
def juiz(t,b=1,o=1): 
    s=boneco(1,(236,236,244),(36,36,52),b,o,pisc(t),('oculos',),longo=True); d=ImageDraw.Draw(s); d.rectangle((30,58,46,76),fill=BR); return contorno(s,1)
def JZ(b=1,o=1): return lambda im,t: (cola(im,juiz(t,b,o),135,248,.95,0,'b'),cola(im,martelo(t),222,232,.9)) and None
def GS(c=VM,x=135,y=322,e=1.1,t0=0): return S(lambda t:gsol(c),x,y,t0,e,0,'b')
def F5(t):
    im=fut(t); im=baia(t,1,236,im); cola(im,voa(AM,t),(t*110)%380-60,150,.7); return im
def oc(im,xs=(44,135,226)):
    d=ImageDraw.Draw(im); [d.rectangle((x-24,268,x+24,280),fill=PT) or d.rectangle((x-22,270,x+22,278),fill=CI) for x in xs]
def lancha(t): return barco(AZ)
def mochila(t=0): s=novo(80,90); d=ImageDraw.Draw(s); d.rounded_rectangle((12,14,68,84),14,fill=LJ); d.rounded_rectangle((20,46,60,78),6,fill=esc_(LJ,.8)); d.arc((28,2,52,26),180,360,fill=LJ,width=6); d.rectangle((36,46,44,54),fill=AM); return contorno(s,2)
def nota_(v): 
    def k(t=0): s=novo(120,64); d=ImageDraw.Draw(s); d.rectangle((6,6,114,58),fill=(120,200,140)); d.rectangle((12,12,108,52),outline=(60,140,90),width=3); tt(d,v,60,14,30,(30,90,60)); return contorno(s,2)
    return k
def notebook(t=0): s=novo(130,90); d=ImageDraw.Draw(s); d.rounded_rectangle((20,6,110,64),5,fill=(60,66,92)); d.rectangle((26,12,104,58),fill=(120,200,250)); [d.rectangle((32,y,32+w,y+4),fill=BR) for y,w in ((20,50),(30,36),(40,56))]; d.polygon([(20,64),(110,64),(124,80),(6,80)],fill=(170,178,200)); return contorno(s,2)
def cooler(t=0): s=novo(110,80); d=ImageDraw.Draw(s); d.rectangle((8,28,102,74),fill=VM); d.rectangle((4,14,106,30),fill=BR); d.arc((26,2,84,40),180,360,fill=(200,206,224),width=5); return contorno(s,2)
def crocs(t=0): return tenis()
def G(*a): return a
HI=lambda b=1,o=1,br=0: lambda im,t: fig(im,HIP(t,0,b,o,br),135,376,t)
SI=lambda b=1,o=1,x=135,y=374,e=1.3,cor=(240,100,60): S(siri(b,o,cor),x,y,0,e,0,'b',3)
# ── revisão: praia ao amanhecer, lagoa ao entardecer, morro largo, falante embaixo da legenda ──
def AB(t): return baia(t,0,236,degrade([(70,60,150),(220,110,140),(255,190,120)],0,236))
def LGT(t): a=np.array(LG(t).convert('RGB')).astype(float)*np.array([1.25,.74,.72])+np.array([26,8,20]); im=Image.fromarray(np.clip(a,0,255).astype('uint8')); sol(im,70,150,t,18); return im
def BM(b=1,o=1):
    def f(t):
        im=dia(t,480); q=int(math.sin(t*3)*2)
        for x,y in ((26,236),(246,232)): arv(x,y+q,im,t)
        d=ImageDraw.Draw(im); d.ellipse((-52,142+q,322,700),fill=PT); d.ellipse((-49,145+q,319,700),fill=(84,170,92)); d.ellipse((60,158+q,190,250),fill=(110,196,108)); d.line([(40,480),(110,400),(70,350),(120,316)],fill=(190,150,112),width=12)
        olhao(im,82,168+q,2,b,o); return im
    return f
SI=lambda b=1,o=1,x=135,y=0,e=1.3,cor=(240,100,60): S(siri(b,o,cor),x,468,0,min(e,1.08),0,'b',3)
