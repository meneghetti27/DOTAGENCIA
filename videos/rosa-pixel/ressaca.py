"""Cuidados na ressaca (NSC Total e Canaltech; 192 = SAMU)."""
from cenas import *
NARRA=('festa',[(cena(SA,P('AI...',190,156,1.,VM,36),lambda im,t:lampada(im,t),g=('trio',0,0)),'VIRADA NO ROSA','E A RESSACA?','*Virada no *Rosa, e acordou de *ressaca? *Calma!'),
(cena(B,N(1,CI),S(agua_,135,222,0,1.5),P('AOS POUCOS',150,302,.8,AZ,22),g=('dupla',0,1)),'PRIMEIRO,','ÁGUA','*Primeiro: *água, e aos *poucos.'),
(cena(SA,N(2,AM),lambda im,t:mesa(im),S(ovo,216,302,1.,.8,0,'b'),S(lanche,70,302,0,1,0,'b'),S(lambda t:fruta(),146,302,.6,1,0,'b'),P('COMIDA LEVE',160,152,.7,VD,24),g=('trio',2,1)),'SEGUNDO,','COME LEVE','*Segundo: come coisa *leve. *Fruta, *pão, ou *ovo.'),
(cena(B,N(3,VD),solzao(226,160,20),S(lambda t:gsol(),135,322,0,1.1,0,'b'),g=('trio',0,1)),'TERCEIRO,','SOMBRA','*Terceiro: *sombra! Sol forte só *piora.'),
(cena(SA,S(cafe,135,232,0,1.4),P('NÃO CURA',160,300,1.1,VM,28),g=('dupla',0,1)),'E O','CAFÉ?','*Café ajuda? Acorda, mas *não cura.'),
(cena(B,X(170,262,.7,40),P('FICA NA AREIA',135,164,.9,VM,26),g=('trio',0,1)),'PASSANDO MAL?','NADA DE MAR','E nada de entrar no *mar passando mal.'),
(cena(SC,S(relog(3),135,214),P('DESCANSA!',135,298,1.4,VD,28),g=('dupla',0,0)),'SÓ O TEMPO','RESOLVE','Só o *tempo resolve. Então *descansa!'),
(cena(RA((190,60,50)),P('192',135,196,.6,VM,64,-4),P('SAMU',135,280,1.,BR,30,3),g=('trio',0,2)),'TÁ MUITO','MAL?','Tá muito *mal? Liga *192.=5')])
