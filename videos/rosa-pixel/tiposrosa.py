"""5 tipos de pessoa na Praia do Rosa (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('festa',[(cena(B,P('5 TIPOS',135,180,.7,AM,40),g=('trio',2,1)),'5 TIPOS','DE PESSOA NO ROSA','*Cinco tipos de pessoa, na *Praia do *Rosa!'),
(cena(B,N(1),S(lambda t:prancha(110),216,332,0,1.1,6,'b'),P('NUNCA ENTROU',150,166,1.2,VM,23),g=('solo',2,1)),'O SURFISTA','DE AREIA','*Um: o *surfista que nunca *entrou no mar.'),
(cena(SA,N(2,AZ),S(notebook,206,322,0,1.1,0,'b'),P('MINUTINHO!',160,166,1.,CI,24),g=('mina',1,1)),'O NÔMADE','DIGITAL','*Dois: o nômade digital, em *reunião desde *terça.'),
(cena(B,N(3,VD),S(cooler,50,326,0,.9,0,'b'),S(mochila,216,326,.3,.9,0,'b'),GS(AM,160,300,.8,.6),P('SÓ O BÁSICO',160,166,1.3,LJ,23),g=('mina',2,1)),'A MÃE','DA MUDANÇA','*Três: a mãe que leva a *casa inteira pra areia.'),
(cena(B,N(4,LJ),lambda im,t:cola(im,boneco(0,(196,150,80),(220,70,70),0,1,pisc(t)),135,376,1,0,'b') if 0 else None,solzao(214,164,22),P('NÃO PRECISO',120,226,.9,VM,24),g=('solo',0,0)),'O','CAMARÃO','*Quatro: o que disse que *não precisava de *protetor.'),
(cena(BN,N(5,RO1),P('SÓ MAIS UMA',160,166,.9,AM,25),lambda im,t:[nota(im,x,220-((t*30+k*14)%26),c) for k,(x,c) in enumerate(((40,VM),(236,AM)))] and None,g=('trio',2,0,1)),'O INIMIGO','DO FIM','*Cinco: o *inimigo do *fim.'),
(cena(MO,P('BÔNUS',84,164,.5,VD,30),S(lambda t:cuia(),212,232,.6,1.3),g=('dupla',2,1)),'E O','BÔNUS','Bônus: o que veio pra *três dias... há *seis anos.'),
(cena(B,P('MARCA ELE',135,176,.5,AM,32),g=('trio',1,1,1)),'E TU,','QUAL É?','E tu, *qual desses é tu?')])
