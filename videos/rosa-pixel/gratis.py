"""Shows e fogos de graça em Garopaba e Imbituba."""
from rosa import *
CO=[(40,30,90),(200,60,140),(70,150,240),(250,190,70)]
def x1(t):
    im=baia(t,1); fogos(im,t,[(60,150,40),(206,150,46),(135,190,34)]); placa(im,'R$ 0',135,250,t-1.2,VD,BR,34,-5); trio(im,t,2,1,br=1); return im
def x2(t):
    im=palco(t,CO); placa(im,'GAROPABA',135,226,t-.2,PLV,BR,28,-3); placa(im,'4 PRAIAS',135,276,t-1.2,AM,PT,22,3); trio(im,t,2,1,br=1); return im
def x3(t):
    im=tarde(t); placa(im,'PRAIA CENTRAL',135,140,t-.2,BR,PT,20,-2); placa(im,'18H',70,220,t-1.4,VM,BR,40,-5); cola(im,som_(t),216,326,1,0,'b'); [nota(im,170+k*30,240-((t*30+k*16)%40),[VM,AM,CI][k]) for k in range(3)]; trio(im,t,2,1); return im
def x4(t):
    im=baia(t,1); [placa(im,s,x,y,t-i,c,BR,20,r) for s,x,y,i,c,r in (('FERRUGEM',80,136,.2,PLV,-3),('SIRIÚ',196,170,.9,AZ,3),('GAMBOA',84,206,1.5,(150,80,170),-2))]; placa(im,'22H',206,246,t-2.4,VM,BR,34,4); cola(im,som_(t),50,328,.8,0,'b'); trio(im,t,2,1,br=1); return im
def x5(t):
    im=mar(t,250,1); fogos(im,t,[(50,140,44),(135,170,48),(220,140,44)]); [cola(im,balsa(t),x,306+int(math.sin(t*2+k)*2)) for k,x in enumerate((46,135,224))]; placa(im,'11 MINUTOS',135,262,t-1.2,AM,PT,22,-3); trio(im,t,1,2); return im
def x6(t):
    im=baia(t,1); fogos(im,t,[(40,140,30),(100,180,30),(160,136,34),(230,170,34)]); placa(im,'IMBITUBA',135,236,t-.2,PLV,BR,24,-2); placa(im,'10 PONTOS',135,284,t-1.2,AM,PT,24,3); trio(im,t,2,1); return im
def x7(t):
    im=raios((230,140,60),(240,160,76),t); [placa(im,s,x,y,t-.5-k*.4,c,BR,20,r) for k,(s,x,y,c,r) in enumerate((('CENTRAL!',76,150,VM,-4),('FERRUGEM!',184,200,AZ,4),('SOFÁ!',90,256,VD,-3)))]; trio(im,t,2 if int(t*7)%2 else 1,2,br=1); return im
NARRA=('festa',[(x1,'VIRADA DE GRAÇA','PERTO DO ROSA','*Virada de *graça perto do *Rosa? *Tem!'),(x2,'SHOW','NA AREIA','*Garopaba vai ter show em *quatro praias.'),(x3,'A PRIMEIRA','COMEÇA CEDO','Na *Praia *Central, começa às *seis da tarde.'),(x4,'PALCO','NA PRAIA','Na *Ferrugem, no *Siriú e na *Gamboa, às *dez da noite, com o palco na *areia!'),(x5,'À','MEIA-NOITE','À meia-noite, são *onze minutos de *fogos na Praia Central, saindo de três *balsas no mar.'),(x6,'E TEM','MAIS FOGOS','E *Imbituba também tem fogos, em *dez pontos!'),(x7,'O MAIS','DIFÍCIL','Agora só falta o mais *difícil: a turma *decidir pra qual ir.')])
