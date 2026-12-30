"""O que fazer no Rosa com chuva (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('liso',[(cena(BC,P('E AGORA?',135,166,.8,AM,30),g=('capa',0,2)),'CHOVEU','NO ROSA!','Choveu no *Rosa. E *agora?'),
(cena(SA,N(1,CI),S(cafe,135,240,0,1.4),P('CENTRINHO',164,160,.8,LJ,24),g=('dupla',2,1)),'PRIMEIRO,','CAFÉ','*Um: *café demorado, no *Centrinho.'),
(cena(lambda t:chuva(ES(t),t),N(2,AM),P('IBIRAQUERA',150,164,.7,VD,26),lambda im,t:cola(im,carro(AZ,'',t),135,326,.9,0,'b'),g=('nada',)),'SEGUNDO,','PASSEIO DE CARRO','*Dois: volta de *carro, pra ver a *Lagoa de *Ibiraquera.'),
(cena(RA((60,100,160)),N(3,VD),lambda im,t:cola(im,baleia(t),135,226,1.2),P('DE GRAÇA',190,296,1.,AM,24,3),g=('nada',)),'TERCEIRO,','MUSEU DA BALEIA','*Três: *Museu da *Baleia, em Imbituba. A visita é *gratuita.'),
(cena(SA,P('VÊ SE ABRE',135,170,.6,VM,27),S(fone(('ABRE','HOJE?')),206,270,.4,.8),g=('dupla',1,1)),'MAS','LIGA ANTES','Mas é *feriado: *liga antes, pra ver se *abre.'),
(cena(SA,N(4,LJ),lambda im,t:mesa(im),P('JOGO E PANELA',160,170,.8,AM,23),g=('trio',2,1)),'QUARTO,','CASA CHEIA','*Quatro: *panela no fogo, e jogo de *carta.'),
(cena(BC,X(135,220,.6,40),lambda im,t:nuvem_(im,t,135,180,1,1.1),g=('capa',0,2)),'O QUE','NÃO FAZER','E o que *não fazer: *mar e *trilha com *raio.'),
(cena(BC,P('SOL OU CHUVA?',135,170,.6,CI,25),g=('trio',1,1)),'E TU, FAZ','O QUÊ?','E tu, faz o *quê, quando *chove no Rosa?')])
