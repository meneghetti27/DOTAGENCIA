"""Reel: Virada em POA de graça (Réveillon 2027, Parque Harmonia). Dados: prefeitura.poa.br, 27/12/2026."""
from montar import *
BRC=(244,244,250); COR=[AM,CI,(255,120,170),(150,255,160),(255,150,80)]
def fogos(im,t,pts,ini=0):
    d=ImageDraw.Draw(im)
    for k,(x,y,R) in enumerate(pts):
        T=(t-ini-k*.33)
        if T<0: continue
        T%=1.9; c=COR[k%5]
        if T<.35: yy=y+(1-T/.35)*130; d.rectangle((x-1,yy,x+1,yy+9),fill=c); continue
        p=min(1,(T-.35)/.55); e=1-(1-p)**2; some=(T-1.1)/.8
        for anel,n in ((1,16),(.62,11),(.3,6)):
            for j in range(n):
                if some>0 and BAY[j%4,(j*3+k)%4]<some: continue
                a=j/n*math.tau+anel*2; r=R*e*anel; cc=BR if anel==.62 else c
                for q in (0,4,8):
                    if r>q: xx,yy=x+math.cos(a)*(r-q),y+math.sin(a)*(r-q)+max(0,some)*12; s=2 if q==0 else 1; d.rectangle((xx-s,yy-s,xx+s-1,yy+s-1),fill=cc)
FG=[(60,150,46),(206,140,50),(130,178,40),(30,220,30),(236,214,34)]
def povo(im,t,y=392,frente=False):
    """Galera de branco."""
    g=[(0,(92,56,36),0),(1,(30,22,24),1),(2,(58,38,32),0),(3,(24,18,20),0),(0,(214,160,70),1)]
    for k,(p,c,l) in enumerate(g):
        up=int(t*3+k)%2; b=boneco(p,c,BRC if k%2==0 else (255,226,130),2,1,pisc(t,k),('boina','lenco') if k==0 else ('chapeu',) if k==2 else (),costas=not frente,braco=up,longo=bool(l)); cola(im,b,18+k*59,y+(k%2)*12+int(abs(math.sin(t*6+k*1.3))*-7),1,anc='t')
