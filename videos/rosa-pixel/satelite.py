"""O Rosa visto do espaço: 2003 a 2025 (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('misterio',[(cena(SAT(10,'2003'),g=('nada',)),'O ROSA VISTO','DO ESPAÇO','Olha a Praia do *Rosa, vista do *espaço, em *2003.=4'),
(cena(SAT(26,'2012'),g=('nada',)),'NOVE ANOS','DEPOIS','Agora, em *2012.=4'),
(cena(SAT(70,'2025'),g=('nada',)),'E EM','2025','E em *2025!=6'),
(cena(MO,lambda im,t:lar(im,t,70,ry(70)+8,.7),lambda im,t:lar(im,t,150,ry(150)+8,.7,(200,230,250)),lambda im,t:lar(im,t,230,ry(230)+8,.7,(250,220,230)),g=('trio',1,2)),'ONDE ERA','SÓ MATO','Onde não morava *ninguém, apareceram *casas, *ruas e passagens.'),
(cena(LG,P('LAGOA DO PIRI',90,164,.8,AZ,22),P('LAGOA DO MEIO',176,226,1.6,VD,22,3),g=('dupla',1,1)),'ENTRE AS','LAGOAS','Um exemplo é a área entre a Lagoa do *Piri e a Lagoa do *Meio.'),
(cena(B,P('5 MIL',84,170,.8,AM,34),P('15 A 20 MIL',170,240,2.2,VM,28,3),g=('trio',1,2)),'MORADOR X','VERÃO','São uns *cinco mil moradores. No *verão, passam até *vinte mil pessoas por *dia.'),
(cena(MO,P('600',135,176,.6,VD,54),g=('trio',1,2)),'HOSPEDAGENS','CERCA DE','E já são cerca de *seiscentas hospedagens.'),
(cena(BT_,P('MELHOR?',84,170,.6,VD,26),P('OU PIOR?',186,236,1.2,VM,26,3),g=('trio',1,1)),'O ROSA','MUDOU...','Pra ti, mudou pra *melhor, ou pra *pior?')])
