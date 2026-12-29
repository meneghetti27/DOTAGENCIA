"""Humor: 5 tipos de gaúcho na praia (sem dado)."""
from praia import *
def x1(t):
    im=praia(t); cola(im,gsol(),210,330,1.2,8,'b'); placa(im,'5',96,206,t-.1,AM,PT,90,-4)
    for k,x in enumerate((40,104,168,232)): fig(im,gente(t,k,[(62,38,32),(30,22,24),(200,150,60),(110,60,40)][k],[VM,VD,(238,176,52),AZ][k],2,1,k*.4,aces=[('oculos',),('boina','lenco'),('chapeu','bigode'),()][k],braco=int(t*4+k)%2,longo=k==3),x,378,t*2,k)
    return im
def x2(t):
    im=praia(t); num(im,1,t); cola(im,gazebo(),150,336,1.25*max(.01,pop(t-2.2)),0,'b'); cola(im,churras(t),52,350,1.1*max(.01,pop(t-1.4)),0,'b')
    if t>3.0: cola(im,sofa(),160,340+0,1.1*pop(t-3.0),0,'b'); placa(im,'ATÉ O SOFÁ!',178,172,t-3.2,AM,PT,22,-4)
    fig(im,gente(t,0,(62,38,32),VM,2,1,aces=('chapeu','bigode'),braco=1),64,380,t*2); placa(im,'A CASA INTEIRA',178,404,t-.9,BR,PT,18,3); return im
def x3(t):
    im=praia(t,196,420); num(im,2,t); b=boneco(0,(62,38,32),BR,1,1,pisc(t),('chapeu','lenco','bigode'),pernas=True); d=ImageDraw.Draw(b); [d.rectangle(r,fill=(120,70,50)) for r in ((14,106,37,124),(38,106,61,124))]; y=230+math.sin(t*2)*4; cola(im,b,135,y,1.0,0,'t')
    im2=im; d=ImageDraw.Draw(im2); [d.ellipse((x+math.sin(t*2)*6,322+math.sin(x+t*3)*3,x+34+math.sin(t*2)*6,346),fill=BR) for x in range(60,200,26)]; d.rectangle((58,334,216,372),fill=(60,130,206)); placa(im2,'BOMBACHA MOLHADA',150,176,t-1.6,AM,PT,18,-3); s=querochero(t); cola(im2,s,46,404,.9); placa(im2,'BAH...',98,390,t-2.4,BR,PT,18,4); return im2
def x4(t):
    q=t>2.4; im=praia(t); sol(im,220,166,t,22); num(im,3,t); cola(im,gsol(AZ,BR),226,350,.9,6,'b')
    if not q: 
        s=novo(150,30); d=ImageDraw.Draw(s); [d.rectangle((4+k*18,6,21+k*18,24),fill=[VM,BR][k%2]) for k in range(8)]; cola(im,contorno(s,2),120,424,1.2); cola(im,boneco(0,(62,38,32),(255,150,60),0,1,True),120,404,1,90); [cola(im,txt('Z',16+k*6,BR),176+((t*.6+k/3)%1)*24,380-((t*.6+k/3)%1)*50) for k in range(3)]; placa(im,'SÓ 5 MINUTINHOS',120,290,t-.9,BR,PT,18,3)
    else: grande(im,camarao(t),130,250+0,1.55); placa(im,'CAMARÃO!',150,190,t-2.5,VM,BR,32,-4)
    return im
def x5(t):
    im=praia(t); num(im,4,t); cola(im,som_(t),62,350,1.5,0,'b'); [nota(im,40+k*52+math.sin(t*4+k)*6,190+k%2*26-((t*30+k*9)%24),[VM,AM,VD,CI][k]) for k in range(1,4)]; fig(im,gente(t,0,(210,210,216),(230,90,150),2,1,aces=('oculos',),longo=True,braco=int(t*4)%2),148,372,t*3); fig(im,gente(t,2,(62,38,32),AZ,0,0,.5),230,384,t,1,.9); placa(im,'TUM TUM TUM',176,150,t-1.0,AM,PT,20,-4); placa(im,'SOCORRO',216,290,t-2.6,BR,PT,17,4); return im
def x6(t):
    im=praia(t); num(im,5,t); placa(im,'ÁGUA FRIA!',164,160,t-1.2,CI,PT,21,-3); placa(im,'MUITO VENTO!',94,212,t-2.2,BR,PT,21,4); placa(im,'ATÉ AMANHÃ!',176,264,t-3.6,AM,PT,23,-4); b=gente(t,1,(30,22,24),VD,2 if t>3.6 else 0,1,olhar=(-3,-2),aces=('bigode',),braco=1 if t>3.6 else 0); grande(im,b,135,296+80,1.0); cola(im,gsol(AM,VM),40,420,.8,-6,'b'); return im
def x7(t):
    im=praia(t); cola(im,gsol(VD,BR),135,344,.8,math.sin(t*3)*4,'b'); placa(im,'QUAL É O TEU?',135,170,t-.1,AM,PT,28,-3)
    for k,(p,x) in enumerate(zip(GAU(t,2,1),(40,135,231))): fig(im,p,x,378,t*2.4,k*2)
    return im
NARRA=('festa',[(x1,'TIPOS DE GAÚCHO','NA PRAIA','*Cinco tipos de *gaúcho na *praia!'),(x2,'O QUE LEVA','A CASA INTEIRA','*Um: o que leva a casa *inteira. *Churrasqueira, *gazebo, e até o *sofá!'),(x3,'O DA','BOMBACHA','*Dois: o que não tira a *bombacha. Nem pra entrar no *mar!'),
(x4,'O QUE DORMIU','NO SOL','*Três: o que *dormiu no *sol. Chegou gente, voltou *camarão.'),(x5,'A TIA DA','CAIXA DE SOM','*Quatro: a tia da *caixa de *som. A praia *inteira escuta a playlist dela!'),(x6,'O QUE SÓ','RECLAMA','*Cinco: o que só *reclama. A água tá *fria, o *vento tá forte, e amanhã ele *volta!'),(x7,'MARCA AÍ','QUEM É QUEM!','*Marca aí *quem é *quem!')])
