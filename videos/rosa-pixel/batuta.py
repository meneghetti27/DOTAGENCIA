"""A ilha que todo mundo vê e quase ninguém pisa (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('misterio',[(cena(IL,P('?',206,170,.9,AM,50),g=('trio',1,2)),'A ILHA QUE','NINGUÉM PISA','Todo mundo *vê essa ilha. Quase *ninguém *pisa nela.'),
(cena(IL,P('ILHA DO BATUTA',135,160,.6,AZ,26),g=('trio',1,1)),'O NOME','É BOM','É a *Ilha do *Batuta!'),
(cena(MO,P('DA TRILHA DO LUZ',135,170,.8,VD,23),g=('dupla',2,1)),'DE ONDE','SE VÊ?','Dá pra ver da trilha da Praia do *Luz, e de *Ibiraquera.'),
(cena(IL,X(135,220,.7,44),P('A PÉ, NÃO',135,296,1.2,VM,27),g=('nada',)),'DÁ PRA IR','A PÉ?','Dá pra ir a *pé? *Não: tem *mar no meio.'),
(cena(IL,lambda im,t:cola(im,barco(VM),70+int(t*14)%130,300+int(math.sin(t*4)*3),.9),P('SÓ DE BARCO',135,160,.7,AM,26),g=('nada',)),'E COMO','CHEGA?','Só de *barco, com quem *conhece.'),
(cena(IL,lambda im,t:[ImageDraw.Draw(im).line((60+k*50+int(t*20)%40,176-k%2*14,68+k*50+int(t*20)%40,168-k%2*14,76+k*50+int(t*20)%40,176-k%2*14),fill=PT,width=3) for k in range(4)] and None,P('NINHO',84,290,.8,LJ,28),g=('nada',)),'QUEM MORA','LÁ?','E quem *mora lá são as *aves. A ilha é usada como *ninho.'),
(cena(IL,S(lambda t:cachorro_b(t),70,464,0,.9,0,'b'),P('NÃO VAI NADANDO',135,160,.7,VM,23),g=('nada',)),'E NADANDO?','NEM PENSA','E *nadando? Nem pensa: ali é mar *aberto.'),
(cena(IL,P('O QUE TEM LÁ?',135,160,.5,AM,25),g=('trio',1,1)),'O QUE TU','ACHA QUE TEM?','O que tu *imagina que tem lá?')])
