"""O morro do Rosa deu entrevista (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('festa',[(cena(BM(0,1),P('AO VIVO',135,290,.6,VM,20),g=('nada',)),'O MORRO DO ROSA','DEU ENTREVISTA','O *morro do Rosa finalmente aceitou dar uma *entrevista!'),
(cena(BM(1,1),P('EU FICO PARADO',135,290,1.6,AM,24),g=('nada',)),'MORRO,','COMO É A ROTINA?','*Morro, como é a tua *rotina? Eu fico *parado. Quem sofre é o *carro.'),
(cena(MO,lambda im,t:cola(im,fusca(t=t),110+int(math.sin(t*9)*2),ry(110)+14,1.1,23,'b'),P('MOTOR 1.0',86,160,.8,VM,27),g=('trio',0,2)),'O PIOR','QUE JÁ VIU?','Qual foi o *pior que tu já viu? Um *mil, com *cinco pessoas, *cooler e *ar ligado.'),
(cena(MO,lambda im,t:cola(im,fusca(t=-t).transpose(Image.FLIP_LEFT_RIGHT),60+int(t*40),ry(60+int(t*40))+14,1.1,23,'b'),P('DE RÉ!',84,160,.9,AM,34),g=('trio',2,2)),'E SUBIU?','SUBIU!','Subiu? *Subiu. De *ré!'),
(cena(MO,S(lambda t:gsol(AZ),226,250,0,.8,0,'b'),P('LÁ LÁ LÁ',80,166,.5,CI,24),g=('trio',2,0,1)),'E QUEM DESCE','A PÉ?','E quem desce a pé, *cantando?'),
(cena(MO,P('SOCORRO',84,164,.5,VM,28),g=('trio',0,2)),'VOLTA','CHORANDO','Esse volta a pé, *chorando.'),
(cena(BM(2,1),P('PRIMEIRA MARCHA',135,290,1.2,VD,24),g=('nada',)),'UM RECADO','PRO TURISTA?','Um recado pro *turista? *Primeira marcha, meu filho. E *fé!'),
(cena(MO,lambda im,t:cola(im,carro(AM,'',t),150,ry(150)+14,.9,23,'b'),g=('trio',1,1)),'E TU,','JÁ SOFREU?','E tu, já *sofreu no morro do Rosa?')])
