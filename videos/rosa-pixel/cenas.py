"""Monta cena de reel informativo em 1 linha: cena(fundo, itens..., g=turma). Peças novas da virada/volta."""
from rosa import *
from agenda import folha, CO, CO2, CO3
from voltafesta import lant, tenis
from tranquila import peru, mesa, cachorro
from emergencia import band
RX,CZ,LJ=(150,80,170),(120,126,150),(240,130,60)
def P(s,x,y,t0=.4,c=AM,tam=24,rot=-3):
    tam=cabe(s,tam,222); w=F(tam).getlength(s)/2+16; x=max(w,min(L-w,x)); return lambda im,t: placa(im,s,x,y,t-t0,c,PT if sum(c)>420 else BR,tam,rot)
def S(fn,x,y,t0=0,e=1,rot=0,anc='c',bob=0): return lambda im,t: cola(im,fn(t),x,y+int(abs(math.sin(t*4))*-bob),(pop(t-t0) if t0 else 1)*e or .01,rot,anc) if t>=t0 else None
def N(k,c=VM): return lambda im,t: placa(im,str(k),36,146,t+1,c,BR if sum(c)<420 else PT,38,-6)
def X(x,y,t0=1,r=40): return lambda im,t: xis(im,x,y,t-t0,r)
def D(dia_,sem,x=62,y=196,t0=-1,e=1.): return lambda im,t: folha(im,dia_,sem,x,y,t-t0,e)
def FG_(*p): return lambda im,t: fogos(im,t,list(p) or [(60,150,42),(206,146,46),(134,186,34)])
def turma(im,t,g):
    if g[0]=="nada": return
    k,b,o,br=(tuple(g)+(1,1,0)[len(g)-1:])[:4]
    if k=='trio': trio(im,t,b,o,br=br)
    elif k=='dupla': fig(im,TU(t,b,o,br),80,376,t); fig(im,MI(t,b,o,br),192,376,t,1)
    elif k=='solo': fig(im,JO(t,b,o,br),135,376,t)
    elif k=='mina': fig(im,MI(t,b,o,br),135,376,t)
    elif k=='capa': [fig(im,capa(t,c,b,o),x,380,t,i) for i,(c,x) in enumerate(((AM,70),(RO1,200)))]
    elif k=='gelado': fig(im,frio_(TU(t,b,o),AZ),x:=70,376,t); fig(im,frio_(MI(t,b,o),VM),200,376,t,1)
    elif k=='pm': fig(im,pm(t,b,o),80,376,t); fig(im,TU(t,b,o),194,376,t,1)
def cena(fundo,*itens,g=('trio',1,1,0)):
    def f(t):
        im=fundo(t)
        for i in itens:
            r=i(im,t); im=r if isinstance(r,Image.Image) else im
        turma(im,t,g); return im
    return f
# ── fundos ──
B=lambda t: baia(t); BN=lambda t: baia(t,1); BT_=lambda t: tarde(t); BC=lambda t: chuva(cinza(t),t)
def BCN(t): return chuva(escuro(cinza(t),.62),t)
def RA(c): return lambda t: raios(c,esc_(c,1.16),t,135,205)
def MO(t): return morro(t)
def MN(t): return morro(t,1)
def ES(t): im=dia(t,262); d=ImageDraw.Draw(im); [d.ellipse((k*90-40,206,k*90+100,320),fill=(84,164,104)) for k in range(4)]; d.rectangle((0,250,L,300),fill=(90,170,100)); return asfalto(im,300,t,70,A-300)
def EP(t): im=dia(t,262); d=ImageDraw.Draw(im); [d.ellipse((k*90-40,206,k*90+100,320),fill=(84,164,104)) for k in range(4)]; d.rectangle((0,250,L,300),fill=(90,170,100)); return asfalto(im,300,t,0,A-300)
def EN(t): return asfalto(noite(t,300),300,t,0,A-300)
def AU(t): im=degrade([(70,60,150),(220,110,140),(255,190,120)],0,262); d=ImageDraw.Draw(im); [d.ellipse((k*90-40,216,k*90+100,320),fill=(60,110,96)) for k in range(4)]; d.rectangle((0,256,L,300),fill=(64,120,96)); return asfalto(im,300,t,70,A-300)
def SA(t): return sala(t)
def SC(t): return sala(t,(196,206,236),(120,100,130))
def LG(t): return lagoa(t)
def PA(cs): return lambda t: palco(t,cs)
def FI(t): return br(t,24)
# ── peças ──
def spr(w,h):
    def dec(fn): 
        def k(t=0): s=novo(w,h); fn(ImageDraw.Draw(s),t); return contorno(s,2)
        return k
    return dec
