"""Reel: o Muro da Mauá. Dados: Prefeitura/DMAE (2,6 km; 3 m + 3 m) e UFRGS (1974). Dois lados, sem tomar partido."""
from kit import *
CC,CE=(172,172,184),(140,140,156)
def muro(im,y0,y1,x0=0,x1=L):
    if y1<y0+8 or x1<x0+24: return im
    d=ImageDraw.Draw(im); d.rectangle((x0,y0,x1,y1),fill=CC); d.rectangle((x0,y0,x1,y0+5),fill=(206,206,216)); d.rectangle((x0,y0,x1,y0+1),fill=PT); [d.rectangle((x,y0+6,x+2,y1),fill=CE) for x in range(x0+20,x1,44)]
    for k in range(7): x=x0+(k*61)%(x1-x0-20); d.rectangle((x,y0+14+k*9%max(8,y1-y0-30),x+9,y0+16+k*9%max(8,y1-y0-30)),fill=CE)
    d.rectangle((x0,y1,x1,y1+1),fill=PT); return im
def marr(t,k=0):
    s=novo(60,80); d=ImageDraw.Draw(s); d.rectangle((27,18,33,76),fill=MR); d.rectangle((10,6,50,26),fill=(110,116,140)); d.rectangle((10,6,50,10),fill=(170,176,200)); return contorno(s,2)
def x1(t):
    im=degrade([(90,180,240),(220,240,250)],0,220); agua(im,196,t,y2=226); muro(im,220,372); d=ImageDraw.Draw(im); d.rectangle((0,372,L,A),fill=(84,84,110)); a=math.sin(t*6)*30
    cola(im,marr(t),92,300,1,-a-20); fig(im,gente(t,0,(62,38,32),VM,2,1,braco=1,olhar=(0,-3)),52,356,t*2); fig(im,gente(t,1,(30,22,24),VD,1,2,.5,olhar=(-3,-2),braco=1,longo=True),220,356,t*2,1)
    placa(im,'DERRUBA!',66,180,t-.7,VM,BR,22,6); placa(im,'NEM PENSAR!',200,268,t-1.0,VD,BR,20,-4); return im
def x2(t):
    im=Image.new('RGB',(L,A),(214,206,196)); agua(im,110,t,y2=222); d=ImageDraw.Draw(im); 
    for k,x in enumerate(range(8,L,50)): cola(im,predio(44,70+k%3*14,((200,150,120),(160,150,190),(190,170,120))[k%3],porta=False,seed=k),x+16,358,anc='b')
    w=int(ease(t,.3,2.2)*L); muro(im,218,250,0,max(24,w)); placa(im,'GUAÍBA',60,150,t-3.6,AZ,BR,20,4); placa(im,'CENTRO',200,408,t-3.2,BR,PT,20,-4); placa(im,'2,6 KM',150,196,t-1.7,AM,PT,34,-3); fig(im,gente(t,2,(58,38,32),(238,176,52),1,2,aces=('chapeu',)),56,384,t); return im
def corte(t,q):
    im=degrade([(90,180,240),(220,240,250)],0,250); d=ImageDraw.Draw(im); a=np.array(im); m=YY>=262; a[m]=(122,78,54); a[m&(BT>.8)]=(98,60,44); a[(YY>=262)&(YY<265)]=PT; im=Image.fromarray(a); d=ImageDraw.Draw(im); d.rectangle((0,250,150,262),fill=(84,170,90)); agua(im,222,t,y2=262) if False else None
    d=ImageDraw.Draw(im); d.rectangle((166,226,L,300),fill=(44,120,196)); d.rectangle((166,226,L,228),fill=BR); muro(im,166,262,132,166); p=ease(t,q,q+.9); 
    if p>0: muro(im,262,262+int(96*p),132,166); d=ImageDraw.Draw(im); d.rectangle((126,262+int(96*p)-10,172,262+int(96*p)),fill=CE)
    return im,p
def x3(t):
    im,p=corte(t,.9); fig(im,gente(t,3,(40,26,26),(230,90,140),1,2,olhar=(3,0),longo=True),60,166,t,0,.72); placa(im,'SÓ METADE?!',72,140,t-.6,BR,PT,18,4); return im
def x4(t):
    im,p=corte(t+3,0); placa(im,'3 METROS',70,212,t-.4,AM,PT,24,3); placa(im,'+ 3 METROS',192,316,t-1.7,VM,BR,24,-3); fig(im,gente(t,3,(40,26,26),(230,90,140),2,2,olhar=(3,0),longo=True),52,382,t); return im
def x5(t):
    im=degrade([(196,150,96),(236,206,150)],0,300); cidade(im,300,t,((170,120,80),(190,150,100))); muro(im,276,372,0,max(20,int(ease(t,.2,2.4)*L))); d=ImageDraw.Draw(im); d.rectangle((0,372,L,A),fill=(120,84,60))
    for k,x in enumerate((60,210)): b=gente(t,k*2,(40,26,26),(230,120,40),1,1,k,braco=int(t*4+k)%2); e=ImageDraw.Draw(b); e.rectangle((12,12,64,26),fill=AM); e.rectangle((8,25,68,30),fill=esc_(AM,.8)); fig(im,b,x,378,t*2,k)
    placa(im,'1974',135,160,t-1.6,AM,PT,40,-4); a=np.array(im).astype(float); g=a.mean(2,keepdims=True); return Image.fromarray(np.clip(a*.55+g*np.array((1.08,.96,.76))*.45,0,255).astype('uint8'))
