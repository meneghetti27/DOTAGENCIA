"""Diário de um siri em janeiro (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('festa',[(cena(B,SI(1,1),P('DIÁRIO',66,160,.6,AM,26),g=('nada',)),'DIÁRIO DE','UM SIRI','*Diário de um *siri, na Praia do Rosa.'),
(cena(B,D('1','JANEIRO',70,190),SI(0,2),g=('nada',)),'DIA 1','ELES CHEGARAM','Dia *primeiro. Os *humanos chegaram. São *muitos.'),
(cena(B,GS(VM,48,316,.8),GS(AZ,128,306,.8,.4),GS(AM,206,320,.8,.8),P('ERA MINHA CASA',150,160,1.3,VM,22),SI(0,2,135,378,.9),g=('nada',)),'FINCARAM','UM GUARDA-SOL','Fincaram um *guarda-sol na minha *sala.'),
(cena(B,D('2','JANEIRO',70,190),S(chin(1,1),206,316,.5,.9,-14,'b'),SI(2,1,110,374,1.),g=('nada',)),'DIA 2','UM CHINELO','Dia *dois. Achei um *chinelo. Virou meu *quarto.'),
(cena(B,lambda im,t:[nota(im,x,170-((t*30+k*14)%30),c) for k,(x,c) in enumerate(((40,VM),(224,AM),(190,VD)))] and None,S(lambda t:caixa(t),206,320,0,.9,0,'b'),SI(0,0,100,374,1.),P('SÃO 7 DA MANHÃ',130,160,1.4,LJ,22),g=('nada',)),'DIA 3','SOM ALTO','Dia *três. Música *alta, às *sete da manhã.'),
(cena(B,lambda im,t:[cola(im,siri()(t),60+k*76,466,.72,0,'b') for k in range(3)] and None,S(lanche,135,250,.6,1.3),P('MIGALHA!',135,180,1.2,VD,28),g=('nada',)),'DIA 4','O LADO BOM','Dia *quatro. Caiu *sanduíche. Até que eles são *legais.'),
(cena(BT_,SI(1,1),P('E OS HUMANOS?',135,284,1.2,AM,24),g=('nada',)),'MARÇO,','QUE SILÊNCIO','Em *março vai ficar um *silêncio... Acho que vou sentir *falta.'),
(cena(B,SI(2,1,72,374,.9),lambda im,t:fig(im,MI(t,2,1),205,376,t),P('LEVA O LIXO!',135,164,.9,VD,26),g=('nada',)),'SÓ UM','PEDIDO','Só um *pedido: leva o teu *lixo. E o *chinelo eu fico.')])
