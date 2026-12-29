"""Peças reaproveitáveis dos reels: carros, prédios, TV, ônibus, raios, asfalto, água, polícia."""
from montar import *
from zero import dia, sol, calcada
from virada import fogos, FG, povo, cachorro
from tristeza import casa, arv
VI=(226,74,44); CZ=(150,156,176); MR=(150,96,62); NV=(30,40,86)     # VI = vermelho ibérico dos táxis de POA
def esc_(c,k): return tuple(max(0,min(255,int(v*k))) for v in c)
def raios(c1,c2,t,cx=135,cy=230,n=10,v=.3):
    a=np.zeros((A,L,3),'uint8'); a[:]=c1; an=np.arctan2(YY-cy,XX-cx)+t*v; a[np.floor(an/(math.pi/n))%2==0]=c2; return Image.fromarray(a)
def asfalto(im,y,t,vel=0,h=None,c=(74,76,100)):
    d=ImageDraw.Draw(im); y2=y+(h or A-y); d.rectangle((0,y,L,y2),fill=c); d.rectangle((0,y,L,y+2),fill=PT); m=(y+y2)//2 if h else y+46
    for k in range(-1,8): x=k*48-int(t*vel)%48; d.rectangle((x,m,x+26,m+4),fill=BR)
    return im
def agua(im,y,t,c=(44,120,196),c2=(96,176,232),y2=A,vel=16):
    d=ImageDraw.Draw(im); d.rectangle((0,y,L,y2),fill=c); d.rectangle((0,y,L,y+1),fill=BR); r=random.Random(5)
    for k in range(int((y2-y)*.45)): w=r.randrange(8,30); x=(r.randrange(L+40)+t*vel*(.5+r.random()))%(L+40)-40; yy=r.randrange(y+5,max(y+6,y2-2)); d.rectangle((x,yy,x+w,yy+1),fill=c2)
    return im
def carro(cor=VM,tipo='',t=0,gente=None):
    """Carro de lado, virado pra direita, 132x74. tipo: '', taxi, policia, tv"""
    s=novo(140,80); d=ImageDraw.Draw(s); e=esc_(cor,.74); c=esc_(cor,1.2)
    if tipo=='tv': d.rounded_rectangle((8,12,128,62),6,fill=cor); d.rectangle((8,54,128,62),fill=e); d.rectangle((94,20,122,38),fill=(150,220,250)); d.rectangle((8,12,126,15),fill=c)
    else:
        d.polygon([(30,36),(44,14),(90,14),(108,36)],fill=cor); d.polygon([(38,35),(48,18),(66,18),(66,35)],fill=(150,220,250)); d.polygon([(70,35),(70,18),(87,18),(99,35)],fill=(150,220,250)); d.rounded_rectangle((6,34,134,62),6,fill=cor); d.rectangle((8,54,132,62),fill=e); d.rectangle((10,36,128,38),fill=c)
        if gente is not None: d.rectangle((74,20,86,34),fill=PELE[gente][0]); d.rectangle((74,19,86,23),fill=(60,38,34)); d.rectangle((82,26,84,29),fill=PT)
    d.rectangle((126,42,134,49),fill=(255,240,150)); d.rectangle((6,42,11,49),fill=(255,90,70)); d.fontmode='1'
    if tipo=='taxi': d.rectangle((56,5,82,14),fill=BR); d.text((58,1),'TAXI',font=F(12),fill=PT)
    if tipo=='policia': k=int(t*8)%2; d.rectangle((54,7,66,14),fill=VM if k else (110,20,30)); d.rectangle((67,7,79,14),fill=(40,60,130) if k else (90,170,255)); d.rectangle((12,44,124,50),fill=NV); d.text((44,38),'POLICIA',font=F(13),fill=NV)
    if tipo=='tv': d.fontmode='1'; d.text((34,22),'TV',font=F(30),fill=BR); d.line((40,12,30,2),fill=PT,width=2); d.ellipse((20,0,34,8),fill=BR)
    for x in (34,104): d.ellipse((x-13,50,x+13,76),fill=PT); d.ellipse((x-7,56,x+7,70),fill=(190,196,214)); a=t*14; d.line((x-math.cos(a)*6,63-math.sin(a)*6,x+math.cos(a)*6,63+math.sin(a)*6),fill=PT,width=2)
    return contorno(s,2)
