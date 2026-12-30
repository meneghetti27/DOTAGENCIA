"""Lei dos fogos de Imbituba, 5.182/2020 (imbituba.sc, Engeplus, Notisul)."""
from cenas import *
NARRA=('festa',[(cena(BN,S(rojao,135,214,0,1.2),X(135,214,1.8,50),P('PROIBIDO?',135,296,2.4,VM,28),g=('trio',1,2)),'VIRADA NO ROSA','FOGO COM BARULHO','*Virada no *Rosa: sabia que fogos com *barulho são *proibidos?'),
(cena(RA((50,70,150)),S(lambda t:papel_lei(),135,212,0,1.15),P('DESDE 2020',135,294,1.2,AM,28),g=('pm',0,1)),'É LEI','EM IMBITUBA','É *lei em *Imbituba, desde *2020.=4'),
(cena(SA,S(lambda t:som_(t),200,322,0,.9,0,'b'),S(rojao,110,250,0,.9),X(110,250,.9,40),P('FESTA EM CASA TAMBÉM',150,152,1.4,VM,18),g=('trio',0,1)),'VALE PRA','TODO MUNDO','E vale pra *todo mundo, até pra festa em *casa!'),
(cena(RA((190,90,60)),lambda im,t:lar(im,t,135,310,1.2),P('LOJA',124,236,-1,AZ,18,0),P('NÃO VENDE',135,160,.7,VM,30),S(rojao,206,250,0,.8),X(206,250,1.,30),g=('dupla',0,1)),'NEM AS','LOJAS','Nem as *lojas podem *vender.'),
(cena(BN,FG_((50,150,40),(135,186,40),(216,146,44)),P('BAIXO RUÍDO',135,264,1.8,VD,27),g=('trio',2,1,1)),'FOGOS DA','PREFEITURA','No ano passado, a queima da *prefeitura já foi de *baixo *ruído.'),
(cena(SC,S(lambda t:cachorro(t*.3),92,322,0,1.2,0,'b'),lambda im,t:cola(im,(q:=JO(t,2,1)).resize((q.width//2,q.height//2),0),196,322,1,0,'b'),P('OBRIGADO!',156,152,.6,VD,26,3),g=('mina',2,1)),'QUEM','AGRADECE?','Quem agradece? Os *cachorros, os *bebês, e os *bichos do mato.'),
(cena(BT_,P('CURTE O SHOW!',135,260,.8,AM,28),g=('trio',2,1,1)),'DEIXA O','ROJÃO PRA LÁ','Então deixa o *rojão pra lá, e *curte o show!')])
