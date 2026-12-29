"""Reel: POA vazia, praia lotada. Dado: Motiva Gaúcha via Litoral na Rede (23/12/2026): ~280 mil veículos sentido praias no pedágio da Freeway, 28/12 a 4/1."""
from kit import *
def x1(t):
    im=dia(t,300); cidade(im,300,t); im=calcada(im,300); d=ImageDraw.Draw(im); q=pop(t-1.0,.3)
    b=gente(t,2,(62,38,32),VM,2,1,braco=1,pernas=True); y=int(abs(math.sin(t*6))*-10); cola(im,b,135,226+y,1.2,anc='t')
    s=novo(70,40); e=ImageDraw.Draw(s); e.polygon([(6,36),(4,8),(20,22),(35,4),(50,22),(66,8),(64,36)],fill=AM); e.rectangle((6,28,64,36),fill=(236,160,40)); e.rectangle((32,29,38,35),fill=VM)
    if q>.05: cola(im,contorno(s,2),135,240+y,q*.95,0,'b')
    r=random.Random(4); [ImageDraw.Draw(im).rectangle((x:=r.randrange(L),(v:=(r.randrange(A)+t*r.randrange(50,120))%A),x+4,v+4),fill=[AM,VM,CI,BR][k%4]) for k in range(26)]
    placa(im,'TUA! SÓ TUA!',198,190,t-2.4,AM,PT,22,-5); return im
def x2(t):
    im=degrade([(90,190,250),(210,240,255)],0,240); d=ImageDraw.Draw(im); d.polygon([(0,480),(0,300),(100,196),(170,196),(270,300),(270,480)],fill=(74,76,100)); d.rectangle((0,196,L,199),fill=PT); [d.line((135+dx*.12,199,135+dx*1.7,480),fill=BR,width=3) for dx in (-70,70)]
    placa(im,'PRAIAS →' if False else 'PRAIAS',135,164,t+1,(40,140,80),BR,26,0)
    cs=[AM,VM,AZ,BR,(180,70,140),(90,170,110)]
    for r in range(6):
        y=206+r*r*7+int(math.sin(t*9+r)*1); e=.22+r*.115
        for k in range(3):
            s=novo(90,76); g=ImageDraw.Draw(s); c=cs[(r*3+k)%6]; g.rounded_rectangle((8,26,82,64),6,fill=c); g.polygon([(18,28),(26,8),(64,8),(72,28)],fill=c); g.polygon([(24,27),(30,12),(60,12),(66,27)],fill=(150,220,250)); g.rectangle((12,36,22,44),fill=(255,70,60)); g.rectangle((68,36,78,44),fill=(255,70,60)); g.rectangle((34,44,56,52),fill=BR); g.rectangle((14,62,26,72),fill=PT); g.rectangle((64,62,76,72),fill=PT)
            cola(im,contorno(s,2),135+(k-1)*(30+r*21),y,e,anc='t')
    n=int(ease(t,.6,2.6)*280); placa(im,f'{n} MIL',135,214,t-.4,AM,PT,44,-3); placa(im,'VEÍCULOS',135,262,t-2.2,BR,PT,24,3); placa(im,'28/12 A 4/1',135,410,t-4.8,VM,BR,26,-3); return im
