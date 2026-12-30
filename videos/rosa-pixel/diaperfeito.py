"""Um dia perfeito no Rosa (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('festa',[(cena(B,P('SALVA ESSE',135,176,.9,AM,32),g=('trio',2,1,1)),'O DIA PERFEITO','NO ROSA','Só tem *um dia no Rosa? Faz *assim!'),
(cena(AB,S(relog(7),62,196,0,.75),P('PRAIA VAZIA',170,240,.9,CI,23),g=('dupla',2,1)),'7 DA MANHÃ','ROSA NORTE','*Sete da manhã: *Rosa *Norte, com a praia *vazia.'),
(cena(MO,S(relog(8),62,196,0,.75),P('VERMELHA',180,170,.8,VM,26),g=('dupla',2,1)),'8 E MEIA','TRILHA','*Oito e meia: trilha da Praia *Vermelha, antes do *calorão.'),
(cena(SA,S(relog(12),62,196,0,.75),P('CENTRINHO',180,166,.7,LJ,24),lambda im,t:mesa(im),g=('trio',2,1)),'MEIO-DIA','ALMOÇO','*Meio-dia: almoço no *Centrinho, longe do *sol.'),
(cena(LG,S(relog(3),62,196,0,.75),S(lambda t:caiaque(),160,290,0,1.1,0,'c',4),P('ÁGUA CALMA',184,166,.8,VD,23),g=('dupla',2,1)),'3 DA TARDE','LAGOA DO MEIO','*Três: *Lagoa do *Meio, de boia.'),
(cena(B,S(relog(5),62,196,0,.75),GS(VM,214,322,.9),P('ROSA SUL',150,262,.7,LJ,25),g=('dupla',2,1)),'5 DA TARDE','ROSA SUL','*Cinco: último *mergulho, no Rosa *Sul.'),
(cena(BT_,S(relog(7),62,196,0,.75),P('CAMINHO DO REI',135,284,.7,AM,20),g=('dupla',2,1)),'7 DA NOITE','PÔR DO SOL','*Sete: *pôr do sol, do alto do Caminho do *Rei.'),
(cena(MN,S(relog(9),62,196,0,.75),lambda im,t:[nota(im,x,200-((t*30+k*14)%26),c) for k,(x,c) in enumerate(((150,VM),(236,AM)))] and None,P('CENTRINHO',184,166,.6,RO1,24),g=('trio',2,1,1)),'9 DA NOITE','CENTRINHO','E de *noite, *Centrinho. *Faltou o quê?')])
