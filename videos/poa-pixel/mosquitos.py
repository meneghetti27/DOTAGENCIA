"""Humor: a assembleia dos mosquitos na beira do Dilúvio (sem dado)."""
from praia import *
def beira(t):
    im=noite(t,300); lua(im,222,160); cidade(im,292,t,((50,44,96),(60,50,110),(44,40,88))); agua(im,292,t,(50,74,90),(90,120,130),380,6); d=ImageDraw.Draw(im); d.rectangle((0,374,L,A),fill=(70,66,90)); d.rectangle((0,374,L,376),fill=PT); [arv(x,296,im,t) for x in (20,120)]; return im
def voa(im,x,y,t,k=0,e=.8,**q): cola(im,mosq(t,k,**q),x+math.sin(t*3+k*2)*4,y+math.cos(t*4+k)*5,e)
def x1(t):
    im=beira(t); s=novo(110,60); d=ImageDraw.Draw(s); d.rectangle((6,14,104,56),fill=(150,92,58)); d.rectangle((2,6,108,18),fill=(180,116,74)); voa(im,135,266,t,0,1.05,chef=1,grav=1); cola(im,contorno(s,2),135,326)
    for k in range(6): voa(im,30+k*42,404+k%2*26,t,k+1,.55)
    placa(im,'00:00',60,176,t-.2,PT,VM,24,4); placa(im,'BZZZZ!',200,204,t-2.9,AM,PT,22,-5); return im
def mapa(t,alvo=None):
    im=raios((44,34,86),(54,42,102),t); s=novo(230,220); d=ImageDraw.Draw(s); d.rectangle((6,6,224,214),fill=(236,216,170)); d.polygon([(6,6),(74,6),(58,70),(84,120),(66,214),(6,214)],fill=(110,180,220))
    d.line((66,84,130,92,170,70,224,84),fill=(130,190,220),width=5); [d.line(z,fill=(200,176,128),width=2) for z in ((90,6,150,214),(224,130,80,140),(190,6,180,214))]
    im.paste(contorno(s,2),(18,166),contorno(s,2)); return im
def alvo(im,x,y,t): d=ImageDraw.Draw(im); r=16+abs(math.sin(t*5))*8; d.ellipse((x-r,y-r,x+r,y+r),outline=VM,width=4); d.rectangle((x-3,y-3,x+3,y+3),fill=VM)
def x2(t):
    im=mapa(t); [alvo(im,x,y,t+k) for k,(x,y) in enumerate(((130,340),(150,240),(80,270))) if t>1.0+k*.35]; voa(im,206,330,t,0,1.0,chef=1,grav=1); placa(im,'PLANO DE ATAQUE',135,170,t-.3,VM,BR,20,-3); return im
def x3(t):
    im=noite(t,340); d=ImageDraw.Draw(im); d.rectangle((0,336,L,A),fill=(60,120,70)); d.rectangle((0,336,L,338),fill=PT); arv(40,330,im,t); arv(238,326,im,t); cola(im,churras(t),70,400,1.1,0,'b'); fig(im,gente(t,0,(62,38,32),VM,2,1,aces=('chapeu',),braco=1),150,372,t*2); placa(im,'ZONA SUL',135,166,t-.4,(40,140,80),BR,26,0); [voa(im,60+k*56,232+k%2*30,t,k,.55) for k in range(4)]; placa(im,'BANQUETE!',178,300,t-3.0,AM,PT,24,-4); return im
def x4(t):
    im=noite(t,480); d=ImageDraw.Draw(im); d.rectangle((0,372,L,A),fill=(120,70,60)); d.rectangle((0,372,L,374),fill=PT); s=novo(50,110); e=ImageDraw.Draw(s); e.rectangle((8,40,42,104),fill=(120,200,120)); e.rectangle((22,30,26,42),fill=PT); f=int(math.sin(t*16)*2); e.polygon([(24+f,2),(36,24),(24,34),(12,24)],fill=(255,150,50)); e.polygon([(24+f,12),(30,25),(24,31),(18,25)],fill=(255,236,140)); cola(im,contorno(s,2),76,372,1.4,0,'b')
    placa(im,'BOM FIM',135,166,t-.3,(40,140,80),BR,26,0); p=ease(t,1.4,2.2); voa(im,130+p*70,270-p*30,t,0,1.0); placa(im,'CITRONELA!',176,330,t-2.0,VM,BR,22,-4); return im
