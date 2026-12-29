"""Treta/humor: paredão dos bairros (brincadeira, sem dado)."""
from pecas import *
def estu(t,c1=(120,20,70),c2=(150,30,90)):
    im=raios(c1,c2,t,135,150); d=ImageDraw.Draw(im); d.rectangle((0,410,L,A),fill=(40,20,50)); d.rectangle((0,410,L,412),fill=AM); [d.ellipse((x-7,120+math.sin(x+t*4)*2,x+7,134+math.sin(x+t*4)*2),fill=(255,240,170) if int(t*5+x)%2 else (200,140,60)) for x in range(14,L,30)]; return im
def banco(im,x,y,b,e=1.): cola(im,b,x,y,e,0,'t'); s=novo(60,60); d=ImageDraw.Draw(s); d.rectangle((6,4,54,14),fill=AM); [d.line(z,fill=(200,150,40),width=5) for z in ((14,14,8,56),(46,14,52,56),(12,36,48,36))]; cola(im,contorno(s,2),x,y+92*e,.8*e,0,'t')
MV=lambda t,b=0,o=0: gente(t,0,(200,200,206),(240,240,246),b,o,0,aces=('oculos',),longo=True)
CB=lambda t,b=2,o=1: gente(t,1,(180,60,160),(40,40,60),b,o,.4,aces=('fone',))
CE=lambda t,b=1,o=2: gente(t,2,(62,38,32),(90,120,180),b,o,.8,aces=('bigode',))
ZS=lambda t,b=2,o=1: gente(t,3,(40,26,26),(60,160,90),b,o,1.2,aces=('chapeu',))
def x1(t):
    im=estu(t); s=novo(130,90); d=ImageDraw.Draw(s); d.ellipse((6,10,124,80),fill=BR); d.ellipse((38,16,92,74),fill=AZ); d.ellipse((52,30,78,60),fill=PT); d.ellipse((56,32,66,42),fill=BR); cola(im,contorno(s,2),135,226,1.3+math.sin(t*4)*.04); placa(im,'PAREDÃO!',135,312,t-1.9,AM,PT,38,-4); [fig(im,f(t),x,374,t*2,k) for k,(f,x) in enumerate(((MV,38),(CB,102),(CE,168),(ZS,232)))]; return im
def acus(t,n,f,b1,q,c): im=estu(t,*c); placa(im,n,135,160,t-.3,BR,PT,25,-2); grande(im,f(t),135,196,1.15); placa(im,b1,135,400,t-q,VM,BR,21,-3); return im
def x2(t):
    im=estu(t,(110,80,130),(130,96,150)); placa(im,'MOINHOS DE VENTO',135,156,t-1.0,BR,PT,23,-2); grande(im,MV(t,2 if t<3 else 0),84,196,1.1); s=novo(80,80); d=ImageDraw.Draw(s); d.rectangle((14,28,54,66),fill=BR); d.arc((46,34,72,58),270,90,fill=BR,width=5); d.rectangle((16,30,52,38),fill=(110,66,44)); d.ellipse((6,64,62,74),fill=(220,220,230)); cola(im,contorno(s,2),200,262,1.3); placa(im,'R$ 89,90',206,206,t-3.0,VM,BR,22,5); placa(im,'UM CAFEZINHO',135,398,t-3.4,AM,PT,23,-3); return im
def x3(t):
    im=estu(t,(40,20,90),(60,30,120)); placa(im,'CIDADE BAIXA',135,156,t-.5,BR,PT,26,-2); cola(im,som_(t),56,322,1.0,0,'b'); cola(im,som_(t+.2),214,322,1.0,0,'b'); grande(im,CB(t,2,1),135,196,1.1); [nota(im,30+k*52,216-((t*40+k*13)%36),[VM,AM,VD,CI,BR][k]) for k in range(5)]; placa(im,'03:47 E TUM TUM',135,398,t-2.4,AM,PT,21,-3); return im
def x4(t):
    im=estu(t,(60,70,100),(74,86,120)); placa(im,'CENTRO',135,156,t-.4,BR,PT,30,-2); [cola(im,carro([AM,VM,AZ][k],'',0),40+k*94,326+int(math.sin(t*20+k)),.85,anc='b') for k in range(3)]; grande(im,CE(t,1,2),135,176,.95); placa(im,'SAÍDA: 2028',135,398,t-3.0,(40,140,80),BR,26,-3); return im
def x5(t):
    im=estu(t,(20,90,70),(28,112,86)); placa(im,'ZONA SUL',135,156,t-.6,BR,PT,30,-2); grande(im,ZS(t,2,1),135,186,1.2); placa(im,'"É PERTINHO"',62,272,t-1.8,AM,PT,17,5) if t>1.8 else None; placa(im,'45 KM',208,300,t-3.2,VM,BR,30,-5) if t>3.2 else None; placa(im,'NUNCA É!',135,400,t-3.8,AM,PT,27,-3); return im
def x6(t):
    im=estu(t); s=novo(190,120); d=ImageDraw.Draw(s); d.rectangle((4,14,186,116),fill=BR); d.polygon([(4,14),(186,14),(95,72)],fill=(226,220,206)); d.line((4,14,95,72,186,14),fill=PT,width=3); d.ellipse((80,52,110,82),fill=VM); cola(im,contorno(s,2),135,236,1.15+math.sin(t*5)*.03,math.sin(t*7)*3); placa(im,'EMPATE!',135,304,t-2.4,AM,PT,42,-5); [fig(im,f(t,1,2),x,374,t*4,k) for k,(f,x) in enumerate(((MV,38),(CB,102),(CE,168),(ZS,232)))]; return im
def x7(t):
    im=estu(t); [placa(im,n,135,172+k*40,t-.2-k*.35,c,BR,22,(-1)**k*2) for k,(n,c) in enumerate((('MOINHOS',(130,96,150)),('CIDADE BAIXA',(80,50,160)),('CENTRO',(74,96,150)),('ZONA SUL',(40,140,80))))]; [fig(im,f(t,1,2),x,374,t*3,k) for k,(f,x) in enumerate(((MV,38),(CB,102),(CE,168),(ZS,232)))]; return im
NARRA=('festa',[(x1,'QUAL BAIRRO','SAI DA CASA?','*Atenção, Porto Alegre: é noite de *paredão! Um *bairro vai sair da casa.'),(x2,'PRIMEIRO','EMPAREDADO','Primeiro banquinho: *Moinhos de *Vento. Acusação: *cafezinho a preço de *rodízio!'),(x3,'SEGUNDO','EMPAREDADO','Segundo: *Cidade *Baixa. Acusação: não deixa *ninguém dormir!'),(x4,'TERCEIRO','EMPAREDADO','Terceiro: *Centro. Acusação: tu entra de *carro, e só sai *ano que vem.'),
(x5,'O QUARTO','EMPAREDADO','E o quarto: *Zona *Sul. Acusação: diz que é *pertinho. *Nunca é!'),(x6,'E O ELIMINADO','É...','O público votou, e o *eliminado é... Deu *empate!'),(x7,'QUEM SAI?','TU DECIDE','Quem *decide é tu. Qual bairro *sai? *Comenta!')])
