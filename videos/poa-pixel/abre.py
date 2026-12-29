"""Reel: o que abre e fecha na virada. Dados: Prefeitura/POA24h (Mercado Público) e BOABreja (Iguatemi), dez/2026."""
from kit import *
def mercado(t,fech=0):
    s=novo(240,170); d=ImageDraw.Draw(s); c=(240,196,110); d.rectangle((8,50,232,166),fill=c); d.rectangle((8,50,232,56),fill=BR); d.rectangle((8,106,232,111),fill=BR)
    for x in (8,92,190): d.rectangle((x,24,x+42 if x!=92 else 148,50),fill=esc_(c,.94)); d.polygon([(x-3,26),((x*2+(42 if x!=92 else 56))//2,6),(x+45 if x!=92 else 151,26)],fill=(170,76,60))
    for x in range(18,222,24): d.rectangle((x,64,x+13,98),fill=(120,70,50)); d.ellipse((x,58,x+13,72),fill=(120,70,50)); d.rectangle((x+2,68,x+11,96),fill=(255,226,130) if not fech else (60,66,96))
    for x in range(16,222,30): d.rectangle((x,120,x+20,166),fill=(80,46,40)); d.ellipse((x,112,x+20,130),fill=(80,46,40)); [d.rectangle((x+1,y,x+19,y+2),fill=(140,146,166)) for y in range(122,166,6)] if fech else d.rectangle((x+3,124,x+17,166),fill=(255,214,120))
    f=F(16); d.fontmode='1'; d.rectangle((50,32,190,48),fill=(50,90,70)); d.text((120-f.getlength('MERCADO PÚBLICO')/2,28),'MERCADO PÚBLICO',font=f,fill=BR); return contorno(s,2)
def relogio(h): 
    s=novo(70,70); d=ImageDraw.Draw(s); d.ellipse((4,4,66,66),fill=BR); [d.rectangle((35+math.cos(k*math.pi/6)*25-1,35+math.sin(k*math.pi/6)*25-1,35+math.cos(k*math.pi/6)*25+1,35+math.sin(k*math.pi/6)*25+1),fill=PT) for k in range(12)]; a=h*math.pi/6-math.pi/2; b=h*2*math.pi-math.pi/2; d.line((35,35,35+math.cos(a)*14,35+math.sin(a)*14),fill=VM,width=5); d.line((35,35,35+math.cos(b)*22,35+math.sin(b)*22),fill=PT,width=3); return contorno(s,2)
def sacola(t,c): s=novo(40,50); d=ImageDraw.Draw(s); d.arc((10,4,30,24),180,360,fill=PT,width=3); d.rectangle((4,14,36,46),fill=c); d.rectangle((4,14,36,18),fill=esc_(c,1.25)); return contorno(s,2)
def x1(t):
    im=raios((230,90,80),(244,110,94),t,135,260); grande(im,gente(t,0,(62,38,32),(90,120,200),1,2,olhar=(int(math.sin(t*9)*4),-1),braco=1),135+int(math.sin(t*24)*2),200,1.7); d=ImageDraw.Draw(im)
    for k in range(4): q=(t*1.2+k/4)%1; d.rectangle((96+k*24,236+q*50,100+k*24,244+q*50),fill=CI)
    cola(im,relogio(t*5),222,176,pop(t-.2),int(math.sin(t*30)*8)); placa(im,'E O PERU?!',62,176,t-.9,BR,PT,20,6); placa(im,'ANOTA!',135,408,t-2.6,AM,PT,34,-4); return im
def x2(t):
    im=dia(t,300); im=calcada(im,336); cola(im,mercado(t),135,344,1.08,anc='b'); q=ease(t,2.0,4.6); placa(im,'31/12',50,140,t-.1,VM,BR,26,-4); placa(im,'8H ÀS 16H',150,140 if False else 142,t-2.2,AM,PT,28,3); cola(im,relogio(8+q*8),238,170,pop(t-.6)*.8)
    for k in range(3): x=((t*(34+k*8)+k*110)%330)-30; b=gente(t,k,[(62,38,32),(30,22,24),(200,200,206)][k],[VM,VD,(180,70,140)][k],1,1,k,longo=k==1); fig(im,b,x,376,t*2,k); cola(im,sacola(t,[AM,CI,VM][k]),x+32,440)
    return im
def x3(t):
    im=degrade([(120,130,160),(180,186,204)],0,336); im=calcada(im,336); cola(im,mercado(t,1),135,344,1.08,anc='b'); placa(im,'1º/1',50,140,t-.1,VM,BR,26,-4); placa(im,'FECHADO!',150,280,t-1.9,VM,BR,40,-6); fig(im,gente(t,1,(30,22,24),VD,0,1,olhar=(0,-4)),96,376,t*.5); cola(im,querochero(t),196,424,.8); return im
def shop(t):
    im=dia(t,300); im=calcada(im,346); s=novo(250,150); d=ImageDraw.Draw(s); d.rectangle((6,34,244,146),fill=(214,220,236)); d.rectangle((6,34,244,40),fill=BR); d.rectangle((60,8,190,60),fill=(120,50,90)); f=F(22); d.fontmode='1'; d.text((125-f.getlength('IGUATEMI')/2,20),'IGUATEMI',font=f,fill=BR)
    for x in range(14,236,28): d.rectangle((x,72,x+22,104),fill=(150,220,250)); d.rectangle((x,72,x+22,75),fill=BR)
    d.rectangle((90,110,160,146),fill=(70,60,90)); o=int(abs(math.sin(t*1.6))*16); d.rectangle((92,112,124-o,146),fill=(150,220,250)); d.rectangle((126+o,112,158,146),fill=(150,220,250)); cola(im,contorno(s,2),135,352,1,anc='b'); return im
def x4(t):
    im=shop(t); placa(im,'31/12',50,140,t-.3,VM,BR,26,-4); placa(im,'10H ÀS 16H',160,150,t-1.9,AM,PT,28,3)
    for k,x in enumerate((60,206)): fig(im,gente(t,k+2,(40,26,26),[(255,150,60),(180,70,140)][k],2,1,k,longo=k==1),x,376,t*2,k); cola(im,sacola(t,[CI,AM][k]),x+34,440)
    return im
def x5(t):
    im=shop(t); placa(im,'1º/1',50,140,t-.1,VM,BR,26,-4); placa(im,'OPCIONAL',170,146,t-1.0,BR,PT,24,3)
    fig(im,gente(t,0,(62,38,32),BR,2,1),60,376,t); s=novo(60,50); d=ImageDraw.Draw(s); d.rectangle((6,8,54,20),fill=(230,160,80)); d.rectangle((4,20,56,26),fill=(110,60,40)); d.rectangle((4,26,56,30),fill=VD); d.rectangle((6,30,54,42),fill=(230,160,80)); cola(im,contorno(s,2),98,416,pop(t-2.4)); cola(im,sacola(t,(180,70,140)),226,416,1.2*pop(t-4.2)); placa(im,'COMIDA: 11H',72,196,t-3.4,AM,PT,18,4); placa(im,'LOJA: 14H',206,212,t-5.0,CI,PT,18,-4); return im
def x6(t):
    im=Image.new('RGB',(L,A),(236,240,246)); d=ImageDraw.Draw(im); [d.rectangle((0,y,L,y+6),fill=(170,176,196)) for y in (190,246,302)]; r=random.Random(4)
    for y in (190,246,302):
        x=4
        while x<L: w=r.randrange(12,22); h=r.randrange(22,40); c=[VM,AM,VD,AZ,(180,70,140),(255,150,60)][r.randrange(6)]; d.rectangle((x,y-h,x+w,y-1),fill=c); d.rectangle((x,y-h+8,x+w,y-h+14),fill=BR); x+=w+r.randrange(2,14)
    d.rectangle((0,350,L,A),fill=(190,200,216)); d.rectangle((0,350,L,352),fill=PT); s=novo(110,90); d=ImageDraw.Draw(s); d.polygon([(20,16),(104,16),(94,58),(30,58)],fill=(210,216,232)); [d.line((x,16,x-2,58),fill=(120,126,150),width=2) for x in range(30,100,12)]; d.line((4,8,20,16,30,66,96,66),fill=PT,width=4); d.ellipse((30,70,44,84),fill=PT); d.ellipse((80,70,94,84),fill=PT); cola(im,contorno(s,2),176+int(math.sin(t*2)*8),424,1.1); fig(im,gente(t,3,(30,22,24),VM,1,1,longo=True,olhar=(3,-1)),92+int(math.sin(t*2)*8),366,t*2)
    placa(im,'CADA REDE É UMA',135,146,t-1.2,BR,PT,20,-3); placa(im,'CONFERE ANTES!',135,280,t-3.0,AM,PT,26,3); return im
def x7(t):
    im=raios((60,150,220),(80,170,236),t,135,280); s=novo(130,140); d=ImageDraw.Draw(s); d.rounded_rectangle((8,20,122,134),14,fill=(200,236,255)); d.polygon([(40,22),(90,22),(78,4),(52,4)],fill=(150,210,245)); r=random.Random(5)
    for k in range(18): x,y=r.randrange(14,98),r.randrange(36,112); d.rectangle((x,y,x+17,y+17),fill=BR); d.rectangle((x+3,y+3,x+17,y+17),fill=(150,214,246))
    f=F(34); d.fontmode='1'; d.rectangle((24,62,106,100),fill=AZ); d.text((65-f.getlength('GELO')/2,58),'GELO',font=f,fill=BR); cola(im,contorno(s,2),135,246+int(abs(math.sin(t*5))*-8),1.1); d=ImageDraw.Draw(im)
    for k in range(4): q=(t*.8+k/4)%1; d.rectangle((86+k*32,322+q*50,90+k*32,330+q*50),fill=CI)
    fig(im,gente(t,0,(62,38,32),(255,150,60),1,2,olhar=(3,-3)),52,378,t*2); fig(im,gente(t,1,(30,22,24),VD,1,2,.5,olhar=(-3,-3),longo=True),218,378,t*2,1); return im
def x8(t):
    im=degrade(NOITE,0,480); est(im,t,260); placa(im,'EU? NUNCA!',200,196,t-.9,BR,PT,20,-5); placa(im,'MARCA AÍ!',84,238,t-.3,AM,PT,28,4)
    for k,(p,x) in enumerate(zip(GAU(t,2,1),(40,135,231))): fig(im,p,x,378,t*2,k*2)
    return im
NARRA=('festa',[(x1,'DEIXOU PRA','ÚLTIMA HORA?','Deixou tudo pra *última *hora, né? Então *anota!'),
(x2,'MERCADO','PÚBLICO','Dia *31,=3 o *Mercado *Público abre às *oito, e fecha às *quatro da tarde.'),(x3,'E NO DIA','PRIMEIRO?','No dia *primeiro, nem adianta: tá *fechado!'),
(x4,'E O','IGUATEMI?','O *Iguatemi, no dia *31,=3 vai das *dez às *quatro.'),(x5,'NO DIA','PRIMEIRO','No dia *primeiro, abre só *quem *quiser: *comida a partir das *onze, e *loja a partir das *duas.'),
(x6,'E O','SUPERMERCADO?','*Supermercado? Cada rede tem o *seu horário, então *confere antes.'),(x7,'NÃO ESQUECE','O GELO!','E não deixa o *gelo pro fim!'),(x8,'MANDA PRA QUEM','SEMPRE ESQUECE','*Manda pra quem sempre *esquece alguma coisa!')])
