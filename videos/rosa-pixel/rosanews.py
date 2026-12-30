"""Plantão Rosa News: acabou o gelo (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('bola',[(cena(NEWS('URGENTE',lambda im,t:cola(im,saco(t,0,2),135,200,1.)),P('PLANTÃO',135,152,.3,AM,26),g=('mina',1,1)),'PLANTÃO','ROSA NEWS','*Interrompemos o teu *banho de mar, com o *plantão Rosa News!'),
(cena(NEWS('ACABOU O GELO',lambda im,t:cola(im,saco(t,0,2),135,196,1.1)),g=('mina',1,2)),'URGENTE!','ACABOU O GELO','*Urgente: acabou o *gelo no *Centrinho!'),
(cena(NEWS('CERVEJA QUENTE',lambda im,t:cola(im,cooler(),135,200,1.3)),g=('trio',0,2)),'POPULAÇÃO','EM PÂNICO','A população está em *pânico, com a bebida *morna na mão.'),
(cena(NEWS('TRÂNSITO',lambda im,t:[cola(im,carro(c,'',t),75+k*60,230-k*8,.5,0,'b') for k,c in enumerate((VM,AM,AZ))]),P('0 KM/H',135,164,.8,VM,28),g=('mina',1,1)),'TRÂNSITO','NO MORRO','No *trânsito: *lento no morro. *Muito lento. *Parado.'),
(cena(NEWS('ESPORTE',lambda im,t:cola(im,prancha(100),135,200,1.)),P('CAIU DE PÉ',135,240,1.3,VD,22),g=('solo',2,1)),'NO','ESPORTE','No *esporte: turista fica em pé na prancha por *dois segundos.'),
(cena(NEWS('ECONOMIA',lambda im,t:cola(im,pastel(2),135,190,1.2)),P('SUBIU!',135,236,1.,VM,28),g=('mina',1,2)),'NA','ECONOMIA','Na *economia: *pastel em alta, *carteira em queda.'),
(cena(NEWS('PREVISÃO',lambda im,t:nuvem_(im,t,135,176,0,.9)),P('SOL OU CHUVA',135,240,1.,CI,22),g=('mina',2,1)),'E A','PREVISÃO?','E a *previsão: sol, *chuva, ou os *dois ao mesmo tempo.'),
(cena(NEWS('E TU?'),P('MANDA A TUA',135,196,.5,AM,28),g=('trio',2,1,1)),'QUAL É A','TUA NOTÍCIA?','E tu, qual é a *notícia do teu verão no Rosa?')])
