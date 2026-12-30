"""O Rosa em 2050 (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('festa',[(cena(F5,P('2050',135,190,.2,CI,56),g=('trio',2,2,1)),'PRAIA DO ROSA','EM 2050','Praia do *Rosa, no ano de *2050!=4'),
(cena(F5,lambda im,t:cola(im,voa(VM,t),135,210+int(math.sin(t*5)*5),1.2),P('SEM VAGA',135,286,1.4,VM,28),g=('trio',1,2)),'O CARRO','JÁ VOA','O carro já *voa. E ainda *não tem vaga.'),
(cena(MN,lambda im,t:cola(im,voa(AM,t),120,ry(120)-20,1.1,20),P('AINDA SOFRE',84,160,1.2,LJ,26),g=('trio',0,1)),'MAS O','MORRO...','O *morro? O carro voador *também sofre.'),
(cena(F5,lambda im,t:drone(im,135,170+int(math.sin(t*4)*5),t,1.4,pastel(2)),P('R$ 400',204,280,1.4,VM,28,3),g=('trio',1,2)),'O PASTEL','VEM DE DRONE','O *pastel vem de *drone. E custa *quatrocentos reais.'),
(cena(F5,S(lambda t:rede(TU(t,2,0)),135,300,0,1.2),P('REDE AUTOMÁTICA',135,170,1.,AM,22),g=('nada',)),'A REDE','SE BALANÇA','A *rede se balança *sozinha.'),
(cena(F5,S(lambda t:cuia(),226,300,0,1.2),P('BAH!',84,170,.8,VD,38),g=('trio',2,1)),'E O GAÚCHO?','IGUAL','E o *gaúcho? Continua descendo com a *cuia na mão.'),
(cena(BN,lambda im,t:(cola(im,baleia(t),180,250,.8),jato(im,160,212,t)) and None,P('ELAS VOLTAM',100,160,1.2,CI,26),g=('trio',2,1)),'E AS','BALEIAS?','E no *inverno, as *baleias ainda *voltam. Tomara!'),
(cena(F5,P('E TU?',135,180,.6,AM,36),g=('trio',1,1)),'O QUE VAI','TER EM 2050?','E tu, o que acha que vai ter no Rosa em *2050?=4')])
