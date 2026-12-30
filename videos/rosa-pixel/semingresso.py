"""Virada sem ingresso (Imbituba via SCTODODIA; Garopaba.sc)."""
from cenas import *
NARRA=('festa',[(cena(BN,P('R$ 0',135,180,.8,VD,54,-5),P('DÁ PRA CURTIR!',135,268,1.7,AM,27,3)),'VIRADA NO ROSA','SEM INGRESSO','*Virada no *Rosa *sem *ingresso? Dá pra *curtir!'),
(cena(BN,N(1,VD),FG_((120,150,40),(210,146,44),(166,190,30)),P('ROSA NORTE',135,262,.8,VD,30),g=('trio',2,1,1)),'FOGOS','NA AREIA','*Um: *fogos no *Rosa *Norte, de graça, na areia.'),
(cena(SA,N(2,VD),lambda im,t:mesa(im),S(lambda t:peru(),135,304,0,1.1,0,'b'),P('CADA UM LEVA UM',160,152,1.2,AM,19),g=('trio',2,1)),'CEIA','EM CASA','*Dois: *ceia em casa, com a turma *dividindo tudo.'),
(cena(PA(CO),N(3,VD),P('GAROPABA',152,162,.4,PLV,28),P('18H',135,238,2.4,AM,40,3),g=('trio',2,1,1)),'SHOW','DE GRAÇA','*Três: show em *Garopaba, na Praia Central, a partir das *6 da tarde.'),
(cena(BN,N(4,VD),P('5, 4, 3, 2...',142,200,.7,AM,38),g=('trio',1,1,1)),'CONTAGEM','NO PÉ DO MAR','*Quatro: *contagem regressiva no pé do *mar.'),
(cena(SA,S(lanche,90,226,0,1.2),lambda im,t:cola(im,carro(AZ,'',0),190,280,.9,0,'c'),P('SÓ ISSO!',135,160,1.2,VD,28),g=('trio',2,1)),'QUANTO','CUSTA?','O custo? A *comida, e a *carona.'),
(cena(BN,S(lambda t:caixa(t,preso=1),135,226,0,1.1),P('APREENDIDA!',135,156,1.4,VM,26),g=('pm',0,1)),'SÓ NÃO','LEVA SOM','Só *não leva *caixa de *som: ela pode ser *apreendida!'),
(cena(BT_,P('TÁ LISO?',135,260,.4,AM,36)),'MANDA PRO','AMIGO LISO','Manda pro amigo que tá *liso.')])