def x6(t):
    im=degrade([(250,150,90),(255,206,130)],0,250); agua(im,214,t,(230,120,90),(255,200,140),250); muro(im,232,372); d=ImageDraw.Draw(im); d.rectangle((0,372,L,A),fill=(84,84,110))
    for k,x in enumerate((50,135,220)): j=abs(math.sin(t*5+k))*46; b=boneco(k,[(62,38,32),(30,22,24),(150,90,50)][k],[VM,(110,80,180),VD][k],costas=True,pernas=True); cola(im,b,x,276-j,1.05,anc='t')
    placa(im,'QUE FEIO!',62,184,t-1.0,BR,PT,20,5); placa(im,'CADÊ A ÁGUA?',194,206,t-1.8,AM,PT,18,-4); return im
def x7(t):
    im=degrade([(50,58,84),(90,100,128)],0,300); cidade(im,350,t,((80,84,112),(94,92,116)),(150,150,140)); y=372-int(ease(t,0,4)*56); agua(im,y,t,(126,96,72),(166,134,104),A,30); d=ImageDraw.Draw(im)
    for k in range(60): x=(k*37+int(t*20))%L; q=(k*53+t*260)%y; d.line((x,q,x-3,q+10),fill=(150,170,210))
    s=novo(130,50); e=ImageDraw.Draw(s); e.polygon([(6,14),(124,14),(106,46),(22,46)],fill=(230,120,40)); e.rectangle((6,14,124,18),fill=BR); yb=y+40+int(math.sin(t*3)*3)
    for k,x in enumerate((106,164)): b=gente(t,k+1,(30,22,24),[(230,120,40),(90,120,180)][k],0,1,k); cola(im,b,x,yb-92,.8,anc='t')
    cola(im,contorno(s,2),135,yb+8,1.25,int(math.sin(t*2)*3)); placa(im,'MAIO DE 2024',135,150,t-.4,BR,PT,22,-3); return im
def x8(t):
    im=raios((50,70,120),(60,84,140),t,135,300); 
    for k,(x,y,s_) in enumerate(((66,190,'?'),(206,214,'...'),(120,250,'!'))): placa(im,s_,x,y,t-.3-k*.4,[AM,BR,CI][k],PT,34,(-1)**k*5)
    muro(im,300,372); d=ImageDraw.Draw(im); d.rectangle((0,372,L,A),fill=(70,70,100)); fig(im,gente(t,0,(62,38,32),VM,0,1,olhar=(3,-1)),60,366,t*.5); fig(im,gente(t,1,(30,22,24),VD,0,1,.5,olhar=(-3,-1),longo=True),210,366,t*.5,1); return im
def x9(t):
    a=np.zeros((A,L,3),'uint8'); m=XX+(YY-240)*.25<135+math.sin(t*3)*8; a[m]=VM; a[~m]=VD; r=((XX+YY+int(t*30))//22%2==0); a[r]=(a[r]*.88).astype('uint8'); im=Image.fromarray(a); muro(im,280,372); d=ImageDraw.Draw(im); d.rectangle((0,372,L,A),fill=(70,70,100)); cola(im,marr(t),104,316,.9,-math.sin(t*6)*28-20)
    fig(im,gente(t,0,(62,38,32),(230,120,40),2,1,braco=1),62,366,t*2); fig(im,gente(t,1,(30,22,24),(90,120,200),2,1,.5,longo=True,braco=1),212,366,t*2,1); placa(im,'DERRUBA?',72,190,t-.5,BR,VM,26,5); placa(im,'DEIXA?',206,230,t-1.2,BR,VD,26,-5); return im
NARRA=('liso',[(x1,'TU DERRUBARIA','O MURO?','Tu *derrubaria o *Muro da *Mauá?'),(x2,'É UM BAITA','DE UM MURO','São *2,6=4 *km=1 de *concreto entre o *Centro e o *Guaíba.'),(x3,'E TU SÓ VÊ','METADE!','E tu só vê *metade!'),
(x4,'O RESTO TÁ','ENTERRADO','São *3 metros pra *cima, e mais *3 *enterrados.'),(x5,'TUDO POR CAUSA','DAS ENCHENTES','Ele ficou pronto em *1974,=6 por causa das *enchentes.'),
(x6,'MUITA GENTE','ACHAVA FEIO','Muita gente sempre achou *feio, e queria ver a *água.'),(x7,'AÍ VEIO','2024','Aí veio a *enchente de *2024.=6 A água *passou, e o Centro *alagou.'),
(x8,'E A CONVERSA','MUDOU','E a conversa sobre o muro *mudou.'),(x9,'E AÍ?','COMENTA!','E aí: *derruba, ou *deixa?')])
