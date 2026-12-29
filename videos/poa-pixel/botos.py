"""História: os botos que pescam junto com os pescadores em Tramandaí. Fontes na legenda."""
import pecas
from pecas import *
BO=pecas.boto; RI,RI2=(56,136,160),(120,196,206)
def rio(t,y=270): im=dia(t,y); d=ImageDraw.Draw(im); d.rectangle((0,y-16,L,y),fill=(110,160,110)); d.rectangle((0,y,L,A),fill=RI); [d.line((x:=(k*47+int(t*16)*(1+k%2))%(L+60)-40,yy:=y+10+k*12,x+30,yy),fill=RI2,width=2) for k in range(18)]; return im
PE=lambda t,b=1,o=1,br=0,k=2: gente(t,k,(60,40,34),AM if k==2 else (90,170,150),b,o,k*.3,braco=br,aces=('chapeu',) if k==2 else ('boina','barba'))
def fundo_(t): im=degrade([(70,160,190),(30,80,130)],0,480); d=ImageDraw.Draw(im); [d.ellipse((x-3,(y-t*40)%340+130,x+3,(y-t*40)%340+136),outline=RI2,width=1) for x,y in ((30,20),(90,130),(160,60),(230,210),(200,300),(60,260))]; return im
def peixe(c=(200,210,222)): s=novo(44,24); d=ImageDraw.Draw(s); d.ellipse((10,4,40,20),fill=c); d.polygon([(2,4),(14,12),(2,20)],fill=(150,164,186)); d.rectangle((31,8,34,11),fill=PT); return contorno(s,1)
def esp(im,x,y,t): d=ImageDraw.Draw(im); [d.ellipse((x+q*11-4,y-abs(math.sin(t*7+q))*12-4,x+q*11+4,y-abs(math.sin(t*7+q))*12+4),fill=BR) for q in range(-4,5)]
def x1(t): im=rio(t); placa(im,'COLEGA DO MÊS',135,180,t-1.6,AM,PT,26,-3); cola(im,BO(t,1),178,304+math.sin(t*4)*5,1.35); esp(im,178,350,t); fig(im,PE(t,2),66,374,t*2); return im
def x2(t):
    im=fundo_(t); p=min(1,t/3); r=random.Random(1); [cola(im,peixe(),130+p*66+r.randrange(-44,44)+math.sin(t*4+k)*4,230+r.randrange(-50,60),.8) for k in range(13)]; cola(im,BO(t),62+p*30,220,1.1,math.sin(t*3)*6); cola(im,BO(t+1),60+p*30,300,1.0,-math.sin(t*3)*6); d=ImageDraw.Draw(im); d.polygon([(L,170),(L,480),(196,480)],fill=(214,184,130)); placa(im,'MARGEM!',200,166,t-2.4,BR,PT,20,-3); placa(im,'CERCANDO!',80,166,t-.5,VM,BR,20,3); return im
def x3(t):
    im=rio(t); a=24*max(0,math.sin(t*5)); cola(im,BO(t),168,300,1.5,a); esp(im,168,346,t); placa(im,'AGORA!',135,190,t-1.9,VM,BR,42,-5); fig(im,PE(t,1,2),60,376,t*3); return im
def rede(e,t): s=novo(170,130); d=ImageDraw.Draw(s); [d.line((85,6,8+k*22,118),fill=BR,width=2) for k in range(8)]; [d.arc((85-w,6+y-14,85+w,6+y+14),0,180,fill=BR,width=2) for w,y in ((22,34),(42,62),(62,90),(78,110))]; [d.ellipse((5+k*22,114,13+k*22,122),fill=(110,116,140)) for k in range(8)]; return s
def x4(t):
    im=rio(t); p=min(1,t/1.1); cola(im,rede(p,t),90+p*85,220+p*40,.3+p*.95,-14+p*14); 
    if t>1.7: [cola(im,peixe(),140+k*24,270-abs(math.sin(t*5+k))*34,.9,math.sin(t*6+k)*40) for k in range(5)]; placa(im,'TAINHA!',135,180,t-1.9,AM,PT,34,-4); esp(im,180,336,t)
    fig(im,PE(t,2,1,1),60,376,t*3); cola(im,BO(t),214,420,.75) if False else None; return im
