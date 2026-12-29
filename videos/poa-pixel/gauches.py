"""Humor: o paulista e o gauchês (gírias de uso comum)."""
from pecas import *
PAU=lambda t,b=1,o=1,br=0,**k: gente(t,0,(70,44,34),(70,80,110),b,o,.5,braco=br,**k)
GA=lambda t,b=2,o=1,br=0,**k: gente(t,1,(30,22,24),VD,b,o,0,braco=br,aces=('boina','lenco','bigode'),**k)
def ruaa(t): im=dia(t,300); cidade(im,300,t); return calcada(im,300)
def dic(im,a,b,t,q1,q2):
    s=novo(230,120); d=ImageDraw.Draw(s); d.rounded_rectangle((4,4,226,116),10,fill=(250,240,214)); d.rectangle((4,4,226,30),fill=VM); d.rectangle((112,34,116,110),fill=(206,190,150)); d.fontmode='1'; d.text((115-F(18).getlength('DICIONÁRIO')/2,6),'DICIONÁRIO',font=F(18),fill=BR); f=22 if len(a)<9 else 17; d.text((58-F(f).getlength(a)/2,58),a,font=F(f),fill=(30,120,60))
    if t>q2: f=20 if len(b)<9 else 16; d.text((170-F(f).getlength(b)/2,58),b,font=F(f),fill=PT)
    cola(im,contorno(s,2),135,238,1.08*max(.01,pop(t-q1)))
def x1(t):
    im=ruaa(t); s=novo(50,64); d=ImageDraw.Draw(s); d.rectangle((6,16,44,58),fill=(200,70,60)); d.rectangle((18,6,32,16),outline=PT,width=3); d.rectangle((6,30,44,34),fill=(150,40,40)); cola(im,contorno(s,2),42,446); fig(im,PAU(t,2 if t<2 else 1,1 if t<2 else 2),96,374,t*2); fig(im,GA(t,2,1,1),204,374,t*2,1); placa(im,'E AÍ, MEU?',84,218,t-.7,BR,PT,22,4); placa(im,'BAH, TCHÊ!',196,270,t-1.8,AM,PT,23,-4); return im
def x2(t): im=ruaa(t); placa(im,'SOBE A LOMBA',104,184,t-1.0,AM,PT,25,-3); placa(im,'E ME TRAZ UM',150,228,t-1.9,AM,PT,20,3); placa(im,'CACETINHO!',150,276,t-2.6,VM,BR,31,-4); fig(im,PAU(t,1,2 if t>2.6 else 1),66,374,t*(4 if t>2.6 else 1)); fig(im,GA(t,1),204,374,t*2,1); return im
def x3(t):
    im=raios((230,226,240),(250,248,255),t); a=np.array(PAU(t,1,2)); [a.__setitem__(((a[...,:3]==np.array(c)).all(2),slice(0,3)),v) for c,v in ((PELE[0][0],(246,244,248)),(PELE[0][1],(214,212,226)))]; grande(im,Image.fromarray(a),135,206,1.6); placa(im,'BRANCO',135,174,t-.5,BR,PT,28,-4); return im
def x4(t):
    im=raios((30,110,70),(36,128,84),t); dic(im,'LOMBA' if t<2.0 else 'CACETINHO','LADEIRA' if t<2.0 else 'PÃO FRANCÊS',t,.5,1.2 if t<2.0 else 2.8)
    if t>2.6: s=novo(90,50); d=ImageDraw.Draw(s); d.ellipse((6,8,84,44),fill=(226,160,80)); [d.line((24+k*16,14,32+k*16,34),fill=(250,214,140),width=4) for k in range(3)]; cola(im,contorno(s,2),216,170,.95,math.sin(t*5)*8)
    fig(im,PAU(t,2,1),70,376,t*2); fig(im,GA(t),200,376,t*2,1); return im
