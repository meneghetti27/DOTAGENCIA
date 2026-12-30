"""A trilha que termina numa praia escondida (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('festa',[(cena(MO,P('TÚNEL DE ÁRVORE',135,170,.8,VD,25),g=('dupla',1,2)),'A TRILHA QUE','ACABA NO MAR','Tem uma trilha no Rosa que passa por um *túnel de *árvore, e acaba no *mar.'),
(cena(mapa_(''),P('COMEÇA NO SUL',150,284,.6,LJ,23,-3),g=('trio',1,1)),'DO ROSA SUL','PRA LUZ','Ela sai do *Rosa *Sul, e vai até a *Praia do *Luz.'),
(cena(MO,P('30 MIN',135,170,.7,AM,38),g=('trio',2,1)),'QUANTO','TEMPO?','São uns *trinta minutos, no nível *médio.'),
(cena(IL,P('ILHA DO BATUTA',135,160,1.,AZ,24),g=('dupla',2,1)),'E A','VISTA?','Lá do alto dá pra ver a *Ilha do *Batuta.'),
(cena(MO,P('DESCIDA FORTE',90,164,.7,VM,24),S(lambda t:tenis(),200,240,.9,1.1),g=('trio',0,2)),'VAI DE','TÊNIS','Tem uma *descida forte: vai de *tênis, não de *chinelo.'),
(cena(B,P('NÃO TEM BAR',135,176,.7,LJ,27),S(agua_,226,320,0,1,0,'b'),g=('dupla',1,1)),'LÁ NÃO','TEM NADA','A praia *não tem estrutura. Leva *água e *lanche.'),
(cena(LG,P('+10 MIN',84,170,.7,AM,28),P('IBIRAQUERA',180,230,1.3,VD,25,3),g=('trio',2,1)),'SOBROU','PERNA?','Sobrou perna? Mais *dez minutos pela areia, e tu tá em *Ibiraquera.'),
(cena(MO,P('LUZ',84,170,.5,AM,30),P('VERMELHA',186,230,1.,VM,28,3),g=('trio',1,1)),'QUAL','TRILHA?','E tu, trilha da *Luz, ou da *Vermelha?')])
