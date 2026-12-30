"""Morar no Rosa: expectativa x realidade (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('festa',[(cena(BT_,P('SONHO',135,284,.8,VD,30),g=('dupla',2,1)),'MORAR NO ROSA','A VERDADE','Morar no *Rosa: *expectativa, e *realidade.'),
(cena(AB,P('EXPECTATIVA',135,166,.4,VD,26),S(lambda t:prancha(100),216,332,0,1,8,'b'),g=('solo',2,1)),'SURFE','TODO DIA','Expectativa: *surfar todo dia, antes do *trabalho.'),
(cena(SA,P('REALIDADE',135,166,.4,VM,28),S(notebook,206,322,0,1.1,0,'b'),g=('solo',0,0)),'REALIDADE:','BOLETO','Realidade: *boleto, e surfe só no *domingo.'),
(cena(B,P('EXPECTATIVA',135,166,.4,VD,26),GS(VM,206,326,.75),g=('dupla',2,1)),'VISITA','DOS AMIGOS','Expectativa: receber os *amigos.'),
(cena(SA,P('REALIDADE',135,166,.4,VM,28),lambda im,t:fila_(im,t,330,5,.6),g=('nada',)),'REALIDADE:','VIROU POUSADA','Realidade: tua casa virou *pousada, de *dezembro a *março.'),
(cena(LG,P('EXPECTATIVA',135,166,.4,VD,26),g=('mina',2,0)),'PAZ E','SILÊNCIO','Expectativa: *paz, o ano *inteiro.'),
(cena(MO,P('REALIDADE',84,166,.4,VM,27),lambda im,t:cola(im,carro(AM,'',t),200,ry(200)+14,.8,23,'b'),g=('dupla',0,2)),'REALIDADE:','PÃO NO VERÃO','Realidade: *quarenta minutos pra comprar *pão em janeiro.'),
(cena(BT_,P('VALE A PENA?',135,284,.8,AM,27),g=('trio',2,1)),'MAS AÍ','TEM ISSO','Mas aí tu olha *isso aqui... E tu, *moraria?')])
