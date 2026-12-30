"""Como voltar da festa da virada no Rosa."""
from rosa import *
def lant(): s=novo(110,50); d=ImageDraw.Draw(s); d.rectangle((8,16,66,34),fill=VM); d.polygon([(66,16),(88,6),(88,44),(66,34)],fill=(220,60,60)); d.rectangle((88,6,94,44),fill=AM); d.rectangle((36,11,48,16),fill=PT); return contorno(s,2)
def tenis(c=AZ): s=novo(110,60); d=ImageDraw.Draw(s); d.polygon([(10,12),(42,8),(56,26),(96,34),(102,48),(10,48)],fill=c); d.rectangle((8,46,104,54),fill=BR); [d.line((44+k*7,16+k*6,56+k*7,14+k*6),fill=BR,width=3) for k in range(3)]; d.rectangle((8,52,60,54),fill=(140,96,60)); return contorno(s,2)
def x1(t): im=baia(t,1); fogos(im,t,[(60,150,40),(206,150,44)]); placa(im,'E A VOLTA?',135,266,t-2.0,VM,BR,32,-4); trio(im,t,1,2); return im
def x2(t):
    im=noite(t,300); asfalto(im,300,t,0,A-300); cola(im,onibus(t,(120,126,150),'?'),135,300,.9,0,'b'); xis(im,135,236,t-2.4,46); placa(im,'NÃO ACHAMOS',135,150,t-3.,AM,PT,24,-3); fig(im,TU(t,0,2),60,376,t); fig(im,MI(t,1,1),210,376,t,1); return im
def n_(im,k,t,c=VM): placa(im,str(k),40,150,t+1,c,BR,40,-6)
def x3(t): im=noite(t,300); asfalto(im,300,t,60,A-300); n_(im,1,t); cola(im,carro(AM,'',t),135,306+int(math.sin(t*20)*.7),1.25,0,'b'); placa(im,'TÁXI',135,186,t-.3,BR,PT,24,2); placa(im,'JÁ COMBINADO',166,142,t-1.1,VD,BR,18,3); fig(im,MI(t,2,1,1),80,376,t); fig(im,JO(t,2,1),190,376,t,1); return im
def x4(t):
    im=morro(t); n_(im,2,t); sol(im,214,150,t,22); [fig(im,g(t,2,1),x,y,t*3,k) for k,(g,x,y) in enumerate(((TU,70,384),(MI,150,380),(JO,228,376)))]; placa(im,'DE DIA!',130,176,t-.5,AM,PT,28,4); placa(im,'OLHA A SUBIDA',160,230,t-1.7,VM,BR,18,-3); return im
def x5(t):
    im=morro(t,1); n_(im,3,t); a=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(a).polygon([(136,178),(272,130),(272,250),(136,196)],fill=(255,240,150,110)); im=Image.alpha_composite(im.convert('RGBA'),a).convert('RGB') if t>.4 else im; cola(im,lant(),96,190,pop(t-.2) if t>.2 else .01); cola(im,tenis(),180,270,pop(t-1.2)*1.1 if t>1.2 else .01,-4); trio(im,t,2,1); return im
def x6(t):
    im=baia(t,1); n_(im,4,t); s=novo(70,90); d=ImageDraw.Draw(s); d.ellipse((6,4,64,62),fill=VM); d.polygon([(12,46),(58,46),(35,86)],fill=VM); d.ellipse((23,20,47,44),fill=BR); cola(im,contorno(s,2),110,220+int(abs(math.sin(t*4))*-8),1.1); placa(im,'É AQUI!',124,292,t-.5,AM,PT,24,-3); cola(im,wifi((150,156,176)),214,186); xis(im,214,190,t-1.8,28); trio(im,t,2,1,br=1); return im
def x7(t):
    im=noite(t,300); asfalto(im,300,t,0,A-300); cola(im,onibus(t,(150,80,170),'TRANSFER'),135,304,1,0,'b'); placa(im,'POSTO RODOIL',135,138,t-1.6,PLV,BR,24,-3); placa(im,'19H ÀS 22H',135,186,t-2.9,AM,PT,26,3); fig(im,TU(t,2,1,1),70,376,t); fig(im,JO(t,2,1),200,376,t,1); return im
def x8(t):
    im=degrade([(60,50,120),(200,100,140),(255,180,120)],0,300); asfalto(im,300,t,70,A-300); cola(im,onibus(t,(150,80,170),'VOLTA'),135,304+int(math.sin(t*20)*.7),1,0,'b'); placa(im,'3H ÀS 6H30',135,176,t-.5,AM,PT,32,-3); fig(im,boneco(0,(62,38,32),VM,0,1,True),70,376,t*.3); fig(im,boneco(2,(196,150,80),VD,3,1,True),200,376,t*.3,1); return im
def x9(t): im=raios((130,30,40),(160,40,50),t,135,210); cola(im,carro(AZ,'',t),135,250,1.2); xis(im,135,216,t-.8,54); placa(im,'BEBEU? NÃO!',135,146,t-.3,AM,PT,26,-3); trio(im,t,0,1); return im
NARRA=('festa',[(x1,'VIRADA NO ROSA','E PRA VOLTAR?','Vai passar a *virada no *Rosa? Então pensa agora em como tu vai *voltar da festa!'),
(x2,'ÔNIBUS','DE MADRUGADA?','A gente procurou, e *não *achou nenhum transporte *público especial pra madrugada.'),
(x3,'COMBINA','A VOLTA ANTES','Então faz assim. *Um: combina a volta *antes, com *táxi ou *motorista.'),(x4,'FAZ O CAMINHO','DE DIA','*Dois: faz o caminho de *dia, pra conhecer as *subidas.'),
(x5,'LANTERNA','E TÊNIS','*Três: leva *lanterna, e um *tênis pro barro.'),(x6,'PONTO','DE ENCONTRO','*Quatro: marca um *ponto de *encontro, porque o sinal pode *cair.'),
(x7,'VAI NA','TANTRAROSA?','Vai na *Tantrarosa? Tem *transfer *pago, saindo do Posto *Rodoil, das *7 às *10 da noite.'),(x8,'E A VOLTA','DO TRANSFER','E a *volta é das *3 às *6h30.=3'),(x9,'BEBEU?','NÃO DIRIGE','E se *bebeu, não *dirige!')])
