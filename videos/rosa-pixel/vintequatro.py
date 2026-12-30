"""24 horas no Rosa em 30 segundos (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('festa',[(cena(AB,S(relog(6),62,196,0,.75),P('SÓ SURFISTA',118,266,1.2,CI,23),S(lambda t:prancha(100),226,332,0,1,8,'b'),g=('solo',2,1)),'24 HORAS','NO ROSA','*Vinte e *quatro horas no Rosa! *Seis da manhã: só *surfista.'),
(cena(B,S(relog(9),62,196,0,.75),P('CAFÉ',190,170,.7,AM,30),g=('dupla',1,0)),'9 DA MANHÃ','CAFÉ','*Nove: *café, e cara de *sono.'),
(cena(B,S(relog(11),62,196,0,.75),GS(VM,226,326,.8),GS(AZ,150,316,.7,.5),P('LOTOU',200,170,1.,VM,32),g=('trio',1,1)),'11 HORAS','LOTOU','*Onze: cadê a *areia que tava aqui?'),
(cena(B,S(relog(1),62,196,0,.75),solzao(210,160,24),S(lambda t:pastel(2),150,270,.4,1.),g=('trio',2,1)),'1 DA TARDE','FOME','*Uma da tarde: *pastel, sombra e *protetor.'),
(cena(LG,S(relog(4),62,196,0,.75),S(lambda t:caiaque(),160,290,0,1.1,0,'c',4),P('LAGOA',190,170,.7,VD,28),g=('dupla',2,1)),'4 DA TARDE','LAGOA DO MEIO','*Quatro: a turma migra pra *Lagoa do *Meio.'),
(cena(BT_,S(relog(7),62,196,0,.75),P('SILÊNCIO...',135,284,.8,AM,24),g=('trio',1,1)),'7 DA NOITE','PÔR DO SOL','*Sete: *pôr do sol, e todo mundo de *celular na mão.'),
(cena(MN,S(relog(10),62,196,0,.75),P('CENTRINHO',186,170,.7,RO1,24),lambda im,t:[nota(im,x,200-((t*30+k*14)%26),c) for k,(x,c) in enumerate(((150,VM),(236,AM)))] and None,g=('trio',2,1,1)),'10 DA NOITE','CENTRINHO','*Dez: *Centrinho *cheio.'),
(cena(BN,S(relog(3),62,196,0,.75),P('CADÊ A CASA?',176,170,.7,VM,23),g=('trio',0,2)),'3 DA MANHÃ','QUAL É A RUA?','*Três da manhã: ninguém lembra a *rua da pousada.'),
(cena(AB,S(relog(6),62,196,0,.75),S(lambda t:prancha(100),226,332,0,1,8,'b'),P('DE NOVO!',170,170,.5,AM,28),g=('solo',2,1)),'6 DA MANHÃ','TUDO DE NOVO','E às *seis, começa *tudo de novo. Qual é o *teu horário?')])
