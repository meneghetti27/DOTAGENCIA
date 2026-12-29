"""Humor: o último carro de aplicativo do ano (sem dado)."""
from pecas import *
def rua(t): im=noite(t,300); cidade(im,300,t,((50,44,96),(60,50,110),(44,40,88))); asfalto(im,300,t,0,180); return im
cara_=lambda t,b=1,o=1,br=0,**k: gente(t,0,(62,38,32),VD,b,o,br and 0,braco=br,**k)
def x1(t): im=rua(t); lua(im,60,150); cola(im,cel(t,3,'PROCURANDO'),196,224,1.02,math.sin(t*4)*3); placa(im,'04:00',72,186,t-.2,PT,VM,32,4); placa(im,'BATERIA: 3%',92,302,t-1.8,VM,BR,19,-3); fig(im,cara_(t,1,2),70,374,t*2); return im
def x2(t):
    im=raios((66,40,120),(84,54,146),t); cola(im,cel(t,3,'CONFIRMAR'),135,232,1.0,math.sin(t*3)*2); placa(im,'PREÇO: 1 RIM',84,170,t-1.7,AM,PT,23,-4); placa(im,'ACEITO!',196,300,t-2.9,VD,BR,25,5); fig(im,cara_(t,2,2,1),135,376,t*3); return im
def x3(t):
    im=raios((130,30,40),(150,40,50),t); cola(im,cel(t,3,'CANCELOU',VM),135,232,1.0,math.sin(t*20)*3); placa(im,'CANCELADO!',135,176,t-.4,VM,BR,32,-6); placa(im,'2 RINS',204,306,t-2.3,AM,PT,26,5); fig(im,cara_(t,1,2),70,376,t); return im
def x4(t):
    im=rua(t); cola(im,cel(t,2,'A 9 MIN'),196,224,1.0); cola(im,carro(BR,'',0),66,330,.9,anc='b'); placa(im,'2%',70,166,t-.1,VM,BR,40,5); placa(im,'NÃO SAI DO LUGAR',98,236,t-2.0,BR,PT,16,-3); q=[cola(im,txt('Z',14+k*4,BR),90+((t*.5+k/3)%1)*26,290-((t*.5+k/3)%1)*30) for k in range(3)]; fig(im,cara_(t,0,1),200,376,t); return im
def x5(t):
    im=rua(t); fim=t>3.0; x=-60+min(t,3)*62; cola(im,carro(BR,'',t),x,330,.9,anc='b'); cola(im,cel(t,0 if fim else 1,'CHEGANDO!'),206,226,.98); placa(im,'1%' if not fim else '0%',70,172,t-(.1 if not fim else 3.0),VM,BR,42,5); 
    if fim: placa(im,'NÃÃÃO!',76,232,t-3.1,AM,PT,26,-5)
    fig(im,cara_(t,1 if fim else 2,2),190,378,t*(3 if fim else 1)); return im
def x6(t):
    p=min(1,t/3.6); c=lambda a,b:tuple(int(a[i]+(b[i]-a[i])*p) for i in range(3)); im=degrade([c((30,26,80),(250,170,110)),c((90,60,140),(255,224,160))],0,300); q=int(t*46); [cola(im,predio(56,110+k%3*30,((150,120,190),(190,130,150),(120,130,190))[k%3],seed=k),(k*64-q)%460-60,306,anc='b') for k in range(7)]; asfalto(im,300,t,46,180); placa(im,'ORLA',62,166,t-.4,(40,140,80),BR,22,3); placa(im,'ZONA NORTE',186,200,t-1.6,(40,140,80),BR,22,-3); b=gente(t,0,(62,38,32),VD,1,0 if t>2 else 1,pernas=True); cola(im,b,135,440+int(abs(math.sin(t*7))*-6),.62,math.sin(t*7)*4,'c'); return im
def x7(t):
    im=dia(t,480); d=ImageDraw.Draw(im); s=casa((240,200,130)); cola(im,s,135,342,1.7,0,'b'); d=ImageDraw.Draw(im); d.rectangle((0,340,L,A),fill=(120,170,100)); d.rectangle((0,340,L,342),fill=PT); placa(im,'08:00',62,170,t-.3,BR,PT,28,4); k=novo(50,30); e=ImageDraw.Draw(k); e.ellipse((2,4,24,26),fill=AM); e.ellipse((8,10,18,20),fill=(0,0,0,0)); e.rectangle((22,12,46,18),fill=AM); e.rectangle((38,18,42,25),fill=AM)
    if t>1.7: cola(im,contorno(k,2),206,196,1.5*pop(t-1.8),math.sin(t*5)*10); placa(im,'CADÊ A CHAVE?',150,250,t-2.2,VM,BR,22,-4)
    fig(im,cara_(t,1,2 if t>1.7 else 0),135,376,t); return im
def x8(t):
    im=rua(t); placa(im,'MARCA ELE!',135,190,t-.4,AM,PT,34,-4); cola(im,carro(AM,'',t),135,330,1.1,anc='b'); [fig(im,b,(44,135,226)[k],378,t*2,k) for k,b in enumerate(GAU(t,2,1))]; return im
NARRA=('bola' if False else 'festa',[(x1,'O ÚLTIMO CARRO','DO ANO','*Quatro da *manhã, dia primeiro. *Bateria: *3%!=3'),(x2,'QUANTO','CUSTA?','Ele chama o *último carro do ano. Preço: um *rim. Ele *aceita!'),(x3,'E ENTÃO...','CANCELOU','O motorista *cancelou. Chama de novo. Agora são *dois *rins!'),(x4,'ACHOU OUTRO','MAS...','*2%.=3 O motorista *aceitou, e tá *parado no mesmo lugar.'),
(x5,'TÁ CHEGANDO!','TÁ NA ESQUINA!','*1%!=3 O carro tá *chegando, tá na *esquina, e o celular *apaga.'),(x6,'SOBROU','IR A PÉ','Aí ele volta a *pé, da *Orla até a *Zona *Norte.'),(x7,'E PRA','COMPLETAR...','Chega em casa às *oito da manhã. E a *chave ficou no carro do *amigo!'),(x8,'TODO GRUPO','TEM UM','*Marca quem sempre passa por *isso!')])
