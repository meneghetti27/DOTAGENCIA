"""Curiosidade: por que o mar gaúcho é chocolatão. Ceclimar/UFRGS via abcmais, Diário de Bagé, O Povo (2026)."""
from praia import *
def alga(t,k=0): s=novo(80,80); d=ImageDraw.Draw(s); d.ellipse((8,8,72,72),fill=(170,120,60)); d.ellipse((14,14,66,66),fill=(206,156,80)); [d.rectangle((x,28,x+11,42),fill=BR) or d.rectangle((x+4,33,x+9,39),fill=PT) for x in (22,46)]; d.rectangle((32,50,48,54),fill=PT); [d.line((40+math.cos(q)*34,40+math.sin(q)*34,40+math.cos(q)*39,40+math.sin(q)*39),fill=(120,80,40),width=3) for q in [j*.785+t*.5 for j in range(8)]]; return contorno(s,2)
def fundo(t,c=(40,110,170),c2=(20,50,110)):
    im=degrade([c,c2],100,420); d=ImageDraw.Draw(im); d.rectangle((0,416,L,A),fill=(190,160,110)); r=random.Random(3)
    for k in range(14): x=r.randrange(L); y=440-((t*r.randrange(20,50)+r.randrange(340))%340); d.ellipse((x-3,y-3,x+3,y+3),outline=(180,220,250))
    return im
def x1(t):
    im=praia(t,mar=MA2); fig(im,gente(t,0,(62,38,32),(255,150,60),1,2,aces=('oculos',),olhar=(3,0)),72,374,t*2); s=novo(80,100); d=ImageDraw.Draw(s); d.polygon([(8,16),(72,16),(62,94),(18,94)],fill=(220,236,250)); d.polygon([(12,30),(68,30),(61,92),(19,92)],fill=(150,96,56)); d.line((50,60,66,2),fill=VM,width=5); cola(im,contorno(s,2),200,330,1.3,math.sin(t*4)*5); placa(im,'CHOCOLATÃO',135,192,t-1.0,(120,70,40),BR,32,-4); return im
def x2(t):
    im=raios((60,150,190),(70,166,206),t); cola(im,gente(t,3,(40,26,26),VD,2,1,longo=True,braco=1),135,240,1.6,0,'t'); placa(im,'SUJEIRA?',82,178,t-.5,(120,70,40),BR,26,4); placa(im,'NÃO!',200,206,t-1.0,VD,BR,34,-6); return im
def x3(t):
    im=fundo(t); p=ease(t,.2,1.6); cola(im,alga(t),135,280+math.sin(t*3)*5,.3+p*1.9,math.sin(t*2)*6); placa(im,'ALGA',135,176,t-.7,AM,PT,32,-3); return im
def x4(t):
    im=fundo(t,(70,150,210),(30,70,150)); 
    for k in range(5): seta(im,40+k*50,420-((t*70+k*47)%230),90,CI,.9)
    [cola(im,alga(t+k,k),50+k*58,250+k%2*60+math.sin(t*3+k)*6,.8) for k in range(4)]; placa(im,'ÁGUA FRIA',84,176,t-.7,CI,PT,24,4); placa(im,'NUTRIENTES',186,396,t-1.8,AM,PT,23,-4); return im
def x5(t):
    im=fundo(t,(110,120,130),(110,80,60)); d=ImageDraw.Draw(im); 
    for k in range(6): v=(t*1.6+k/5.3)%1; d.line((L+40-v*380,150+k*12,L+100-v*380,150+k*12),fill=BR,width=2)
    for k in range(12): q=t*3+k*.52; r=24+k*8; cola(im,alga(t+k),135+math.cos(q)*r,300+math.sin(q)*r*.7,.42,q*57)
    placa(im,'VENTO!',62,196,t-.4,BR,PT,26,5); placa(im,'ONDA!',206,226,t-1.2,CI,PT,26,-5); return im
def x6(t):
    im=praia(t,210,330,mar=MA2); [cola(im,alga(t+k,k),18+k*34,300+k%3*16+math.sin(t*4+k)*4,.45) for k in range(8)]; placa(im,'ACHOCOLATADO!',135,190,t-2.0,(120,70,40),BR,26,-3); fig(im,gente(t,2,(30,22,24),VM,2,2,braco=1),135,384,t*3); return im
