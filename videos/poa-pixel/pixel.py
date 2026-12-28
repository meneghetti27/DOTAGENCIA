"""Kit do estilo POA em pixel: bonecos quadrados, contorno preto, título gigante, placas e legenda."""
import numpy as np, math, random, json, os
from PIL import Image, ImageDraw, ImageFont
AQ=os.path.dirname(os.path.abspath(__file__)); L,A=270,480
PT=(16,14,26); BR=(250,250,244); AM=(255,200,46); VM=(222,52,68); AZ=(44,112,214); VD=(52,160,84); CI=(110,240,255)
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+1/32
BT=np.tile(BAY,(A//4+1,L//4+1))[:A,:L]; YY,XX=np.mgrid[0:A,0:L]
def fonte(s,w=700):
    s=int(round(s*1.32)); return ImageFont.truetype(f'{AQ}/dados/Jersey{15 if s>=30 else 10}-Regular.ttf',s)
_fc={}
def F(s,w=700):
    if (s,w) not in _fc: _fc[s,w]=fonte(s,w)
    return _fc[s,w]
def degrade(c,y0=0,y1=A):
    c=np.array(c,float); p=np.clip((YY-y0)/(y1-y0),0,.9999)*(len(c)-1); i=np.floor(p).astype(int); i=np.minimum(i+((p-i)>BT),len(c)-1)
    return Image.fromarray(c[i].astype('uint8'))
def novo(w=L,h=A): return Image.new('RGBA',(w,h),(0,0,0,0))
def contorno(s,e=2,cor=PT):
    """Contorno preto grosso em volta de qualquer desenho."""
    a=np.array(s); m=a[...,3]>0; o=m.copy()
    for dx in range(-e,e+1):
        for dy in range(-e,e+1):
            if abs(dx)+abs(dy)<=e:
                H,W=m.shape; o[max(0,dy):H+min(0,dy),max(0,dx):W+min(0,dx)]|=m[max(0,-dy):H-max(0,dy),max(0,-dx):W-max(0,dx)]
    a[o&~m]=(*cor,255); return Image.fromarray(a)
def cola(im,s,x,y,esc=1,rot=0,anc='c'):
    if esc!=1: s=s.resize((max(1,int(s.width*esc)),max(1,int(s.height*esc))),0)
    if rot: s=s.rotate(rot,Image.NEAREST,expand=True)
    x=int(x-s.width/2); y=int(y-(s.height/2 if anc=='c' else s.height if anc=='b' else 0)); im.paste(s,(x,y),s)
def pop(t,d=.32):
    """Entrada com quique."""
    if t<=0: return 0
    p=min(1,t/d); return 1+2.2*(p-1)**3+1.2*(p-1)**2
_tx={}
def txt(s,tam,cor,peso=700,b=2,sombra=2):
    k=(s,tam,cor,peso,b,sombra)
    if k in _tx: return _tx[k]
    f=F(tam,peso); w=int(f.getlength(s))+b*2+6; h=int(tam*1.6)+b*2+sombra; im=novo(w,h); d=ImageDraw.Draw(im); d.fontmode='1'
    d.text((b+2,b),s,font=f,fill=cor)
    if b: im=contorno(im,b)
    if sombra:
        z=novo(w,h); a=np.array(im)[...,3]>0; q=np.array(z); q[np.roll(a,sombra,0)]=(*PT,255); z=Image.fromarray(q); z.paste(im,(0,0),im); im=z
    _tx[k]=im; return im
def cabe(s,tam,mx):
    while F(tam).getlength(s)>mx: tam-=1
    return tam
def titulo(im,a,b,t,y=62):
    for i,(s,c) in enumerate(((a,BR),(b,AM))):
        if s:
            z=txt(s,cabe(s,34,238),c); q=pop(t-.08-i*.38,.26)
            if q>.05: cola(im,z,135,y+i*32,q)
def placa(im,s,x,y,t,cor=BR,tx=PT,tam=17,rot=4,cab=None):
    q=pop(t,.28)
    if q<=.05: return
    f=F(tam); w=int(f.getlength(s))+20; h=tam+14; p=novo(w+6,h+7); d=ImageDraw.Draw(p)
    d.rectangle((3,4,w+5,h+6),fill=PT); d.rectangle((0,0,w+1,h+1),fill=PT); d.rectangle((2,2,w-1,h-1),fill=cor); es=tuple(int(v*.78) for v in cor); d.rectangle((2,h-3,w-1,h-1),fill=es); d.rectangle((2,2,w-1,3),fill=tuple(min(255,v+40) for v in cor))
    d.fontmode='1'; d.text((11,int(6-tam*.16)),s,font=f,fill=tx); 
    # inclina em degraus de 1 px (não torce as letras)
    a=np.array(p); k=math.tan(math.radians(rot)); e=int(abs(k)*a.shape[1])+2; o=np.zeros((a.shape[0]+e*2,a.shape[1],4),'uint8')
    for c in range(a.shape[1]): v=e+int(round(-k*(c-a.shape[1]/2))); o[v:v+a.shape[0],c]=a[:,c]
    cola(im,Image.fromarray(o),x,y+int(math.sin(t*4)*1.5),q)
def legenda(im,pal,t,y=338):
    """pal=[(palavra,ini,fim,destaque)] em linhas de até 3-4 palavras."""
    m=lambda l:F(20).getlength(' '.join(q[0] for q in l))
    n=max(1,math.ceil(m(pal)/200)); melhor=None
    def div(i,n):  # quebra equilibrada: a linha mais larga fica o menor possível
        if n==1: return m(pal[i:]),[pal[i:]]
        o=(1e9,[pal[i:]])
        for k in range(i+1,len(pal)-n+2):
            r,l=div(k,n-1); v=max(m(pal[i:k]),r)-(14 if pal[k-1][0][-1] in '.,:?' else 0)
            if v<o[0]: o=(v,[pal[i:k]]+l)
        return o
    lin=div(0,min(n,len(pal)))[1]
    at=None
    for l in lin:
        if t>=l[0][1]-.05: at=l
    if not at: return
    x=135-F(20).getlength(' '.join(q[0] for q in at))/2
    for w,i,f,k in at:
        on=t>=i; c=(AM if k else BR) if on else ((150,122,60) if k else (138,140,150)); z=txt(w,20,c,b=2,sombra=1); im.paste(z,(int(x)-4,y-(2 if on and t<i+.1 else 0)),z); x+=F(20).getlength(w+' ')

# ───────── bonecos ─────────
PELE=[((244,192,150),(212,150,116)),((150,96,66),(112,68,52)),((206,148,104),(168,112,82)),((98,62,50),(70,44,40))]
def boneco(pele=0,cabelo=(62,38,32),roupa=VM,boca=0,olho=1,pisca=False,aces=(),costas=False,olhar=(0,-2),pernas=False,braco=0,longo=False):
    """Boneco 72x132. aces: boina, lenco, fone, quepe, piloto, cuia, oculos, barba"""
    s=novo(76,140); d=ImageDraw.Draw(s); P,P2=PELE[pele]; R=roupa; R2=tuple(int(v*.72) for v in R); R3=tuple(min(255,int(v*1.18+14)) for v in R); C=cabelo; C2=tuple(min(255,v+34) for v in C)
    hx,hy=17,20
    if longo: d.rectangle((hx-4,hy,hx+45,hy+56),fill=C)
    # corpo
    y0=hy+43; d.rectangle((18,y0,57,y0+44),fill=R); d.rectangle((18,y0,25,y0+44),fill=R2); d.rectangle((44,y0+4,47,y0+36),fill=R3)
    for e in (0,1):
        x=8 if e==0 else 59
        up=braco and e==1
        if up: d.rectangle((x,y0-16,x+8,y0+10),fill=R2); d.rectangle((x,y0-25,x+8,y0-16),fill=P)
        else: d.rectangle((x,y0+2,x+8,y0+28),fill=R2 if e==0 else R); d.rectangle((x,y0+29,x+8,y0+37),fill=P)
    if pernas:
        d.rectangle((20,y0+45,36,y0+66),fill=(38,42,78)); d.rectangle((39,y0+45,55,y0+66),fill=(48,54,98)); d.rectangle((18,y0+67,36,y0+72),fill=(46,30,30)); d.rectangle((39,y0+67,57,y0+72),fill=(46,30,30))
    d.rectangle((30,y0-3,45,y0),fill=P2)
    # cabeça
    d.rectangle((hx,hy,hx+41,hy+39),fill=C if costas else P)
    if costas: d.rectangle((hx+26,hy+4,hx+30,hy+34),fill=C2)
    else:
        d.rectangle((hx,hy+34,hx+41,hy+39),fill=P2); d.rectangle((hx,hy,hx+41,hy+9),fill=C); d.rectangle((hx,hy,hx+5,hy+20),fill=C); d.rectangle((hx+36,hy,hx+41,hy+20),fill=C); d.rectangle((hx+10,hy+2,hx+20,hy+4),fill=C2)
        ox,oy=olhar
        for e in (0,1):
            x=hx+8+e*16
            if pisca: d.rectangle((x,hy+19,x+9,hy+21),fill=PT)
            elif olho==0: d.rectangle((x+3,hy+15,x+6,hy+22),fill=PT); d.point((x+3,hy+15),fill=BR)
            else:
                g=2 if olho==2 else 0; d.rectangle((x-1-g//2,hy+13-g,x+10+g//2,hy+24+g//2),fill=PT); d.rectangle((x-g//2,hy+14-g,x+9+g//2,hy+23+g//2),fill=(255,255,255)); q=3 if olho==2 else 4; d.rectangle((x+3+ox,hy+17+oy,x+2+ox+q,hy+16+oy+q),fill=PT)
            d.rectangle((x-1,hy+10-(2 if olho==2 else 0),x+9,hy+11-(2 if olho==2 else 0)),fill=C)
        d.rectangle((hx+3,hy+27,hx+7,hy+29),fill=(236,124,112)); d.rectangle((hx+34,hy+27,hx+38,hy+29),fill=(236,124,112)); d.rectangle((hx+19,hy+22,hx+22,hy+26),fill=P2)
        if 'barba' in aces: d.rectangle((hx,hy+28,hx+41,hy+39),fill=C); d.rectangle((hx+12,hy+28,hx+29,hy+30),fill=C)
        if 'bigode' in aces: d.rectangle((hx+10,hy+27,hx+31,hy+30),fill=C); d.rectangle((hx+8,hy+29,hx+12,hy+32),fill=C); d.rectangle((hx+29,hy+29,hx+33,hy+32),fill=C)
        if boca==0: d.rectangle((hx+15,hy+32,hx+26,hy+33),fill=(110,40,48))
        elif boca==1: d.rectangle((hx+16,hy+30,hx+25,hy+36),fill=(96,24,40)); d.rectangle((hx+18,hy+34,hx+23,hy+36),fill=(226,90,96))
        elif boca==2: d.rectangle((hx+10,hy+29,hx+31,hy+35),fill=(96,24,40)); d.rectangle((hx+11,hy+29,hx+30,hy+31),fill=BR)
    if 'lenco' in aces:
        d.polygon([(22,y0),(53,y0),(44,y0+9),(38,y0+12),(31,y0+9)],fill=(230,40,52)); 
        if not costas: d.polygon([(36,y0+10),(30,y0+24),(36,y0+22)],fill=(190,26,44)); d.polygon([(39,y0+10),(46,y0+24),(40,y0+22)],fill=(230,40,52))
    if 'piloto' in aces:
        d.rectangle((18,y0,26,y0+5),fill=(28,34,74)); d.rectangle((49,y0,57,y0+5),fill=(28,34,74))
        for q in (20,23,51,54): d.line((q,y0+1,q,y0+4),fill=AM)
        if not costas: d.polygon([(28,y0),(37,y0+7),(47,y0),(44,y0+11),(37,y0+7),(31,y0+11)],fill=(255,255,255)); d.rectangle((35,y0+7,40,y0+34),fill=(28,34,74))
    if 'boina' in aces:
        B=(40,42,54) if roupa!=(40,42,54) else (120,40,46); d.rectangle((hx-5,hy-7,hx+44,hy+4),fill=B); d.rectangle((hx+2,hy-11,hx+38,hy-7),fill=B); d.rectangle((hx+17,hy-14,hx+21,hy-11),fill=B); d.rectangle((hx-1,hy-6,hx+18,hy-4),fill=tuple(v+32 for v in B))
    if 'chapeu' in aces:
        B=(92,58,40); d.rectangle((hx-12,hy-2,hx+53,hy+4),fill=B); d.rectangle((hx+3,hy-15,hx+38,hy-2),fill=B); d.rectangle((hx+3,hy-5,hx+38,hy-2),fill=(48,28,28)); d.rectangle((hx-8,hy-1,hx+20,hy),fill=(132,88,58))
    if 'quepe' in aces:
        d.rectangle((hx-4,hy-13,hx+45,hy-2),fill=(34,42,92)); d.rectangle((hx-1,hy-3,hx+42,hy+3),fill=(20,24,56)); d.rectangle((hx-1,hy-3,hx+42,hy-2),fill=AM); d.rectangle((hx-1,hy-11,hx+24,hy-9),fill=(70,86,158))
        if not costas: d.rectangle((hx+4,hy+3,hx+37,hy+6),fill=PT); d.rectangle((hx+17,hy-10,hx+24,hy-4),fill=AM)
    if 'fone' in aces:
        if 'quepe' not in aces: d.rectangle((hx-2,hy-5,hx+43,hy-1),fill=(88,98,148))
        for x in (hx-6,hx+40): d.rectangle((x,hy+10,x+7,hy+26),fill=(88,98,148)); d.rectangle((x+2,hy+12,x+4,hy+24),fill=(160,172,220))
        if not costas: d.rectangle((hx-4,hy+27,hx-2,hy+34),fill=(60,66,104)); d.rectangle((hx-4,hy+33,hx+11,hy+35),fill=(60,66,104)); d.rectangle((hx+9,hy+31,hx+14,hy+36),fill=PT)
    if 'cuia' in aces:
        d.rectangle((52,y0+14,66,y0+28),fill=(128,74,40)); d.rectangle((54,y0+28,64,y0+31),fill=(96,52,32)); d.rectangle((51,y0+11,67,y0+14),fill=(220,220,228)); d.rectangle((53,y0+8,65,y0+11),fill=(88,168,72)); d.line((62,y0+8,68,y0-6),fill=(224,226,236),width=2); d.rectangle((55,y0+16,57,y0+24),fill=(176,112,66)); d.rectangle((58,y0+24,67,y0+33),fill=P)
    return contorno(s,2)
def querochero(t):
    """Quero-quero, mascote da página."""
    s=novo(58,64); d=ImageDraw.Draw(s); q=int(t*4)%2
    d.polygon([(8,30),(34,24),(42,34),(36,46),(18,46),(2,36)],fill=(132,120,122)); d.polygon([(8,30),(28,28),(32,38),(12,42),(0,37)],fill=(96,86,96)); d.rectangle((20,40,36,47),fill=BR)
    d.rectangle((30,12,45,30),fill=(132,120,122)); d.rectangle((36,20,45,40),fill=PT); d.rectangle((30,8,45,14),fill=(110,98,106)); d.line((30,10,18,4+q),fill=PT,width=2)
    d.rectangle((38,13,43,18),fill=(230,50,60)); d.rectangle((40,14,42,17),fill=PT); d.rectangle((46,17,54,20),fill=(240,96,70)); d.rectangle((52,17,55,20),fill=PT)
    d.line((22,47,22,60),fill=(222,80,80),width=2); d.line((31,47,31,60),fill=(222,80,80),width=2); d.line((20,60,27,60),fill=(222,80,80),width=2); d.line((29,60,36,60),fill=(222,80,80),width=2)
    return contorno(s,2)
def nuvem(w=62,c=BR,c2=(198,212,236)):
    s=novo(w+4,34); d=ImageDraw.Draw(s); 
    for x,y,r in ((.28,17,11),(.52,13,13),(.76,18,9)): X=w*x; d.ellipse((X-r,y-r+2,X+r,y+r+2),fill=c)
    d.rounded_rectangle((2,16,w,28),5,fill=c); d.rectangle((6,25,w-4,28),fill=c2); return s
def aviaozinho(cor=BR,lado=1,piloto=None):
    """Avião gordinho de lado, contorno preto."""
    s=novo(132,74); d=ImageDraw.Draw(s); K=tuple(int(v*.78) for v in cor)
    d.polygon([(8,8),(24,8),(42,32),(16,34)],fill=AZ); d.polygon([(8,8),(13,8),(24,34),(16,34)],fill=(28,78,168))
    d.rounded_rectangle((12,26,122,54),13,fill=cor); d.rectangle((22,45,112,54),fill=K); d.rectangle((14,41,119,44),fill=AZ); d.polygon([(104,28),(118,34),(104,35)],fill=(34,50,96)); d.rectangle((100,28,105,35),fill=(34,50,96)); d.rectangle((108,30,111,31),fill=CI)
    for x in range(34,96,9): d.rectangle((x,31,x+5,37),fill=(255,216,110)); d.rectangle((x,31,x+5,32),fill=(255,244,190))
    d.polygon([(52,46),(80,46),(54,70),(40,70)],fill=(168,182,214)); d.polygon([(52,46),(58,46),(44,70),(40,70)],fill=(130,144,184)); d.rounded_rectangle((60,56,78,66),3,fill=(90,102,150)); d.polygon([(8,38),(24,38),(12,48),(3,48)],fill=(168,182,214))
    s=contorno(s,2); return s if lado>0 else s.transpose(0)
def estrela_luz(im,x,y,r=6,f=1.,cor=CI):
    x,y=int(x),int(y); R=int(r*4); x0,x1,y0,y1=max(0,x-R),min(im.width,x+R+1),max(0,y-R),min(im.height,y+R+1)
    if x1>x0 and y1>y0:
        a=np.array(im.crop((x0,y0,x1,y1)).convert('RGB')).astype(float); D=np.hypot(XX[y0:y1,x0:x1]-x,YY[y0:y1,x0:x1]-y); 
        for k,o in ((1,.22),(.66,.3),(.38,.4)): m=(D<R*k*f)&((k<1)|(BT[y0:y1,x0:x1]>.45)); a[m]=a[m]*(1-o)+np.array(cor)*o
        im.paste(Image.fromarray(a.astype('uint8')),(x0,y0))
    s=novo(r*4+9,r*4+9); d=ImageDraw.Draw(s); c=r*2+4; e=r*2-2; d.polygon([(c,c-e),(c+r//2,c-r//2),(c+e,c),(c+r//2,c+r//2),(c,c+e),(c-r//2,c+r//2),(c-e,c),(c-r//2,c-r//2)],fill=(196,250,255)); d.rectangle((c-r//2,c-r//2,c+r//2,c+r//2),fill=(255,255,255)); s=contorno(s,1,(28,96,150)); cola(im,s,x,y)
def tres(im,cx,cy,R,t,r=6,ach=.6,vel=2.8):
    d=ImageDraw.Draw(im)
    for k in range(3):
        for j in range(16,1,-1):
            a=(t-j*.045)*vel+k*2.094; x,y=cx+math.cos(a)*R,cy+math.sin(a)*R*ach; q=1-j/17; e=max(1,int(r*.45*q)); d.rectangle((x-e,y-e,x+e-1,y+e-1),fill=tuple(int(v*(.35+.6*q)) for v in CI))
    for k in range(3): a=t*vel+k*2.094; estrela_luz(im,cx+math.cos(a)*R,cy+math.sin(a)*R*ach,r)
def cortina(im,p,cor=AM):
    """Troca de cena em blocos: sobe em escadinha."""
    d=ImageDraw.Draw(im); n=10; w=L//n
    for i in range(n):
        o=((i*7)%n)/n*.35; q=(p-o)/.65; h=A+90; y=A-q*h
        d.rectangle((i*w,y,i*w+w-1,y+h*3),fill=cor); d.rectangle((i*w,y,i*w+w-1,y+13),fill=BR)
def descortina(im,ant,p,cor=AM):
    d=ImageDraw.Draw(im); n=10; w=L//n
    for i in range(n):
        o=((i*7)%n)/n*.35; q=(p-o)/.65; y=A-q*(A+20); 
        if y<0: continue
        d.rectangle((i*w,-9,i*w+w-1,y),fill=cor); d.rectangle((i*w,y-13,i*w+w-1,y),fill=BR)
_v=np.clip((np.hypot((XX-135)/200,(YY-240)/330)-.62)*.9,0,.42); _v=np.floor(_v*12+BT*.9)/12
FINAL=(1-_v)[...,None]
def acaba(im):
    a=np.array(im.convert('RGB')); return (a*FINAL).astype('uint8')