def x5(t):
    im=rio(t)
    for k,(n,x,y) in enumerate((('OI, GURI!',70,290),('BAH!',200,300))): cola(im,BO(t+k),x,y+math.sin(t*3+k)*4,1.05); esp(im,x,y+36,t+k)
    placa(im,'CONHECE CADA UM',135,184,t-1.6,BR,PT,23,-2); placa(im,'PELO NOME!',135,226,t-3.0,AM,PT,25,3); fig(im,PE(t,2,1,1),80,378,t*2); fig(im,PE(t,2,1,0,1),192,378,t*2,1); return im
def x6(t):
    im=raios((30,120,90),(38,138,104),t); s=novo(100,130); d=ImageDraw.Draw(s); d.polygon([(28,70),(46,70),(36,126),(14,122)],fill=AZ); d.polygon([(54,70),(72,70),(86,122),(64,126)],fill=(230,60,60)); d.ellipse((10,6,90,86),fill=AM); d.ellipse((20,16,80,76),fill=(255,236,140)); d.polygon([(50,20),(57,38),(76,40),(61,51),(66,70),(50,59),(34,70),(39,51),(24,40),(43,38)],fill=(230,150,40)); cola(im,contorno(s,2),66,256,1.05*max(.01,pop(t-1.3)),math.sin(t*4)*4); cola(im,BO(t),180,244,1.25,math.sin(t*3)*5); placa(im,'PATRIMÔNIO DO BRASIL',135,162,t-1.7,AM,PT,18,-2); [fig(im,PE(t,2,1,1,k),80+i*110,376,t*3,i) for i,k in enumerate((2,1))]; return im
def x7(t):
    im=rio(t); s=novo(120,150); d=ImageDraw.Draw(s); d.rounded_rectangle((6,6,114,144),6,fill=(40,70,150)); d.fontmode='1'; [d.text((60-F(f).getlength(z)/2,y),z,font=F(f),fill=AM) for z,y,f in (('CARTEIRA DE',18,14),('TRABALHO',36,18),('BOTO',120,20))]; m=BO(t).resize((84,52),0); s.alpha_composite(m,(18,62)); cola(im,contorno(s,2),196,250,1.0*max(.01,pop(t-.5)),math.sin(t*3)*4); cola(im,BO(t,1),76,292+math.sin(t*4)*4,1.05); esp(im,76,330,t); placa(im,'CLT JÁ!',70,190,t-1.0,VM,BR,28,4); [fig(im,PE(t,2,1,1,k),80+i*110,376,t*3,i) for i,k in enumerate((2,1))]; return im
def x8(t):
    im=rio(t); cola(im,BO(t),135,290+math.sin(t*4)*4,1.6); esp(im,135,342,t); s=novo(150,50); d=ImageDraw.Draw(s); d.rectangle((4,4,146,46),fill=BR); d.rectangle((4,4,146,22),fill=VM); d.fontmode='1'; d.text((75-F(14).getlength('MEU NOME É')/2,6),'MEU NOME É',font=F(14),fill=BR); d.text((68,23),'?',font=F(24),fill=PT); cola(im,contorno(s,2),135,200,1.1,math.sin(t*3)*3); [fig(im,b,(44,135,226)[k],384,t*2,k) for k,b in enumerate(GAU(t,2,1))]; return im
NARRA=('lua' if False else 'festa',[(x1,'O COLEGA','DIFERENTE','Em *Tramandaí, tem um colega de trabalho diferente: o *boto!'),(x2,'ELE CERCA','OS PEIXES','Ele *cerca os peixes, e *empurra o cardume até a *margem.'),(x3,'AÍ ELE DÁ','O SINAL','Aí, com a *cabeça, ele dá o *sinal: *agora!'),(x4,'O PESCADOR','JOGA A REDE','E o pescador joga a *tarrafa. É *tainha na rede!'),(x5,'CADA BOTO','TEM NOME','A parceria é tão antiga, que os pescadores conhecem os botos pelo *nome.'),
(x6,'VIROU','PATRIMÔNIO!','E em *2026,=6 virou *patrimônio cultural do *Brasil!'),(x7,'SÓ FALTA','UMA COISA','Só falta a *carteira *assinada.'),(x8,'BATIZA','O BOTO!','Que *nome tu daria pra um *boto?')])
