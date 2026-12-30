"""Banho de mar no dia 1º (IMA/SC e Bombeiros via NSC Total)."""
from cenas import *
NARRA=('festa',[(cena(B,P('PODE OU NÃO?',135,264,1.2,AM,28),g=('trio',1,2)),'VIRADA NO ROSA','E O MAR?','*Virada no *Rosa: posso entrar no *mar no dia *primeiro?'),
(cena(BC,lambda im,t:nuvem_(im,t,135,178,0,1.3),P('CHOVEU FORTE?',135,286,.8,AZ,27),g=('capa',0,1)),'PRIMEIRO,','OLHA PRO CÉU','Primeiro, olha pro *céu: *choveu *forte?'),
(cena(BC,P('ESPERA',135,158,.1,VM,26),P('1 A 2 DIAS',135,222,.6,AM,36,3),g=('capa',0,1)),'ENTÃO','SEGURA','Então espera de *um a *dois *dias. A chuva leva *sujeira pro mar.'),
(cena(B,lambda im,t:band(im,146,320,VM,t,1.15),P('NEM ENTRA!',135,290,1.2,VM,28),g=('trio',0,2)),'DEPOIS,','A BANDEIRA','Depois, olha a *bandeira. *Vermelha? *Nem *entra!'),
(cena(B,lambda im,t:band(im,146,320,(40,40,56),t,1.15),P('SEM GUARDA-VIDAS',135,290,.6,(40,40,56),21),g=('trio',0,1)),'BANDEIRA','PRETA','*Preta: o posto tá *sem *guarda-vidas.'),
(cena(B,P('PRÓPRIO',135,182,2.2,VD,40),P('RELATÓRIO DE 28/12',135,270,1.4,BR,20,3),g=('trio',2,1)),'E A ÁGUA','TÁ LIMPA?','E a água tá *limpa? No último *relatório, o Rosa deu *próprio pra banho.'),
(cena(RA((40,110,160)),S(fone(('IMA','SC'),AZ),135,206,0,.85),P('MUDA TODA SEMANA',135,302,.9,AM,19,3),g=('trio',2,1)),'CONFERE','DE NOVO','Confere *de *novo no site do *Instituto do *Meio *Ambiente.'),
(cena(BN,P('NA AREIA!',135,264,.7,VM,34),g=('trio',0,1)),'E SE','BEBEU?','E se *bebeu, fica na *areia!')])
