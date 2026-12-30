"""Um dia no Rosa gastando quase nada (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('liso',[(cena(B,S(nota_('R$ 0'),135,220,0,1.2),g=('trio',2,2)),'UM DIA NO ROSA','QUASE DE GRAÇA','Dá pra passar um *dia no Rosa, gastando *quase *nada?'),
(cena(AB,S(relog(5),70,196,0,.8),P('NASCER DO SOL',170,250,1.,AM,22),g=('dupla',1,0)),'DÁ!','COMEÇA CEDO','*Dá! Começa com o *nascer do sol na praia: *zero reais.'),
(cena(PN,P('R$ 0',84,160,.6,VD,34),g=('dupla',2,1)),'DEPOIS,','PISCINA NATURAL','Depois, *piscina natural, se o mar tiver *calmo: *zero.'),
(cena(SA,S(lanche,96,302,0,1.4,0,'b'),S(lambda t:fruta(),200,300,.5,1.,0,'b'),P('LEVA DE CASA',135,170,1.,LJ,25),g=('trio',2,1)),'ALMOÇO','DE MERCADO','Almoço? *Sanduíche de mercado, feito em *casa.'),
(cena(LG,P('R$ 0',84,164,.6,VD,34),g=('trio',2,1)),'DE TARDE,','LAGOA DO MEIO','De tarde, *Lagoa do *Meio: *zero.'),
(cena(MO,P('A PÉ',84,164,.6,AM,32),P('R$ 0',190,226,1.2,VD,30,3),g=('dupla',2,1)),'NO FIM,','PÔR DO SOL','No fim, *pôr do sol no Caminho do *Rei. *Zero, e *perna.'),
(cena(MO,P('ESTACIONAMENTO',135,170,.7,VM,25),lambda im,t:cola(im,carro(VM,'',t),200,ry(200)+14,.8,23,'b'),g=('trio',0,2)),'O QUE','PESA?','O que pesa é o *estacionamento. Então deixa o *carro, e vai a *pé.'),
(cena(B,P('QUAL A TUA?',135,176,.5,AM,30),g=('trio',1,1)),'TUA DICA','DE LISO?','Qual é a tua dica pra *economizar no Rosa?')])
