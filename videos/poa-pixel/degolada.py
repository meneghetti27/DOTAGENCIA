"""História: Maria Francelina (Maria Degolada). Tom sóbrio, sem mostrar violência. Fontes na legenda."""
from pecas import *
MF=lambda t,b=0,o=1,ol=(0,-2): gente(t,0,(196,150,80),(230,224,240),b,o,0,longo=True,olhar=ol)
def tarde(t,y=330,c=((90,60,120),(220,140,130),(250,200,160))): im=degrade(list(c),0,y); d=ImageDraw.Draw(im); [d.ellipse((x,y-46+k%2*14,x+130,y+70),fill=(80,74,110)) for k,x in enumerate(range(-40,L,76))]; d.rectangle((0,y,L,A),fill=(70,100,84)); return im
def figueira(): s=novo(200,190); d=ImageDraw.Draw(s); d.polygon([(82,186),(92,96),(112,96),(124,186)],fill=(96,66,54)); d.line((102,120,50,76),fill=(96,66,54),width=9); d.line((102,116,154,70),fill=(96,66,54),width=9); [d.ellipse(z,fill=c) for z,c in (((4,30,96,104),(46,100,72)),((100,26,196,100),(46,100,72)),((44,4,156,86),(58,120,84)))]; return contorno(s,2)
def gruta(t,luz=1):
    s=novo(180,170); d=ImageDraw.Draw(s); d.pieslice((6,6,174,290),180,360,fill=(130,124,140)); d.rectangle((6,146,174,168),fill=(130,124,140)); r=random.Random(4); [d.ellipse((x:=r.randrange(12,150),y:=r.randrange(24,140),x+22,y+14),fill=(112,106,124)) for _ in range(16)]; d.pieslice((38,40,142,220),180,360,fill=(40,34,54)); d.rectangle((38,128,142,166),fill=(40,34,54))
    if luz: d.pieslice((56,64,124,190),180,360,fill=(96,70,70))
    d.rectangle((86,78,94,124),fill=(230,224,240)); d.rectangle((74,90,106,98),fill=(230,224,240)); return contorno(s,2)
def velas(im,t,y,n=9): [vela(im,26+k*27,y+k%2*12,t,18+k%3*6,k) for k in range(n)]
def flor(im,x,y,c): d=ImageDraw.Draw(im); d.rectangle((x-1,y,x+1,y+14),fill=(60,140,80)); [d.ellipse((x+dx-4,y+dy-4,x+dx+4,y+dy+4),fill=c) for dx,dy in ((-4,0),(4,0),(0,-4),(0,4))]; d.ellipse((x-2,y-2,x+2,y+2),fill=AM)
def nt(t,y=330): im=noite(t,y); d=ImageDraw.Draw(im); d.ellipse((-60,250,340,470),fill=(40,44,80)); d.rectangle((0,y+20,L,A),fill=(40,44,80)); return im
def x1(t): im=nt(t); cola(im,gruta(t),135,332,1.25,0,'b'); velas(im,t,326); return im
def x2(t): im=tarde(t); placa(im,'1899',135,176,t-2.0,(240,226,190),(80,50,40),40,-2); grande(im,MF(t),135,218,1.45); return im
def x3(t): im=tarde(t); cola(im,figueira(),194,336,.95,0,'b'); placa(im,'21 ANOS',74,190,t-1.0,BR,PT,28,3); fig(im,MF(t,2),100,374,t); [flor(im,x,452+x%9,c) for x,c in ((20,(240,150,180)),(44,AM),(184,(240,150,180)),(216,BR),(246,AM))]; return im
def x4(t):
    im=tarde(t); p=min(1,max(0,(t-1.2)/1.6)); cola(im,figueira(),135,346,1.25,0,'b'); d=ImageDraw.Draw(im); d.polygon([(60,404),(210,404),(236,440),(34,440)],fill=(230,220,220)); [d.line((60+k*30-(k-2)*-2,404,34+k*40,440),fill=(210,90,90),width=3) for k in range(6)]; d.ellipse((104,410,136,424),fill=(200,150,90)); a=np.array(im).astype(float); a=a*(1-.55*p)+np.array((30,26,60))*.55*p; im=Image.fromarray(a.astype('uint8'))
    if p>0: flor(im,170,414,(255,255,255))
    placa(im,'PARTENON',135,166,t-.6,BR,PT,24,-2); return im
