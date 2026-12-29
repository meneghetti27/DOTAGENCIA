"""Ficção/humor: Porto Alegre na virada de 2050."""
from kit import *
from lacador import est_
FN=((60,90,170),(90,70,170),(40,120,160))
def fut(t,y=480): im=degrade([(24,16,70),(90,40,140),(230,80,160),(120,220,240)],0,y); est(im,t,160); return im
def voa(cor,t): 
    s=novo(140,80); d=ImageDraw.Draw(s); d.polygon([(34,34),(50,14),(92,14),(108,34)],fill=(150,230,255)); d.rounded_rectangle((6,32,134,56),10,fill=cor); d.rectangle((14,50,126,56),fill=esc_(cor,.7)); [d.polygon([(x,57),(x+20,57),(x+10,66+int(t*20+x)%8)],fill=CI) for x in (22,96)]; d.rectangle((126,38,134,45),fill=(255,240,150)); d.rectangle((6,38,11,45),fill=(255,80,70)); return contorno(s,2)
def predios(im,y,t):
    r=random.Random(9); x=0
    while x<L+10:
        w=r.randrange(34,52); h=r.randrange(90,170); s=predio(w,h,FN[r.randrange(3)],luz=(110,240,255),porta=False,seed=x); cola(im,s,x+w//2,y+4,anc='b'); d=ImageDraw.Draw(im); d.line((x+w//2,y-h-4,x+w//2,y-h-18),fill=PT,width=2); d.ellipse((x+w//2-3,y-h-22,x+w//2+3,y-h-16),fill=VM if int(t*3+x)%2 else (90,20,40)); x+=w
def x1(t):
    im=fut(t); predios(im,350,t); d=ImageDraw.Draw(im); d.rectangle((0,350,L,A),fill=(40,36,90)); d.rectangle((0,350,L,353),fill=CI); cola(im,txt('2050',84,CI),135,186,pop(t-.1)); x=(t*120)%380-60; cola(im,voa(AM,t),x,262,.7)
    for k,x in enumerate((50,135,220)): b=gente(t,k,(30,22,24),[(150,90,200),(60,200,190),(230,80,150)][k],2,1,k*.4,braco=int(t*4+k)%2); d=ImageDraw.Draw(b); d.rectangle((18,27,60,39),fill=CI); d.rectangle((18,27,60,29),fill=BR); d.rectangle((18,26,60,26),fill=PT); d.rectangle((18,40,60,40),fill=PT); fig(im,b,x,378,t*2,k)
    return im
def x2(t):
    im=Image.new('RGB',(L,A),(96,74,150)); s=fut(t); d=ImageDraw.Draw(s); predios(s,350,t); cs=[AM,VM,AZ,BR,(180,70,140),VD]
    for r,y in enumerate((150,196,242,288)):
        for k in range(4): x=((k*88+r*44+t*(9 if r%2 else -9))%352)-40; c=voa(cs[(r*2+k)%6],t); c=c if r%2 else c.transpose(Image.FLIP_LEFT_RIGHT); cola(s,c,x,y+math.sin(t*4+k+r)*2,.62)
    im.paste(s.crop((16,120,254,330)),(16,120)); d=ImageDraw.Draw(im); d.rectangle((10,114,260,336),outline=BR,width=6); d.line((135,118,135,332),fill=BR,width=5); d.rectangle((0,330,L,342),fill=BR); d.rectangle((0,342,L,344),fill=PT)
    b=gente(t,0,(62,38,32),CI,2 if t>2.6 else 1,2,olhar=(0,-4),braco=int(t>2.6)); fig(im,b,135,378,t); placa(im,'BIP BIP!',58,176,t-3.0,AM,PT,20,5); placa(im,'SAI DA FRENTE!',192,262,t-3.6,BR,PT,18,-4); return im
def robo():
    a=np.array(est_(True).convert('RGBA')).astype(float); m=a[...,3]>0; g=a[...,:3].mean(2); n=a.copy(); n[m,0]=g[m]*.95; n[m,1]=g[m]*1.15; n[m,2]=np.clip(g[m]*1.6+16,0,255); s=Image.fromarray(np.clip(n,0,255).astype('uint8')); d=ImageDraw.Draw(s); d.rectangle((37,9,56,14),fill=PT); d.rectangle((40,10,45,13),fill=VM); d.rectangle((49,10,54,13),fill=VM); d.rectangle((44,46,52,54),fill=CI); d.rectangle((46,48,50,52),fill=BR); return s
_R=robo()
def drone(im,x,y,t,e=1,carga=None):
    s=novo(90,46); d=ImageDraw.Draw(s); d.line((14,16,76,16),fill=(90,96,120),width=5); d.rounded_rectangle((30,12,60,32),6,fill=(120,128,150)); d.ellipse((41,18,49,26),fill=VM); w=22 if int(t*24)%2 else 12
    for q in (16,74): d.line((q-w//2,9,q+w//2,9),fill=BR,width=3); d.rectangle((q-1,9,q+1,16),fill=PT)
    cola(im,contorno(s,2),x,y,e)
    if carga is not None: d=ImageDraw.Draw(im); d.line((x-8,y+14,x-8,y+34),fill=PT,width=2); d.line((x+8,y+14,x+8,y+34),fill=PT,width=2); cola(im,carga,x,y+50)
def x3(t):
    im=fut(t); predios(im,350,t); d=ImageDraw.Draw(im); d.rectangle((0,350,L,A),fill=(40,36,90)); d.rectangle((0,350,L,353),fill=CI); cola(im,_R,90,372,1.6,0,'b'); p=ease(t,.9,1.5); x=214-math.sin(t*5)*(8 if p<1 else 3); y=190+math.cos(t*4)*8; drone(im,x,y,t); d=ImageDraw.Draw(im)
    if p>0: tx,ty=112+(x-112)*p,270+(y-270)*p; d.line((112,270,tx,ty),fill=AM,width=3); d.ellipse((tx-24,ty-12,tx+24,ty+16),outline=AM,width=3)
    placa(im,'BIP. TCHÊ. BIP.',190,300,t-.9,BR,PT,18,-4); placa(im,'LAÇADOR 3000',135,412,t-.3,CI,PT,24,-3); return im
def cuia(): s=novo(44,54); d=ImageDraw.Draw(s); d.ellipse((4,14,38,50),fill=(130,76,50)); d.rectangle((8,12,34,20),fill=(200,206,220)); d.rectangle((10,8,32,13),fill=(80,150,70)); d.line((26,12,36,0),fill=(220,226,240),width=3); return contorno(s,2)
_CU=cuia()
def x4(t):
    im=raios((40,110,110),(48,130,126),t,135,250); p=ease(t,0,1.5); drone(im,-40+p*175,170+math.sin(t*4)*4,t,1.1,_CU if t<2.4 else None); ps=(44,135,226)
    for k,x in enumerate(ps): fig(im,gente(t,k,[(62,38,32),(30,22,24),(200,200,206)][k],[VM,(150,90,200),AZ][k],1,1,k*.4,aces=(('boina',),(),('bigode',))[k],longo=k==1),x,372,t*1.4,k)
    if t>=2.4: q=(t-2.4)*.9%2; q=q if q<1 else 2-q; cola(im,_CU,44+q*182,446-abs(math.sin(q*6.28))*14,1.1)
    placa(im,'ENTREGA!',206,214,t-1.3,AM,PT,20,-5); placa(im,'PASSA A CUIA!',84,264,t-3.0,BR,PT,18,4); return im
def x5(t):
    im=degrade([(8,8,26),(20,18,54)],0,480); est(im,t,300); d=ImageDraw.Draw(im); d.ellipse((30,140,78,188),fill=(50,120,220)); d.ellipse((38,148,58,166),fill=(80,180,100)); d.ellipse((56,166,72,180),fill=(80,180,100)); d.ellipse((-120,250,390,700),fill=(196,196,212)); r=random.Random(4)
    for k in range(12): x,y=r.randrange(L),r.randrange(290,470); w=r.randrange(12,30); d.ellipse((x,y,x+w,y+w*.5),fill=(164,164,186))
    for x in (30,240): d.rectangle((x-16,238,x+16,242),fill=BR); d.rectangle((x-16,238,x-13,276),fill=BR); d.rectangle((x+13,238,x+16,276),fill=BR)
    for k,(x,c) in enumerate(((56,(60,160,230)),(214,VM),(135,AM))): 
        b=gente(t,k,(30,22,24),c,2 if k<2 else 1,1,k*.4,braco=int(t*4+k)%2); y=(364,364,250)[k]-int(abs(math.sin(t*1.8+k))*20); s=novo(96,130); s.paste(b,(8,12),b) if b.mode=='RGBA' else s.paste(b,(8,12)); g=Image.new('RGBA',s.size,(0,0,0,0)); e=ImageDraw.Draw(g); e.ellipse((8,8,88,86),fill=(200,236,255,60),outline=(240,250,255,255),width=2); s.alpha_composite(g); cola(im,s,x,y,1 if k<2 else .8,0,'t')
    q=(t*.5)%1; d=ImageDraw.Draw(im); x=60+q*150; y=300-math.sin(q*3.14)*120; d.ellipse((x-8,y-8,x+8,y+8),fill=PT); d.ellipse((x-6,y-6,x+6,y+6),fill=BR); placa(im,'JUIZ LADRÃO!' if False else 'FOI PÊNALTI!',204,186,t-1.8,VM,BR,20,-4); placa(im,'NÃO FOI!',84,222,t-2.4,(60,160,230),BR,20,4); return im
def x6(t):
    im=fut(t); predios(im,350,t); d=ImageDraw.Draw(im); d.rectangle((0,350,L,A),fill=(40,36,90)); d.rectangle((0,350,L,353),fill=CI); s=novo(140,120); e=ImageDraw.Draw(s); e.rounded_rectangle((20,4,120,90),14,fill=(150,40,70)); e.rectangle((8,70,132,100),fill=(190,60,90)); e.rectangle((20,4,120,10),fill=AM); e.rectangle((16,100,28,116),fill=AM); e.rectangle((112,100,124,116),fill=AM); cola(im,contorno(s,2),135,366,1.2,0,'b'); cola(im,querochero(t),135,246+math.sin(t*3)*2,1.7); s=novo(44,30); e=ImageDraw.Draw(s); e.polygon([(4,26),(2,6),(14,16),(22,3),(30,16),(42,6),(40,26)],fill=AM); cola(im,contorno(s,2),146,192+math.sin(t*3)*2,.9*pop(t-.7),0,'b')
    for k,x in enumerate((46,224)): b=gente(t,k,(30,22,24),(34,36,50),0,1,k*.4,aces=('oculos',)); fig(im,b,x,384,t*.4,k)
    placa(im,'PRESIDENTE!',70,166,t-1.1,BR,PT,20,5); return im
def x7(t):
    im=degrade([(250,170,110),(255,214,150)],0,350); predios(im,330,t); d=ImageDraw.Draw(im); d.rectangle((0,330,L,A),fill=(150,110,84)); d.rectangle((0,330,L,332),fill=PT); d.ellipse((150,372,256,410),fill=PT); d.ellipse((156,376,250,408),fill=(70,46,40))
    for x in (134,262): s=novo(34,46); e=ImageDraw.Draw(s); e.polygon([(17,4),(30,38),(4,38)],fill=(255,120,40)); e.rectangle((10,18,24,24),fill=BR); e.rectangle((2,38,32,43),fill=(230,90,30)); cola(im,contorno(s,2),x,400)
    s=novo(180,64); e=ImageDraw.Draw(s); [e.polygon([(x,4),(x+16,4),(x+2,20),(x-14,20)],fill=PT) for x in range(8,180,32)]; e.rectangle((4,20,176,60),fill=AM); e.fontmode='1'; f=F(26); m='OBRAS 2026'; e.text((90-f.getlength(m)/2,20),m,font=f,fill=PT); cola(im,contorno(s,2),150,296,1,-3 if t<3.2 else -9); n=int(ease(t,2.4,3.6)*24)
    if t>2.2: placa(im,f'{max(1,n)} ANOS',184,180,t-2.2,VM,BR,36,-4)
    placa(im,'QUASE PRONTA!',84,150 if False else 226,t-1.2,BR,PT,18,4); b=gente(t,2,(62,38,32),(230,120,40),1,0,0,braco=0); e=ImageDraw.Draw(b); e.rectangle((12,12,64,26),fill=AM); e.rectangle((8,25,68,30),fill=esc_(AM,.8)); fig(im,b,54,372,t*.3); 
    for k in range(3): q=(t*.5+k/3)%1; cola(im,txt('Z',14+k*5,BR),96+q*22,412-q*26)
    return im
def x8(t):
    im=fut(t); predios(im,350,t); d=ImageDraw.Draw(im); d.rectangle((0,350,L,A),fill=(40,36,90)); d.rectangle((0,350,L,353),fill=CI); placa(im,'O CALOR?',64,170,t-.6,VM,BR,22,5); placa(im,'O XIS?',208,186,t-1.0,AM,PT,24,-5); placa(im,'O GRENAL?',84,232,t-1.4,BR,PT,22,-3); placa(im,'COMENTA!',190,286,t-1.9,CI,PT,28,4)
    for k,(p,x) in enumerate(zip(GAU(t,2,1),(40,135,231))): fig(im,p,x,378,t*2,k*2)
    return im
NARRA=('festa',[(x1,'PORTO ALEGRE','EM 2050','Porto Alegre, virada de *2050!=4'),(x2,'TRÂNSITO','ATÉ NO CÉU!','O *guri acorda, e olha pela *janela. Tem *carro voador, e tem *engarrafamento no céu!'),
(x3,'O LAÇADOR','VIROU ROBÔ','O *Laçador virou *robô, e agora laça *drone.'),(x4,'O MATE VEM','VOANDO','O *chimarrão chega *voando, mas a *cuia ainda passa de mão em mão.'),
(x5,'O GRENAL É','NA LUA','O *Grenal é na *Lua, e ainda reclamam do *juiz!'),(x6,'ELE CONTINUA','MANDANDO','O *quero-quero? Continua *mandando em tudo.'),
(x7,'E A OBRA DA','RUA DELE?','E a *obra da rua dele? Tá quase *pronta! Faz *24=3 *anos que tá quase *pronta!'),(x8,'O QUE NUNCA','VAI MUDAR?','E tu, o que acha que *nunca vai mudar? *Comenta!')])
