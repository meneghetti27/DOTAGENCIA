"""Melhor horário da volta (Motiva Costeira, via SCTODODIA, 21/12/2026)."""
from cenas import *
NARRA=('festa',[(cena(FI,P('QUE HORAS?',135,190,1.6,AM,34)),'PASSOU A VIRADA','E PRA VOLTAR?','Passou a *virada no *Rosa? Qual a *melhor *hora pra voltar?'),
(cena(EP,lambda im,t:verde(im,'BR-101 SUL',135,176,t-.2,30),P('A DICA',135,250,1.7,AM,30,3)),'QUEM CUIDA','DA RODOVIA','A *concessionária da *BR-101=4 já deu a *dica.'),
(cena(AU,S(relog(6.6),84,188,0,.85),P('ANTES DAS 7H',168,272,.4,AM,27),g=('trio',2,1)),'OU BEM','CEDO','*Antes das *7 da manhã,',dict(min=1.6)),
(cena(EN,S(relog(8.2),84,188,0,.85),P('DEPOIS DAS 20H',160,272,.4,RX,25),g=('trio',2,1)),'OU DE','NOITE','ou *depois das *8 da noite.',dict(min=1.6)),
(cena(ES,D('4','SEGUNDA',84,200,0,1),P('ATÉ DIA 4',170,262,.6,VD,28)),'VALE ATÉ','SEGUNDA','Vale até *segunda, dia *quatro.'),
(cena(FI,P('PACIÊNCIA!',135,190,1.1,VM,34),g=('trio',0,1)),'SAIU NO','MEIO DO DIA?','Saiu no *meio do dia? Prepara a *paciência!'),
(cena(SC,S(relog(10),84,216,0,.8),P('DORME BEM',176,180,.7,AZ,25),P('SEM BEBER',176,252,1.6,VM,25,3),g=('dupla',0,0)),'VAI SAIR','CEDO?','Vai sair *cedo? *Dorme bem, e *não *bebe na véspera.'),
(cena(EN,lambda im,t:lar(im,t,60,302,1),lambda im,t:cola(im,carro(VM,'',0),180,308,1.1,0,'b'),P('JÁ PRONTO',150,160,.7,VD,28),g=('trio',2,1)),'CARRO PRONTO','DE NOITE','E deixa o *carro *pronto de noite.'),
(cena(AU,lambda im,t:cola(im,fusca(t=t),135,310,1.2,0,'b'),P('MANDA AÍ!',135,170,.4,AM,30)),'AVISA','O MOTORISTA','Manda pro *motorista da turma!')])
