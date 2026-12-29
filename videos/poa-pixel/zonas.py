"""Humor: Zona Norte x Zona Sul (brincadeira, sem dado)."""
from pecas import *
GN=lambda t,b=1,o=1,br=0,**k: gente(t,0,(62,38,32),VM,b,o,0,braco=br,**k); MS=lambda t,b=2,o=1,br=0,**k: gente(t,1,(30,22,24),(60,190,120),b,o,.6,braco=br,longo=True,**k)
def via(t,noi=0,v=46):
    im=noite(t,300) if noi else dia(t,300); q=int(t*v); [cola(im,predio(56,96+k%3*30,((230,150,120),(250,210,130),(150,170,220))[k%3] if not noi else ((60,56,110),(70,60,120),(50,48,100))[k%3],seed=k),(k*64-q)%460-60,304,anc='b') for k in range(7)]; asfalto(im,300,t,v,180); return im
def x1(t):
    im=degrade([(20,20,60),(50,40,110)],0,480); est(im,t,480); d=ImageDraw.Draw(im); [d.line((60+k*15,250-int(math.sin(k/10*3.14)*50),67+k*15,250-int(math.sin((k+.5)/10*3.14)*50)),fill=AM,width=3) for k in range(int(min(10,t*6)))]; 
    for x,c,n in ((50,(230,90,80),'NORTE'),(220,(60,190,120),'SUL')): d.ellipse((x-34,226,x+34,294),fill=PT); d.ellipse((x-31,229,x+31,291),fill=c); d.ellipse((x-18,240,x+4,256),fill=tuple(min(255,v+40) for v in c)); placa(im,n,x,306,t-.2,BR,PT,20,0)
    r=novo(40,40); e=ImageDraw.Draw(r); e.polygon([(4,30),(20,4),(36,30)],fill=BR); e.ellipse((14,16,26,28),fill=AZ); e.polygon([(12,30),(28,30),(20,39)],fill=(255,150,50)); p=min(1,t/3.6); cola(im,contorno(r,2),60+p*150,236-math.sin(p*3.14)*56,1.0,60); placa(im,'DISTÂNCIA: SIM',135,166,t-1.8,AM,PT,23,-3); fig(im,GN(t,1,2),70,384,t*2); fig(im,MS(t,1,2),200,384,t*2,1); return im
def x2(t): im=via(t,0,0); placa(im,'ENCONTRO!',135,180,t-1.2,VM,BR,30,-3); s=novo(50,46); d=ImageDraw.Draw(s); d.ellipse((4,4,26,26),fill=VM); d.ellipse((22,4,44,26),fill=VM); d.polygon([(5,18),(43,18),(24,42)],fill=VM); cola(im,contorno(s,2),135,256,1.5+math.sin(t*6)*.12); fig(im,GN(t,2),66,374,t*2); fig(im,MS(t,2),204,374,t*2,1); return im
def x3(t):
    im=dia(t,300); im=calcada(im,300); cola(im,casa((250,190,120)),66,306,.9,0,'b'); cola(im,carro(VM,'',0),180,336,1.1,anc='b'); [cola(im,contorno(m,2),150+k*30,250-k*0,.8) for k,m in enumerate(mala())]; placa(im,'MALA: OK',70,166,t-.5,BR,PT,18,3); placa(im,'TANQUE: OK',192,180,t-1.2,BR,PT,18,-3); placa(im,'TCHAU, MÃE!',135,216,t-1.9,AM,PT,22,-2); fig(im,GN(t,1,1,1),200,374,t*2); fig(im,gente(t,0,(200,200,206),(230,120,170),1,2,.6,braco=1,longo=True,aces=('oculos',)),66,374,t*2,1); return im
def mala():
    o=[]
    for c in ((200,80,60),(60,120,200)): s=novo(50,44); d=ImageDraw.Draw(s); d.rectangle((4,12,46,40),fill=c); d.rectangle((18,4,32,13),outline=PT,width=3); d.rectangle((4,24,46,27),fill=PT); o.append(s)
    return o
def zap(im,txts,t,y0=160):
    for k,(z,dela,q) in enumerate(txts):
        if t<q: continue
        w=int(F(18).getlength(z))+26; s=novo(w+8,44); d=ImageDraw.Draw(s); d.rounded_rectangle((4,4,w+4,38),9,fill=BR if dela else (200,250,180)); d.fontmode='1'; d.text((17,10),z,font=F(18),fill=PT); x=20+w/2 if dela else L-20-w/2; cola(im,contorno(s,2),x,y0+k*50,max(.01,pop(t-q)))
