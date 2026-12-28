"""Reel: o bairro chamado Tristeza. Dados: Jornal do Comércio, GeraçãoE, 26/5/2022 (historiador Vinícius Mitto)."""
from montar import *
from zero import dia, sol, calcada
def casa(c,c2=(170,70,60),luz=0,cara=0,t=0):
    s=novo(100,110); d=ImageDraw.Draw(s); d.rectangle((14,46,86,104),fill=c); d.rectangle((78,46,86,104),fill=tuple(int(v*.8) for v in c)); d.polygon([(6,48),(50,10),(94,48)],fill=c2); d.rectangle((66,14,74,30),fill=(150,90,70)); J=(255,230,140) if luz else (90,140,190)
    if cara:   # casa com cara triste
        for x in (24,56): d.rectangle((x,54,x+16,70),fill=BR); d.rectangle((x+6,62,x+12,69),fill=PT); y=72+int(t*26+x)%26; d.rectangle((x+4,y,x+8,y+6),fill=(90,180,255))
        d.rectangle((36,84,60,87),fill=PT); d.rectangle((32,87,36,91),fill=PT); d.rectangle((60,87,64,91),fill=PT)
    else:
        for x in (22,60): d.rectangle((x,58,x+16,74),fill=BR); d.rectangle((x+2,60,x+14,72),fill=J); d.line((x+8,60,x+8,72),fill=BR)
        d.rectangle((42,72,56,104),fill=(120,72,50)); d.rectangle((52,88,53,90),fill=AM)
    return contorno(s,2)
def arv(x,y,im,t,c=(40,140,80)): s=novo(64,96); d=ImageDraw.Draw(s); d.rectangle((28,54,36,92),fill=(110,70,46)); d.ellipse((6,6,58,62),fill=c); d.ellipse((12,10,36,34),fill=tuple(min(255,v+50) for v in c)); cola(im,contorno(s,2),x+int(math.sin(t+x)*1.5),y,anc='b')
CHAC=lambda t,boca=0,olho=1,olhar=(0,0):boneco(0,(120,84,50),(226,214,180),boca,olho,pisc(t),('chapeu','bigode'),olhar=olhar)
def t1(t):
    im=degrade([(70,84,130),(110,124,166),(150,160,190)],0,300); nuv(im,t,[(40,170,90,10),(170,150,110,8),(250,186,80,12)],(110,118,150),(80,88,122)); im=calcada(im,330,(96,100,126),(120,126,152)); r=random.Random(4); d=ImageDraw.Draw(im)
    for k in range(46): x=r.randrange(L+30)-15; y=(r.randrange(200)+t*260)%200+168; d.line((x,y,x-3,y+10),fill=(150,196,240))
    cola(im,casa((214,190,170),(110,90,130),0,1,t).resize((150,165),0),70,340,anc='b'); s=novo(130,170); d=ImageDraw.Draw(s); d.rectangle((60,50,68,166),fill=(120,126,150)); d.rectangle((6,14,124,54),fill=(34,130,84)); d.rectangle((9,17,121,51),outline=BR); d.fontmode='1'; f=F(22); d.text((65-f.getlength('TRISTEZA')/2,20),'TRISTEZA',font=f,fill=BR); d.rectangle((40,45,90,46),fill=AM); cola(im,contorno(s,2),200,346,pop(t-.3,.3),2*math.sin(t*3),anc='b')
    for k,(p,x) in enumerate(zip(GAU(t,0 if t<1.4 else 1,2),(40,135,231))): fig(im,p,x,390,t*.6,k*2)
    placa(im,'BUÁÁÁ',62,190,t-1.2,CI,PT,22,-6); return im
