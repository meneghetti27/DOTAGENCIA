"""Checklist da saída (dicas da casa)."""
from cenas import *
NARRA=('festa',[(cena(AU,lambda im,t:lar(im,t,135,304,1.2),P('CONFERE!',135,170,1.5,AM,34)),'ACABOU A VIRADA','CONFERE ISSO','Acabou a *virada no *Rosa? *Confere antes de sair!'),
(cena(SA,N(1),S(lambda t:tomada(),135,226,0,1.6),P('TODAS!',176,302,1.4,VM,26)),'O','CARREGADOR','*Um: *carregador. Olha em *todas as tomadas!'),
(cena(SA,N(2),S(lambda t:geladeira(),92,322,0,1.1,0,'b'),lambda im,t:chuveiro(im,204,190,t)),'GELADEIRA,','CHUVEIRO, VARAL','*Dois: *geladeira, *chuveiro, e *varal.'),
(cena(MO,N(3),S(lixo,110,250,0,1.1),S(lixo,176,258,.5,.9),P('BEM FECHADO',160,170,.8,VD,23)),'O','LIXO','*Três: *lixo fechado, no lugar *certo.'),
(cena(AU,N(4),lambda im,t:lar(im,t,190,304,.9),S(fone(('FOTO!',),RX),92,248,0,.75),P('ANTES DA CHAVE',160,166,1.5,AM,21)),'FOTO','DA CASA','*Quatro: *foto da casa, antes de entregar a *chave.'),
(cena(EP,N(5),S(pneu,80,226,0,1.1),S(agua_,146,226,.6,1),S(lambda t:bomba(),212,226,1.2,1)),'REVISA','O CARRO','*Cinco: *pneu, *água, e *tanque.'),
(cena(ES,N(6),S(cnh,150,170,0,.9),S(praca(''),140,266,1.,.7)),'DOCUMENTO','E PEDÁGIO','*Seis: *documento, e dinheiro pro *pedágio.'),
(cena(SA,S(lambda t:rede(JO(t*.1,0,0)),135,240,0,1.2,3),P('ZZZ...',200,162,1.,CI,30),g=('dupla',1,2)),'O MAIS','ESQUECIDO','E o mais *esquecido: aquele *amigo dormindo na *rede!'),
(cena(AU,P('MANDA!',135,250,.3,VD,38),g=('trio',2,1,1)),'MANDA NO','GRUPO DA CASA','Manda no *grupo da casa!',dict(min=1.6))])
