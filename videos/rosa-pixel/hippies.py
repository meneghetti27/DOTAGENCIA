"""Anos 70: hippies e surfistas descobrem o Rosa (NSC)."""
from rosa import *
def hs(im,t,b=2,o=1,y=376,br=0): [fig(im,HIP(t,k,b,o,br),(44,135,226)[k],y,t,k) for k in range(3)]
def x1(t):
    im=raios((240,150,60),(250,180,90),t); cola(im,fusca((240,200,70),t),135,320+int(abs(math.sin(t*9))*-4),1.35,math.sin(t*6),'b'); placa(im,'ANOS 70',135,140,t-.1,RO2,BR,30,-4); hs(im,t); return im
def x2(t):
    im=tarde(t); placa(im,'UAAAU!',74,150,t-1.0,AM,PT,28,-5); hs(im,t,1,2); return im
def x3(t):
    im=dia(t,300); d=ImageDraw.Draw(im); d.polygon([(0,300),(0,240),(80,200),(170,250),(272,214),(272,300)],fill=(60,150,84)); roca(im,300); 
    for k,(s,x,y,i) in enumerate((('PRÉDIO',70,146,.1),('RUA CHEIA',182,176,1.0),('NINGUÉM',86,214,2.0))): placa(im,s if k==2 else 'SEM '+s,x,y,t-i,[VM,VM,AM][k],PT if k==2 else BR,18,(-1)**k*3)
    fig(im,gente(t,1,(40,26,26),(90,130,190),1,1,0,aces=('chapeu',)),60,384,t); fig(im,DOR(t,2,1),200,384,t,1); return im
def x4(t):
    im=dia(t,300); roca(im,300); cola(im,prancha(),226,262,1.15,8) if t>2.6 else 0
    if t>2.6: cola(im,HIP(t,1,2,1,1),170,336,1.15,0,'b'); placa(im,'E AÍ, BICHO!',90,160,t-3.0,AM,PT,20,-4)
    fig(im,DOR(t,0,2 if t>2.6 else 0),70,384,t); return im
def x5(t):
    im=baia(t); cola(im,casa((250,230,200),(210,90,80),1),190,332,1.3,0,'b'); cola(im,DOR(t,2,1,1),96,332,.95,0,'b'); placa(im,'ESPALHA!',90,150,t-3.0,AM,PT,24,-4); hs(im,t,2,1,382,1); return im
def x6(t):
    im=baia(t); n=int(min(1,t/1.8)*15000); placa(im,f'{n:,}'.replace(',','.'),135,150,t,AM,PT,38,-3); placa(im,'POR DIA',135,206,t-1.6,VM,BR,22,3); [cola(im,[TU,MI,JO,SOG][(k*3+j)%4](t,2,1,(k+j)%2),12+k*30+j*14,(288,408,450)[j]+int(abs(math.sin(t*6+k+j))*-4),.6,0,'c') for j in range(3) for k in range(9)]; return im
def x7(t):
    im=raios(RO1,RO2,t); placa(im,'CULPADOS!',135,160,t-1.2,VM,BR,32,-4); d=ImageDraw.Draw(im); [cola(im,prancha(110,c,f),x,256,1,r) for x,c,f,r in ((60,BR,RO1,-10),(135,AM,VM,0),(210,CI,AZ,10))]; hs(im,t,2,1,376,1); return im
NARRA=('festa',[(x1,'OS HIPPIES','ACHARAM O ROSA','*Anos *setenta. Uma turma de *cabeludos sai atrás de *onda,'),(x2,'ESCONDIDA','ATRÁS DO MORRO','e encontra uma baía *escondida atrás do *morro.'),(x3,'SEM','NADA','Sem *prédio, sem rua *cheia, quase sem *ninguém! Só uns *agricultores, cuidando da *roça.'),(x4,'IMAGINA','A CENA','Agora imagina a cena: tu tá lá, plantando *mandioca, e aparece um *hippie com uma *prancha!'),(x5,'A NOTÍCIA','CORREU','Um dono de terra resolveu *receber essa gente em *casa. E a notícia *correu!'),(x6,'E HOJE,','NO VERÃO...','Hoje, no verão, passam de *15 *mil pessoas por *dia.'),(x7,'A CULPA','É DELES!','A *culpa é de quem? Dos *cabeludos!')])
