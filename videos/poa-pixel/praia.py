"""Peças de praia e verão para os reels: areia, mar, guarda-sol, mosquito, cooler, caixa de som."""
from kit import *
from bairros import noite
AR,AR2=(240,212,156),(222,190,132); MA,MA2=((60,130,206),(130,190,236)),((150,106,70),(196,152,110))
def praia(t,y=236,y2=316,mar=MA,ceu=None):
    im=ceu or dia(t,y); agua(im,y,t,mar[0],mar[1],y2); d=ImageDraw.Draw(im); o=math.sin(t*1.6)*5
    for x in range(-12,L+12,22): d.ellipse((x,y2-9+o+math.sin(x+t*2)*2,x+28,y2+9+o),fill=BR)
    d.rectangle((0,y2+o,L,A),fill=AR); a=np.array(im); m=(YY>y2+10)&(BT>.86); a[m]=AR2; return Image.fromarray(a)
def gsol(c=VM,c2=BR,e=1.):
    s=novo(130,170); d=ImageDraw.Draw(s); d.rectangle((62,30,67,166),fill=(230,230,238)); d.pieslice((4,6,125,110),180,360,fill=c)
    for k in (1,3): d.polygon([(4+k*24.2,57),(28+k*24.2,57),(65,7)],fill=c2)
    d.rectangle((62,2,67,8),fill=c2); return contorno(s,2)
def gazebo():
    s=novo(150,130); d=ImageDraw.Draw(s); d.polygon([(4,40),(75,4),(146,40)],fill=(40,130,210)); d.rectangle((4,40,146,50),fill=(30,100,170)); [d.rectangle((x,50,x+5,126),fill=(220,224,236)) for x in (10,135)]; return contorno(s,2)
def sofa(): s=novo(110,64); d=ImageDraw.Draw(s); d.rounded_rectangle((10,6,100,44),8,fill=(170,70,90)); d.rounded_rectangle((4,24,24,56),6,fill=(140,50,72)); d.rounded_rectangle((86,24,106,56),6,fill=(140,50,72)); d.rectangle((22,36,88,54),fill=(196,96,112)); return contorno(s,2)
def churras(t):
    s=novo(70,90); d=ImageDraw.Draw(s); d.rectangle((8,40,62,58),fill=(70,70,90)); [d.line((x,58,x+q,88),fill=(70,70,90),width=4) for x,q in ((16,-6),(54,6))]; [d.rounded_rectangle((x,30,x+16,40),4,fill=(186,72,54)) for x in (10,28,46)]
    for k in range(3): q=(t*.7+k/3)%1; r=3+q*6; x=35+math.sin(q*6+k)*8; d.ellipse((x-r,26-q*20-r,x+r,26-q*20+r),fill=(226,226,236))
    return contorno(s,2)
def som_(t): 
    s=novo(70,90); d=ImageDraw.Draw(s); b=int(abs(math.sin(t*8))*4); d.rounded_rectangle((6,6,64,84),6,fill=(40,40,60)); d.ellipse((14-b//2,42-b//2,56+b//2,80+b//2),fill=(110,110,140)); d.ellipse((26,52,44,70),fill=PT); d.ellipse((24,14,46,36),fill=(110,110,140)); d.rectangle((6,6,64,9),fill=[VM,AM,CI,VD][int(t*6)%4]); return contorno(s,2)
def nota(im,x,y,c): s=novo(24,30); d=ImageDraw.Draw(s); d.ellipse((3,18,12,26),fill=c); d.rectangle((10,4,12,22),fill=c); d.rectangle((10,4,20,8),fill=c); cola(im,contorno(s,2),x,y)
def camarao(t):
    s=boneco(0,(62,38,32),(255,150,60),1,2,pisc(t)); a=np.array(s); m=(a[...,:3]==np.array(PELE[0][0])).all(2); a[m,:3]=(240,84,70); m=(a[...,:3]==np.array(PELE[0][1])).all(2); a[m,:3]=(206,60,54); return Image.fromarray(a)
def mosq(t,k=0,grav=0,chef=0,o=1):
    s=novo(100,110); d=ImageDraw.Draw(s); w=int(math.sin(t*40+k)*6); d.ellipse((4,16+w,42,40+w),fill=(196,226,246)); d.ellipse((58,16-w,96,40-w),fill=(196,226,246)); d.ellipse((30,44,70,96),fill=(104,98,124)); [d.rectangle((33,y,67,y+4),fill=(66,60,86)) for y in (60,72,84)]; d.rounded_rectangle((26,16,74,54),12,fill=(124,118,148))
    for x in (32,52): d.ellipse((x,22,x+17,40),fill=BR); q=5 if o else 2; d.rectangle((x+6,29,x+6+q,29+q),fill=PT); d.line((x,20,x+16,24) if x==32 else (x,24,x+16,20),fill=PT,width=2)
    d.polygon([(46,44),(54,44),(50,74)],fill=(220,70,80))
    for sg in (-1,1): [d.line((50+sg*18,58+j*12,50+sg*34,66+j*13),fill=PT,width=3) for j in range(3)]
    if grav: d.polygon([(44,56),(56,56),(50,62)],fill=VM); d.polygon([(47,62),(53,62),(56,84),(50,90),(44,84)],fill=VM)
    if chef: d.rectangle((24,10,76,17),fill=(40,40,56)); d.rectangle((34,0,66,11),fill=(40,40,56)); d.rectangle((34,8,66,11),fill=AM)
    return contorno(s,2)
def num(im,n,t): placa(im,str(n),34,142,t-.05,VM,BR,38,-5)
