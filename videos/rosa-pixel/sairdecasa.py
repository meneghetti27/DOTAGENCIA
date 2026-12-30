"""Que horas sair pra virada (Garopaba Trip, 12/12/2026)."""
from cenas import *
NARRA=('festa',[(cena(EN,S(relog(9),135,204,0,1),P('QUE HORAS?',135,290,.7,AM,30)),'VIRADA NO ROSA','HORA DE SAIR','*Virada no *Rosa: que *horas sair de *casa?'),
(cena(BN,FG_(),P('ROSA NORTE',135,262,.3,VD,30),g=('trio',2,1,1)),'ONDE TEM','FOGOS','O Rosa *Norte é o ponto dos *fogos.'),
(cena(MN,S(lambda t:proib(),200,318,0,1.1,0,'b'),lambda im,t:cola(im,carro(AZ,'',0),92,316,1,0,'b'),P('NAS LATERAIS NÃO',135,158,1.4,VM,23),g=('pm',0,1)),'PROIBIDO','ESTACIONAR','Só que ali é *proibido *estacionar nas laterais.'),
(cena(MO,P('ESTACIONAMENTO',135,158,.2,AZ,26),lambda im,t:cola(im,carro(VM,'',0),84,322,1,0,'b'),P('ANTES DO MORRO',168,226,1.3,AM,20,3)),'O PAGO','FICA LONGE','O estacionamento *pago fica *antes do *morro.'),
(cena(MN,P('15 MINUTOS',135,166,.9,AM,34),S(lambda t:tenis(),135,250,1.4,1.2)),'DALI ATÉ','O MAR','Dali até o mar, são uns *15 *minutos a *pé!'),
(cena(MN,P('CENTRINHO',88,158,.1,RX,24),P('40 MINUTOS',150,232,1.2,VM,34,3),g=('dupla',0,2)),'E DO','CENTRINHO?','E do *Centrinho? Pela rua, dá uns *40 *minutos.'),
(cena(EN,S(relog(10),135,206),P('2 HORAS ANTES',135,292,1.2,VD,28),g=('trio',2,1)),'A NOSSA','DICA','A nossa *dica: sai umas *duas *horas antes.'),
(cena(MN,S(lambda t:tenis(),80,196,0,1.1,-4),S(lambda t:lant(),190,226,.7,1.2,6)),'TÊNIS','E LANTERNA','Vai de *tênis, e leva *lanterna.'),
(cena(EN,lambda im,t:cola(im,carro(AM,'taxi',t),135,308,1.2,0,'b'),P('E A VOLTA?',135,176,.4,VM,30),g=('trio',2,1)),'COMBINA','A VOLTA','E combina a *volta antes de ir!')])
