"""Reel: crimes da Rua do Arvoredo (1864). O boato da linguiça é dito como não provado. Sem mostrar violência."""
from kit import *
from bairros import noite
SO=(56,58,96)
def linguica(t,k=0):
    s=novo(150,80); d=ImageDraw.Draw(s)
    for i in range(4): x=22+i*35; y=34+math.sin(i*1.4+t*2)*8; d.line((x,y,x+35,34+math.sin((i+1)*1.4+t*2)*8),fill=(120,50,40),width=3) if i<3 else None; d.rounded_rectangle((x-15,y-9,x+15,y+9),9,fill=(190,70,56)); d.rectangle((x-9,y-6,x+4,y-4),fill=(232,130,104))
    return contorno(s,2)
def sobrado(t,luz=0,ab=0,e=1.):
    s=novo(150,170); d=ImageDraw.Draw(s); d.polygon([(4,46),(75,8),(146,46)],fill=(110,52,50)); d.rectangle((12,46,138,166),fill=(196,176,150)); d.rectangle((120,46,138,166),fill=(156,136,118)); d.rectangle((12,46,138,51),fill=(226,208,180)); d.rectangle((12,104,138,108),fill=(156,136,118))
    for x in (26,62,98): d.rectangle((x,62,x+24,94),fill=(90,56,44)); d.rectangle((x+3,65,x+21,94),fill=AM if luz and x==62 else (40,40,66)); d.line((x+12,65,x+12,94),fill=(90,56,44),width=2)
    d.rectangle((58,118,90,166),fill=(70,40,36)); d.rectangle((62,122,86,166),fill=PT if ab else (112,66,48)); d.rectangle((24,122,46,146),fill=(40,40,66)); d.rectangle((102,122,118,146),fill=(40,40,66)); return contorno(s,2)
def sombra(cha=1,olho=1):
    s=novo(80,120); d=ImageDraw.Draw(s); d.rectangle((14,60,66,118),fill=SO); d.rectangle((20,20,60,60),fill=SO)
    if cha: d.rectangle((8,16,72,22),fill=SO); d.rectangle((22,2,58,16),fill=SO)
    else: d.rectangle((14,16,66,70),fill=SO)
    if olho: d.rectangle((28,34,34,40),fill=AM); d.rectangle((46,34,52,40),fill=AM)
    return contorno(s,2)
def pol(t,k=0,ol=(0,-2),br=0): return boneco(k*2,(50,34,30),(40,54,110),0,1,pisc(t,k),('quepe','bigode'),olhar=ol,braco=br)
def x1(t):
    im=raios((70,24,40),(90,30,48),t,135,230); s=novo(130,60); d=ImageDraw.Draw(s); d.ellipse((4,10,126,54),fill=BR); d.ellipse((20,18,110,46),fill=(214,220,234)); cola(im,contorno(s,2),135,262,1.5); cola(im,linguica(t),135,240,1.35*max(.05,pop(t-.2)))
    placa(im,'?',44,170,t-1.6,AM,PT,44,8); placa(im,'?',228,176,t-1.9,AM,PT,44,-8); fig(im,gente(t,0,(62,38,32),VD,0,2,olhar=(2,-5)),66,380,t); fig(im,gente(t,1,(30,22,24),(150,90,200),1,2,.5,olhar=(-2,-5),longo=True),204,380,t,1); return im
