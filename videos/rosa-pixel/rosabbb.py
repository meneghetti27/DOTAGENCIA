"""O Rosa no BBB (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('bola',[(cena(SA,S(TV(BT_,'BBB 26',AZ),150,250,0,1.1),g=('trio',2,2)),'TEVE ROSA','NO BBB!','Tu sabia que teve *Praia do *Rosa no *BBB?'),
(cena(RA((60,90,190)),S(TV(B,'SAMIRA',RO2),135,226,0,1.2),g=('trio',1,1)),'QUEM','FOI?','A *Samira, do BBB *vinte e *seis.'),
(cena(B,P('MORADORA',135,176,.8,VD,30),g=('trio',2,1)),'ELA MORAVA','AQUI','Quando entrou na casa, ela era *moradora do *Rosa.'),
(cena(MO,P('SEM MORRO',90,164,.8,AM,28),P('SEM MAR',190,230,1.5,CI,28,3),g=('trio',0,2)),'TROCOU','ISSO AQUI','Trocou *isso aqui, por uma casa *sem mar e *sem morro!'),
(cena(RA((190,60,120)),P('ROSA NORTE',90,176,.7,AZ,24),P('ROSA SUL',186,240,1.4,LJ,24,3),g=('trio',2,2,1)),'E SE O BBB','FOSSE AQUI?','Agora imagina um *Big Brother aqui: casa *Norte, contra casa *Sul.'),
(cena(MO,P('PROVA DO LÍDER',135,166,.6,VM,25),lambda im,t:cola(im,cooler(),206,ry(206)+4,.8,0,'b'),g=('trio',1,2)),'PROVA','DO LÍDER','Prova do *líder: subir o morro com o *cooler *cheio.'),
(cena(SA,P('PAREDÃO',135,166,.6,VM,34),S(lambda t:caixa(t,preso=1),206,322,0,.9,0,'b'),g=('dupla',0,1)),'E O','PAREDÃO?','E no *paredão: quem levou *caixa de *som.'),
(cena(B,P('VOTA AÍ!',135,176,.6,AM,32),g=('trio',2,1,1)),'QUEM TU','BOTAVA NA CASA?','Quem da tua turma tu botava nessa *casa?')])
