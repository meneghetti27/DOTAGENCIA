"""Treta/humor: qual é a melhor praia gaúcha? (opinião, sem dado)"""
from praia import *
from guaiba import ringue
def lutp(t,pe,cab,c,b=1,o=1,br=0,f=0,**k):
    s=gente(t,pe,cab,c,b,o,f,braco=br,**k); d=ImageDraw.Draw(s)
    for x,y in ((12,96),(64,96 if not br else 40)): d.ellipse((x-11,y-11,x+11,y+11),fill=PT); d.ellipse((x-9,y-9,x+9,y+9),fill=VM); d.rectangle((x-6,y-6,x-3,y-3),fill=(255,150,150))
    return s
TRA=lambda t,b=1,br=0,o=1: lutp(t,2,(62,38,32),AM,b,o,br,0,aces=('chapeu',))
CAP=lambda t,b=1,br=0,o=1: lutp(t,1,(30,22,24),AZ,b,o,br,.4,aces=('oculos',))
ATL=lambda t,b=1,br=0,o=1: lutp(t,0,(230,190,90),(240,130,180),b,o,br,.8,longo=True)
TOR=lambda t,b=1,br=0,o=1: lutp(t,3,(40,26,26),VD,b,o,br,1.2,longo=True)
def canto(im,n,t,c,cc=PT): placa(im,n,135,150,t-.1,c,cc,30,-3)
def x1(t):
    im=ringue(t); p=int(abs(math.sin(t*5))*8)
    for k,(f,x) in enumerate(((TRA,38+p),(CAP,102+p),(ATL,170-p),(TOR,234-p))): cola(im,f(t,1,int(t*4+k)%2),x,372,.95,anc='t')
    placa(im,'NO RINGUE!',135,190,t-2.4,AM,PT,34,-4); return im
def x2(t):
    im=praia(t,mar=MA2); canto(im,'TRAMANDAÍ',t,AM); cola(im,gsol(),52,336,.95,-14+math.sin(t*9)*6,'b'); s=novo(100,80); d=ImageDraw.Draw(s); d.rectangle((8,26,92,60),fill=AM); d.fontmode='1'; d.text((24,26),'MILHO',font=F(20),fill=PT); d.rectangle((4,20,96,28),fill=VD); [d.ellipse((x,56,x+20,76),fill=PT) for x in (16,64)]; [d.rounded_rectangle((x,6,x+10,24),4,fill=(255,216,80)) for x in range(16,80,16)]; cola(im,contorno(s,2),196,300); d=ImageDraw.Draw(im)
    for k in range(9): q=(t*1.6+k/9)%1; y=170+k*17; d.line((L+20-q*340,y,L+60-q*340,y),fill=BR,width=2)
    placa(im,'RAIZ!',58,204,t-1.4,VM,BR,24,5); cola(im,TRA(t,2,1),135,374,1.05,anc='t'); return im
def x3(t):
    im=dia(t,300); [cola(im,predio(48,120+k%3*34,((190,200,220),(210,190,170),(170,190,210))[k%3],porta=False,luz=(150,220,250),seed=k),24+k*46,314,anc='b') for k in range(6)]; d=ImageDraw.Draw(im); d.rectangle((0,310,L,A),fill=AR); d.rectangle((0,310,L,312),fill=PT); canto(im,'CAPÃO DA CANOA',t,AZ,BR); placa(im,'DE CHINELO',200,300,t-2.6,AM,PT,20,-4); cola(im,CAP(t,2,1),110,374,1.05,anc='t')
    s=novo(60,40); e=ImageDraw.Draw(s); [e.rounded_rectangle((4+q,8,24+q,36),8,fill=VM) for q in (0,28)]; [e.line((14+q,14,8+q,24),fill=BR,width=2) or e.line((14+q,14,20+q,24),fill=BR,width=2) for q in (0,28)]; cola(im,contorno(s,2),208,430,1.2); return im
def x4(t):
    im=praia(t,ceu=degrade([(250,150,180),(255,220,200)],0,236)); canto(im,'ATLÂNTIDA',t,(240,130,180),BR); grande(im,ATL(t,2,0),135,238,1.6); s=novo(60,70); d=ImageDraw.Draw(s); d.rounded_rectangle((6,8,50,32),8,fill=(150,90,200)); d.rectangle((24,30,36,64),fill=(120,60,170)); d.rectangle((2,12,8,28),fill=PT); cola(im,contorno(s,2).transpose(Image.FLIP_LEFT_RIGHT),50,250,1.2,math.sin(t*8)*10); r=random.Random(int(t*5)); [estrela_luz(im,r.randrange(90,190),r.randrange(210,320),2) for _ in range(2)]; placa(im,'VRUUUM',60,204,t-.9,BR,PT,18,5); return im
