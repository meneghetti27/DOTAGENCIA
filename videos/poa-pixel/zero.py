"""Reel: POA com zero reais, parte 1. Dados: margs.rs.gov.br, ccmq.com.br, iberecamargo.org.br, prefeitura.poa.br (28/12/2026)."""
from montar import *
DIA=[(58,160,236),(120,204,250),(206,238,250)]; TARDE=[(66,54,150),(196,84,150),(250,130,96),(255,206,110)]
def dia(t,y=300): im=degrade(DIA,0,y); nuv(im,t,[(30,128,70,7),(180,112,58,5),(250,160,64,8)],BR,(196,220,244)); return im
def sol(im,x,y,t,r=22):
    s=novo(90,90); d=ImageDraw.Draw(s)
    for k in range(8): a=k*math.pi/4+t*.8; d.line((45+math.cos(a)*(r+4),45+math.sin(a)*(r+4),45+math.cos(a)*(r+12),45+math.sin(a)*(r+12)),fill=(255,170,50),width=5)
    d.ellipse((45-r,45-r,45+r,45+r),fill=AM); [d.rectangle((q,38,q+4,46),fill=PT) for q in (36,51)]; d.rectangle((39,51,52,54),fill=(170,70,40)); cola(im,contorno(s,2),x,y)
