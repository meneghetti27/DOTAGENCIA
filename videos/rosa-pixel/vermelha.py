"""A praia onde carro não chega (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('misterio',[(cena(B,P('SEM CARRO',84,166,.7,VM,25),P('SEM PRÉDIO',186,230,1.4,LJ,25,3),g=('trio',1,2)),'A PRAIA','SÓ A PÉ','Do lado do Rosa tem uma praia onde carro *não chega.'),
(cena(MO,P('PRAIA VERMELHA',135,176,.5,VM,30),g=('trio',2,1)),'O NOME','DELA?','O nome dela? *Praia *Vermelha.'),
(cena(mapa_(''),lambda im,t:seta(im,176,122,-60,VM,1.),P('COMEÇA AQUI',172,170,.8,VM,22,3),g=('trio',1,1)),'A TRILHA','SAI DO NORTE','A trilha começa no canto do *Rosa *Norte.'),
(cena(MO,P('45 MIN',84,164,.7,AM,32),P('NÍVEL MÉDIO',180,232,1.6,LJ,24,3),g=('dupla',0,1)),'QUANTO','TEMPO?','São uns *quarenta e *cinco minutos, com *subida e escada.'),
(cena(B,solzao(214,160,24),P('SEM SOMBRA',110,176,.8,LJ,27),g=('trio',0,0)),'ATENÇÃO:','SOL FORTE','Quase toda no *sol: leva *água e *protetor.'),
(cena(B,X(135,230,.6,40),S(lambda t:cooler(),135,232,0,1.),g=('trio',0,2)),'LÁ NÃO TEM','NADA','Lá não tem *bar, nem *casa. Então leva o teu *lixo de volta.'),
(cena(BC,P('PEDRA LISA',135,170,.6,VM,28),g=('capa',0,1)),'CHOVEU?','OUTRO DIA','*Choveu? Deixa pra *outro dia.'),
(cena(B,P('BORA?',135,176,.5,AM,36),g=('trio',2,1,1)),'TU JÁ','FOI LÁ?','E tu, já foi na *Praia *Vermelha?')])