def tt(d,s,cx,y,tam,c=PT): d.fontmode='1'; d.text((cx-F(tam).getlength(s)/2,y),s,font=F(tam),fill=c)
def termo(g,cor):
    def k(t=0):
        s=novo(66,150); d=ImageDraw.Draw(s); d.rounded_rectangle((20,6,46,112),13,fill=BR); d.ellipse((10,94,56,140),fill=BR); h=int(78*g*min(1,max(0,t/.8))); d.rectangle((28,98-h,38,108),fill=cor); d.ellipse((17,101,49,133),fill=cor); [d.rectangle((40,y,45,y+2),fill=PT) for y in range(22,92,14)]; return contorno(s,2)
    return k
def frio_(b,c): 
    s=b.copy(); d=ImageDraw.Draw(s); w=s.width; d.rounded_rectangle((12,54,w-13,70),6,fill=c); [d.rectangle((x,54,x+4,70),fill=BR) for x in range(20,w-18,12)]; d.rectangle((w-30,66,w-20,92),fill=c); return contorno(s,1)
@spr(110,110)
def casaco(d,t): d.polygon([(30,14),(80,14),(104,40),(96,82),(82,78),(82,102),(28,102),(28,78),(14,82),(6,40)],fill=AZ); d.rectangle((53,20,57,102),fill=AM); d.polygon([(36,14),(74,14),(66,30),(44,30)],fill=(30,70,150)); d.rectangle((34,66,47,82),fill=(30,70,150)); d.rectangle((63,66,76,82),fill=(30,70,150))
@spr(50,110)
def agua_(d,t): d.rounded_rectangle((8,26,42,104),7,fill=(150,214,250)); d.rectangle((17,12,33,28),fill=(150,214,250)); d.rectangle((15,5,35,14),fill=AZ); d.rectangle((8,52,42,76),fill=AZ); d.rectangle((13,30,17,48),fill=BR)
@spr(46,120)
def vidro(d,t): d.rounded_rectangle((8,46,38,114),6,fill=(50,130,80)); d.rectangle((17,8,29,48),fill=(50,130,80)); d.rectangle((15,5,31,13),fill=AM); d.rectangle((8,66,38,92),fill=BR); d.rectangle((12,50,15,64),fill=(150,220,170))
@spr(100,60)
def sandu(d,t): d.pieslice((6,4,94,60),180,360,fill=(230,170,90)); d.rectangle((6,32,94,38),fill=VD); d.rectangle((10,38,90,42),fill=VM); d.rounded_rectangle((6,42,94,54),5,fill=(230,170,90))
@spr(80,96)
def lixo(d,t): d.polygon([(28,20),(20,6),(60,6),(52,20)],fill=(60,62,84)); d.rounded_rectangle((8,20,72,90),18,fill=(48,50,72)); d.rectangle((26,18,54,24),fill=VM); d.rectangle((18,38,22,62),fill=(100,104,134))
@spr(50,130)
def rojao(d,t): d.rectangle((23,60,27,126),fill=(196,140,90)); d.rectangle((13,28,37,84),fill=VM); [d.rectangle((13,y,37,y+6),fill=AM) for y in (38,58)]; d.polygon([(9,28),(25,4),(41,28)],fill=AZ)
def praca(v):
    def k(t=0):
        s=novo(210,150); d=ImageDraw.Draw(s); d.rectangle((6,10,204,44),fill=AZ); tt(d,'PEDÁGIO',105,10,22,BR); [d.rectangle((x,44,x+16,144),fill=(214,220,234)) for x in (10,94,184)]; [d.rectangle((x,70,x+16,96),fill=(120,200,240)) for x in (94,)]; q=int(6+14*abs(math.sin(t*1.5)))
        [d.line((x,104,x+64,104-q),fill=VM,width=6) for x in (28,112)]; [d.ellipse((x,52,x+14,66),fill=VD if k else VM) for k,x in enumerate((54,140))]
        if v: d.rectangle((58,112,152,142),fill=AM); tt(d,v,105,112,18)
        return contorno(s,2)
    return k
