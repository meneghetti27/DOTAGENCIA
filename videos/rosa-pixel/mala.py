"""O que levar pra areia (HojeSC, Lei 1.593/1996 e LC 5.476/2024 de Imbituba)."""
from cenas import *
NARRA=('festa',[(cena(BN,FG_(),P('LEVA OU DEIXA?',135,266,.9,AM,28),g=('trio',1,2)),'VIRADA NO ROSA','O QUE LEVAR?','*Virada no *Rosa: o que *levar pra *areia?'),
(cena(B,N(1,VD),S(agua_,96,226,0,1.1),S(sandu,184,240,.7,1.1)),'PRA BEBER','E COMER','*Um: *água, e algo pra *comer.'),
(cena(BC,N(2,VD),lambda im,t:nuvem_(im,t,160,180,0,1.2),P('CAPA DE CHUVA',135,288,.7,AM,25),g=('capa',2,1)),'SE','PINGAR','*Dois: *capa de chuva, porque pode cair pancada.'),
(cena(MN,N(3,VD),S(lambda t:lant(),140,190,0,1.3),S(fone(('100%',)),140,270,.9,.5)),'PRA','VOLTAR','*Três: *lanterna, e *bateria cheia.'),
(cena(B,N(4,VD),S(lixo,140,228,0,1.2,0,'c',6),P('LEVA DE VOLTA',135,300,1.,VD,22)),'UM SACO','PRO LIXO','*Quatro: um saco pro teu *lixo.'),
(cena(B,S(vidro,135,218,0,1.2),X(135,218,1.1,50),P('EM CASA!',135,300,1.8,VM,26),g=('trio',0,2)),'O QUE FICA','EM CASA?','E o que fica em *casa? *Vidro, que quebra e corta o pé.'),
(cena(BN,S(lambda t:caixa(t),135,226,0,1.1),P('APREENSÃO',135,152,1.,VM,26),X(135,232,1.2,46),g=('pm',0,1)),'CAIXA','DE SOM','*Caixa de *som, que pode ser *apreendida.'),
(cena(SC,S(lambda t:cachorro(t*.3),135,318,0,1.4,0,'b'),P('NA AREIA NÃO',135,158,1.2,VM,26),g=('solo',2,1)),'E O','CACHORRO','E o *cachorro: a *lei não deixa ele na *areia.'),
(cena(BT_,P('SALVA!',135,256,.2,VD,38),g=('trio',2,1,1)),'CONFERE','ANTES DE SAIR','*Salva, e confere antes de sair!')])
