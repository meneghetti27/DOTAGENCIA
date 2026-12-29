"""Reel: como ir e voltar da virada no Harmonia. Dado: EPTC via Porto Alegre 24 Horas (dez/2026)."""
from kit import *
from virada import palco
def mapa(t,aberta=1):
    im=Image.new('RGB',(L,A),(120,186,120)); agua(im,0,t); d=ImageDraw.Draw(im); a=np.array(im); m=XX>66+np.sin(YY/40)*8; a[m]=(134,196,124); a[m&(BT>.85)]=(120,184,112); im=Image.fromarray(a); d=ImageDraw.Draw(im)
    pts=[(96+math.sin(y/40)*8,y) for y in range(110,372,6)]; d.line(pts,fill=PT,width=22); d.line(pts,fill=(74,76,100),width=18); p2=[(96,140),(210,150),(216,240),(210,340),(100,352)]; d.line(p2,fill=PT,width=20,joint='curve'); d.line(p2,fill=(94,96,120),width=16,joint='curve')
    for y in (136,350): x=96+math.sin(y/40)*8; d.ellipse((x-17,y-17,x+17,y+17),fill=PT); d.ellipse((x-14,y-14,x+14,y+14),fill=(74,76,100)); d.ellipse((x-7,y-7,x+7,y+7),fill=VD)
    d.rectangle((0,372,L,A),fill=(70,60,110)); d.rectangle((0,372,L,374),fill=PT); return im,pts,p2
def x1(t):
    im=palco(t,[(255,90,140),(110,240,255),(255,200,46)],None); 
    if not isinstance(im,Image.Image): im=degrade(NOITE,0,480)
    placa(im,'SALVA ESSE VÍDEO!',135,214,t-1.6,AM,PT,24,-3)
    for k,(p,x) in enumerate(zip(GAU(t,2,1),(40,135,231))): fig(im,p,x,382,t*2,k*2)
    return im
def x2(t):
    im,pts,p2=mapa(t); d=ImageDraw.Draw(im); q=ease(t,1.2,2.4); n=int(q*len(pts)); 
    if n>2: d.line(pts[4:max(6,n-4)],fill=VM,width=10)
    if t>2: 
        for k in (12,22,32): x,y=pts[k]; s=novo(50,30); e=ImageDraw.Draw(s); e.rectangle((4,8,46,20),fill=BR); [e.polygon([(z,8),(z+7,8),(z+2,20),(z-5,20)],fill=VM) for z in range(10,46,14)]; cola(im,contorno(s,2),x,y,pop(t-2-k*.01))
    placa(im,'QUINTA, 6H',196,196,t-1.9,VM,BR,24,4); placa(im,'GASÔMETRO',170,130,t-3.9,BR,PT,18,-3); placa(im,'CUIAS',160,318,t-5.4,BR,PT,18,3); fig(im,pm(t,1,1,0,0,(0,-2),1),214,376,t); return im
def x3(t):
    im,pts,p2=mapa(t); d=ImageDraw.Draw(im); d.line(pts[4:-4],fill=VM,width=8); q=ease(t,.2,2.0)*(len(p2)-1); 
    for k in range(46):
        u=k/45*(len(p2)-1)
        if u<=q: i=min(len(p2)-2,int(u)); f=u-i; x=p2[i][0]+(p2[i+1][0]-p2[i][0])*f; y=p2[i][1]+(p2[i+1][1]-p2[i][1])*f; d.rectangle((x-3,y-3,x+3,y+3),fill=AM)
    i=min(len(p2)-2,int(q)); f=q-i; cola(im,carro(AZ,'',t),p2[i][0]+(p2[i+1][0]-p2[i][0])*f,p2[i][1]+(p2[i+1][1]-p2[i][1])*f,.42); placa(im,'LOUREIRO',160,206,t-1.2,AM,PT,20,-3); placa(im,'DA SILVA',160,240,t-1.5,AM,PT,20,-3); fig(im,gente(t,2,(62,38,32),AZ,2,1,braco=1),214,376,t); return im
def ruas(t,c,nomes,t0): 
    im=degrade(NOITE,0,300); est(im,t,200); cidade(im,300,t,((70,60,120),(90,70,130),(60,70,130))); asfalto(im,300,t,0,180)
    for k,(n,y) in enumerate(nomes): placa(im,n,135,y,t-t0-k*.8,[AM,BR][k],PT,20,(-1)**k*3)
    return im
def x4(t):
    im=ruas(t,0,(('AUGUSTO DE CARVALHO',150),('EDVALDO P. PAIVA',190)),1.0); p=ease(t,0,.8); cola(im,carro(VI,'taxi',t if p<1 else 0,0),-80+p*200,452,1.25,anc='b'); fig(im,gente(t,3,(30,22,24),(230,90,140),1,1,longo=True,braco=1,olhar=(-3,-1)),232,352,t); return im
