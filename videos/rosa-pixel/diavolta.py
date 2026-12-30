"""Pior dia pra voltar (Motiva Costeira e Arteris, via SCTODODIA)."""
from cenas import *
NARRA=('festa',[(cena(FI,P('E O PIOR DIA?',135,190,1.6,VM,30),g=('trio',0,1)),'PASSOU A VIRADA','QUE DIA VOLTAR?','Passou a *virada no *Rosa? Qual o *pior *dia pra voltar?'),
(cena(FI,D('3','DOMINGO',135,206,2.,1.2),g=('trio',0,2)),'O PIOR É','DOMINGO','Na *BR-101=4 Sul, a previsão é *domingo, dia *três!'),
(cena(FI,P('221 MIL',135,170,.2,VM,46),P('NUM DIA SÓ',135,248,1.9,AM,26,3),g=('trio',0,2)),'QUANTO','CARRO!','São *221=5 *mil veículos num dia *só.'),
(cena(FI,D('2','SÁBADO',62,200,1.6,.95),P('NORTE DE SC',196,170,.3,PLV,17),P('PICO NO SÁBADO',160,270,1.8,VM,21,3),g=('trio',0,1)),'VAI PRO','NORTE?','Vai pro *norte do estado? Lá, o pico é *sábado, dia *dois.'),
(cena(EP,D('1','SEXTA',68,196,0,1),P('SEM DORMIR?',176,240,1.,VM,23),lambda im,t:cola(im,carro(AZ,'',t),170,312,.9,0,'b'),g=('trio',0,0)),'SEXTA,','ATENÇÃO','E na *sexta, cuidado com quem *virou a noite.'),
(cena(ES,D('4','SEGUNDA',68,200,0,1),P('MELHORA',192,220,1.4,VD,28),g=('trio',2,1)),'E NA','SEGUNDA?','*Segunda ainda tem movimento, mas o *pico já *passou.'),
(cena(AU,S(relog(6.6),84,188,0,.85),P('ANTES DAS 7H',168,276,1.2,AM,27),g=('trio',2,1)),'VAI NO','DOMINGO?','Vai no *domingo? Sai antes das *7 da manhã.'),
(cena(AU,lambda im,t:cola(im,fusca(t=t),135,310,1.2,0,'b'),P('COMENTA!',135,170,.4,AM,30)),'E TU,','VOLTA QUANDO?','E aí, tu volta que *dia?')])
