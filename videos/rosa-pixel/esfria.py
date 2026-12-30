"""Queda de temperatura na virada (HC Notícias e HojeSC)."""
from cenas import *
NARRA=('festa',[(cena(BN,S(lambda t:casaco(t),135,212,0,1.1),P('LEVA CASACO',135,290,1.2,AM,28),g=('gelado',1,2)),'VIRADA NO ROSA','VAI ESFRIAR?','*Virada no *Rosa: prepara o *casaco!'),
(cena(B,solzao(212,170,28),S(termo(.95,VM),70,220),P('36 GRAUS',176,262,1.1,VM,34),g=('trio',1,1)),'QUARTA','CALORÃO','Na *quarta, *36=3 graus no Litoral Sul.'),
(cena(BC,S(termo(.4,AZ),70,220),P('23 GRAUS',176,250,1.4,AZ,34),g=('gelado',0,2)),'QUINTA','DESPENCA','Na *quinta? A máxima cai pra *23!=3'),
(cena(RA((40,90,170)),P('36',74,200,.1,VM,54,-4),lambda im,t:seta(im,135,202,0,BR),P('23',198,206,.7,CI,54,4),P('13 GRAUS A MENOS',135,284,1.,AM,23),g=('gelado',1,2)),'DE UM DIA','PRO OUTRO','São *13 graus a *menos, de um dia pro outro.'),
(cena(MN,S(termo(.3,AZ),70,214),P('MÍNIMA: 19',176,240,1.8,AZ,30),g=('gelado',0,1)),'AQUI DO LADO','EM GAROPABA','Em *Garopaba, aqui do lado, a mínima é *19.'),
(cena(BCN,lambda im,t:nuvem_(im,t,135,180,0,1.2),P('BRRR!',135,286,.9,CI,40),g=('gelado',0,2)),'COM VENTO','PIORA','Com *vento e roupa *molhada, parece bem menos.'),
(cena(SA,S(lambda t:casaco(t),190,220),S(lambda t:tenis(),70,280,1.,1),P('ROUPA SECA',176,300,1.2,VD,24),g=('dupla',2,1)),'BOTA NA','MALA','Então leva um *casaco, e uma roupa *seca.'),
(cena(BT_,P('AVISA LÁ!',135,262,.5,AM,34)),'AVISA QUEM','SÓ LEVOU BIQUÍNI','E avisa quem só botou *biquíni na mala!')])