def ponte(im,t):
    im=agua(im,292,t); d=ImageDraw.Draw(im); y=268
    d.polygon([(131,140),(139,140),(144,300),(126,300)],fill=(230,234,244)); d.line((131,140,126,300),fill=PT,width=2); d.line((139,140,144,300),fill=PT,width=2); d.line((131,140,139,140),fill=PT,width=2)
    for k in range(1,8): d.line((135,146+k*4,135-k*17,y),fill=AM,width=2); d.line((135,146+k*4,135+k*17,y),fill=AM,width=2)
    d.rectangle((0,y,L,y+14),fill=(150,156,176)); d.rectangle((0,y,L,y+1),fill=PT); d.rectangle((0,y+14,L,y+15),fill=PT); [d.rectangle((x,y+15,x+10,310),fill=(120,126,150)) for x in (20,74,190,242)]
    for k,c in enumerate((VM,AM,CI)): cola(im,carro(c,'',t),((k*110+t*46)%370)-50,y+3,.45,0,'b')
    return im
@spr(110,80)
def cafe(d,t): d.rounded_rectangle((14,28,78,74),10,fill=BR); d.arc((66,34,102,62),270,90,fill=BR,width=7); d.rectangle((20,32,72,40),fill=(110,66,44)); [d.line((30+k*14,20+int(math.sin(t*4+k)*3),34+k*14,6),fill=(226,226,236),width=3) for k in range(3)]
@spr(110,70)
def bafo(d,t): d.rounded_rectangle((26,10,104,62),8,fill=(50,56,84)); d.rectangle((6,28,28,40),fill=BR); d.rectangle((36,18,94,40),fill=(150,230,170)); tt(d,'0,00' if int(t*3)%2 else '----',65,17,18); [d.ellipse((42+k*18,46,52+k*18,56),fill=(VM,AM,VD)[k]) for k in range(3)]
@spr(120,80)
def cnh(d,t): d.rounded_rectangle((6,8,114,72),6,fill=(196,230,200)); d.rectangle((6,8,114,22),fill=VD); tt(d,'CNH',60,5,14,BR); d.rectangle((14,30,42,64),fill=(150,190,220)); d.rectangle((22,38,34,52),fill=(240,190,150)); [d.rectangle((50,y,104,y+4),fill=(90,130,100)) for y in (32,44,56)]
@spr(90,70)
def chave(d,t): d.ellipse((6,14,46,54),fill=AM); d.ellipse((18,26,34,42),fill=(0,0,0,0)); d.rectangle((42,30,84,38),fill=AM); d.rectangle((66,38,72,50),fill=AM); d.rectangle((78,38,84,48),fill=AM)
@spr(90,90)
def pneu(d,t): d.ellipse((6,6,84,84),fill=(40,40,56)); d.ellipse((22,22,68,68),fill=(196,202,218)); [d.line((45,45,45+math.cos(q+t*3)*20,45+math.sin(q+t*3)*20),fill=CZ,width=5) for q in (0,1.256,2.513,3.77,5.03)]; d.ellipse((38,38,52,52),fill=PT)
@spr(70,100)
def cadeira(d,t): d.rounded_rectangle((12,4,58,66),12,fill=VM); d.rounded_rectangle((20,12,50,58),8,fill=(250,130,140)); d.rounded_rectangle((6,58,64,86),8,fill=VM); d.rectangle((14,84,56,94),fill=(50,50,74)); d.line((24,14,35,48),fill=PT,width=3); d.line((46,14,35,48),fill=PT,width=3)
def trans(t=0): s=novo(150,110); d=ImageDraw.Draw(s); d.rounded_rectangle((6,20,144,104),10,fill=AZ); d.rectangle((54,8,96,20),fill=(30,70,150)); d.rectangle((20,34,130,96),fill=(30,34,60)); z=cachorro(t*.3); z=z.crop((0,0,z.width,int(z.height*.62))).resize((70,int(z.height*.62*70/z.width)),0); s.paste(z,(40,96-z.height),z); d=ImageDraw.Draw(s); [d.rectangle((x,34,x+3,96),fill=(200,206,224)) for x in range(24,130,17)]; return contorno(s,2)
@spr(110,100)
def triang(d,t): d.polygon([(55,6),(104,90),(6,90)],fill=VM); d.polygon([(55,34),(80,78),(30,78)],fill=(250,240,230))
def pisca(im,t):
    cola(im,carro(AM,'',0),135,306,1.2,0,'b'); d=ImageDraw.Draw(im)
    if int(t*3)%2: [d.rectangle((x-6,262,x+6,274),fill=LJ) or d.rectangle((x-6,262,x+6,274),outline=PT,width=2) for x in (57,213)]