def calcada(im,y,c=(206,196,186),c2=(178,166,160)):
    a=np.array(im); m=YY>=y; a[m]=c; a[m&((((YY-y)%16)<1)|(((XX+((YY-y)//16)*11)%24)<1))]=c2; a[(YY>=y)&(YY<y+2)]=PT; return Image.fromarray(a)
def tres_b(im,t,y=388,b=2,o=1):
    for k,(p,x) in enumerate(zip(GAU(t,b if int(t*5)%3 else 1,o),(40,135,231))): fig(im,p,x,y-(4 if k==1 else 0),t,k*2)
def z1(t):
    im=degrade([(40,150,120),(90,206,150),(210,244,190)],0,480); a=np.array(im); an=np.arctan2(YY-240,XX-135)+t*.25; m=(np.floor(an/(math.pi/9))%2==0); a[m]=np.clip(a[m]*.9,0,255); im=Image.fromarray(a.astype('uint8'))
    s=novo(150,120); d=ImageDraw.Draw(s); o=int(min(1,max(0,(t-.3)*4))*12); d.polygon([(12,44),(138,44),(132,30-o),(18,30-o)],fill=(96,56,40)); d.rounded_rectangle((8,44,142,108),6,fill=(150,92,58)); d.rectangle((14,50,136,51),fill=(214,160,110)); d.rectangle((14,101,136,102),fill=(214,160,110)); d.rectangle((112,66,142,86),fill=(116,68,46)); d.ellipse((118,71,128,81),fill=AM)
    for x in (44,76): d.rectangle((x,62,x+13,76),fill=BR); d.rectangle((x+4,69,x+8,75),fill=PT)
    d.rectangle((56,86,76,89),fill=PT); d.rectangle((54,89,58,92),fill=PT); d.rectangle((74,89,78,92),fill=PT); cola(im,contorno(s,2),135,250+int(math.sin(t*3)*3))
    if t>.6:  # mariposa saindo da carteira
        T=t-.6; x,y=135+math.sin(T*2.4)*60,196-min(1,T)*34+math.sin(T*6)*8; w=int(abs(math.sin(T*16))*9)+3; m=novo(36,24); d=ImageDraw.Draw(m); d.ellipse((17-w-1,4,17,16),fill=(210,196,170)); d.ellipse((18,4,18+w+1,16),fill=(230,216,190)); d.rectangle((16,5,19,18),fill=(110,84,70)); cola(im,contorno(m,1),x,y)
    placa(im,'PARTE 1',212,302,t-1,VM,BR,21,4); tres_b(im,t,390,0 if t<1.6 else 2,1); return im
def z2(t):
    im=dia(t); im=calcada(im,316); d=ImageDraw.Draw(im); s=novo(230,200); e=ImageDraw.Draw(s); C,C1,C2=(240,214,170),(252,236,206),(200,164,124)
    e.rectangle((10,70,220,190),fill=C); e.rectangle((10,70,220,76),fill=C1); e.rectangle((10,126,220,130),fill=C2); e.rectangle((84,44,146,190),fill=C1); e.rectangle((84,44,146,49),fill=C2); e.pieslice((90,8,140,72),180,360,fill=(110,160,150)); e.rectangle((112,0,117,12),fill=C2)
    for x in (12,196): e.rectangle((x,48,x+22,72),fill=C1); e.pieslice((x,32,x+22,64),180,360,fill=(110,160,150))
    for x in (22,46,66,152,174,198):
        for y in (84,140): e.rectangle((x-1,y-1,x+13,y+33),fill=C2); e.rectangle((x,y,x+12,y+32),fill=(70,110,150)); e.line((x+6,y,x+6,y+32),fill=C1)
    for x in (92,132): e.rectangle((x,54,x+6,186),fill=C2)
    e.rectangle((102,146,128,190),fill=(100,60,44)); e.pieslice((102,132,128,160),180,360,fill=(100,60,44)); e.rectangle((88,56,142,74),fill=PT); e.fontmode='1'; f=F(15); e.text((115-f.getlength('MARGS')/2,55),'MARGS',font=f,fill=BR); e.pieslice((102,84,128,112),180,360,fill=(70,110,150)); e.rectangle((102,98,128,120),fill=(70,110,150)); cola(im,contorno(s,2),135,318,1,anc='b')
    placa(im,'TERÇA A DOMINGO',135,284,t-1,AM,PT,20,3); placa(im,'10H ÀS 19H',196,316,t-1.7,VM,BR,18,-3); tres_b(im,t); return im
def z3(t):
    im=Image.new('RGB',(L,A),(226,210,196)); a=np.array(im); a[(YY>310)]=(150,96,66); a[(YY>310)&((XX+YY//2)%30<1)]=(116,70,50); a[(YY>300)&(YY<=310)]=(250,244,236); a[(YY>298)&(YY<=300)]=PT; im=Image.fromarray(a); s=novo(170,150); d=ImageDraw.Draw(s); d.rectangle((6,6,164,144),fill=(214,160,50)); d.rectangle((10,10,160,140),fill=(255,220,110)); d.rectangle((18,18,152,132),fill=(40,60,120)); 
    r=random.Random(8)
    for _ in range(26): x,y=r.randrange(18,140),r.randrange(18,122); d.rectangle((x,y,min(152,x+r.randrange(8,34)),min(132,y+r.randrange(3,12))),fill=r.choice([VM,AM,CI,(255,120,170),VD,BR,(120,70,190)]))
    c=novo(60,80); e=ImageDraw.Draw(c); e.ellipse((8,26,50,70),fill=(128,74,40)); e.rectangle((12,20,46,30),fill=(210,214,226)); e.ellipse((12,12,46,26),fill=(88,168,72)); e.line((38,18,52,2),fill=(224,226,236),width=3); e.rectangle((15,38,19,56),fill=(176,112,66)); c=contorno(c,2); s.paste(c,(55,40),c); cola(im,contorno(s,2),135,196)
    for x in (70,200): ImageDraw.Draw(im).polygon([(x-4,94),(x+4,94),(x+8,104),(x-8,104)],fill=PT)
    placa(im,'PROFUNDO...',196,290,t-1.5,CI,PT,20,-4); b=boneco(2,(58,38,32),(238,176,52),0,1,pisc(t,1.4),('chapeu','lenco','bigode'),olhar=(0,-3)); c=boneco(0,(92,56,36),VD,1,2,pisc(t),('boina','lenco','cuia'),olhar=(2,-2)); fig(im,c,74,370,t*.6); fig(im,b,190,370,t*.6,2); return im
def z4(t):
    im=dia(t); im=calcada(im,316,(196,186,190),(168,156,164)); s=novo(240,196); d=ImageDraw.Draw(s); R,R1,R2=(240,140,150),(252,186,186),(200,96,116)
    for lx in (8,146):
        d.rectangle((lx,24,lx+84,190),fill=R); d.rectangle((lx,24,lx+84,29),fill=R1); d.rectangle((lx+78,30,lx+84,190),fill=R2); d.pieslice((lx+22,2,lx+62,46),180,360,fill=R1); d.rectangle((lx+38,0,lx+46,6),fill=R2)
        for y in (38,72,106,140):
            for x in (lx+10,lx+34,lx+58): d.rectangle((x,y,x+13,y+22),fill=(96,56,80)); d.rectangle((x+1,y+1,x+5,y+21),fill=(255,230,150)); d.rectangle((x-2,y+22,x+15,y+25),fill=BR)
    for y in (58,98,138): d.rectangle((92,y,146,y+12),fill=R1); d.rectangle((92,y+12,146,y+14),fill=R2); [d.rectangle((x,y-8,x+2,y),fill=BR) for x in range(94,146,7)]; d.rectangle((92,y-9,146,y-7),fill=BR)
    cola(im,contorno(s,2),135,318,1,anc='b')
    # poeta no passadiço
    q=boneco(0,(236,236,240),(120,110,150),0,1,pisc(t,.4),olhar=(int(math.sin(t*2)*3),0)); q=q.crop((0,0,76,88)); cola(im,q,135,262+int(math.sin(t*3)*2),.75,anc='b'); d=ImageDraw.Draw(im); d.rectangle((106,260,164,272),fill=R1); d.rectangle((106,258,164,260),fill=PT); d.rectangle((106,272,164,274),fill=PT)
    placa(im,'TERÇA A DOMINGO',135,292,t-1.6,AM,PT,20,-3); placa(im,'10H ÀS 20H',206,322,t-2.2,VM,BR,16,3); tres_b(im,t); return im
def z5(t):
    im=dia(t); 
    for x in range(-10,290,46): q=novo(76,110); d=ImageDraw.Draw(q); d.rectangle((33,60,42,106),fill=(110,70,46)); d.ellipse((6,6,70,72),fill=(40,140,80)); d.ellipse((14,10,44,38),fill=(90,190,104)); cola(im,contorno(q,2),x+int(math.sin(t+x)*1.5),296,1,anc='b')
    im=calcada(im,300)
    for k,(x,c) in enumerate(((68,VM),(202,AZ))):
        s=novo(124,120); d=ImageDraw.Draw(s); d.rectangle((12,30,16,114),fill=(120,80,54)); d.rectangle((106,30,110,114),fill=(120,80,54)); d.rectangle((8,72,114,112),fill=(176,116,70)); d.rectangle((8,72,114,76),fill=(214,160,104))
        for q in range(6): d.polygon([(8+q*18,10),(26+q*18,10),(24+q*18+(2 if q==5 else 0),38),(6+q*18,38)],fill=c if q%2==0 else BR); d.pieslice((6+q*18,30,24+q*18,46),0,180,fill=c if q%2==0 else BR)
        if k==0: d.rectangle((20,54,34,72),fill=(214,160,50)); d.rectangle((23,57,31,69),fill=CI); d.ellipse((44,50,64,72),fill=(128,74,40)); d.rectangle((47,48,61,53),fill=BR); d.rectangle((74,58,98,72),fill=VM); d.ellipse((78,60,86,68),fill=BR); d.rectangle((90,46,92,58),fill=PT)
        else: d.ellipse((18,46,44,72),fill=AM); d.ellipse((24,52,38,66),fill=BR); d.rectangle((54,50,62,72),fill=VD); d.rectangle((66,44,74,72),fill=(255,120,170)); d.rectangle((78,54,86,72),fill=(120,70,190)); d.rectangle((92,60,104,72),fill=(210,214,226))
        cola(im,contorno(s,2),x,322,1,anc='b')
    placa(im,'SÓ NÃO COMPRA NADA',135,196,t-1.5,AM,PT,19,-3); tres_b(im,t); return im
def z6(t):
    im=dia(t,320); sol(im,30,196,t,14); d=ImageDraw.Draw(im); d.polygon([(0,230),(60,190),(130,214),(200,180),(270,210),(270,320),(0,320)],fill=(44,130,84)); im=calcada(im,316,(120,124,146),(150,154,176)); s=novo(220,150); d=ImageDraw.Draw(s); W,W1,W2=(238,240,248),(255,255,255),(178,186,212)
    d.polygon([(30,146),(30,40),(60,14),(150,14),(168,40),(168,146)],fill=W); d.polygon([(150,14),(168,40),(168,146),(150,146)],fill=W2)
    for y,x1 in ((36,204),(70,212),(104,200)): d.polygon([(70,y),(x1,y+8),(x1,y+22),(70,y+16)],fill=PT); d.polygon([(70,y+1),(x1-2,y+9),(x1-2,y+19),(70,y+13)],fill=W1); d.polygon([(70,y+9),(x1-2,y+15),(x1-2,y+20),(70,y+14)],fill=W2)
    d.rectangle((44,60,56,70),fill=(70,90,140)); d.rectangle((44,96,52,104),fill=(70,90,140)); d.rectangle((92,124,120,146),fill=(60,70,110)); cola(im,contorno(s,2),128,318,1,anc='b')
    placa(im,'QUINTA = GRÁTIS',135,146,t-.9,AM,PT,21,3); placa(im,'REABRE DIA 7/1',135,304,t-1.8,VM,BR,18,-3); tres_b(im,t); return im
def z7(t):
    im=degrade(TARDE,0,292); y=min(1,t/3)*26; s=novo(130,130); d=ImageDraw.Draw(s); d.ellipse((10,10,118,118),fill=(255,214,90)); d.ellipse((20,18,108,106),fill=(255,236,150)); im2=im.copy(); cola(im2,contorno(s,2,(230,100,70)),135,226+y); im=im2; d=ImageDraw.Draw(im)
    for x in (50,86): d.rectangle((x+58,int(214+y),x+64,int(222+y)),fill=PT)
    d.rectangle((126,int(230+y),146,int(233+y)),fill=(170,70,40)); nuv(im,t,[(30,150,60,6),(220,176,70,5)],(255,170,150),(214,110,140)); d=ImageDraw.Draw(im)
    d.rectangle((0,286,L,A),fill=(120,70,150)); d.rectangle((0,286,L,288),fill=PT); r=random.Random(6)
    for i in range(20): w=max(8,90-i*3)+int(math.sin(t*4+i)*10); d.rectangle((135-w//2,292+i*5,135+w//2,293+i*5),fill=(255,200,110) if i%2 else (255,150,110))
    q=novo(80,60); e=ImageDraw.Draw(q); e.polygon([(38,4),(38,42),(12,42)],fill=BR); e.polygon([(42,12),(42,42),(62,42)],fill=(255,150,110)); e.polygon([(6,46),(70,46),(60,56),(16,56)],fill=VM); cola(im,contorno(q,2),216-t*6,302+math.sin(t*2)*2,1,anc='b')
    placa(im,'R$ 0,00',60,250,t-1.2,VD,BR,24,5); grama(im,410); 
    for k,(b,x) in enumerate(((boneco(0,(92,56,36),VD,costas=True,aces=('boina','lenco')),40),(boneco(1,(40,26,26),VM,costas=True,longo=True),135),(boneco(2,(58,38,32),(238,176,52),costas=True,aces=('chapeu','lenco')),231))): fig(im,b,x,384,t*.5,k)
    return im
def z8(t):
    im=orla(t,310); grama(im,322); q=querochero(t).resize((116,128),0); y=336+int(abs(math.sin(t*6))*-10); cola(im,q,84,y,1,anc='b'); tres_b(im,t)
    q=pop(t-.8,.3)
    if q>.05: s=novo(120,56); d=ImageDraw.Draw(s); d.rounded_rectangle((4,4,114,38),6,fill=BR); d.polygon([(14,36),(32,36),(8,50)],fill=BR); d.fontmode='1'; f=F(16); n='FALTOU QUAL?'; d.text((59-f.getlength(n)/2,8),n,font=f,fill=PT); cola(im,contorno(s,2),196,176+math.sin(t*4)*2,q)
    placa(im,'PARTE 2 VEM AÍ',186,268,t-1.5,VM,BR,18,3); return im
CENAS=[(z1,3.5,'POA COM','ZERO REAIS','Tá *liso? Dá pra curtir Porto Alegre com *zero *reais.'),
(z2,3.6,'1. MUSEU','DE GRAÇA!','O *MARGS não cobra *nada pra entrar.'),
(z3,3.0,'FINGE QUE','ENTENDE!','Dá até pra fingir que *entende de *arte.'),
(z4,3.9,'2. A CASA','DO POETA','Na *Casa de *Cultura morou o *Mario *Quintana. *Grátis!'),
(z5,3.6,'3. BRIQUE','NO DOMINGO','Domingo tem *Brique na *Redenção. Olhar é *grátis!'),
(z6,3.8,'4. IBERÊ','NA QUINTA','Na *quinta-feira, o *Iberê libera a entrada.'),
(z7,3.6,'5. PÔR DO SOL','NA ORLA','E o *pôr *do *sol nunca cobrou de ninguém.'),
(z8,3.6,'QUAL LUGAR','FALTOU?','*Comenta aí que entra na *parte *2!')]
NARRA=('liso',[(z1,'POA COM','ZERO REAIS','Tá *liso? Dá pra curtir Porto Alegre com *zero *reais.'),
(z2,'1. MUSEU','DE GRAÇA!','Um: o *MARGS, um museu que não cobra *nada pra entrar.'),
(z3,'FINGE QUE','ENTENDE!','Dá até pra *fingir que entende de *arte.'),
(z4,'2. A CASA','DO POETA','Dois: a *Casa de *Cultura Mario Quintana, onde o *poeta morou. Também é *grátis!'),
(z5,'3. BRIQUE','NO DOMINGO','Três: domingo tem *Brique na *Redenção. Olhar não custa *nada!'),
(z6,'4. IBERÊ','NA QUINTA','Quatro: o *Iberê, de graça na *quinta. Mas só reabre dia *7 de *janeiro.'),
(z7,'5. PÔR DO SOL','NA ORLA','Cinco: o *pôr do *sol na *Orla, que nunca cobrou de ninguém.'),
(z8,'QUAL LUGAR','FALTOU?','Faltou algum? *Comenta aí, que entra na *parte *dois!')])
if __name__=='__main__': rodar(CENAS)
