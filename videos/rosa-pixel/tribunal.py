"""Tribunal do Rosa: o caso do guarda-sol (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('misterio',[(cena(TRI,JZ(1,1),P('SILÊNCIO!',135,294,.9,AM,26),g=('nada',)),'TRIBUNAL','DO ROSA','Está aberta a sessão do *Tribunal do *Rosa!'),
(cena(TRI,JZ(0,1),P('RÉU',135,294,.5,VM,30),g=('solo',0,2)),'O CASO DO','GUARDA-SOL','O réu montou o *guarda-sol *colado no da vítima.'),
(cena(B,GS(VM,100,322,1.1),GS(AZ,150,322,1.1,.6),P('30 CENTÍMETROS',135,164,1.2,VM,24),g=('dupla',0,2)),'COM A PRAIA','VAZIA!','Com a praia *vazia! A *trinta centímetros!'),
(cena(TRI,JZ(1,1),P('E TINHA ESPAÇO',135,294,.8,AM,22),g=('mina',0,1)),'A VÍTIMA','FALOU','A vítima disse: eu ouvi até a *mastigação dele.'),
(cena(TRI,JZ(0,1),P('A SOMBRA ERA BOA',135,294,.8,LJ,21),g=('solo',1,1)),'E A','DEFESA?','A defesa: *excelência, a *sombra dela era *melhor.'),
(cena(TRI,JZ(1,2),S(lambda t:caixa(t),50,322,.2,.8,0,'b'),P('PIOROU',135,294,.9,VM,30),g=('solo',0,2)),'E ELE TINHA','CAIXA DE SOM','E tem mais: ele levou *caixa de *som.'),
(cena(TRI,JZ(1,1),P('CULPADO!',135,294,.7,VM,40),g=('solo',0,2)),'O','VEREDITO','*Culpado! Pena: buscar *gelo, no *morro, a *pé.'),
(cena(TRI,JZ(1,1),P('PRÓXIMO CASO?',135,294,.6,AM,26),g=('trio',1,1)),'QUEM TU','PROCESSAVA?','E tu, quem tu *processava na praia?')])
