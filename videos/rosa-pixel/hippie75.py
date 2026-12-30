"""Um hippie de 1975 acorda no Rosa de 2027 (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('festa',[(cena(BT_,HI(2,1,1),P('1975',135,284,.4,AM,40),g=('nada',)),'O HIPPIE QUE','DORMIU DEMAIS','Um *hippie dormiu no Rosa em *1975...=6'),
(cena(B,HI(1,2),P('2027',200,160,.4,CI,40,3),g=('nada',)),'E ACORDOU','EM 2027','e *acordou em *2027.=6'),
(cena(MO,lambda im,t:cola(im,carro(BR,'',t),216,ry(216)+12,.66,23,'b'),lambda im,t:cola(im,carro(AZ,'',t),130,ry(130)+12,.66,23,'b'),HI(1,2),P('CADÊ O MATO?',90,160,.8,VD,24),g=('nada',)),'CADÊ','A TRILHA?','Procurou a *trilha. Achou uma *fila de carro.'),
(cena(SA,S(fone(('PIX?',)),200,250,0,.9),HI(0,2),P('TROCO POR PEIXE',126,150,1.3,LJ,21),g=('nada',)),'QUIS PAGAR','COM PEIXE','Quis pagar o café com um *peixe. Pediram um *pix.'),
(cena(SA,S(lambda t:wifi(),205,236,0,1.),HI(1,2),P('É DE COMER?',120,150,1.2,AM,24),g=('nada',)),'PERGUNTARAM','DO WI-FI','Falaram a *senha do *wi-fi. Ele achou que era um *mantra.'),
(cena(SA,S(notebook,208,300,0,1.,0,'b'),lambda im,t:fig(im,MI(t,1,1),208,384,t) if 0 else None,HI(1,1),P('ISSO É TRABALHO?',135,150,1.3,VM,21),g=('nada',)),'CONHECEU UM','NÔMADE DIGITAL','Conheceu um cara que trabalha na *praia... *sem parar.'),
(cena(BT_,S(lambda t:prancha(100),226,330,0,1,8,'b'),HI(2,1,1),P('AH, BOM!',135,284,.8,VD,30),g=('nada',)),'MAS AÍ','VIU O MAR','Mas aí ele viu o *mar. E o mar tava *igualzinho.'),
(cena(BT_,HI(2,0),P('MAIS 5 MINUTOS',135,284,1.,AM,24),g=('nada',)),'E VOLTOU','A DORMIR','Tá bom, disse ele. E *voltou a dormir.')])
