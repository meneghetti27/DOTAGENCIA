"""Plano B da chuva (HojeSC e HC Notícias)."""
from cenas import *
NARRA=('festa',[(cena(BCN,lambda im,t:nuvem_(im,t,135,172),P('PLANO B',135,284,1.7,AM,38),g=('capa',1,2)),'CHUVA NA','VIRADA DO ROSA?','E se *chover na *virada do *Rosa? *Plano *B!'),
(cena(BC,N(1,AZ),lambda im,t:lar(im,t,150,308,1.4),P('CABE TODO MUNDO?',160,160,1.4,AM,18),g=('capa',2,1)),'LUGAR','COBERTO','*Um: separa um lugar *coberto, que caiba todo mundo.'),
(cena(SA,N(2,AZ),lambda im,t:mesa(im),S(lanche,96,302,0,1,0,'b'),S(lambda t:fruta(),178,302,.4,1,0,'b'),P('SEM BRASA',164,152,1.2,VM,25),g=('trio',2,1)),'COMIDA','FÁCIL','*Dois: comida que *não depende da *churrasqueira.'),
(cena(SA,N(3,AZ),S(fone(('BAIXA!',),RX),92,238,0,.85),S(lambda t:wifi(CZ),200,220,1,1.1),X(200,224,2.,30),g=('trio',2,1)),'BAIXA','A MÚSICA','*Três: *baixa a música antes, porque a *internet pode cair.'),
(cena(SC,N(4,AZ),S(lambda t:casaco(t),92,232),S(lambda t:toalha(),200,232,.8,1.1),g=('capa',2,1)),'CAPA','E TOALHA','*Quatro: *capa, e toalha *seca perto da porta.'),
(cena(lambda t:escuro(sala(t),.45),N(5,AZ),S(lambda t:lant(),135,226,0,1.5),g=('trio',1,2)),'SE FALTAR','LUZ','*Cinco: *lanterna, se faltar *luz.'),
(cena(BCN,lambda im,t:nuvem_(im,t,135,170,1),P('NINGUÉM NO MAR',135,290,1.4,VM,25),g=('capa',0,2)),'TEM','RAIO?','Tem *raio? *Ninguém na areia, e *nem no mar!'),
(cena(BN,FG_(),P('CORRE!',135,262,.9,VD,36),g=('trio',2,2,1)),'PAROU','DE CHOVER?','E se a chuva *parar, corre pros *fogos!'),
(cena(BT_,P('SALVA!',135,256,.1,AM,38),g=('trio',2,1,1)),'SALVA','O PLANO','*Salva o plano.',dict(min=1.5))])