def fone(n):
    def k(t=0): s=cel(t,20,'',VD); d=ImageDraw.Draw(s); d.rectangle((12,40,108,132),fill=BR); [tt(d,l,60,44+i*28,17) for i,l in enumerate(n)]; d.ellipse((42,136,78,172),fill=VD); return contorno(s,1)
    return k
def nuvem_(im,t,x=135,y=176,raio=0,e=1.5):
    s=nuvem(92,(150,158,184),(110,118,150)); cola(im,contorno(s,2),x,y,e); d=ImageDraw.Draw(im); [d.line((x-50+k*17,y+26+((t*90+k*23)%50),x-54+k*17,y+38+((t*90+k*23)%50)),fill=(90,170,250),width=3) for k in range(7)]
    if raio and t%1.4<.5: r=novo(60,100); ImageDraw.Draw(r).polygon([(34,2),(10,54),(28,54),(18,96),(52,40),(32,40),(46,2)],fill=AM); cola(im,contorno(r,2),x+4,y+72)
def solzao(x,y,r=24): return lambda im,t: sol(im,x,y,t,r)
def relog(h):
    def k(t=0): s=novo(130,130); d=ImageDraw.Draw(s); d.ellipse((6,6,124,124),fill=AM); d.ellipse((15,15,115,115),fill=(255,252,240)); [d.line((65,65,65+math.sin(q)*r,65-math.cos(q)*r),fill=PT,width=w) for q,r,w in ((h/12*math.tau,28,7),(t*2.2,42,4))]; [d.rectangle((65+math.sin(k*math.pi/6)*44-1,65-math.cos(k*math.pi/6)*44-1,65+math.sin(k*math.pi/6)*44+1,65-math.cos(k*math.pi/6)*44+1),fill=PT) for k in range(12)]; return contorno(s,2)
    return k