def x5(t):
    im=degrade([(66,54,150),(250,130,96)],0,280); agua(im,262,t,(60,90,170),(240,170,150),340,10); d=ImageDraw.Draw(im); d.rectangle((0,336,L,A),fill=(170,150,140)); d.rectangle((0,336,L,338),fill=PT); placa(im,'ORLA',135,166,t-.3,(40,140,80),BR,28,0)
    for k,x in enumerate((60,136,212)): 
        b=boneco(k,[(62,38,32),(30,22,24),(200,150,60)][k],[VM,AZ,AM][k],1,1,pisc(t,k),pernas=True); e=ImageDraw.Draw(b); c=PELE[k%4][0]; e.rectangle((16,112,33,124),fill=c); e.rectangle((42,112,59,124),fill=c); cola(im,b,x,344,.95,0,'t')
    [voa(im,40+k*62,262+k%2*26,t,k,.62) for k in range(4)]; [placa(im,z,x,y,t-.9-k*.25,AM,PT,16,(-1)**k*5) for k,(z,x,y) in enumerate((('EU!',46,204),('EU!',226,214),('EU EU!',140,214)))]; return im
def x6(t):
    im=beira(t); q=t>1.55; [voa(im,38+k*64,[270,250,250,270][k],t if not q else 0,k,.68) for k in range(4)]; voa(im,135,424,t,9,1.05,o=1 if not q else 0); placa(im,'E O REPELENTE?',135,322,t-.5,BR,PT,20,-3); 
    if q: placa(im,'...',135,184,t-1.8,PT,BR,40,0)
    return im
def x7(t):
    im=Image.new('RGB',(L,A),(26,22,56)); d=ImageDraw.Draw(im); d.rectangle((150,150,240,230),fill=(60,70,130)); [d.rectangle(z,fill=PT) for z in ((193,150,197,230),(150,188,240,192))]; d.rectangle((0,400,L,A),fill=(60,40,60)); d.rounded_rectangle((20,326,250,410),8,fill=(90,100,170)); d.rounded_rectangle((24,304,104,340),10,fill=BR); a=novo(76,132); b=boneco(0,(62,38,32),VM,1,2 if t>2.9 else 0,t<2.9); z=b.crop((0,0,76,86)); cola(im,z,76,306,.95,78); d=ImageDraw.Draw(im); d.rounded_rectangle((104,322,252,404),10,fill=(110,120,200)); d.rectangle((104,322,252,326),fill=PT)
    p=ease(t,.4,2.6); voa(im,236-p*110,206+p*46,t*1.5,0,.8); placa(im,'BZZZZZZZ',150,180,t-2.3,AM,PT,22+int(abs(math.sin(t*12))*3),-4); return im
def x8(t):
    im=mapa(t); [alvo(im,x,y,t+k) for k,(x,y) in enumerate(((110,330),(160,316),(120,276)))]; voa(im,205,250,t,0,.95,chef=1,grav=1); placa(im,'BAIRRO?',100,196,t-.3,AM,PT,30,-4); fig(im,gente(t,0,(62,38,32),VM,1,2),66,376,t*3); return im
NARRA=('sombrio' if False else 'festa',[(x1,'A ASSEMBLEIA','DOS MOSQUITOS','*Meia-noite, na beira do *Dilúvio: começou a assembleia dos *mosquitos!'),(x2,'O PLANO','DE ATAQUE','O *chefe abre o *mapa, e divide a *cidade.'),(x3,'UM FICA COM','A ZONA SUL','Tu fica com a *Zona *Sul. Tem *pátio, tem *árvore, tem *churrasco: é *banquete!'),
(x4,'OUTRO VAI','PRO BOM FIM','Tu vai pro *Bom *Fim. Cuidado com a vela de *citronela!'),(x5,'E A ORLA?','TODOS QUEREM!','E a *Orla? Todo mundo levanta a *asa: lá tem *perna de *fora!'),(x6,'AÍ O NOVATO','PERGUNTA...','Aí o *novato pergunta: e o *repelente? *Silêncio total na reunião.'),
(x7,'O ATAQUE','TÁ MARCADO','*Fechado! O ataque é quando apagarem a *luz. Bem no *ouvido!'),(x8,'QUAL BAIRRO','TEM MAIS?','Qual *bairro tem mais *mosquito? *Comenta!')])