def onibus(t,cor=(40,110,200),nome='EXTRA'):
    s=novo(210,100); d=ImageDraw.Draw(s); d.rounded_rectangle((6,8,204,82),8,fill=cor); d.rectangle((6,58,204,66),fill=BR); d.rectangle((8,8,202,12),fill=esc_(cor,1.3))
    for k,x in enumerate(range(14,166,30)):
        d.rectangle((x,26,x+24,48),fill=(160,226,250)); p=PELE[k%4]; d.rectangle((x+6,32,x+18,48),fill=p[0]); d.rectangle((x+6,30,x+18,35),fill=[(62,38,32),(30,22,24),(200,150,60),(90,56,40)][k%4]); d.rectangle((x+9,39,x+10,41),fill=PT); d.rectangle((x+14,39,x+15,41),fill=PT)
    d.rectangle((170,22,202,54),fill=(160,226,250)); d.rectangle((112,10,202,22),fill=PT); d.fontmode='1'; f=F(14); d.text((157-f.getlength(nome)/2,6),nome,font=f,fill=AM); d.rectangle((198,62,206,70),fill=(255,240,150))
    for x in (46,164): d.ellipse((x-14,66,x+14,94),fill=PT); d.ellipse((x-7,73,x+7,87),fill=(190,196,214)); a=t*12; d.line((x-math.cos(a)*6,80-math.sin(a)*6,x+math.cos(a)*6,80+math.sin(a)*6),fill=PT,width=2)
    return contorno(s,2)
def predio(w,h,c,nome=None,luz=(255,226,130),porta=True,seed=1,cn=None,vid=False):
    s=novo(w+8,h+8); d=ImageDraw.Draw(s); r=random.Random(seed); d.rectangle((4,4,w+3,h+3),fill=c); d.rectangle((w-6,4,w+3,h+3),fill=esc_(c,.76)); d.rectangle((4,4,w+3,8),fill=esc_(c,1.2)); y0=34 if nome else 16
    for y in range(y0,h-(34 if porta else 10),18):
        for x in range(13,w-12,16): d.rectangle((x,y,x+9,y+10),fill=luz if r.random()<.55 else (60,80,130)); d.rectangle((x,y,x+9,y+1),fill=esc_(c,.6))
    if porta: d.rectangle((w//2-12,h-26,w//2+14,h+3),fill=(70,44,40)); d.rectangle((w//2-9,h-23,w//2,h+3),fill=(150,220,250)); d.rectangle((w//2+3,h-23,w//2+11,h+3),fill=(150,220,250))
    if nome: f=F(16); d.rectangle((9,11,w-2,29),fill=cn or PT); d.fontmode='1'; d.text((4+w/2-f.getlength(nome)/2,7),nome,font=f,fill=BR)
    return contorno(s,2)
def cidade(im,y,t,cs=((150,120,190),(190,130,150),(120,130,190)),luz=(255,226,130),seed=3):
    r=random.Random(seed); x=-10
    while x<L: w=r.randrange(34,60); h=r.randrange(70,140); cola(im,predio(w,h,cs[r.randrange(len(cs))],luz=luz,porta=False,seed=int(x)+99),x+w//2,y+4,anc='b'); x+=w-2
def tv(w,h,tela):
    """tela: imagem RGB qualquer, encolhida pra dentro da TV"""
    s=novo(w+20,h+36); d=ImageDraw.Draw(s); d.line((w//2,14,w//2-16,0),fill=PT,width=2); d.line((w//2+10,14,w//2+26,0),fill=PT,width=2); d.rounded_rectangle((2,12,w+17,h+27),6,fill=(120,72,48)); d.rectangle((9,19,w+10,h+20),fill=PT); s.paste(tela.convert('RGB').resize((w-2,h-2),0),(11,21)); d.polygon([(13,22),(30,22),(16,50),(13,50)],fill=(255,255,255,90)); return contorno(s,2)
def pm(t,b=0,o=1,pe=0,f=0,ol=(0,-2),br=0): return boneco(pe,(50,34,30),(58,74,120),b,o,pisc(t,f),('quepe',),olhar=ol,braco=br)
def pf(t,b=0,o=1,pe=0,f=0,ol=(0,-2),br=0):
    s=boneco(pe,(40,30,30),(34,36,50),b,o,pisc(t,f),olhar=ol,braco=br); d=ImageDraw.Draw(s); d.fontmode='1'; d.rectangle((26,72,53,88),fill=AM); d.text((31,68),'PF',font=F(16),fill=PT); d.rectangle((14,17,63,24),fill=(24,24,34)); d.rectangle((54,22,72,26),fill=(24,24,34)); return s
def gente(t,pe=0,cab=(62,38,32),r=VM,b=1,o=1,f=0,**k): return boneco(pe,cab,r,b,o,pisc(t,f),**k)
def grande(im,b,x,y,e=1.6): cola(im,b.resize((int(b.width*e),int(b.height*e)),0),x,y,anc='t')
def seta(im,x,y,rot,cor=BR,esc=1): s=novo(50,40); d=ImageDraw.Draw(s); d.polygon([(4,14),(26,14),(26,4),(46,20),(26,36),(26,26),(4,26)],fill=cor); cola(im,contorno(s,2),x,y,esc,rot)
def escuro(im,k): return Image.fromarray((np.array(im.convert('RGB'))*k).astype('uint8'))
def ease(t,a,b): p=min(1,max(0,(t-a)/(b-a))); return p*p*(3-2*p)