def t2(t):
    im=dia(t,300); sol(im,226,178,t,18); d=ImageDraw.Draw(im); d.rectangle((0,262,L,310),fill=(60,140,220)); d.rectangle((0,262,L,264),fill=PT); [d.rectangle(((x*37+t*12)%290-10,270+x*7%34,(x*37+t*12)%290+8,271+x*7%34),fill=(150,210,255)) for x in range(12)]
    q=novo(80,60); e=ImageDraw.Draw(q); e.polygon([(38,4),(38,42),(12,42)],fill=BR); e.polygon([(42,12),(42,42),(62,42)],fill=(255,190,90)); e.polygon([(6,46),(70,46),(60,56),(16,56)],fill=VM); cola(im,contorno(q,2),40+t*14,266+math.sin(t*2)*2,.9,anc='b'); grama(im,304,(76,176,96),(60,152,86))
    arv(20,336,im,t); arv(252,336,im,t); cola(im,casa((255,214,120)),84,346,anc='b'); cola(im,casa((150,210,240),(210,90,70)),176,346,anc='b'); placa(im,'ZONA SUL',86,214,t-1.2,AM,PT,24,-4); tres_(im,t); return im
def tres_(im,t,y=392,b=2,o=1):
    for k,(p,x) in enumerate(zip(GAU(t,b if int(t*5)%3 else 1,o),(40,135,231))): fig(im,p,x,y,t,k*2)
def t3(t):
    im=dia(t,320); grama(im,330,(76,176,96),(60,152,86)); cola(im,casa((240,200,170)),58,336,1.1,anc='b'); arv(236,336,im,t)
    if t<1.9:
        s=novo(110,110); d=ImageDraw.Draw(s); d.polygon([(12,14),(98,14),(94,66),(55,100),(16,66)],fill=(110,130,200)); [d.polygon([(x,38),(x+22,32) if x<50 else (x+22,38),(x+18,46),(x+4,46)],fill=PT) for x in (24,64)]; d.arc((36,62,74,90),190,350,fill=PT,width=5); cola(im,contorno(s,2),150,240,pop(t,.3),math.sin(t*4)*6); placa(im,'TRAGÉDIA? NÃO!',140,316,t-.8,VM,BR,20,-3)
    u=min(1,max(0,(t-1.95)*4)); cola(im,CHAC(t,2 if int(t*6)%2 else 1,1).crop((0,0,76,110)).resize((114,165),0),150,int(400-192*u),anc='t') if u>0 else None
    d=ImageDraw.Draw(im); d.rectangle((0,366,L,A),fill=(90,56,40))
    for x in range(-4,L,24): s=novo(28,120); e=ImageDraw.Draw(s); e.polygon([(3,14),(13,4),(23,14),(23,116),(3,116)],fill=(200,140,90)); e.rectangle((3,14,6,116),fill=(232,180,126)); e.rectangle((3,34,23,38),fill=(150,96,62)); cola(im,contorno(s,2),x+12,360,anc='t')
    placa(im,'BOM DIA, VIZINHO!',135,178,t-2.4,BR,PT,18,3); return im