def x5(t):
    im=praia(t,250,330); d=ImageDraw.Draw(im); 
    for x0,w,h in ((-20,120,150),(176,120,120)): 
        y=330-h; d.polygon([(x0,336),(x0+10,y),(x0+w-20,y+8),(x0+w,336)],fill=(120,96,84)); [d.rectangle((x0+16+k*20,y+16,x0+22+k*20,330),fill=(96,76,70)) for k in range(5)]; d.polygon([(x0+6,y+12),(x0+10,y-6),(x0+w-20,y),(x0+w-14,y+14)],fill=(70,160,84))
    canto(im,'TORRES',t,VD,BR); placa(im,'EU SEI.',206,210,t-2.6,BR,PT,22,-4); cola(im,TOR(t,2,1),135,374,1.05,anc='t'); return im
def x6(t):
    im=ringue(t); p=ease(t,.4,1.4); q=1 if t<2.2 else 0; cola(im,CAP(t,0,0,2),196,374,.95,anc='t'); cola(im,ATL(t,1,0,2),242,374,.95,anc='t'); b=lutp(t,2,(150,90,50),(240,110,50),1,2,1,0,aces=('barba',)); cola(im,b,-40+p*110,350+int(math.sin(t*14)*3),1.25,anc='t'); placa(im,'CIDREIRA',74,186,t-.3,(240,110,50),BR,26,4); placa(im,'E EU?!',190,250,t-1.9,AM,PT,32,-5); return im
def x7(t):
    im=degrade([(120,150,190),(200,214,226)],0,370); d=ImageDraw.Draw(im); d.rectangle((0,370,L,A),fill=AR); d.rectangle((0,370,L,372),fill=PT)
    for k in range(16): v=(t*1.8+k/7.3)%1; y=130+k*20; d.line((L+40-v*380,y,L+100-v*380,y),fill=BR,width=3); d.arc((L+96-v*380,y-12,L+116-v*380,y),270,90,fill=BR,width=3)
    for k,(f,x) in enumerate(((TRA,40),(CAP,104),(ATL,168),(TOR,232))): cola(im,f(t,1,1,2),x-14+math.sin(t*9+k)*3,384,.9,-14 if False else 12,'t')
    cola(im,gsol(),(290-t*110)%400-60,240+math.sin(t*5)*20,.8,t*160%360); placa(im,'O VENTO!',135,176,t-.9,CI,PT,40,-4); return im
def x8(t):
    im=ringue(t); s=novo(170,70); d=ImageDraw.Draw(s); d.rectangle((4,22,166,50),fill=(120,60,50)); d.ellipse((52,4,118,66),fill=AM); d.ellipse((62,14,108,56),fill=(255,226,120)); [d.ellipse((x,24,x+22,48),fill=AM) for x in (16,132)]; d.fontmode='1'; d.text((66,18),'Nº1' if False else 'TOP',font=F(24),fill=PT); cola(im,contorno(s,2),135,208+int(math.sin(t*4)*4),1.2*max(.01,pop(t-.3)))
    for k,(f,x) in enumerate(((TRA,38),(CAP,102),(ATL,170),(TOR,234))): cola(im,f(t,2,1),x,374-int(abs(math.sin(t*6+k))*6),.95,anc='t')
    return im
NARRA=('festa',[(x1,'QUAL É A MELHOR','PRAIA GAÚCHA?','Qual é a melhor *praia *gaúcha? Hoje a gente resolve no *ringue!'),(x2,'A MAIS','RAIZ','*Tramandaí: a mais *raiz. *Milho, *muvuca, e *vento na cara!'),(x3,'CIDADE GRANDE','NA AREIA','*Capão da *Canoa: virou *cidade grande, só que de *chinelo.'),
(x4,'A DO CABELO','ARRUMADO','*Atlântida: a que vai pra praia de *cabelo *arrumado.'),(x5,'A QUE SABE','QUE É BONITA','*Torres: tem *morro, tem *falésia, e *sabe que é bonita.'),(x6,'OPA, FALTOU','UMA!','E *Cidreira? Ficou de *fora, e já tá vindo tirar *satisfação!'),
(x7,'E O CAMPEÃO','É...','Só que o *campeão de todas é o *vento. Esse, ninguém *derruba!'),(x8,'QUEM LEVA','O CINTURÃO?','E aí: quem leva o *cinturão?')])