def x4(t): im=via(t); zap(im,(('já tá chegando?',1,1.7),('tô só na metade!',0,3.1)),t,174); placa(im,'CENTRO',60,270,t-.1,(40,140,80),BR,22,3); cola(im,carro(VM,'',t),170,334,1.1,anc='b'); fig(im,GN(t,0,2 if t>1.7 else 1),135,376,t*4); return im
def x5(t):
    im=via(t,1,0); lua(im,216,160); placa(im,'ZONA SUL',66,176,t-.1,(40,140,80),BR,22,3); zap(im,(('semana que vem',1,1.9),('eu vou até ti!',1,2.7)),t,214); cola(im,carro(VM,'',0),206,334,.85,anc='b'); fig(im,GN(t,0,0),66,376,t); fig(im,MS(t,2,1,1),190,376,t*2,1); return im
def x6(t):
    im=via(t,1,0); m=t>1.1
    if m: placa(im,'2 ANOS DEPOIS',135,190,t-1.3,PT,AM,26,-3); s=novo(60,54); d=ImageDraw.Draw(s); d.ellipse((4,4,30,30),fill=VM); d.ellipse((26,4,52,30),fill=VM); d.polygon([(5,20),(51,20),(28,50)],fill=VM); d.line([(28,8),(22,20),(34,28),(26,46)],fill=PT,width=4); cola(im,contorno(s,2),135,266,1.5); fig(im,GN(t,0,0),52,376,t*.4); fig(im,MS(t,0,0),218,376,t*.4,1)
    else: placa(im,'KKKKK',135,190,t-.1,AM,PT,34,-3); fig(im,GN(t,2),80,376,t*5); fig(im,MS(t,2),190,376,t*5,1)
    return im
def x7(t):
    im=degrade([(230,90,120),(250,150,160)],0,480); d=ImageDraw.Draw(im); [d.ellipse((x,y,x+4,y+4),fill=(250,180,190)) for x in range(10,L,34) for y in range(130,A,40)]; d.line((135,130,135,480),fill=BR,width=6)
    for x,f,z in ((66,GN(t,2),'NORTE'),(204,MS(t,2),'SUL')): d.rounded_rectangle((x-52,214,x+52,334),10,fill=PT); d.rectangle((x-46,222,x+46,326),fill=(170,220,250)); cola(im,f.crop((0,0,76,76)),x,326,1.15,0,'b'); placa(im,z,x,200,t-.2,BR,PT,20,0)
    placa(im,'NAMORO À DISTÂNCIA',135,160,t-1.0,AM,PT,20,-3); return im
def x8(t): im=raios((40,60,160),(54,78,186),t); placa(im,'NORTE',66,190,t-.8,VM,BR,30,5); placa(im,'SUL',206,190,t-1.4,(40,160,100),BR,34,-5); placa(im,'OU',135,250,t-1.2,AM,PT,26,0); fig(im,GN(t,1,1,1),70,374,t*3); fig(im,MS(t,1,1,1),200,374,t*3,1); return im
NARRA=('bola',[(x1,'ZONA NORTE','X ZONA SUL','*Zona *Norte e *Zona *Sul: a maior distância do *planeta!'),(x2,'O GURI SE','APAIXONOU','O guri da Zona *Norte marcou um *encontro na Zona *Sul.'),(x3,'PREPARATIVOS','PRA VIAGEM','Fez *mala, encheu o *tanque, e se despediu da *mãe.'),(x4,'NO MEIO','DO CAMINHO','Passou o Centro, e ela mandou mensagem: já tá *chegando? Tô só na *metade!'),
(x5,'CHEGOU','DE NOITE','Quando ele chegou, já era *noite. Ela disse: semana que vem, *eu vou até ti!'),(x6,'OS DOIS','RIRAM...','Os dois *riram. *Nunca *mais se viram!'),(x7,'É NAMORO','À DISTÂNCIA','Porque namoro entre *zonas, é namoro à *distância.'),(x8,'E TU:','NORTE OU SUL?','E tu: é da *Norte, ou da *Sul?')])