def palco(t,cores,nome=None):
    im=degrade([(20,18,62),(64,36,124),(142,60,150)],0,360); est(im,t,120); d=ImageDraw.Draw(im)
    x0,y0,x1,y1=26,146,244,306; d.rectangle((x0-8,y0-10,x1+8,y1),fill=PT); d.rectangle((x0-6,y0-8,x1+6,y0-1),fill=(120,126,160))
    for x in range(x0-6,x1+4,8): d.line((x,y0-8,x+6,y0-1),fill=(70,74,110))
    a=np.array(im); C=np.array(cores); q=((XX//10+YY//10+int(t*5))+(np.sin(XX/26+t*3)*2+np.cos(YY/19-t*2)*2).astype(int))%len(C); m=(XX>=x0)&(XX<=x1)&(YY>=y0)&(YY<=y1); a[m]=C[q[m]]
    for k,bx in enumerate((50,110,160,220)):  # feixes de luz
        an=math.sin(t*1.7+k*1.4)*.5; mm=(np.abs((XX-bx)-(YY-y0)*an)<3+(YY-y0)*.09)&(YY>y0)&(YY<y1); a[mm]=a[mm]*.62+np.array(COR[k])*.38
    im=Image.fromarray(a.astype('uint8')); d=ImageDraw.Draw(im)
    for x in (2,236): d.rectangle((x,196,x+32,312),fill=PT); [(d.ellipse((x+4,y,x+28,y+24),fill=(66,70,98)),d.ellipse((x+11,y+7,x+21,y+17),fill=(24,24,40))) for y in (202,230,258,286)]
    for k in range(4): bx=(50,110,160,220)[k]; d.rectangle((bx-6,y0-4,bx+6,y0+5),fill=PT); d.rectangle((bx-4,y0+2,bx+4,y0+5),fill=COR[k])
    d.rectangle((0,310,L,A),fill=(38,30,74)); d.rectangle((0,310,L,314),fill=PT); d.rectangle((0,314,L,318),fill=(120,96,190)); return im
def instr(b,tipo,t):
    d=ImageDraw.Draw(b)
    if tipo=='mic': d.rectangle((50,54,54,68),fill=(60,62,84)); d.rectangle((48,46,56,54),fill=PT); d.rectangle((50,47,54,52),fill=(190,196,220))
    if tipo=='gaita':
        e=int(math.sin(t*7)*4); d.rectangle((8-e,72,68+e,102),fill=PT); d.rectangle((10-e,74,22-e,100),fill=VM); d.rectangle((54+e,74,66+e,100),fill=VM)
        for k,x in enumerate(range(24-e,54+e,3)): d.rectangle((x,76,x+1,98),fill=(240,232,220) if k%2 else (150,40,56))
        [d.rectangle((57+e,y,63+e,y+2),fill=BR) for y in range(77,99,4)]; [d.rectangle((13-e,y,15-e,y+1),fill=AM) for y in range(78,98,5)]
    if tipo=='pandeiro': y=78+int(math.sin(t*12)*3); d.ellipse((40,y-14,70,y+16),fill=PT); d.ellipse((42,y-12,68,y+14),fill=(230,150,60)); d.ellipse((46,y-8,64,y+10),fill=(250,240,220)); [d.rectangle((x,yy,x+3,yy+2),fill=AM) for x,yy in ((43,y),(64,y),(53,y-12),(53,y+11))]
    if tipo=='surdo': d.rectangle((14,78,62,112),fill=PT); d.rectangle((16,80,60,110),fill=VM); d.rectangle((16,80,60,85),fill=BR); d.rectangle((16,105,60,110),fill=BR); [d.line((x,85,x+6,105),fill=AM) for x in range(18,56,9)]
    return b
def banda(im,t,g,y=322):
    for k,(x,b,i) in enumerate(g): cola(im,instr(b,i,t+k*.3),x,y+int(abs(math.sin(t*6+k*1.7))*-6),1,anc='b')
def v1(t):
    im=orla(t,310); fogos(im,t,FG); povo(im,t,384); placa(im,'31 DE DEZEMBRO',135,278,t-1.2,VM,BR,20,3); return im
def v2(t):
    im=degrade([(30,30,96),(74,60,170),(150,90,190)],0,480); est(im,t,440); d=ImageDraw.Draw(im); cx,cy,R=135,226,84
    s=novo(190,190); e=ImageDraw.Draw(s); e.ellipse((8,8,180,180),fill=AM); e.ellipse((18,18,170,170),fill=(255,252,240))
    h=19+8*min(1,max(0,(t-.6)/1.7)); a0=19/12*360-90; e.pieslice((24,24,164,164),a0,a0+(h-19)*30,fill=(255,150,170))
    for k in range(12): a=k*math.pi/6; x,y=94+math.cos(a)*64,94+math.sin(a)*64; z=3 if k%3==0 else 1; e.rectangle((x-z,y-z,x+z,y+z),fill=PT)
    def pont(a,r,w): e.line((94,94,94+math.cos(a)*r,94+math.sin(a)*r),fill=PT,width=w)
    pont((h%12)*math.pi/6-math.pi/2,40,7); pont((h%1)*math.tau-math.pi/2,56,4); e.rectangle((89,89,99,99),fill=VM)
    for x in (66,112): e.rectangle((x,76,x+10,86),fill=PT); e.rectangle((x+3,77,x+6,80),fill=BR)
    e.rectangle((80,112,108,120),fill=(150,40,56)); cola(im,contorno(s,3),cx,cy+int(math.sin(t*8)*2))
    placa(im,'19H',44,290,t-.6,CI,PT,24,5); placa(im,'3H',230,290,t-2.1,VM,BR,24,-5); povo(im,t,390,True); return im
def v3(t):
    im=Image.new('RGB',(L,A),(64,164,92)); a=np.array(im); a[((XX//3+YY//3)%7==0)&(BT>.6)]=(50,144,82); mar=96+np.sin(YY/34)*10; a[XX<mar]=(38,104,200); a[(XX<mar)&(((YY+int(t*8))%22)<2)&((XX+YY)%31<14)]=(100,170,240); a[(XX>=mar)&(XX<mar+3)]=PT; a[(XX>=mar+3)&(XX<mar+10)]=(236,206,150)
    rua=mar+30; a[(XX>rua)&(XX<rua+16)]=(74,78,104); a[(XX>rua+7)&(XX<rua+9)&(YY%14<7)]=AM; im=Image.fromarray(a); d=ImageDraw.Draw(im)
    r=random.Random(5)
    for y in range(140,220,30):  # prédios do Centro
        for x in range(158,270,30): h=r.randrange(16,34); d.rectangle((x-2,y-h-2,x+22,y+2),fill=PT); d.rectangle((x,y-h,x+20,y),fill=r.choice([(150,130,214),(214,140,110),(110,150,210)])); [d.rectangle((x+3+q*6,yy,x+5+q*6,yy+3),fill=(255,230,150)) for q in range(3) for yy in range(y-h+4,y-4,8)]
    s=novo(60,80); e=ImageDraw.Draw(s); e.rectangle((4,46,40,74),fill=(214,122,86)); [e.rectangle((x,54,x+4,68),fill=(255,214,110)) for x in range(8,38,8)]; e.polygon([(42,74),(44,6),(51,6),(54,74)],fill=(240,160,112)); e.rectangle((43,6,52,11),fill=BR); e.rectangle((43,14,52,18),fill=VM); cola(im,contorno(s,2),112,176)
    for x,y in ((176,300),(204,250),(246,262),(256,312),(166,342),(232,356),(190,392),(250,408),(160,420),(214,440)):
        q=novo(34,40); e=ImageDraw.Draw(q); e.rectangle((14,24,19,36),fill=(110,70,46)); e.ellipse((4,4,30,28),fill=(34,122,70)); e.ellipse((8,6,20,16),fill=(80,180,100)); cola(im,contorno(q,2),x,y+int(math.sin(t*2+x)*1.5))
    q=pop(t-.7,.35)
    if q>.05:
        s=novo(48,62); e=ImageDraw.Draw(s); e.polygon([(6,26),(42,26),(24,58)],fill=VM); e.ellipse((4,4,44,42),fill=VM); e.ellipse((14,13,34,33),fill=BR); cola(im,contorno(s,2),212,322-abs(math.sin(t*5))*8,q,anc='b')
    placa(im,'GASÔMETRO',58,226,t-.4,BR,PT,16,3); placa(im,'É AQUI!',210,238,t-1.2,AM,PT,24,-4); return im
def v4(t):
    im=palco(t,[(210,30,50),(150,16,40),(250,250,244),(240,70,70)])
    banda(im,t,[(62,boneco(1,(30,22,24),VM,2,1,pisc(t),('boina',)),'surdo'),(136,boneco(3,(24,18,20),(250,250,244),2,1,pisc(t,1),(),longo=True),'pandeiro'),(208,boneco(2,(40,28,26),(36,38,60),1 if int(t*7)%2 else 2,1,pisc(t,.6),('barba',),braco=0),'mic')])
    placa(im,'SAMBA',66,166,t-.8,VM,BR,21,4); placa(im,'RAP',206,166,t-1.7,CI,PT,21,-4); povo(im,t,398); return im
def v5(t):
    im=palco(t,[(28,120,70),(210,40,50),(240,190,50),(20,86,60)]); G=('chapeu','lenco')
    banda(im,t,[(62,boneco(2,(58,38,32),(238,176,52),2,1,pisc(t),G+('bigode',)),'mic'),(136,boneco(0,(92,56,36),VD,2,1,pisc(t,1),('boina','lenco')),'gaita'),(208,boneco(1,(30,22,24),(70,110,200),2,1,pisc(t,.6),G),'pandeiro')])
    placa(im,'VANEIRÃO!',135,166,t-1,VD,BR,24,3); povo(im,t,398); return im
def v6(t):
    im=palco(t,[(90,40,190),(255,120,60),(40,20,110),(230,60,150)])
    banda(im,t,[(56,boneco(2,(36,26,26),(24,26,40),1 if int(t*8)%2 else 0,1,pisc(t),('fone',)),'mic'),(150,boneco(1,(30,22,24),BRC,2,1,pisc(t,1)),'pandeiro'),(212,boneco(3,(24,18,20),BRC,1 if int(t*6)%2 else 2,1,pisc(t,.6)),'mic')])
    placa(im,'RAP',56,166,t-.5,CI,PT,21,4); placa(im,'PAGODE',190,166,t-1.3,AM,PT,21,-3); povo(im,t,398); return im
def cachorro(t):
    s=novo(84,80); d=ImageDraw.Draw(s); C,C2=(222,158,88),(176,112,60); r=int(math.sin(t*14)*4)
    d.line((62,52,76,38+r),fill=C,width=6); d.rectangle((20,46,64,72),fill=C); d.rectangle((22,72,30,77),fill=C2); d.rectangle((54,72,62,77),fill=C2); d.rectangle((12,12,54,48),fill=C); d.rectangle((6,14,14,38),fill=C2); d.rectangle((52,14,60,38),fill=C2)
    for x in (19,37): d.rectangle((x,22,x+9,32),fill=BR); d.rectangle((x+3,23,x+7,27),fill=PT)
    d.rectangle((25,34,41,46),fill=(250,232,204)); d.rectangle((29,34,37,38),fill=PT); d.rectangle((30,42,36,49),fill=(236,100,110)); d.rectangle((14,48,52,52),fill=VM); d.rectangle((30,51,36,57),fill=AM); return contorno(s,2)
def v7(t):
    im=orla(t,310); fogos(im,t,FG,-1); grama(im,400); b=boneco(0,(92,56,36),VD,2,1,pisc(t),('boina','lenco')); fig(im,b,44,384,t); fig(im,boneco(3,(24,18,20),BRC,2,1,pisc(t,1),longo=True),226,380,t,2); cola(im,cachorro(t),135,474+int(abs(math.sin(t*5))*-5),1.0,anc='b'); placa(im,'BAIXO RUÍDO',135,272,t-1.3,CI,PT,21,-3); return im
def v8(t):
    im=degrade([(70,180,240),(150,220,250),(240,244,220)],0,360); nuv(im,t,[(40,140,70,8),(190,166,60,6)],BR,(196,220,244)); grama(im,300,(76,176,96),(60,152,86))
    s=novo(130,110); d=ImageDraw.Draw(s); a=min(1,max(0,(t-.4)*4)); y=34-int(a*18)
    for k,(x,c) in enumerate(((24,(52,160,84)),(48,(240,90,60)),(72,(255,200,46)),(92,(110,200,255)))): yy=44-int(a*(20+(k%2)*6)); d.rectangle((x,yy,x+14,yy+34),fill=c); d.rectangle((x,yy,x+14,yy+3),fill=(210,214,226)); d.rectangle((x+3,yy+10,x+11,yy+18),fill=BR)
    d.rectangle((8,48,120,104),fill=(44,112,214)); d.rectangle((8,48,120,56),fill=BR); d.rectangle((8,96,120,104),fill=(28,78,168)); d.rectangle((46,66,82,84),fill=BR); f=F(16); d.fontmode='1'; d.text((52,63),'34 L',font=f,fill=PT); cola(im,contorno(s,2),78,304,1,anc='b')
    # garrafa de vidro proibida
    q=pop(t-1.3,.3)
    if q>.05:
        g=novo(74,88); d=ImageDraw.Draw(g); d.rectangle((32,14,42,34),fill=(60,150,90)); d.rectangle((26,34,48,74),fill=(60,150,90)); d.rectangle((26,46,48,60),fill=BR); d.rectangle((30,36,32,70),fill=(150,220,160)); g=contorno(g,2); d=ImageDraw.Draw(g); d.ellipse((4,10,70,80),outline=PT,width=11); d.ellipse((6,12,68,78),outline=VM,width=7); d.line((16,22,58,68),fill=VM,width=7); cola(im,g,220,158,q) if t<9 else 0
    placa(im,'VIDRO NÃO!',214,200,t-1.6,VM,BR,18,4)
    q=pop(t-2.4,.3)
    if q>.05:
        g=novo(40,96); d=ImageDraw.Draw(g); y=0 if t<2.8 else -min(12,int((t-2.8)*60)); d.rectangle((13,16,25,40),fill=(255,200,46)); d.polygon([(13,40),(25,40),(33,54),(33,90),(5,90),(5,54)],fill=(40,120,76)); d.rectangle((5,60,33,76),fill=(255,244,200)); d.rectangle((8,54,10,88),fill=(120,200,140)); d.rectangle((14,65,16,68),fill=PT); d.rectangle((22,65,24,68),fill=PT); d.rectangle((15,71,23,72),fill=(170,40,60)); d.rectangle((14,8+y//3,24,15+y//3),fill=(214,170,120)); cola(im,contorno(g,2),220,318+int(abs(math.sin(t*7))*-4),q,anc='b')
        placa(im,'ESPUMANTE PODE',178,318,t-2.7,VD,BR,17,-3)
    for k,(p,x) in enumerate(zip(GAU(t,2,1),(40,135,231))): fig(im,p,x,382,t,k*2)
    return im
def v9(t):
    im=orla(t,310); fogos(im,t,FG,-1); grama(im,322); q=querochero(t).resize((116,128),0); d=ImageDraw.Draw(q); h=novo(60,60); e=ImageDraw.Draw(h); e.polygon([(8,48),(48,48),(28,6)],fill=VM); e.polygon([(17,30),(39,30),(34,20),(22,20)],fill=AM); e.rectangle((24,2,32,9),fill=BR); h=contorno(h,2)
    y=336+int(abs(math.sin(t*6))*-10); cola(im,q,84,y,1,anc='b'); cola(im,h,102,y-134,1,8); povo(im,t,388,True)
    placa(im,'TE VEJO LÁ!',190,250,t-1.1,AM,PT,24,-3); return im
CENAS=[(v1,3.2,'VIRADA EM POA','DE GRAÇA!','Vai virar o ano em *Porto *Alegre?'),
(v2,3.7,'SÃO 8 HORAS','DE FESTA!','Das *sete da *noite até as *três da *manhã.'),
(v3,3.4,'ONDE? NO','HARMONIA!','No *Parque *Harmonia, do ladinho do *Gasômetro.'),
(v4,3.6,'ABRE COM','IMPERADORES','Tem *Imperadores do *Samba e o rapper *Dalaya.'),
(v5,3.2,'DEPOIS VEM','TCHÊ GURI','*Tchê *Guri bota todo mundo no *vaneirão.'),
(v6,3.2,'PROJOTA E','OS TRAVESSOS','Aí vem *Projota e *Os *Travessos.'),
(v7,3.7,'FOGOS À','MEIA-NOITE','Fogos de *baixo *ruído. O *cachorro agradece!'),
(v8,4.4,'PODE LEVAR','TEU COOLER!','*Cooler até *34 *litros. De vidro, só o *espumante!'),
(v9,3.4,'MANDA PRA QUEM','VAI JUNTO!','*Manda pra quem vai virar o ano contigo!')]
NARRA=('festa',[(v1,'VIRADA EM POA','DE GRAÇA!','Vai virar o ano em *Porto *Alegre? Tem festa de *graça!'),
(v2,'SÃO 8 HORAS','DE FESTA!','São *8 horas de festa: das *7 da noite até as *3 da manhã.'),
(v3,'ONDE? NO','HARMONIA!','É no *Parque *Harmonia, do ladinho do *Gasômetro.'),
(v4,'ABRE COM','IMPERADORES','Abre com *Imperadores do *Samba e o rapper *Dalaya.'),
(v5,'DEPOIS VEM','TCHÊ GURI','Depois, *Tchê *Guri bota todo mundo no *vaneirão.'),
(v6,'PROJOTA E','OS TRAVESSOS','Aí vem *Projota e *Os *Travessos.'),
(v7,'FOGOS À','MEIA-NOITE','Meia-noite, tem fogos de *baixo *ruído. O *cachorro agradece!'),
(v8,'PODE LEVAR','TEU COOLER!','Pode levar *cooler de até *34=3 litros. Vidro *não entra, só garrafa de *espumante!'),
(v9,'MANDA PRA QUEM','VAI JUNTO!','*Manda pra quem vai virar o ano contigo!')])
if __name__=='__main__': rodar(CENAS)