def vovo(t): s=boneco(0,(226,226,234),(190,130,200),2,1,pisc(t),('oculos',),braco=1,longo=True); return s
def lar(im,t,x=135,y=312,e=1.2,cor=(250,200,120)): z=casa(cor); cola(im,z,x,y,e,0,'b')
def anuncio(t=0):
    s=novo(190,150); d=ImageDraw.Draw(s); d.rounded_rectangle((6,6,184,144),8,fill=BR); d.rectangle((14,14,176,92),fill=(130,210,250)); d.rectangle((14,70,176,92),fill=(250,222,164)); d.rectangle((60,40,130,80),fill=(250,250,240)); d.polygon([(52,42),(95,18),(138,42)],fill=VM); d.rectangle((88,58,102,80),fill=(120,70,46)); d.ellipse((132,74,172,90),fill=(50,140,220)); [d.rectangle((66+q,52,80+q,66),fill=(90,170,220)) for q in (0,44)]; tt(d,'PÉ NA AREIA',70,94,16); [d.text((130+k*10,96),'*',font=F(18),fill=AM) for k in range(4)]; d.rounded_rectangle((104,118,176,138),6,fill=VD); tt(d,'PIX JÁ',140,117,14,BR); return contorno(s,2)
def zap(l,c=(214,250,210),w=200): 
    def k(t=0): s=novo(w,40*len(l)//2+44); d=ImageDraw.Draw(s); h=s.height; d.rounded_rectangle((6,6,w-6,h-12),10,fill=c); d.polygon([(24,h-14),(24,h-3),(40,h-14)],fill=c); [tt(d,x,w/2,8+i*22,17) for i,x in enumerate(l)]; return contorno(s,2)
    return k
def mapa_(l,alvo=None):
    """Mapinha da baía: Norte em cima, Sul embaixo, lagoa no meio."""
    def f(t):
        im=Image.new('RGB',(L,A),(112,184,112)); im=agua(im,0,t); d=ImageDraw.Draw(im); c=[(148-int(math.sin((y-110)/200*math.pi)*52),y) for y in range(104,330,6)]; d.polygon([(0,96),(160,96)]+c+[(160,330),(0,330)],fill=(250,222,164)); d.polygon([(0,96),(130,96)]+[(x-24,y) for x,y in c]+[(130,330),(0,330)],fill=(112,184,112)); d.line(c,fill=BR,width=4); d.ellipse((24,190,70,232),fill=PT); d.ellipse((26,192,68,230),fill=(70,170,190)); d.polygon([(110,96),(190,96),(172,122),(140,128)],fill=(60,150,84)); d.polygon([(120,330),(190,330),(176,304),(140,300)],fill=(60,150,84)); d.rectangle((0,330,L,A),fill=(70,60,110)); d.rectangle((0,330,L,332),fill=PT); return im
    return f
@spr(110,130)
def _lei(d,t): d.rounded_rectangle((8,6,100,122),4,fill=BR); tt(d,'LEI',54,8,24); [d.rectangle((20,y,88,y+3),fill=(160,168,190)) for y in (50,60,70,80)]; d.ellipse((66,88,92,114),fill=VM); d.ellipse((72,94,86,108),fill=AM)
def papel_lei(): return _lei(0)
@spr(90,60)
def _fruta(d,t): d.polygon([(8,30),(82,30),(68,54),(22,54)],fill=BR); [d.ellipse((x,y,x+22,y+22),fill=c) for x,y,c in ((14,12,VM),(34,8,AM),(54,12,VD))]; d.rectangle((24,8,26,14),fill=(90,60,40))
def fruta(): return _fruta(0)
@spr(70,90)
def _toa(d,t): d.rounded_rectangle((8,6,62,82),4,fill=RO1); [d.rectangle((8,y,62,y+7),fill=BR) for y in (18,40,62)]
def toalha(): return _toa(0)
@spr(70,90)
def _bom(d,t): d.rounded_rectangle((8,8,46,82),5,fill=VM); d.rectangle((14,16,40,36),fill=(200,230,240)); d.line((46,30,60,40,60,66),fill=PT,width=4); d.rectangle((55,26,64,40),fill=AM)
def bomba(): return _bom(0)
@spr(140,80)
def _pas(d,t): d.rectangle((8,10,132,70),fill=BR); d.rectangle((8,10,132,26),fill=AZ); tt(d,'PASSAGEM',66,6,15,BR); d.line((100,28,100,70),fill=CZ,width=2); [d.rectangle((16,y,88,y+4),fill=(160,168,190)) for y in (36,48,58)]; [d.rectangle((x,34,x+2,64),fill=PT) for x in (106,111,115,121,125)]
def passagem(): return _pas(0)
def lampada(im,t): d=ImageDraw.Draw(im); [d.line((135+math.cos(q+t)*34,226+math.sin(q+t)*34,135+math.cos(q+t)*50,226+math.sin(q+t)*50),fill=VM,width=4) for q in [k*.785 for k in range(8)]]; cola(im,gelo_(),135,226)
@spr(66,60)
def _gel(d,t): d.rounded_rectangle((8,16,58,54),12,fill=AZ); d.rectangle((24,6,42,18),fill=BR); d.rectangle((18,28,26,36),fill=(150,200,250))
def gelo_(): return _gel(0)
def cachorro_b(t):
    z=cachorro(t*.3); s=novo(76,104); z=z.resize((70,int(z.height*70/z.width)),0); s.paste(z,(4,16),z); return s
def pickup(im,t):
    s=novo(210,96); d=ImageDraw.Draw(s); d.rounded_rectangle((8,40,202,76),6,fill=VD); d.polygon([(108,42),(116,10),(158,10),(172,42)],fill=VD); d.polygon([(114,38),(121,16),(154,16),(164,38)],fill=(150,220,250)); d.rectangle((14,34,104,42),fill=esc_(VD,.7)); d.rectangle((194,48,202,56),fill=(255,240,150)); [d.ellipse((x-15,60,x+15,90),fill=PT) or d.ellipse((x-7,68,x+7,82),fill=(190,196,214)) for x in (48,160)]; z=cachorro(t); z=z.resize((66,int(z.height*66/z.width)),0); cola(im,z,82,262,1,0,'b'); cola(im,contorno(s,2),135,316,1,0,'b')
# ── revisão: celular com texto grande, lanche leve, chão embaixo da ponte/lagoa, mapa até o topo ──
def fone(n,cor=VD,pc=100):
    def k(t=0): s=cel(t,0,'',cor); d=ImageDraw.Draw(s); d.rectangle((13,20,107,38),fill=cor); d.rectangle((78,24,100,34),fill=BR); d.rectangle((100,27,103,31),fill=BR); d.rectangle((80,26,98,32),fill=(90,220,120)); d.rectangle((12,40,108,176),fill=BR); y=92-len(n)*14; [tt(d,l,60,y+i*28,cabe(l,24 if len(n)<3 else 17,88)) for i,l in enumerate(n)]; d.ellipse((44,140,76,172),fill=cor); return contorno(s,1)
    return k
@spr(100,70)
def lanche(d,t): d.polygon([(8,60),(50,8),(92,60)],fill=(240,200,130)); d.polygon([(16,54),(50,14),(84,54)],fill=(255,240,205)); d.rectangle((8,54,92,62),fill=(230,170,90)); d.line((22,48,78,48),fill=VD,width=5); d.line((28,41,72,41),fill=VM,width=4)
@spr(80,50)
def ovo(d,t): d.ellipse((6,10,74,44),fill=BR); d.ellipse((26,14,52,36),fill=AM)
def LG(t): im=lagoa(t); d=ImageDraw.Draw(im); d.polygon([(0,336),(90,322),(200,330),(L,318),(L,A),(0,A)],fill=(250,222,164)); d.line([(0,336),(90,322),(200,330),(L,318)],fill=BR,width=3); return im
_ponte=ponte
def ponte(im,t): im=_ponte(im,t); d=ImageDraw.Draw(im); d.rectangle((0,326,L,A),fill=(74,150,90)); d.rectangle((0,324,L,326),fill=PT); return im
_mapa=mapa_
def mapa_(l,alvo=None):
    f=_mapa(l)
    def g(t): im=f(t); d=ImageDraw.Draw(im); d.polygon([(0,0),(118,0),(150,60),(140,98),(0,98)],fill=(112,184,112)); d.polygon([(96,98),(110,40),(150,56),(178,98)],fill=(60,150,84)); return im
    return g