def x2(t):
    im=noite(t,360); lua(im,222,150); d=ImageDraw.Draw(im); d.rectangle((0,356,L,A),fill=(66,60,80)); [d.rounded_rectangle((x+(y//14%2)*12,y,x+20+(y//14%2)*12,y+10),3,fill=(84,78,100)) for y in range(372,A,14) for x in range(-12,L,24)]; cola(im,sobrado(t,1,t>1.6),104,362,1.2,anc='b')
    placa(im,'1864',216,212,t-.2,AM,PT,34,-4); placa(im,'RUA DO ARVOREDO',92,414,t-3.4,BR,PT,17,-3); fig(im,pol(t,0,(-3,-3),1),226,372,t*2,0,.95); return im
def x3(t):
    im=Image.new('RGB',(L,A),(62,50,60)); d=ImageDraw.Draw(im); [d.rectangle((x+(y//18%2)*16,y,x+28+(y//18%2)*16,y+14),fill=(80,64,74)) for y in range(110,350,18) for x in range(-16,L,32)]; d.rectangle((0,350,L,A),fill=(98,60,44)); d.rectangle((0,350,L,352),fill=PT)
    a=np.array(im).astype(float); cx=135+math.sin(t*1.4)*40; m=np.hypot((XX-cx)/70,(YY-300)/90)<1; a[~m]*=.45; a[m]=np.clip(a[m]*1.3+24,0,255); im=Image.fromarray(a.astype('uint8')); d=ImageDraw.Draw(im); d.ellipse((84,362,186,392),fill=(50,30,30)); d.polygon([(186,378),(212,352),(244,384)],fill=(150,100,70)); s=novo(30,90); e=ImageDraw.Draw(s); e.rectangle((12,4,17,60),fill=MR); e.polygon([(4,58),(26,58),(22,82),(15,88),(8,82)],fill=(170,176,196)); cola(im,contorno(s,2),216,330,1,18)
    fig(im,pol(t,0,(2,4)),60,236,t); fig(im,pol(t+1,1,(-2,4)),200,214,t,1,.9); placa(im,'NO PORÃO...',135,160,t-.9,VM,BR,26,-4); return im
def x4(t):
    im=raios((36,34,74),(44,42,88),t,135,240); 
    for k,(x,n) in enumerate(((74,'JOSÉ RAMOS'),(198,'CATARINA PALSE'))):
        q=pop(t-.3-k*1.0)
        if q>.05: s=novo(108,150); d=ImageDraw.Draw(s); d.rectangle((4,4,103,145),fill=(232,214,176)); d.rectangle((12,12,95,120),fill=(150,130,110)); z=sombra(1-k); s.paste(z,(14,10),z); cola(im,contorno(s,2),x,220,q,(-1)**k*3); placa(im,n,x,304,t-.6-k,BR,PT,15 if k else 18,(-1)**k*3)
    fig(im,gente(t,0,(62,38,32),VM,0,2,olhar=(0,-5)),135,384,t); return im
def x5(t):
    im=noite(t,360); d=ImageDraw.Draw(im); d.rectangle((0,356,L,A),fill=(66,60,80)); cola(im,sobrado(t,1,1),196,362,1.1,anc='b'); p=ease(t,0,3.2); x=30+p*100; b=boneco(0,(200,150,60),(120,90,60),1,1,pisc(t),('chapeu',),olhar=(3,0)); fig(im,b,x,366,t*2,0,.95); s=novo(34,40); d=ImageDraw.Draw(s); d.ellipse((4,10,30,36),fill=(180,130,70)); d.rectangle((12,4,22,12),fill=(180,130,70)); d.fontmode='1'; d.text((12,12),'$',font=F(16),fill=AM); cola(im,contorno(s,2),x-36,446+math.sin(t*6)*3)
    placa(im,'ENTRA, ENTRA...',92,190,t-1.0,BR,PT,20,5); placa(im,'ROUBADAS!',90,250,t-3.2,VM,BR,26,-5); return im
def x6(t):
    im=degrade([(250,170,110),(255,214,150)],0,320); cidade(im,306,t,((190,130,100),(206,160,110)),seed=5); im=calcada(im,306); d=ImageDraw.Draw(im); d.rectangle((30,176,240,182),fill=MR); [d.rectangle((x,176,x+6,306),fill=MR) for x in (30,234)]; [d.polygon([(30+k*30,150),(60+k*30,150),(60+k*30,176),(30+k*30,176)],fill=VM if k%2 else BR) for k in range(7)]; d.rectangle((30,148,240,150),fill=PT); cola(im,linguica(t),92,212,.85); cola(im,linguica(t+1),184,212,.85)
    d=ImageDraw.Draw(im); d.rectangle((36,262,234,306),fill=(150,96,62)); d.rectangle((36,262,234,268),fill=(190,130,86)); placa(im,'PSIU...',52,254,t-.4,BR,PT,18,5); placa(im,'É DE GENTE!',188,276,t-1.4,AM,PT,20,-4)
    for k,x in enumerate((44,135,226)): fig(im,gente(t,k,[(62,38,32),(30,22,24),(150,150,160)][k],[VD,(150,90,200),AZ][k],[1,0,1][k],2,k*.5,olhar=((3,0),(0,-3),(-3,0))[k],longo=k==1),x,384,t*2,k)
    return im
def x7(t):
    im=raios((30,60,110),(38,72,126),t,135,250); s=novo(180,150); d=ImageDraw.Draw(s); d.rectangle((6,6,172,142),fill=(240,226,190)); d.fontmode='1'; d.text((50,8),'PROCESSO',font=F(18),fill=PT); [d.rectangle((20,40+k*13,158-(k*37)%50,44+k*13),fill=(170,150,120)) for k in range(7)]; cola(im,contorno(s,2),135,222,pop(t),-3)
    if t>.9: cola(im,txt('NÃO PROVADO',38,VM),135,232,pop(t-.9,.2),10)
    fig(im,boneco(0,(190,190,200),(34,34,48),0,1,pisc(t),('oculos','bigode'),olhar=(0,-4)),135,378,t); return im
def x8(t):
    im=dia(t,240); cidade(im,300,t,((196,150,130),(150,160,196),(210,190,140)),(150,220,250)); im=calcada(im,300); d=ImageDraw.Draw(im); d.rectangle((130,196,137,390),fill=(110,116,140)); d.rectangle((130,196,132,390),fill=PT)
    placa(im,'R. DO ARVOREDO' if t<2.1 else 'R. FERNANDO MACHADO',135,206,t-.1 if t<2.1 else t-2.1,(130,86,60) if t<2.1 else AZ,BR,22 if t<2.1 else 19,0); fig(im,gente(t,3,(40,26,26),(230,90,140),1,1,longo=True,olhar=(3,-4)),62,378,t*2); fig(im,gente(t,0,(62,38,32),VM,1,2,.4,olhar=(-3,-4)),210,378,t*2,1); return im
def x9(t):
    a=np.zeros((A,L,3),'uint8'); m=XX+(YY-240)*.25<135+math.sin(t*3)*8; a[m]=(150,40,60); a[~m]=(60,70,150); r=((XX+YY+int(t*30))//22%2==0); a[r]=(a[r]*.88).astype('uint8'); im=Image.fromarray(a); cola(im,linguica(t),135,270,1.2); placa(im,'VERDADE?',72,178,t-.5,BR,VM,26,5); placa(im,'LENDA?',204,210,t-1.0,BR,AZ,26,-5); fig(im,gente(t,0,(62,38,32),(230,120,40),1,2,braco=1),62,378,t*2); fig(im,gente(t,1,(30,22,24),(90,120,200),1,1,.5,longo=True,braco=1),212,378,t*2,1); return im
NARRA=('misterio',[(x1,'LINGUIÇA','DE GENTE?','Será que Porto Alegre já comeu *linguiça de *gente?'),(x2,'A POLÍCIA','CHEGOU','*1864.=6 A *polícia entra numa casa da *Rua do *Arvoredo.'),(x3,'O QUE TINHA','LÁ EMBAIXO','E acha *restos de gente, enterrados no *porão.'),
(x4,'QUEM MORAVA','NA CASA?','Na casa moravam *José *Ramos e *Catarina *Palse.'),(x5,'ERA UMA','ARMADILHA','Segundo a acusação, as vítimas eram *atraídas pra lá, e *roubadas.'),(x6,'AÍ CORREU','O BOATO','Aí correu o *boato: a carne virava *linguiça, e a cidade *comprava!'),
(x7,'SÓ QUE...','CADÊ A PROVA?','Só que isso *nunca foi *provado.'),(x8,'A RUA','EXISTE!','A rua existe até *hoje. Só mudou de *nome: *Fernando *Machado.'),(x9,'E AÍ?','COMENTA!','E aí: *verdade, ou *lenda?')])