def x5(t):
    im=ruas(t,0,(('AUGUSTO DE CARVALHO',150),('LOUREIRO DA SILVA',190)),.9); cola(im,carro((60,62,84),'',0,1),100,452,1.25,anc='b'); s=novo(64,100); e=ImageDraw.Draw(s); e.rounded_rectangle((4,4,60,96),8,fill=PT); e.rectangle((9,12,55,86),fill=(160,214,170)); e.line((14,80,30,50,46,44,50,20),fill=AZ,width=3); e.ellipse((44,14,56,26),fill=VM); cola(im,s,206,276,1.1*pop(t-.2),6); fig(im,gente(t,0,(62,38,32),VD,1,1,olhar=(-2,-3)),232,352,t); return im
def x6(t):
    im=palco(t,[(110,240,255),(255,90,140),(255,200,46)],None); im=im if isinstance(im,Image.Image) else degrade(NOITE,0,480); placa(im,'ATÉ AS 3H',135,214,t-.4,VM,BR,40,-3); povo(im,t); return im
def x7(t):
    im=degrade([(30,28,80),(90,60,140),(200,110,140)],0,300); cidade(im,300,t,((70,60,120),(90,70,130))); asfalto(im,300,t,90,180); 
    for k in range(3): x=-120+ease(t,.2+k*.35,1.6+k*.35)*(255-k*22)+t*4; cola(im,onibus(t,[(40,110,200),(40,150,90),(200,60,60)][k],['NORTE','LESTE','SUL'][k]),x,352+k*48,.84,anc='b')
    placa(im,'8 EXTRAS ÀS 3H',135,160,t-.9,AM,PT,28,-3); return im
def x8(t):
    im=raios((70,50,120),(84,62,138),t,135,280); b=gente(t,0,(62,38,32),(255,150,60),1,2,olhar=(3,-1),braco=0); grande(im,b,96,210,1.6); s=novo(80,120); e=ImageDraw.Draw(s); e.rounded_rectangle((4,4,76,116),10,fill=PT); e.rectangle((10,14,70,104),fill=(40,40,60) if t>2.2 else (120,200,250)); n=max(0,int(5-t*2.4)); e.rectangle((22,46,54,72),outline=BR,width=3); e.rectangle((54,54,59,64),fill=BR); e.rectangle((26,50,26+max(1,n*5),68),fill=VM); cola(im,s,210,270,1.05,-6+int(math.sin(t*20)*2*(t<2.2)))
    placa(im,f'{n}%',208,186,t-.3,VM,BR,28,4); placa(im,'NÃÃÃO!',70,176,t-2.6,AM,PT,26,-6); return im
def x9(t):
    im=degrade(NOITE,0,480); est(im,t,260)
    for j,(x,y) in enumerate(((60,170),(210,180))):
        q=(t*.8+j/2)%1; d=ImageDraw.Draw(im)
        for m in range(16): g=m*math.pi/8; R=q*50; d.rectangle((x+math.cos(g)*R-2,y+math.sin(g)*R-2,x+math.cos(g)*R+2,y+math.sin(g)*R+2),fill=[AM,CI][j])
    placa(im,'MANDA NO GRUPO!',135,250,t-.3,AM,PT,26,-3)
    for k,(p,x) in enumerate(zip(GAU(t,2,1),(40,135,231))): fig(im,p,x,378,t*2,k*2)
    return im
NARRA=('festa',[(x1,'VAI PRA','VIRADA?','Vai pra virada no *Harmonia? *Salva esse vídeo!'),
(x2,'RUA QUE','FECHA','A *Edvaldo Pereira Paiva *fecha na *quinta, às *seis da manhã, entre a Rótula do *Gasômetro e a Rótula das *Cuias.'),
(x3,'DE CARRO,','DESVIA','De *carro, o desvio é pela *Loureiro da Silva.'),(x4,'PONTO','DE TÁXI','*Táxi? Tem ponto na *Augusto de Carvalho e na própria *Edvaldo.'),
(x5,'CARRO DE','APLICATIVO','*Aplicativo? Na *Augusto de Carvalho e na *Loureiro.'),(x6,'A FESTA VAI','ATÉ AS 3','A *festa vai até as *três.'),
(x7,'ÔNIBUS EXTRA','NA SAÍDA','E nessa hora, saem *oito *ônibus *extras, pras zonas *norte, *leste e *sul!'),
(x8,'COMBINA A','VOLTA ANTES','Só combina a *volta antes, porque a *bateria do celular sempre *morre.'),(x9,'MANDA PRA QUEM','VAI CONTIGO','*Manda pra quem vai *contigo!')])