def rocado(t):
    im=degrade([(250,190,110),(255,220,150),(255,240,200)],0,300); nuv(im,t,[(60,164,70,6),(210,184,60,5)],BR,(250,214,170)); d=ImageDraw.Draw(im); d.polygon([(0,270),(70,226),(150,258),(220,220),(270,250),(270,320),(0,320)],fill=(90,160,90)); a=np.array(im); m=YY>=300; a[m]=(140,88,56); a[m&(((XX-135)/np.maximum(1,YY-240)*60).astype(int)//14%2==0)]=(116,70,46); a[(YY>=300)&(YY<302)]=PT; im=Image.fromarray(a); r=random.Random(2)
    for y in (320,350,384):
        for x in range(-6,280,30): s=novo(26,26); e=ImageDraw.Draw(s); e.ellipse((3,6,22,22),fill=(60,160,80)); e.ellipse((8,3,17,13),fill=(130,210,110)); cola(im,contorno(s,1),x+y%19+int(math.sin(t*2+x)),y,(y-200)/150)
    return im
def t4(t):
    im=rocado(t); cola(im,casa((236,220,190),(150,80,60)),46,306,.9,anc='b'); b=CHAC(t,1 if int(t*4)%2 else 0,1); cola(im,b.resize((int(b.width*1.45),int(b.height*1.45)),0),150,206+int(abs(math.sin(t*4))*-3),anc='t')
    s=novo(40,170); d=ImageDraw.Draw(s); d.rectangle((17,24,23,166),fill=(150,96,62)); d.polygon([(6,6),(34,6),(34,26),(6,30)],fill=(190,198,220)); cola(im,contorno(s,2),226,400,1,4+math.sin(t*3)*5,anc='b'); placa(im,'SÉCULO 19',72,190,t-.9,AM,PT,22,-5); placa(im,'SEU JOSÉ',206,196,t-2.3,BR,PT,20,4); return im
def t5(t):
    v=t>2.0; im=rocado(t) if not v else dia(t,320)
    if v:
        grama(im,330,(76,176,96),(60,152,86)); cola(im,casa((255,214,120)),40,340,anc='b'); cola(im,casa((150,210,240),(210,90,70)),232,340,anc='b')
    b=boneco(0,(120,84,50),(226,214,180),0,1,pisc(t),('chapeu',),olhar=(0,1)); d=ImageDraw.Draw(b); P=(110,40,48); d.rectangle((30,50,45,56),fill=b.getpixel((38,44))[:3]); d.rectangle((33,51,42,52),fill=P); d.rectangle((30,53,33,55),fill=P); d.rectangle((42,53,45,55),fill=P); y=44+int(t*20)%16; d.rectangle((25,y,28,y+5),fill=(90,180,255)); cola(im,b.resize((int(b.width*1.45),int(b.height*1.45)),0),135,214,anc='t')
    if v: 
        s=novo(170,56); d=ImageDraw.Draw(s); d.rectangle((6,6,164,48),fill=(34,130,84)); d.rectangle((9,9,161,45),outline=BR); d.fontmode='1'; f=F(26); n='TRISTEZA'; d.text((85-f.getlength(n)/2,11),n,font=f,fill=BR); cola(im,contorno(s,2),135,408,pop(t-2.0,.3),-3); placa(im,'VIROU BAIRRO!',135,190,t-2.6,AM,PT,22,3)
    else: placa(im,'"TRISTEZA"',135,186,t-1.0,CI,PT,30,-4)
    return im
def vila(t,luz):
    im=degrade([(20,22,70),(44,40,110),(90,60,140)],0,330); est(im,t,280); lua(im,226,168); im=calcada(im,336,(70,62,104),(92,82,130))
    for k,(x,c) in enumerate(((44,(190,150,130)),(136,(150,160,200)),(228,(200,170,120)))): cola(im,casa(c,(110,60,80),luz>k),x,340,1,anc='b')
    return im
def lampiao(t,cara=0,esc=1):
    s=novo(70,100); d=ImageDraw.Draw(s); d.arc((18,2,52,34),180,360,fill=(90,96,130),width=3); d.rectangle((22,18,48,26),fill=(90,96,130)); d.rounded_rectangle((14,26,56,76),6,fill=(255,226,140) if cara<2 else (190,190,190)); d.rectangle((12,74,58,90),fill=(150,60,60)); d.rectangle((12,74,58,77),fill=(206,96,90))
    if cara<2: h=int(math.sin(t*12)*2); d.polygon([(30,46+h),(35,30+h),(40,46+h)],fill=(255,130,40))
    if cara:
        for x in (22,40): d.line((x,48,x+7,55),fill=PT,width=2); d.line((x+7,48,x,55),fill=PT,width=2)
        d.rectangle((30,66,40,67),fill=PT); d.rectangle((28,67,30,69),fill=PT); d.rectangle((40,67,42,69),fill=PT)
    return contorno(s,2)
def t6(t):
    n=int(max(0,(t-1.7)/.28)); im=vila(t,n); d=ImageDraw.Draw(im); d.line((0,204,L,214),fill=PT,width=3)
    for k,x in enumerate((44,136,228)):
        on=n>k; y=207+k*3
        if on: a=np.array(im); D=np.hypot(XX-x,YY-y-22); m=(D<46)&(BT>D/46-.15); a[m]=np.clip(a[m]*.55+np.array((255,220,110))*.5,0,255); im=Image.fromarray(a.astype('uint8'))
        s=novo(36,48); d=ImageDraw.Draw(s); d.rectangle((14,4,22,14),fill=(150,160,196)); d.ellipse((5,12,31,40),fill=(255,236,130) if on else (96,100,130)); d.rectangle((14,24,22,26),fill=(255,150,50) if on else (60,64,90)); cola(im,contorno(s,2),x,y+20)
    placa(im,'1923',135,292,t-.5,AM,PT,34,-4); tres_(im,t,392,2 if n>1 else 0,2 if n>1 else 1); placa(im,'E AGORA?',200,330,t-3.4,VM,BR,20,4); return im
def t7(t):
    im=vila(t,3); x0=135; y=318+int(abs(math.sin(t*5))*-5); s=novo(190,80); d=ImageDraw.Draw(s); d.polygon([(26,14),(164,14),(182,38),(158,70),(32,70),(8,38)],fill=(120,72,50)); d.polygon([(32,20),(158,20),(172,38),(152,64),(38,64),(18,38)],fill=(160,40,60)); cola(im,lampiao(t,2),x0,y-56,1.3,0); s=contorno(s,2); cola(im,s,x0,y)
    for x,c in ((62,(255,120,170)),(92,AM),(180,BR),(208,(255,120,170))): d=ImageDraw.Draw(im); d.rectangle((x-5,y-4,x+5,y+4),fill=PT); d.rectangle((x-3,y-2,x+3,y+2),fill=c)
    for k,(x,p,c) in enumerate(((26,1,(30,22,24)),(246,2,(58,38,32)))): 
        b=boneco(p,c,(40,40,60),1 if int(t*5)%2 else 0,1,pisc(t,k),('chapeu',) if k==0 else (),olhar=(3-6*k,0),longo=k==1); cola(im,b,x,300+int(abs(math.sin(t*5+k))*-5),anc='t')
    for k,x in enumerate((64,206)): d=ImageDraw.Draw(im); d.rectangle((x-3,250,x+3,276),fill=BR); d.rectangle((x-2,240+int(math.sin(t*14+k)*2),x+2,249),fill=(255,150,50))
    if t>1.9:
        r=random.Random(5); d=ImageDraw.Draw(im); [d.rectangle((x,yy,x+3,yy+3),fill=[AM,CI,VM,VD][k%4]) for k in range(30) for x,yy in [(r.randrange(L),(r.randrange(200)+(t-1.9)*110)%230+160)]]
    placa(im,'DESCANSE EM PAZ',135,392,t-.6,BR,PT,18,-3); placa(im,'E TEVE FESTA!',135,186,t-2.0,AM,PT,22,4); return im
def t8(t):
    im=orla(t,310); grama(im,322); q=querochero(t).resize((87,96),0); cola(im,q,36,322+int(abs(math.sin(t*6))*-8),anc='b'); s=novo(180,130); d=ImageDraw.Draw(s); d.rectangle((86,56,94,126),fill=(120,126,150)); d.rectangle((6,8,174,60),fill=(34,130,84)); d.rectangle((9,11,171,57),outline=BR); d.fontmode='1'; f=F(16); d.text((90-f.getlength('BAIRRO')/2,11),'BAIRRO',font=f,fill=AM); n=['TEU APELIDO','MAGRÃO','ALEMÃO','GORDO','BIGODE'][0 if t<.7 else 1+int((t-.7)*3.2)%4]; f=F(26); d.text((90-f.getlength(n)/2,26),n,font=f,fill=BR); cola(im,contorno(s,2),176,338,pop(t,.3),math.sin(t*3),anc='b'); tres_(im,t); placa(im,'COMENTA O TEU!',150,186,t-1.3,AM,PT,20,-3); return im
NARRA=('triste',[(t1,'TU MORARIA','NA TRISTEZA?','Tu moraria num bairro chamado *Tristeza?'),
(t2,'O BAIRRO','EXISTE!','Ele *existe, e fica na *Zona *Sul de Porto Alegre.'),
(t3,'E O NOME','VEM DE...','E o nome não vem de tragédia nenhuma. Vem de um *vizinho!'),
(t4,'O CHACAREIRO','SEU JOSÉ','Um *chacareiro do século *19: José da Silva Guimarães.'),
(t5,'O APELIDO','PEGOU!','O apelido dele? *Tristeza. E pegou tanto, que virou *bairro.'),
(t6,'CHEGOU A','LUZ ELÉTRICA','Aí, em *1923,=6 chegou a *luz *elétrica. E o povo fez o *quê?'),
(t7,'O ENTERRO','DO LAMPIÃO!','O *enterro do *lampião! Uma *festa pra se despedir do coitado.'),
(t8,'E O TEU','APELIDO?','E o teu *apelido, daria nome de *bairro?')])
