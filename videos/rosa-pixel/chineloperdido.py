"""A jornada do chinelo perdido (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('triste',[(cena(B,S(chin(0,2),135,468,0,1.05,-8,'b',3),P('PERDIDO',72,160,.8,VM,26),g=('nada',)),'A HISTÓRIA DO','CHINELO PERDIDO','Essa é a história de um *chinelo, *perdido na Praia do Rosa.'),
(cena(SA,S(chin(2,1),100,468,0,1.05,-6,'b'),S(chin(2,1),176,468,0,1.05,6,'b'),P('UM PAR FELIZ',150,160,1.,VD,24),g=('nada',)),'ELE TINHA','UM PAR','Ele tinha um *par. Eram *inseparáveis.'),
(cena(MO,S(chin(0,2),200,ry(200),0,.8,30,'b',6),P('PLOFT!',84,164,.6,AM,32),g=('trio',2,1)),'ATÉ QUE,','NO MORRO...','Até que, na descida do *morro... a tira *soltou.'),
(cena(MN,S(chin(0,1),135,468,0,1.05,-10,'b'),P('OI?',208,170,1.,BR,28),g=('nada',)),'A TURMA','SEGUIU','A turma seguiu. E ele *ficou.'),
(cena(BC,S(chin(0,2),135,468,0,1.05,-10,'b'),g=('nada',)),'PEGOU','CHUVA','Pegou *chuva, sol, e um *siri tentou morar nele.'),
(cena(B,S(chin(1,2),110,468,0,1.05,-8,'b'),S(lambda t:cachorro_b(t),204,466,.3,1,0,'b'),P('NHAC!',190,180,1.2,VM,32),g=('nada',)),'CONHECEU','UM CACHORRO','Conheceu um *cachorro. Foi... *intenso.'),
(cena(BT_,S(chin(2,1),92,468,0,1.05,-6,'b'),S(lambda t:chinelo().transpose(Image.FLIP_LEFT_RIGHT),182,468,.5,1.05,8,'b'),P('PÉ TROCADO',135,284,1.4,RO1,26),g=('nada',)),'E ACHOU','OUTRO','Até que na areia ele achou *outro: também *sozinho, e também *esquerdo.'),
(cena(B,S(chin(2,1),226,330,0,.7,8,'b'),P('CADÊ O TEU?',135,166,.7,AM,28),g=('trio',1,1)),'E TU,','JÁ PERDEU?','E tu, já *perdeu um chinelo no Rosa?')])