def x7(t):
    im=fundo(t,(120,150,130),(90,80,70)); [cola(im,peixe,(x+t*v)%340-30,y+math.sin(t*3+y)*4,e) for x,y,v,e in ((0,190,40,1),(90,240,56,.8),(180,300,34,1.2),(40,350,60,.7),(240,390,44,.9))]; [cola(im,alga(t+k),30+k*52,214+k%2*120,.45) for k in range(5)]; placa(im,'CHEIO DE VIDA',135,170,t-.8,VD,BR,26,-3); return im
_p=novo(70,44); _d=ImageDraw.Draw(_p); _d.polygon([(4,8),(22,22),(4,36)],fill=(230,120,60)); _d.ellipse((14,6,64,38),fill=(250,160,70)); _d.ellipse((48,14,56,22),fill=BR); _d.rectangle((52,17,55,20),fill=PT); peixe=contorno(_p,2)
def x8(t):
    p=ease(t,.6,2); mi=lambda a,b:tuple(int(a[i]+(b[i]-a[i])*p) for i in range(3)); im=praia(t,mar=(mi(MA2[0],(40,190,210)),mi(MA2[1],(150,236,236)))); s=novo(90,130); d=ImageDraw.Draw(s); d.polygon([(40,126),(50,126),(56,40),(48,40)],fill=MR); [d.polygon([(52,40),(52+math.cos(q)*40,40+math.sin(q)*30),(52+math.cos(q+.35)*26,40+math.sin(q+.35)*20)],fill=(40,160,80)) for q in (3.4,4.0,4.7,5.4,6.1,.3,2.6)]
    cola(im,contorno(s,2),224,338,1.15*max(.01,pop(t-2.6)),0,'b'); placa(im,'VIROU CARIBE!',135,190,t-3.2,CI,PT,28,-4); fig(im,gente(t,0,(62,38,32),(255,150,60),2,2,braco=1,aces=('oculos',)),70,378,t*3); fig(im,gente(t,3,(40,26,26),VD,2,1,.5,braco=1,longo=True),150,378,t*3,1); return im
def x9(t):
    a=np.array(praia(t,mar=MA2)); b=np.array(praia(t,mar=((40,190,210),(150,236,236)))); m=XX>135; a[m]=b[m]; im=Image.fromarray(a); d=ImageDraw.Draw(im); d.rectangle((133,100,137,A),fill=PT); fig(im,gente(t,2,(30,22,24),VM,2,1,aces=('chapeu','bigode'),braco=1),66,374,t*2); fig(im,gente(t,0,(220,180,90),(250,130,160),1,1,.5,aces=('oculos',)),204,374,t,1); placa(im,'RAIZ',66,200,t-.7,(120,70,40),BR,30,4); placa(im,'SÓ AZUL',204,200,t-1.6,CI,PT,24,-4); return im
NARRA=('festa',[(x1,'POR QUE O MAR','É CHOCOLATÃO?','Por que o mar gaúcho é *chocolatão?'),(x2,'CALMA, NÃO','É SUJEIRA!','*Calma: não é *sujeira!'),(x3,'A CULPA É','DE UMA ALGA','A *culpa é de uma *alga bem *pequenininha.'),(x4,'ELA ADORA','ÁGUA FRIA','Ela adora a água *fria, cheia de *nutriente, que vem lá do *sul.'),
(x5,'O VENTO','MEXE TUDO','Aí bate o *vento, vem a *onda, e *mexe tudo no *fundo.'),(x6,'E PRONTO:','ACHOCOLATADO!','As *algas se juntam na *beira, e pronto: *achocolatado!'),(x7,'É SINAL','DE VIDA','É *sinal de que o mar tá *cheio de *vida.'),(x8,'E SE O VENTO','ACALMA?','E quando o vento *acalma? A água *clareia, e todo mundo grita: *virou *Caribe!'),(x9,'CHOCOLATÃO','OU AZUL?','E aí: *chocolatão *raiz, ou só entra se for *azul?')])
