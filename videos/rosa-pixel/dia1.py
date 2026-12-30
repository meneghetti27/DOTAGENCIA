"""O que fazer no dia 1º (Garopaba Trip e Pensanoevento)."""
from cenas import *
NARRA=('festa',[(cena(AU,D('1','SEXTA',135,206,0,1.1),P('FEZ O QUÊ?',135,294,1.5,VD,26)),'PASSOU A VIRADA','E AGORA?','Passou a *virada no *Rosa? E o que fazer no dia *primeiro?'),
(cena(B,solzao(60,176),S(lambda t:prancha(100),232,330,0,1,8,'b'),P('VAZIA!',150,262,.7,AM,32),g=('solo',2,1,1)),'DE MANHÃ','PRAIA','De *manhã, praia *vazia: muita gente ainda tá *dormindo.'),
(cena(LG,S(lambda t:caiaque(),135,286,0,1.2,0,'c',4),P('ÁGUA CALMA',135,158,1.7,VD,28)),'DEPOIS,','LAGOA DO MEIO','Depois, a *Lagoa do *Meio: água mais *calma, e mais *quentinha.'),
(cena(MO,P('PRAIA VERMELHA',140,160,1.4,VM,25),S(lambda t:tenis(),200,236,.4,1),g=('dupla',2,1)),'TÁ COM PERNA?','TRILHA!','Tá com perna? Tem *trilha do Rosa Norte até a *Praia *Vermelha.'),
(cena(MO,P('1,2 KM',90,166,.2,AM,36),P('COM SUBIDA',172,228,1.4,VM,25,3),g=('trio',0,1)),'QUANTO','ANDA?','É um *quilômetro e *duzentos, com *subida.'),
(cena(BC,lambda im,t:nuvem_(im,t,135,178,0,1.2),P('HOJE NÃO',135,288,.8,VM,30),g=('capa',0,1)),'CHOVEU?','DEIXA PRA LÁ','*Choveu? Deixa a trilha pra *outro dia.'),
(cena(PA(CO3),P('FELP 22 · PICO',135,170,1.4,VM,24,-2),P('SAMBA · BEN JOR',135,240,2.6,VD,22,2),P('22H',135,294,3.4,AM,26),g=('trio',2,1,1)),'E DE NOITE','TEM FESTA','E de noite tem *festa: *Felp *22=3 no Pico, e *samba no Ben Jor.'),
(cena(AU,S(relog(11),135,214),P('E TU?',135,300,.4,AM,28)),'ACORDA','QUE HORAS?','E tu, acorda que *horas?')])
