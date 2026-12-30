"""Humor: os 5 estágios da freeway em janeiro (sem dado)."""
from praia import *
CS=[AM,AZ,BR,(180,70,140),(90,170,110),(230,120,60)]
def estrada(t,vel=0,cheia=1):
    im=dia(t,262); d=ImageDraw.Draw(im); d.rectangle((0,240,L,266),fill=(90,170,100)); asfalto(im,262,t,vel,A-262)
    if cheia: [cola(im,carro(CS[(k+3)%6],'',0),((k*92-t*vel*.4)%370)-50,312+int(math.sin(t*20+k)*.7),.62,anc='b') for k in range(4)]
    return im
def dentro(t,ps,c=(60,150,220),pl='POA 40'):
    """Carro visto de frente com a turma dentro. ps = [(boneco,...)]"""
    s=novo(250,190); d=ImageDraw.Draw(s); d.rounded_rectangle((26,6,223,110),18,fill=c); d.rounded_rectangle((38,16,211,96),10,fill=(196,232,250)); 
    for k,b in enumerate(ps): z=b.crop((0,0,b.width,86)); x=[42,88,134][k] if len(ps)==3 else [56,122][k]; s.paste(z,(x,12),z)
    d=ImageDraw.Draw(s); d.rounded_rectangle((8,92,241,166),14,fill=c); d.rectangle((8,92,241,97),fill=esc_(c,1.25)); d.rectangle((70,116,180,140),fill=PT); [d.rectangle((74,y,176,y+2),fill=(120,126,150)) for y in (122,130)]; [d.ellipse((x,110,x+36,146),fill=(255,244,180)) for x in (20,194)]; d.rectangle((98,144,152,160),fill=BR); d.fontmode='1'; d.text((103,138),pl,font=F(15),fill=PT); [d.rectangle((x,164,x+34,184),fill=PT) for x in (22,194)]
    return contorno(s,2)
def tr(t,b,o,ol=((0,-2),)*3): return [gente(t,0,(62,38,32),VM,b[0],o[0],0,olhar=ol[0]),gente(t,3,(40,26,26),(230,90,140),b[1],o[1],.7,olhar=ol[1]),gente(t,2,(150,90,50),VD,b[2],o[2],1.3,olhar=ol[2])]
def x1(t):
    im=estrada(t,0,0); [cola(im,carro(CS[(r*2+k)%6],'',0),((k*84+r*40)%340)-34,y+int(math.sin(t*20+k+r)),.6,anc='b') for r,y in enumerate((304,350,398,446)) for k in range(4)]; placa(im,'FREEWAY',135,150,t+1,(40,140,80),BR,28,0); placa(im,'JANEIRO!',135,212,t-.4,AM,PT,38,-4); return im
def x2(t):
    im=estrada(t,150); num(im,1,t); s=dentro(t,tr(t,(2,2,2) if int(t*6)%2 else (1,1,1),(1,1,1))); cola(im,s,135,322+abs(math.sin(t*8))*-5+130,1,math.sin(t*8)*2,'b'); [nota(im,60+k*50,190-((t*40+k*14)%50),[VM,AM,VD,CI][k]) for k in range(4)]; placa(im,'LÁ LÁ LÁ!',190,150,t-1.2,AM,PT,24,-5); return im
def x3(t):
    im=estrada(t,0); num(im,2,t); [placa(im,'FOM!',x,y,t-.7-k*.4,[AM,BR][k%2],PT,18,(-1)**k*5) for k,(x,y) in enumerate(((100,196),(214,180)))]; cola(im,dentro(t,tr(t,(0,0,0),(1,2,1),((3,0),(0,-2),(-3,0)))),135,436,.92,0,'b'); cola(im,querochero(t),-20+t*70,452,.8,0,'c'); placa(im,'RAPIDINHO...',160,142,t-2.0,BR,PT,20,-3); return im
def x4(t):
    im=raios((230,140,60),(240,160,76),t,135,250); num(im,3,t); r=random.Random(2)
    for k in range(14): x=r.randrange(L); y=(r.randrange(A)+t*r.randrange(40,90))%A; ImageDraw.Draw(im).rectangle((x,y,x+4,y+3),fill=(250,226,170))
    s=novo(140,90); d=ImageDraw.Draw(s); d.rounded_rectangle((8,24,132,84),8,fill=(40,140,220)); d.rectangle((4,14,136,28),fill=BR); d.rectangle((54,4,86,14),fill=(200,206,220)); d.fontmode='1'; d.text((34,40),'VAZIO',font=F(26),fill=BR); cola(im,contorno(s,2),135,248,1.2,math.sin(t*6)*3); placa(im,'O LANCHE DA VOLTA!',152,166,t-1.0,BR,PT,18,-3)
    for k,b in enumerate(tr(t,(1,2,1),(1,1,2))): fig(im,b,(44,135,226)[k],378,t*3,k)
    placa(im,'PEDÁGIO: 40 KM' if False else 'E O PEDÁGIO?',135,318,t-2.8,VM,BR,18,3); return im
