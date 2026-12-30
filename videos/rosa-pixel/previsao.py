"""Previsão da virada (HojeSC e HC Notícias, 28 e 29/12/2026)."""
from cenas import *
NARRA=('festa',[(cena(BCN,lambda im,t:nuvem_(im,t,135,170),P('OLHA ISSO!',135,284,1.2,AM,28),g=('capa',1,2)),'VIRADA NO ROSA','A PREVISÃO','Vai passar a *virada no *Rosa? Olha a *previsão!'),
(cena(BC,D('31','QUINTA'),lambda im,t:nuvem_(im,t,190,176,1,1.1),P('FRENTE FRIA',135,288,1.2,AZ,26),g=('capa',0,2)),'QUINTA','DIA 31','Dia *31:=3 *frente *fria, com *chuva e *temporal.'),
(cena(BN,FG_(),P('PERDE FORÇA',135,262,1.2,VD,26),g=('trio',2,1,1)),'E NA','MEIA-NOITE?','Na hora da virada, a chuva *perde *força.'),
(cena(BCN,lambda im,t:nuvem_(im,t,135,180,0,1.2),P('PANCADAS',135,284,.8,AM,28),g=('capa',0,1)),'MAS AINDA','PODE PINGAR','Mas ainda podem cair umas *pancadas.'),
(cena(BC,D('1','SEXTA'),lambda im,t:nuvem_(im,t,190,176,0,1.1),P('MAIS CHUVA',135,288,1.,AZ,28),g=('trio',0,1)),'E NO','DIA PRIMEIRO?','E o dia *primeiro? Previsão de *mais *chuva.'),
(cena(BC,D('2','SÁBADO'),lambda im,t:nuvem_(im,t,190,176,0,1.1),P('PERÍODOS DE CHUVA',135,288,.8,AZ,22),g=('capa',2,1)),'SÁBADO','DIA 2','Dia *dois: *períodos de chuva também.'),
(cena(RA((90,80,170)),S(fone(('TEMPO','HOJE?'),AZ),135,206,0,.85),P('OLHA DE NOVO',135,300,1.5,AM,22,3)),'A PREVISÃO','MUDA!','Previsão *muda rápido! Olha *de *novo antes de sair.'),
(cena(BCN,lambda im,t:nuvem_(im,t,135,170,1),P('SAI DA AREIA!',135,288,.8,VM,28),g=('capa',0,2)),'VIU RAIO?','SAI NA HORA','E com *raio, *sai da *areia na hora!')])
