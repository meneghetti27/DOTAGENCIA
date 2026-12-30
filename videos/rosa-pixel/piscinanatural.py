"""A piscina escondida nas pedras do Rosa Norte (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('festa',[(cena(PN,P('DE GRAÇA',84,160,1.,VD,28),g=('trio',2,2)),'A PISCINA','ESCONDIDA','O Rosa tem uma *piscina *escondida no meio das *pedras!'),
(cena(mapa_(''),lambda im,t:seta(im,176,122,-60,VM,1.),P('ROSA NORTE',172,176,.7,AZ,24,3),g=('trio',1,1)),'ONDE','FICA?','Fica no canto do *Rosa *Norte.'),
(cena(MO,P('5 A 10 MIN',135,170,.8,AM,30),g=('dupla',2,1)),'COMO','CHEGA?','Pega a trilha da Praia *Vermelha. Uns *cinco minutos depois, desvia pelas *pedras.'),
(cena(PN,P('MARÉ BAIXA',84,160,.6,AZ,26),P('MAR CALMO',190,206,1.3,VD,25,3),g=('dupla',2,1)),'QUANDO','IR?','Só com *maré *baixa, e mar *calmo.'),
(cena(PN,P('PERIGO!',135,170,.6,VM,38),g=('trio',0,2)),'MAR','AGITADO?','Mar *agitado? *Não vai: a onda bate em *cima da pedra.'),
(cena(B,S(lambda t:prancha(100),110,330,0,1,8,'b'),P('POUCO SURFISTA',135,166,1.,AM,23),g=('solo',2,1)),'O','MACETE','Um macete: *pouco surfista no mar, é sinal de *pouca onda.'),
(cena(MO,S(lambda t:tenis(),150,262,0,1.2),P('ESCORREGA',135,170,.8,LJ,28),g=('dupla',0,1)),'VAI DE','TÊNIS','E a pedra *escorrega: vai de *tênis, e *nunca sozinho.'),
(cena(PN,P('SALVA ESSE',135,170,.6,AM,30),g=('trio',2,1,1)),'JÁ','CONHECIA?','Tu já *conhecia essa piscina?')])
