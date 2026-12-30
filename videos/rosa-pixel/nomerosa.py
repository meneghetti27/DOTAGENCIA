"""Por que Praia do Rosa? Seu Dorvino Manoel da Rosa (NSC)."""
from rosa import *
def flor(r=30):
    s=novo(120,120); d=ImageDraw.Draw(s); [d.ellipse((60+math.cos(k*1.047)*r-20,60+math.sin(k*1.047)*r-20,60+math.cos(k*1.047)*r+20,60+math.sin(k*1.047)*r+20),fill=RO2 if k%2 else RO1) for k in range(6)]; d.ellipse((34,34,86,86),fill=(255,160,196)); d.ellipse((46,46,74,74),fill=RO2); return contorno(s,2)
def x1(t):
    im=baia(t); a=np.array(im); im=Image.fromarray(a); cola(im,flor(),135,206,1.1,math.sin(t*3)*12); xis(im,135,206,t-2.0,46); placa(im,'NÃO É A COR!',135,290,t-2.3,VM,BR,22,-3); trio(im,t,1,2); return im
def x2(t):
    im=raios(RO1,RO2,t); cola(im,DOR(t,2 if int(t*6)%2 else 1,1,1),135,330,1.6,0,'b'); placa(im,'SEU DORVINO',72,286,t-1.2,AM,PT,18,-4); placa(im,'DA ROSA',212,250,t-2.4,BR,PT,20,4); fig(im,TU(t,1,2),50,376,t); fig(im,MI(t,2,1),220,376,t,1); return im
def x3(t):
    im=baia(t); d=ImageDraw.Draw(im); [d.rectangle((x,296,x+5,330),fill=MR) for x in range(8,L,36)]; d.rectangle((0,304,L,308),fill=MR); d.rectangle((0,318,L,322),fill=MR); placa(im,'TERRAS DO ROSA',135,150,t-.7,AM,PT,20,-2); seta(im,150,264,0,BR,1.3) if int(t*3)%3 else 0; fig(im,DOR(t,2,1,1),135,372,t); return im
def x4(t):
    im=tarde(t); placa(im,'PRAIA DO',135,150,t-1.7,BR,PT,20,-2); placa(im,'PORTO NOVO',135,196,t-2.1,AZ,BR,30,-2); cola(im,barco(MR),180,300+int(math.sin(t*2)*3),.9); trio(im,t,1,2); return im
def x5(t):
    im=baia(t); cola(im,casa((250,230,200),(210,90,80),1),66,332,1.25,0,'b'); placa(im,'ENTRA!',66,150,t-.6,AM,PT,24,-4); cola(im,DOR(t,2,1,1),150,332,.95,0,'b'); n=t>1.7; fig(im,gente(t,1,(30,22,24),(90,130,190),2,1,0,aces=('chapeu',)),60,382,t) 
    if t>2.6: cola(im,prancha(),250,430,.8,6); fig(im,HIP(t,1,2,1,1),196,382,t,1)
    return im
def x6(t):
    im=baia(t); 
    for k in range(6): x,y=(60,190,110,220,70,170)[k],(140,160,196,220,250,284)[k]; placa(im,'ROSA!',x,y,t-.1-k*.22,[RO1,BR,AM][k%3],PT,20,(-1)**k*5)
    trio(im,t,2 if int(t*8)%2 else 1,1,br=1); return im
def x7(t):
    im=baia(t); placa(im,'PRAIA DO SILVA',90,146,t-.8,PLV,BR,18,-3); placa(im,'PRAIA DA SOUZA',180,196,t-1.6,PLV,BR,18,3); placa(im,'PRAIA DO ____?',135,262,t-2.4,AM,PT,22,-2); trio(im,t,1,1); return im
NARRA=('liso',[(x1,'PRAIA DO ROSA','NÃO É PELA COR','A Praia do *Rosa não se chama Rosa por causa da *cor.'),(x2,'ROSA ERA','UM CARA!','Rosa era um *cara! Seu *Dorvino Manoel da *Rosa.'),(x3,'O DONO','DAS TERRAS','Ele era dono das *terras por onde o povo chegava no *mar.'),(x4,'E ANTES','DELE?','E *antes dele, sabe como a praia se chamava? Praia do *Porto *Novo!'),(x5,'GENTE','BOA','Só que seu Dorvino era gente *boa: chegava *viajante, chegava *surfista, e ele recebia todo mundo em *casa.'),(x6,'O NOME','PEGOU','De tanto falarem no *Rosa, a praia virou *do *Rosa!'),(x7,'E SE FOSSE','O TEU?','Agora imagina: qual praia ia ter o teu *sobrenome?')])
