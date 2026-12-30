"""Álcool e direção (CTB; Correio Braziliense, Canaltech)."""
from cenas import *
NARRA=('festa',[(cena(EN,lambda im,t:cola(im,carro(AZ,'',0),135,308,1.2,0,'b'),P('QUANDO DÁ?',135,180,1.7,AM,30),g=('trio',0,1)),'BEBEU NA','VIRADA DO ROSA?','*Bebeu na *virada do *Rosa? Quando dá pra *dirigir?'),
(cena(SC,S(relog(4),135,210),P('DEPENDE',135,298,1.4,VM,30),g=('trio',0,1)),'NÃO EXISTE','HORA CERTA','*Não existe hora *certa: depende do *corpo, e de *quanto tu bebeu.'),
(cena(RA((150,40,70)),P('ATÉ 24 HORAS',135,196,2.,VM,36),P('NO SANGUE',135,268,1.2,BR,24,3),g=('trio',0,2)),'O ÁLCOOL','DEMORA','O álcool pode ficar no *sangue até *24=3 *horas.'),
(cena(SA,S(cafe,88,226,0,1.2),lambda im,t:chuveiro(im,200,176,t),X(88,230,1.5,34),X(200,214,1.8,34),P('NÃO ACELERA',135,298,2.1,VM,24),g=('trio',0,1)),'CAFÉ?','BANHO GELADO?','*Café? *Banho gelado? *Não aceleram nada!'),
(cena(EN,P('R$ 2.934,70',135,196,.9,VM,42,-4),P('DE MULTA',135,276,1.5,AM,26,3),g=('pm',0,1)),'E A MULTA','DÓI','E a multa *dói: *2.934=7 *reais.'),
(cena(EN,S(cnh,135,212,0,1.3),X(135,214,.8,46),P('12 MESES',135,296,.5,AM,30),g=('pm',0,1)),'E SEM','CARTEIRA','Mais *12 *meses sem *carteira.'),
(cena(EN,S(bafo,135,210,0,1.4),P('MESMA MULTA',135,294,1.2,VM,28),g=('pm',0,2)),'RECUSOU O','BAFÔMETRO?','Recusou o *bafômetro? *Mesma multa!'),
(cena(AU,S(chave,135,206,0,1.4,0,'c',6),P('PASSA A CHAVE',135,290,.6,VD,28),g=('trio',2,1)),'NA DÚVIDA,','PASSA A CHAVE','Na dúvida, passa a *chave pra quem *não *bebeu.')])
