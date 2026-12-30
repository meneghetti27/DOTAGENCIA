"""Pedágios Rosa-Porto Alegre (Sulinfoco, Folha Popular, Jornal do Comércio, HC Notícias)."""
from cenas import *
NARRA=('festa',[(cena(EP,lambda im,t:verde(im,'PORTO ALEGRE',135,170,t-1.6,28),lambda im,t:cola(im,fusca(t=t),135,310,1.2,0,'b')),'PASSOU A VIRADA','VOLTA PRA POA','Passou a *virada no *Rosa? Olha a volta pra *Porto *Alegre!'),
(cena(EP,S(praca(''),135,216),P('SÃO 7!',135,300,.6,VM,32),g=('trio',0,2)),'QUANTOS','PEDÁGIOS?','São *sete *pedágios no caminho.'),
(cena(ES,S(praca('R$ 3,00'),135,216),P('4 EM SC',135,300,.3,PLV,28),g=('trio',2,1)),'SANTA','CATARINA','*Quatro em Santa Catarina, a *3 *reais cada.'),
(cena(ES,S(praca('R$ 6,90'),135,216),P('3 NO RS',135,300,.3,VD,28),g=('trio',0,1)),'RIO GRANDE','DO SUL','E *três no Rio Grande do Sul, a *6,90.=3'),
(cena(RA((40,130,90)),P('R$ 32,70',135,196,.6,AM,50,-4),P('POR CARRO',135,282,1.6,BR,24,3)),'TOTAL','DA VOLTA','Total pro *carro: *32=3 reais e *70.'),
(cena(lambda t:ponte(dia(t,300),t),P('2 FAIXAS POR LADO',135,304,2.4,VD,19),g=('trio',2,1)),'E A PONTE','DE LAGUNA?','E a ponte de *Laguna? *Boa notícia: voltou a ter *duas *faixas pra cada lado!'),
(cena(lambda t:ponte(dia(t,300),t),P('SEM ACOSTAMENTO',135,304,.6,VM,19),g=('trio',0,1)),'MAS','ATENÇÃO','Mas ali o *acostamento segue *fechado.'),
(cena(FI,D('3','DOMINGO',84,200,0,1),X(84,204,.9,42),P('MAIS CHEIO',180,240,1.3,VM,24),g=('trio',0,1)),'EVITA','O DOMINGO','E evita o *domingo: é o dia *mais *cheio.'),
(cena(AU,lambda im,t:cola(im,carro(VM,'',t),135,310,1.2,0,'b'),P('BAH, MANDA!',135,170,.3,AM,30)),'MANDA PRA','GAUCHADA','Manda pra *gauchada!',dict(min=1.6))])
