"""Como reconhecer um gaúcho no Rosa (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('festa',[(cena(B,P('5 SEGUNDOS',135,176,.9,AM,30),g=('trio',2,1)),'COMO ACHAR UM','GAÚCHO NO ROSA','Como reconhecer um *gaúcho no Rosa, em *cinco segundos!'),
(cena(B,N(1),S(lambda t:cuia(),206,280,0,1.6),solzao(220,160,18),P('36 GRAUS',130,166,1.,VM,26),g=('solo',2,1)),'MATE','NO CALORÃO','*Um: tá de *mate na mão, num calor de *trinta e *seis graus.'),
(cena(B,N(2,AZ),P('BAH!',150,190,.7,VD,54),g=('trio',1,2)),'CHEGOU','E JÁ DISSE','*Dois: viu o mar, e falou *bah.'),
(cena(MO,N(3,VD),P('LÁ É MELHOR?',150,166,1.,AM,23),g=('dupla',1,1)),'COMPARA','COM TUDO','*Três: compara com *Torres. E *perde a discussão.'),
(cena(SA,N(4,LJ),S(lambda t:churras(t),200,326,0,1.,0,'b'),P('EU ASSO',150,166,.8,VM,28),g=('dupla',2,1)),'MAL CHEGOU,','JÁ ASSOU','*Quatro: a casa tem *churrasqueira? É ele que *assa.'),
(cena(FI,N(5,RO1),P('SAIU ÀS 4',150,170,.9,CI,27),g=('trio',1,0)),'ORGULHO','DA ESTRADA','*Cinco: conta que saiu às *quatro da manhã, e *não pegou fila.'),
(cena(BT_,P('EU MORAVA AQUI',135,284,.8,AM,24),g=('solo',2,1)),'E A FRASE','FINAL','E no último dia, sempre: bah, eu *morava aqui.'),
(cena(B,P('MARCA ELE!',135,176,.5,VD,30),g=('trio',2,1,1)),'QUEM É','O TEU?','Marca o teu *gaúcho do Rosa!')])
