"""Criança e cachorro na estrada (Contran 819/2021 e CTB, via Portal do Trânsito)."""
from cenas import *
NARRA=('festa',[(cena(ES,lambda im,t:cola(im,carro(CI,'',t),105,310,1.1,0,'b'),S(lambda t:cachorro(t),214,316,0,.9,0,'b'),P('OLHA ISSO!',135,170,1.9,AM,30),g=('trio',1,2)),'VOLTA DA VIRADA','CRIANÇA E PET','Volta da *virada no *Rosa, com *criança ou *cachorro? Olha *isso!'),
(cena(RA((60,120,190)),S(cadeira,135,216,0,1.5),P('NO BANCO DE TRÁS',135,304,1.2,AM,21),g=('mina',2,1)),'CRIANÇA','PEQUENA','*Criança pequena vai no banco de *trás, com a *cadeirinha certa pra idade.'),
(cena(EP,S(cadeira,70,222,0,.9),X(70,222,.4,34),P('R$ 293,47',170,216,1.,VM,31),g=('pm',0,1)),'SEM A','CADEIRINHA','*Sem ela, são *293=5 *reais de *multa.'),
(cena(lambda t:EP(t),lambda im,t:cola(im,dentro(t,[MI(t,0,2),cachorro_b(t)],AZ,'ROSA'),135,226,.86),X(166,200,1.6,24),P('MULTA!',200,302,1.8,VM,26),g=('pm',0,1)),'CACHORRO','NO COLO?','*Cachorro no *colo do motorista? Dá *multa também!'),
(cena(EP,lambda im,t:pickup(im,t),X(92,214,1.,38),P('OUTRA MULTA!',160,160,1.2,VM,24),g=('pm',0,1)),'SOLTO NA','CAÇAMBA?','*Solto na *caçamba? *Outra multa!'),
(cena(RA((60,150,110)),S(trans,135,222,0,1.3),P('ASSIM SIM!',135,304,.9,VD,27),g=('trio',2,1)),'O JEITO','CERTO','Usa *caixa de transporte, ou *cinto próprio.'),
(cena(MO,S(agua_,96,226,0,1.2),S(lambda t:cachorro(t),180,300,0,1,0,'b'),P('PAUSA!',150,160,.4,CI,30),g=('trio',2,1)),'FAZ','PARADAS','Faz *paradas, com *água pra todo mundo.'),
(cena(EP,solzao(216,168,24),lambda im,t:cola(im,carro(VM,'',0),120,308,1.2,0,'b'),X(120,264,1.2,44),P('NUNCA!',90,178,.4,VM,34),g=('trio',0,2)),'CARRO','FECHADO','E *nunca deixa *ninguém no carro *fechado!')])