def x3(t):
    im=dia(t,290); d=ImageDraw.Draw(im); d.rectangle((0,270,L,300),fill=(90,170,100)); asfalto(im,290,t,120,190); y=430+int(math.sin(t*16)*2); s=carro(AM,'',t); s=s.resize((int(s.width*1.7),int(s.height*1.7)),0); cola(im,s,135,y,anc='b'); d=ImageDraw.Draw(im); top=y-118
    if t>.55: q=pop(t-.55); e=novo(90,40); g=ImageDraw.Draw(e); [g.rectangle((x,6,x+9,34),fill=[VM,BR][(x//10)%2]) for x in range(6,80,10)]; cola(im,contorno(e,2),96,top+2,q,4,'b')
    if t>1.3: q=pop(t-1.3); e=novo(60,46); g=ImageDraw.Draw(e); g.rectangle((6,14,54,42),fill=(40,140,220)); g.rectangle((4,6,56,16),fill=BR); cola(im,contorno(e,2),166,top+2,q,0,'b')
    if t>1.85: cola(im,cachorro(t),82,top-28,.62*pop(t-1.85),0,'b')
    if t>2.6: b=gente(t,0,(200,200,206),(190,70,130),1,2,aces=('oculos',),longo=True,braco=1); cola(im,b,160,top-12,.85*pop(t-2.6),0,'b'); placa(im,'EU VOU NA FRENTE!',188,150,t-2.9,BR,PT,16,4)
    return im
def x4(t):
    im=dia(t,280); cidade(im,300,t,((210,160,130),(180,170,210),(150,190,190))); d=ImageDraw.Draw(im); asfalto(im,300,t,0,180); [d.line((x,304,x-14,366),fill=BR,width=3) for x in range(50,L+30,52)]
    b=querochero(t); s=novo(120,130); cola(im,b,135,312,1.35); g=novo(60,16); e=ImageDraw.Draw(g); 
    if t>3.0: e=novo(90,60); g=ImageDraw.Draw(e); g.polygon([(6,6),(20,6),(74,48),(74,56),(62,56),(6,16)],fill=(40,160,80)); g.polygon([(6,10),(20,10),(74,52),(68,56)],fill=AM); cola(im,e,135,318,.8*pop(t-3.0)); placa(im,'SR. PREFEITO',135,232,t-3.6,AM,PT,22,-3)
    placa(im,'SOBRA VAGA',68,170,t-1.5,BR,PT,19,5); placa(im,'FILA? QUE FILA?',188,196,t-2.4,BR,PT,17,-4); x=(t*40)%340-30; d=ImageDraw.Draw(im); r=9; d.ellipse((x-r,404-r,x+r,404+r),outline=(150,110,60),width=3); a=t*6; d.line((x-math.cos(a)*7,404-math.sin(a)*7,x+math.cos(a)*7,404+math.sin(a)*7),fill=(150,110,60),width=2); return im
def x5(t):
    im=degrade([(66,54,150),(196,84,150),(250,130,96)],0,280); asfalto(im,262,t,0,218); cs=[AM,VM,AZ,BR,(180,70,140),(90,170,110)]
    for r,y in enumerate((302,350,398,446)):
        for k in range(4): x=((k*84+r*40-t*12)%340)-34; cola(im,carro(cs[(r*2+k)%6],'',t*.2).transpose(Image.FLIP_LEFT_RIGHT),x,y+int(math.sin(t*20+k+r)),.6,anc='b')
    for k,(x,y) in enumerate(((60,190),(206,216),(120,236))): placa(im,['FOM!','BIII!','FOOOM!'][k],x,y,t-1.0-k*.45,[AM,BR,VM][k],BR if k==2 else PT,22+k*2,(-1)**k*6)
    placa(im,'TODO MUNDO JUNTO',135,160,t-2.2,BR,PT,18,-3); return im
def x6(t):
    a=np.zeros((A,L,3),'uint8'); m=XX+(YY-240)*.25<135+math.sin(t*3)*6; a[m]=(255,206,120); a[~m]=(120,180,220); r=((XX+YY+int(t*30))//22%2==0); a[r]=(a[r]*.93).astype('uint8'); im=Image.fromarray(a); r=random.Random(5)
    for k in range(16): b=gente(t,k%4,[(62,38,32),(30,22,24),(200,150,60)][k%3],[VM,AZ,AM,VD,(180,70,140)][k%5],1,1,k*.3); cola(im,b,8+k%4*32,190+k//4*34+int(abs(math.sin(t*5+k))*-4),.48,anc='t')
    cola(im,querochero(t),212,270+int(math.sin(t*4)*3),1); placa(im,'PRAIA',64,170,t-.6,AM,PT,26,5); placa(im,'CIDADE',206,190,t-1.6,AZ,BR,26,-5); fig(im,gente(t,0,(62,38,32),(255,150,60),2,1,braco=1),58,376,t*2); fig(im,gente(t,3,(30,22,24),VD,2,1,.5,longo=True),212,376,t*2,1); return im
NARRA=('festa',[(x1,'A CIDADE','É TODA TUA!','Se tu ficou em *Porto *Alegre, *parabéns: a cidade é *tua!'),
(x2,'TODO MUNDO','FOI PRA PRAIA','São esperados *280=3 *mil *veículos indo pra praia, só na *freeway, entre *28=3 de dezembro e *4 de janeiro.'),
(x3,'E VAI TUDO','NO CARRO','É carro com *cadeira, *cooler, *cachorro e *sogra!'),
(x4,'ENQUANTO ISSO,','NA CAPITAL...','Enquanto isso, na *capital: sobra *vaga, falta *fila, e o *quero-quero virou *prefeito.'),
(x5,'MAS TEM','A VOLTA...','Só que quem foi, vai ter que *voltar. Todo mundo *junto!'),
(x6,'PRAIA CHEIA OU','CIDADE VAZIA?','E tu: *praia lotada, ou *cidade vazia?')])