def x5(t):
    im=raios((130,30,40),(160,40,50),t,135,250,14,.8); num(im,4,t); r=int(math.sin(t*30)*2); cola(im,dentro(t,tr(t,(1,1,1),(2,2,2),((3,0),(-3,0),(-3,0)))),135+r,446,1.0,0,'b'); placa(im,'FOI TU!',72,206,t-.8,BR,VM,28,5); placa(im,'EU NÃO!',200,240,t-1.4,AM,PT,26,-5); placa(im,'@#%!',150,160,t-2.0,PT,BR,28,-3); return im
def x6(t):
    im=degrade([(90,90,130),(160,150,180)],0,262); d=ImageDraw.Draw(im); d.rectangle((0,240,L,266),fill=(80,120,96)); asfalto(im,262,t,0,A-262); num(im,5,t); cola(im,dentro(t,[boneco(0,(62,38,32),VM,0,0),boneco(3,(40,26,26),(230,90,140),0,0),boneco(2,(150,90,50),VD,0,0)],(100,130,160)),135,446,1.0,0,'b'); placa(im,'...',135,190,t-1.0,BR,PT,44,0); x=280-t*50;  s=novo(40,40); d=ImageDraw.Draw(s); [d.arc((4+q,4+q,36-q,36-q),int(t*200)+q*70,int(t*200)+q*70+250,fill=(200,160,90),width=2) for q in range(0,14,3)]; cola(im,s,x,462); return im
def x7(t):
    im=praia(t,236,316); sol(im,216,160,t,20); placa(im,'O MAAAAR!',100,180,t-.9,CI,PT,34,-5); [fig(im,b,(44,135,226)[k],360-int(abs(math.sin(t*7+k))*14)+14,t,k) for k,b in enumerate([gente(t,p,c,r,2,2,k*.4,braco=1,longo=k==1) for k,(p,c,r) in enumerate(((0,(62,38,32),VM),(3,(40,26,26),(230,90,140)),(2,(150,90,50),VD)))])]; return im
def x8(t):
    im=estrada(t,0,0); d=ImageDraw.Draw(im); d.rectangle((0,262,L,A),fill=(120,170,90)); d.rectangle((0,262,L,264),fill=PT); d.polygon([(80,A),(190,A),(150,330),(200,290),(170,266),(160,266),(176,290),(110,330)],fill=(160,116,80)); cola(im,carro(AM,'',t),150,340,.9,14); placa(im,'ATALHO',214,216,t-.3,MR,BR,22,0); placa(im,'EU CONHEÇO!',90,170,t-1.4,AM,PT,23,4); fig(im,gente(t,0,(62,38,32),VM,2,1,braco=1,aces=('oculos',)),52,380,t*2); fig(im,gente(t,3,(40,26,26),(230,90,140),0,0,longo=True),222,380,t*.4,1); return im
NARRA=('festa',[(x1,'5 ESTÁGIOS','DA FREEWAY','Os *cinco estágios de quem pega a *freeway em *janeiro!'),(x2,'A','ANIMAÇÃO','*Um: a *animação. Vidro aberto, *música alta, e todo mundo *cantando!'),(x3,'O TRÂNSITO','PAROU','*Dois: o trânsito *parou. Deve ser *rapidinho, né?'),
(x4,'A','FOME','*Três: a *fome. Já comeram o lanche da *volta, e nem chegaram no *pedágio.'),(x5,'A','BRIGA','*Quatro: a *briga. Quem foi que mandou sair *nesse *horário?'),(x6,'O','SILÊNCIO','*Cinco: o *silêncio. Ninguém *fala, ninguém *canta, ninguém *pisca.'),
(x7,'AÍ APARECE','O MAR...','Aí aparece o *mar, e todo mundo *esquece tudo!'),(x8,'TEM SEMPRE','UM ESPERTO','*Marca quem sempre diz: eu conheço um *atalho!')])
