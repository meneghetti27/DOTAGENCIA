"""Volta de ônibus (Garopaba Trip, DeÔnibus e Penha; horários mudam)."""
from cenas import *
NARRA=('festa',[(cena(ES,lambda im,t:cola(im,onibus(t,(150,80,170),'ROSA'),135,308,1,0,'b'),P('DE BUSÃO?',135,176,1.5,AM,32)),'PASSOU A VIRADA','VOLTA DE ÔNIBUS','Passou a *virada no *Rosa, e vai voltar de *ônibus?'),
(cena(ES,lambda im,t:cola(im,onibus(t,(40,110,200),'P. ALEGRE'),135,308,1,0,'b'),P('SAI DE GAROPABA',135,172,1.5,PLV,25),g=('trio',2,1)),'PRA PORTO','ALEGRE','Pra *Porto *Alegre, tem ônibus saindo de *Garopaba.'),
(cena(ES,lambda im,t:cola(im,onibus(t,(200,60,70),'FLORIPA'),135,308,1,0,'b'),P('2 HORAS',135,172,1.6,AM,34),g=('trio',2,1)),'PRA','FLORIPA','Pra *Floripa também, e são umas *duas *horas de viagem.'),
(cena(MO,lambda im,t:cola(im,onibus(t,(40,150,90),'GRÁTIS'),135,318,.95,0,'b'),P('R$ 0',160,166,1.8,VD,40),g=('trio',2,2)),'DO ROSA ATÉ','GAROPABA','E do Rosa até *Garopaba? Tem ônibus de *graça!'),
(cena(MO,S(relog(1),84,206,0,.9),P('ÚLTIMO: 13H',160,264,2.6,VM,26),P('FERIADO E FDS',178,160,.6,AM,18,3),g=('trio',0,2)),'MAS ACABA','CEDO','Só que em *feriado e fim de *semana, o último volta *uma da tarde.'),
(cena(MO,lambda im,t:cola(im,onibus(t,(40,150,90),'GRÁTIS'),135,318,.95,0,'b'),P('FORA DO CENTRINHO',135,170,.7,VM,21),g=('trio',0,1)),'E ELE','NÃO ENTRA','E ele *não entra no *Centrinho.'),
(cena(EP,lambda im,t:cola(im,carro(AM,'taxi',t),135,308,1.2,0,'b'),P('PLANO B: TÁXI',135,176,.9,AM,26),g=('trio',0,1)),'PERDEU?','VAI DE TÁXI','*Perdeu? Vai precisar de *carro ou *táxi.'),
(cena(RA((60,110,180)),S(lambda t:passagem(),135,210,0,1.3,-4),P('CHEGA CEDO',135,292,1.6,VD,28),g=('trio',2,1)),'COMPRA','ANTES','Então compra a *passagem *antes, e chega *cedo.'),
(cena(AU,lambda im,t:cola(im,onibus(t,(150,80,170),'TCHAU'),135,308,1,0,'b'),P('MANDA AÍ!',135,172,.4,AM,30)),'MANDA PRA','TURMA DO BUSÃO','Manda pra quem vai de *busão!')])
