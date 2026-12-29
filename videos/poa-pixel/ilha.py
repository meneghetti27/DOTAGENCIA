"""Reel: Ilha do Presídio (Pedras Brancas). Tom sério, sem humor em cima dos presos."""
from kit import *
from bairros import noite
def ilha(modo='ruina',t=0,luz=0):
    s=novo(240,170); d=ImageDraw.Draw(s); r=random.Random(4)
    if modo!='nada':
        c=(206,196,186) if modo!='ruina' else (170,166,160); d.rectangle((60,56,180,118),fill=c); d.rectangle((166,56,180,118),fill=esc_(c,.76)); d.rectangle((56,50,184,58),fill=esc_(c,.86))
        for x in range(70,164,24): d.rectangle((x,74,x+13,92),fill=AM if luz else (36,36,60)); [d.line((x+q,74,x+q,92),fill=PT,width=1) for q in (4,8)]
        if modo=='presidio': d.rectangle((26,24,48,118),fill=c); d.rectangle((20,14,54,34),fill=esc_(c,.8)); d.rectangle((25,18,49,28),fill=AM); d.polygon([(16,14),(37,2),(58,14)],fill=(110,60,56))
        if modo=='ruina':
            for x,w,h in ((62,26,22),(118,18,30),(156,26,18)): d.polygon([(x,48),(x+w,48),(x+w//2,48+h)],fill=(0,0,0,0))
            for x in (58,100,150): d.ellipse((x,38+x%9,x+30,60+x%9),fill=(52,120,74))
            d.rectangle((90,96,112,118),fill=(36,36,60))
        if modo=='polvora': d.polygon([(52,52),(120,20),(188,52)],fill=(150,74,60))
    for k,(x,y,w,h) in enumerate(((8,118,70,44),(50,108,80,56),(110,112,76,50),(166,120,66,42),(30,132,170,32))): d.ellipse((x,y,x+w,y+h),fill=(190,190,198) if k%2 else (164,166,180)); d.ellipse((x+8,y+5,x+w//2,y+h//2),fill=(220,220,226))
    for x in (22,204): d.rectangle((x,92,x+5,124),fill=(90,60,44)); d.ellipse((x-14,72,x+20,104),fill=(44,120,74))
    return contorno(s,2)
def mar(t,m='ruina',c=0,y=300,e=1.,luz=0):
    im=[noite(t,320),degrade([(250,150,90),(255,206,150)],0,320),dia(t,320)][c]; agua(im,y,t,*(((28,44,96),(60,84,150)),((190,96,80),(255,180,130)),((44,120,196),(96,176,232)))[c]); cola(im,ilha(m,t,luz),135,y+26+math.sin(t*1.2)*0,e,anc='b'); return agua_f(im,y+18,t,c)
def agua_f(im,y,t,c):
    d=ImageDraw.Draw(im); q=((60,84,150),(255,180,130),(96,176,232))[c]
    for k in range(7): x=20+k*34+math.sin(t*1.5+k)*8; d.rectangle((x,y+k%3*5,x+22,y+1+k%3*5),fill=q)
    return im
def x1(t): im=mar(t,'ruina',0,310,1.05); lua(im,220,150); placa(im,'O QUE É ISSO?',86,166,t-1.0,BR,PT,20,4); fig(im,gente(t,0,(62,38,32),VM,1,2,costas=True),76,388,t); fig(im,gente(t,1,(30,22,24),VD,1,2,costas=True),196,388,t,1); return im
def x2(t): im=mar(t,'ruina',2,310,1.05); placa(im,'PEDRAS BRANCAS' if t<2.4 else 'ILHA DO PRESÍDIO',135,166,(t-.6) if t<2.4 else t-2.4,BR if t<2.4 else VM,PT if t<2.4 else BR,25,-3); return im
def barril(t):
    s=novo(56,64); d=ImageDraw.Draw(s); d.rounded_rectangle((6,6,49,58),8,fill=(150,90,56)); [d.rectangle((6,y,49,y+4),fill=(110,116,140)) for y in (14,46)]; d.fontmode='1'; d.rectangle((13,23,42,41),fill=BR); d.text((17,18),'BUM',font=F(15),fill=VM); return contorno(s,2)
def x3(t):
    im=mar(t,'polvora',1,300,.95); x=int(300-ease(t,0,3.2)*160); s=novo(150,54); d=ImageDraw.Draw(s); d.polygon([(4,14),(146,14),(124,48),(26,48)],fill=(130,80,54)); d.rectangle((4,14,146,19),fill=(180,120,80)); [cola(im,barril(t),x-34+k*34,386+int(math.sin(t*3)*3),.75) for k in range(3)]; cola(im,contorno(s,2),x,424+int(math.sin(t*3)*3)); placa(im,'1860',70,158,t-.3,AM,PT,38,4); placa(im,'PÓLVORA!',204,190,t-1.9,VM,BR,22,-4); return im
def x4(t):
    im=mar(t,'presidio',0,310,1.05,1); a=np.array(im).astype(float); an=np.abs(np.arctan2(YY-168,XX-50)-(.25+math.sin(t*1.3)*.5))<.13; an&=XX>50; a[an]=np.clip(a[an]*.75+np.array((255,236,150))*.3,0,255); im=Image.fromarray(a.astype('uint8')); placa(im,'ANOS 50',200,150,t-.2,AM,PT,28,-4); d=ImageDraw.Draw(im)
    for x in range(8,L,30): 
        y=ease(t,.5,1.1)*110; d.rectangle((x,470-y,x+7,A),fill=(120,126,150)); d.rectangle((x,470-y,x+1,A),fill=(180,186,206))
    return im
def x5(t):
    im=Image.new('RGB',(L,A),(44,46,68)); d=ImageDraw.Draw(im); [d.rectangle((x+(y//20%2)*18,y,x+32+(y//20%2)*18,y+16),fill=(54,56,82)) for y in range(110,A,20) for x in range(-18,L,36)]; d.rectangle((88,146,182,212),fill=(80,110,170)); d.rectangle((88,146,182,150),fill=PT); [d.rectangle((x,146,x+4,212),fill=PT) for x in range(88,186,18)]
    a=np.array(im).astype(float); m=(np.abs(XX-135)<44+(YY-212)*.35)&(YY>212); a[m]=np.clip(a[m]+np.array((26,34,56)),0,255); im=Image.fromarray(a.astype('uint8')); placa(im,'MAIS DE 100',135,250,t-1.6,AM,PT,36,-3); placa(im,'PRESOS POLÍTICOS',135,296,t-3.0,VM,BR,23,3)
    for k,x in enumerate((46,135,224)): fig(im,gente(t,k,[(62,38,32),(30,22,24),(150,90,50)][k],[(120,124,150),(140,120,120),(110,130,130)][k],0,1,k,olhar=(0,-3),longo=k==2),x,380,t*.3,k)
    return im
def x6(t): im=agua(Image.new('RGB',(L,A),(44,120,196)),0,t,(30,70,140),(50,100,180)); e=.95-.45*ease(t,0,2.2); cola(im,ilha('presidio',t),135,250,e); placa(im,'SÓ ÁGUA',135,400,t-.7,BR,PT,30,-3); return im
def x7(t): im=mar(t,'ruina',1,310,1.15); placa(im,'PATRIMÔNIO',80,154,t-.8,AM,PT,22,4); placa(im,'EM RUÍNAS',190,400,t-3.0,VM,BR,28,-4); return im
def x8(t):
    im=mar(t,'ruina',1,250,.62); im2=calcada(im,330,(190,150,130),(170,130,116)); im=im2; d=ImageDraw.Draw(im); d.rectangle((0,322,L,332),fill=(120,90,80))
    for k,x in enumerate((52,135,218)): 
        b=gente(t,k,[(62,38,32),(200,150,60),(30,22,24)][k],[VD,(230,90,140),AZ][k],1,1,k,olhar=(0,4),aces=('cuia',) if k==0 else (),longo=k==1)
        if k: e=ImageDraw.Draw(b); e.rectangle((54,80,66,100),fill=PT); e.rectangle((56,82,64,97),fill=CI)
        fig(im,b,x,376,t*.6,k)
    placa(im,'OLHA PRA TRÁS!',135,166,t-1.5,BR,PT,22,-4); s=novo(30,36); e=ImageDraw.Draw(s); e.polygon([(8,2),(22,2),(22,18),(29,18),(15,34),(1,18),(8,18)],fill=VM); cola(im,contorno(s,2),135,196+int(abs(math.sin(t*5))*6),.8*max(.01,pop(t-1.7))+.02); return im
def x9(t): im=mar(t,'ruina',0,300,.9); placa(im,'TU SABIA?',135,162,t-.2,AM,PT,32,-3); [fig(im,gente(t,p,c,r,1,o,k*.6,longo=k==1,aces=('boina','lenco') if k==0 else ()),x,384,t,k) for k,(p,c,r,o,x) in enumerate(((0,(62,38,32),VD,1,44),(3,(40,26,26),(230,90,140),2,135),(2,(58,38,32),AZ,1,226)))]; return im
NARRA=('misterio',[(x1,'A PRISÃO NO','MEIO DO GUAÍBA','Tem uma *prisão *abandonada no meio do *Guaíba.'),(x2,'A ILHA COM','DOIS NOMES','É a Ilha das *Pedras *Brancas. Mas muita gente chama de Ilha do *Presídio.'),(x3,'ANTES,','GUARDAVA PÓLVORA','Lá em *1860,=4 ela guardava *pólvora.'),
(x4,'DEPOIS VIROU','PRESÍDIO','Nos anos *50, virou *presídio.'),(x5,'NA','DITADURA','E na *ditadura, mais de *100 pessoas ficaram presas ali por motivos *políticos.'),(x6,'EM VOLTA?','SÓ ÁGUA','Em volta, só *água.'),
(x7,'E HOJE,','COMO TÁ?','Hoje ela é *patrimônio protegido. Mas ficou *largada, em *ruínas.'),(x8,'TÁ BEM ALI','NA TUA FRENTE','Tem gente que *olha pra ela todo dia, e nem *sabe.'),(x9,'CONTA','PRA ALGUÉM!','Tu *sabia dessa história? *Conta pra alguém.')])
