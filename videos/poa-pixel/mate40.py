"""Humor: 40 graus e o gaúcho no mate quente (sem dado)."""
from praia import *
from poa2050 import cuia
def forno(t): im=degrade([(250,140,60),(255,214,120)],0,310); sol(im,214,170,t,30); cidade(im,300,t,((220,130,90),(200,110,90),(230,160,100))); return calcada(im,300)
def termo(im,x,y,t,e=1.): s=novo(50,130); d=ImageDraw.Draw(s); d.rounded_rectangle((14,4,36,96),11,fill=BR); d.ellipse((4,84,46,126),fill=VM); h=int(ease(t,.3,1.6)*76); d.rectangle((20,88-h,30,96),fill=VM); [d.rectangle((30,q,36,q+1),fill=PT) for q in range(16,84,10)]; cola(im,contorno(s,2),x+int(math.sin(t*24)*2),y,e)
def tur(t,b=0,o=1,br=0,**k): return gente(t,0,(220,180,90),(250,130,160),b,o,.5,braco=br,aces=k.pop('aces',('oculos',)),**k)
def gau(t,b=1,o=1,br=0,**k): return gente(t,1,(30,22,24),VD,b,o,0,braco=br,aces=('boina','lenco','cuia'),**k)
def suor(im,x,y,t,n=5): d=ImageDraw.Draw(im); [d.rectangle((x+k*13,y+((t*1.1+k/n)%1)*60,x+3+k*13,y+6+((t*1.1+k/n)%1)*60),fill=CI) for k in range(n)]
def vapor(im,x,y,t): d=ImageDraw.Draw(im); [d.ellipse((x+math.sin(q*7+k)*6-3-q*6,y-q*50-3-q*6,x+math.sin(q*7+k)*6+3+q*6,y-q*50+3+q*6),fill=(240,240,248)) for k in range(3) for q in [(t*.6+k/3)%1]]
def x1(t):
    im=forno(t); termo(im,56,226,t,1.1); placa(im,'40 GRAUS',165,226,t-.8,VM,BR,34,-4); d=ImageDraw.Draw(im); a=ease(t,1.4,4)
    d.ellipse((60,410,210,452),fill=(60,56,76)); [d.ellipse((90+k*30-a*8,430,104+k*30+a*8,440+a*14),fill=(60,56,76)) for k in range(4)]; fig(im,tur(t,0,2),135,366,t); suor(im,108,390,t); return im
def garra(c,txt_): s=novo(60,100); d=ImageDraw.Draw(s); d.rounded_rectangle((12,26,48,94),8,fill=c); d.rectangle((20,8,40,28),fill=(210,214,226)); d.fontmode='1'; d.text((30-F(13).getlength(txt_)/2,52),txt_,font=F(13),fill=PT); return contorno(s,2)
def x2(t):
    im=raios((110,190,240),(130,206,250),t); grande(im,tur(t,0,2,1),104,206,1.6); cola(im,garra((190,236,255),'GELO'),216,268,1.4,math.sin(t*5)*5); suor(im,70,230,t); placa(im,'GELADA!',160,168,t-1.0,CI,PT,26,-4); return im
def x3(t):
    im=raios((230,110,60),(244,130,76),t); grande(im,gau(t,2,1,1),104,206,1.6); cola(im,garra((240,90,70),'FOGO'),216,268,1.4,math.sin(t*5)*4); vapor(im,216,204,t); placa(im,'QUENTE!',160,168,t-.9,VM,BR,28,4); return im
def x4(t):
    im=forno(t); grande(im,gau(t,2 if t>2.4 else 1,0 if t>2.4 else 1),135,230,1.7); vapor(im,176,330,t); suor(im,90,250,t,4); placa(im,'BAH...',70,180,t-2.4,BR,PT,28,5); placa(im,'QUE DELÍCIA!',178,404,t-3.0,AM,PT,22,-3); return im
def x5(t):
    im=forno(t); fig(im,tur(t,1 if t<2.6 else 0,2,olhar=(3,0)),76,368,t*2); fig(im,gau(t,2 if t>2.8 else 0,1,olhar=(-3,0)),200,368,t); suor(im,56,392,t); suor(im,184,392,t+.3,4); vapor(im,226,400,t); placa(im,'E O CALOR?!',88,214,t-.9,BR,PT,21,4); placa(im,'TÔ, UÉ!',200,262,t-2.7,AM,PT,24,-4); return im
def x6(t):
    im=raios((230,80,50),(246,104,66),t); b=gente(t,0,(220,180,90),(250,130,160),1 if t<3.3 else 2,2,0,aces=('cuia',)); a=np.array(b)
    if 1.2<t<3.4: m=(a[...,:3]==np.array(PELE[0][0])).all(2); a[m,:3]=(240,84,70)
    grande(im,Image.fromarray(a),135+int(math.sin(t*30)*2*(1.2<t<3.4)),226,1.7); suor(im,84,240,t,8)
    if 1.2<t<3.4: [cola(im,txt('*',30,AM),60+k*150,230-((t*50+k*20)%50)) for k in range(2)]
    placa(im,'AI AI AI!',74,176,t-1.3,VM,BR,24,5); placa(im,'MAIS UM!',184,404,t-3.4,AM,PT,26,-4); return im
def x7(t):
    im=forno(t); fig(im,tur(t,2,1,1,),0,0) if False else None; fig(im,gente(t,0,(220,180,90),VM,2,1,.5,braco=1,aces=('boina','lenco','cuia')),84,368,t*2); fig(im,gau(t,2,1,1),196,368,t*2,1); placa(im,'TCHÊ!',84,236,t-.5,VM,BR,30,5); return im
def x8(t):
    im=raios((66,40,120),(84,54,146),t); a=novo(L,A); d=ImageDraw.Draw(im); s=cuia(); cola(im,s,72,300,2.1,math.sin(t*4)*5); vapor(im,66,236,t); g=novo(60,80); e=ImageDraw.Draw(g); e.polygon([(8,8),(52,8),(46,74),(14,74)],fill=(180,230,190)); e.rectangle((14,24,46,34),fill=BR); e.rectangle((20,44,32,56),fill=(230,248,255)); e.line((36,40,48,0),fill=(220,226,240),width=3); cola(im,contorno(g,2),200,300,1.5,-math.sin(t*4)*5); placa(im,'MATE',68,196,t-.4,VM,BR,28,5); placa(im,'TERERÊ',200,196,t-1.6,VD,BR,26,-5); placa(im,'X',135,300,t-.9,AM,PT,30,0); return im
NARRA=('festa',[(x1,'PORTO ALEGRE,','40 GRAUS','*Porto *Alegre, *40 *graus. O asfalto tá *derretendo.'),(x2,'O TURISTA','QUER GELO','O *turista pede água *gelada.'),(x3,'O GAÚCHO','QUER FOGO','O *gaúcho pede água *quente!'),(x4,'E AINDA','ELOGIA','Ele enche a *cuia, toma um gole, e diz: *bah, que *delícia.'),
(x5,'O TURISTA','NÃO ENTENDE','O turista não *entende. Moço, tu não tá com *calor? *Tô, *ué! Por isso que eu tô tomando *mate.'),(x6,'AÍ ELE','PROVA...','Aí o turista *prova. *Queima a língua, *sua até a alma, e pede *mais *um!'),(x7,'PRONTO,','VIROU GAÚCHO','Pronto: já tá falando *tchê.'),(x8,'MATE OU','TERERÊ?','E tu: *mate quente no *verão, ou só *tererê?')])