def x5(t):
    im=ruaa(t); s=novo(50,110); d=ImageDraw.Draw(s); d.rounded_rectangle((6,4,44,100),8,fill=(50,50,70)); q=int(t*2)%3; [d.ellipse((13,10+k*30,37,34+k*30),fill=c if q==k else tuple(v//3 for v in c)) for k,c in enumerate(((255,60,50),(255,210,60),(70,240,110)))]; cola(im,contorno(s,2),52,254,1.5); placa(im,'SINALEIRA',176,206,t-1.3,VD,BR,26,-3); placa(im,'= SEMÁFORO',180,262,t-2.9,BR,PT,21,3); fig(im,PAU(t,1,1),100,376,t); fig(im,GA(t),208,376,t*2,1); return im
def x6(t):
    im=raios((230,120,40),(244,140,60),t); s=novo(100,100); d=ImageDraw.Draw(s); d.ellipse((8,16,92,94),fill=(250,150,40)); d.ellipse((22,28,42,46),fill=(255,200,110)); d.polygon([(50,18),(70,2),(78,14)],fill=VD); [d.point((30+k*7%50,50+k*11%36),fill=(210,110,20)) for k in range(18)]; cola(im,contorno(s,2),135,236,1.25,math.sin(t*3)*6); placa(im,'BERGAMOTA',92,170,t-.7,VD,BR,25,4); placa(im,'= MEXERICA',182,310,t-1.8,BR,PT,23,-3); fig(im,PAU(t,2,2),70,376,t*2); fig(im,GA(t),200,376,t*2,1); return im
def x7(t):
    im=ruaa(t); sol(im,214,160,t,18); placa(im,'BAH!',62,190,t-1.8,AM,PT,30,5); placa(im,'TCHÊ!',196,214,t-2.1,VM,BR,30,-5); placa(im,'QUE TRI!',124,272,t-2.5,VD,BR,32,-3); fig(im,gente(t,0,(70,44,34),(70,80,110),2,1,.5,braco=1,aces=('boina','lenco','cuia')),80,372,t*3); fig(im,GA(t,2,1,1),198,372,t*3,1); return im
def x8(t):
    im=ruaa(t); s=novo(110,90); d=ImageDraw.Draw(s); cola(im,casa((250,210,130)),190,342,1.2,0,'b'); placa(im,'FICOU!',84,200,t-1.0,AM,PT,36,5); fig(im,gente(t,0,(70,44,34),(70,80,110),2,1,.5,braco=1,aces=('chapeu','lenco','cuia')),80,376,t*3); return im
def x9(t): im=raios((30,110,70),(36,128,84),t); [placa(im,z,x,y,t-.1-k*.18,[AM,BR,VM,CI,VD][k],BR if k in (2,4) else PT,22,(-1)**k*4) for k,(z,x,y) in enumerate((('CAPAZ!',70,176),('TRI',204,186),('GURI',74,232),('PILA',206,244),('???',135,296)))]; fig(im,PAU(t,1,2),70,376,t*3); fig(im,GA(t),200,376,t*3,1); return im
NARRA=('festa',[(x1,'O PAULISTA','E O GAUCHÊS','O *paulista chegou em *Porto *Alegre, e ninguém avisou do *idioma!'),(x2,'PRIMEIRA','LIÇÃO','Primeira lição: sobe a *lomba, e me traz um *cacetinho.'),(x3,'ELE FICOU','BRANCO','Ele ficou *branco!'),(x4,'CALMA,','EU TRADUZO','Calma: *lomba é *ladeira, e *cacetinho é pão *francês.'),(x5,'SEGUNDA','LIÇÃO','Segunda: dobra ali na *sinaleira. Sinaleira é o *semáforo!'),
(x6,'TERCEIRA','LIÇÃO','Terceira: quer uma *bergamota? É *mexerica, vivente!'),(x7,'NO FIM','DO DIA...','No fim do dia, ele já tava falando: *bah, *tchê, que *tri!'),(x8,'RESULTADO?','FICOU!','Resultado: *nunca mais foi embora.'),(x9,'QUAL PALAVRA','FALTOU?','Qual palavra *faltou? *Ensina aí!')])