def x5(t):
    im=degrade([(50,50,80),(80,80,116)],0,480); d=ImageDraw.Draw(im); [d.rectangle((x,130,x+9,480),fill=(30,30,50)) for x in range(6,L,34)]; [d.rectangle((x,130,x+2,480),fill=(110,110,150)) for x in range(6,L,34)]; d.rectangle((0,220,L,230),fill=(30,30,50)); placa(im,'CONDENADO',135,186,t-.5,BR,PT,30,-3); s=novo(120,90); d=ImageDraw.Draw(s); d.rounded_rectangle((10,8,84,34),8,fill=(150,96,60)); d.rectangle((40,34,54,60),fill=(110,66,44)); d.rectangle((20,66,100,82),fill=(150,96,60)); cola(im,contorno(s,2),135,286,1.3,-6*max(0,math.sin(t*3))); return im
def x6(t): im=nt(t); cola(im,gruta(t),200,336,.9,0,'b'); velas(im,t,328,4); [cola(im,gente(t,k,[(62,38,32),(30,22,24),(210,210,216)][k],[(90,110,160),(120,80,120),(90,130,110)][k],0,0,k*.3,longo=k==2),50+k*84,384,.95,0,'t') for k in range(3)]; placa(im,'O POVO REZAVA',110,186,t-1.0,(240,226,190),(80,50,40),21,-2); return im
def x7(t):
    im=nt(t); cola(im,gruta(t),135,320,1.15,0,'b'); velas(im,t,326); [flor(im,20+k*46,398+k%2*10,c) for k,c in enumerate(((240,150,180),AM,BR,(240,150,180),AM,(200,160,250)))]; d=ImageDraw.Draw(im)
    for k,(x,y,z) in enumerate(((56,436,'saúde'),(135,446,'justiça'),(214,436,'proteção'))):
        if t>2.0+k*.25: s=novo(74,34); e=ImageDraw.Draw(s); e.rectangle((4,4,70,30),fill=(250,244,220)); e.fontmode='1'; e.text((37-F(14).getlength(z)/2,9),z,font=F(14),fill=PT); cola(im,contorno(s,2),x,y,pop(t-2.0-k*.25),(-1)**k*4)
    return im
def x8(t): im=nt(t); cola(im,gruta(t),70,330,.8,0,'b'); velas(im,t,326,4); placa(im,'DIZ A LENDA...',135,176,t-.4,(240,226,190),(80,50,40),25,-2); q=gente(t,0,(50,34,30),(40,54,110),0,1,0,aces=('quepe','bigode')); cola(im,q,204,376,1.05,0,'t'); placa(im,'MENOS ELE',198,300,t-2.8,VM,BR,21,3); fig(im,gente(t,2,(30,22,24),(90,130,110),0,0,.4,longo=True),86,376,t*.6); return im
def x9(t):
    im=degrade([(60,40,90),(180,110,130),(240,190,160)],0,480); d=ImageDraw.Draw(im); [d.polygon([(135,250),(135+math.cos(q)*340,250+math.sin(q)*340),(135+math.cos(q+.12)*340,250+math.sin(q+.12)*340)],fill=(206,140,150)) for q in [k*.42+t*.05 for k in range(15)]]; cola(im,MF(t),135,320,1.6,0,'b'); s=novo(250,46); e=ImageDraw.Draw(s); e.rectangle((4,4,246,42),fill=(250,244,220)); e.fontmode='1'; z='MARIA FRANCELINA'; e.text((125-F(24).getlength(z)/2,11),z,font=F(24),fill=(80,50,40)); [flor(im,x,410+x%7,c) for x,c in ((24,BR),(60,(240,150,180)),(98,AM),(172,AM),(210,(240,150,180)),(246,BR))]
    if t>2.0: cola(im,contorno(s,2),135,320,pop(t-2.0))
    velas(im,t,466); return im
def x10(t): im=nt(t); cola(im,gruta(t),135,332,1.25,0,'b'); velas(im,t,326); velas(im,t+1,430); return im
NARRA=('triste',[(x1,'A SANTA','DO POVO','Porto Alegre tem uma *santa do *povo.'),(x2,'É UMA HISTÓRIA','TRISTE','E a história dela é *triste. *1899.=6'),(x3,'MARIA','FRANCELINA','*Maria *Francelina tinha *21=3 anos.'),(x4,'UM DOMINGO','NO PARTENON','Num *piquenique no Partenon, ela foi morta pelo *companheiro, um soldado da *Brigada.'),(x5,'TEVE','JULGAMENTO','Ele foi *condenado, e morreu na *prisão.'),(x6,'E O POVO','NÃO ESQUECEU','Com o tempo, o povo começou a *rezar pra ela.'),(x7,'A GRUTA','NO MORRO','Hoje, tem uma *gruta no morro, com *velas, *flores, e *bilhetes.'),
(x8,'UMA LENDA','DIZ ASSIM','E uma *lenda diz: ela atende todo mundo, menos *policial.'),(x9,'O NOME','DELA','Ficou conhecida como Maria Degolada. Mas o *nome dela era *Maria *Francelina.'),(x10,'TU JÁ','CONHECIA?','Tu já *conhecia essa história?')])
