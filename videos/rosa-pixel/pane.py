"""Carro parado na BR-101 (Motiva Costeira; Portal do Trânsito; PRF 191)."""
from cenas import *
NARRA=('festa',[(cena(EP,pisca,P('PAROU!',135,180,1.6,VM,36),g=('trio',0,2)),'VOLTA DA VIRADA','O CARRO PAROU?','Na volta da *virada no *Rosa, o *carro *parou na *BR? Faz *assim.'),
(cena(EP,N(1),pisca,P('PISCA-ALERTA',150,186,1.6,LJ,27),g=('trio',0,1)),'VAI PRO','ACOSTAMENTO','*Um: vai pro *acostamento, e liga o *pisca-alerta.'),
(cena(EP,N(2),S(triang,72,276,0,.9),lambda im,t:cola(im,carro(AM,'',0),206,306,.9,0,'b'),P('30 PASSOS',150,186,1.4,AM,30),g=('trio',0,1)),'BOTA O','TRIÂNGULO','*Dois: *triângulo, a *30 *passos do carro, no mínimo.'),
(cena(lambda t:chuva(EN(t),t),S(triang,72,276,0,.9),lambda im,t:cola(im,carro(AM,'',0),206,306,.9,0,'b'),P('60 PASSOS',135,180,1.3,VM,34),g=('capa',0,1)),'NOITE OU','CHUVA?','De *noite, ou com *chuva, *dobra a distância.'),
(cena(EP,N(3),lambda im,t:cola(im,carro(AM,'',0),210,320,.8,0,'b'),P('LONGE DA PISTA',145,196,1.4,VD,25),g=('trio',0,1)),'TODO MUNDO','PRA FORA','*Três: todo mundo *sai, e fica *longe da pista.'),
(cena(RA((40,120,90)),N(4),S(fone(('0800','255','5550')),140,222,0,1.05),g=('trio',1,1)),'LIGA PRA','RODOVIA','*Quatro: liga *0800=2 *255=3 *5550.=4'),
(cena(RA((40,120,90)),P('0800 255 5550',135,180,-1,AM,32),P('24 HORAS',90,240,.5,VD,25),P('DE GRAÇA',176,292,1.4,AZ,23,3),g=('trio',2,1)),'ATENDE','SEMPRE','Atende *24=3 *horas, de *graça.'),
(cena(RA((40,60,130)),P('191',135,196,1.6,AZ,64,-4),P('PRF',135,280,.9,AM,30,3),g=('pm',0,1)),'DEU','ACIDENTE?','Deu *acidente? *Polícia Rodoviária: *191.=5'),
(cena(AU,S(fone(('0800','255','5550'),VM),135,220,0,1),g=('trio',2,1)),'SALVA','AGORA!','*Salva agora, que na hora *ninguém acha!')])
