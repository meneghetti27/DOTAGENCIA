"""Historinha do falso aluguel (alertas da Polícia Civil e do Creci-SC)."""
from cenas import *
NARRA=('festa',[(cena(B,S(anuncio,135,212,0,1),g=('trio',2,2)),'VIRADA NO ROSA','A CASA PERFEITA','*Virada no *Rosa, e a turma achou a *casa *perfeita!'),
(cena(RA((60,150,190)),S(anuncio,135,206,0,1),P('BOM DEMAIS...',135,304,2.,AM,25),g=('trio',1,2)),'PÉ NA AREIA','E PISCINA','Pé na *areia, *piscina, e um preço... *bom *demais.'),
(cena(RA((40,120,90)),S(zap(('FAZ O PIX AGORA!',)),120,170,.6,1.05),S(zap(('TEM OUTRO','QUERENDO...')),150,246,1.6,1.05),g=('trio',1,1)),'O DONO','COM PRESSA','O dono tinha *pressa: faz o *Pix *agora, que tem *outro querendo!'),
(cena(RA((40,120,90)),S(fone(('PIX','FEITO')),135,220,0,1),g=('trio',2,1)),'E ELES','FIZERAM','Eles *fizeram.',dict(min=1.2)),
(cena(ES,lambda im,t:cola(im,dentro(t,[TU(t,2,1),MI(t,1,1),JO(t,2,1)],(110,206,222),'ROSA'),135,232+int(math.sin(t*18)),.9),lambda im,t:[nota(im,x,150-((t*30+k*14)%26),c) for k,(x,c) in enumerate(((30,VM),(236,AM),(210,VD)))] and None,g=('nada',)),'DIA 31','ESTRADA!','Dia *31,=3 mala no carro, e todo mundo *cantando.'),
(cena(AU,lambda im,t:lar(im,t,190,304,1.5),lambda im,t:cola(im,vovo(t),84,308,1,0,'b') if t>1.5 else None,P('POIS NÃO?',84,144,2.4,BR,24),g=('trio',1,2)),'ABRIU A','PORTA...','Chegaram no endereço, e quem abriu a porta... foi uma *vovó de *pantufa!'),
(cena(AU,lambda im,t:lar(im,t,190,304,1.5),lambda im,t:cola(im,vovo(t),84,308,1,0,'b'),P('É MINHA!',84,144,.4,VM,27),g=('trio',0,2)),'A CASA','ERA DELA','A casa era *dela, e *nunca foi pra *alugar.'),
(cena(RA((150,40,60)),S(anuncio,135,212,0,1),X(135,212,.8,60),P('GOLPE!',135,300,1.,VM,38),g=('trio',0,2)),'E AS','FOTOS?','As fotos? *Copiadas da *internet!'),
(cena(RA((60,90,170)),P('NOME DA CONTA',135,160,1.2,AM,25,-2),P('PESQUISA AS FOTOS',135,220,2.5,CI,22,2),P('VÍDEO AO VIVO',135,282,3.6,VD,26,-2),g=('trio',2,1)),'ANTES','DO PIX','Então, *antes do *Pix: confere o *nome da conta, pesquisa as *fotos, e pede um *vídeo ao *vivo.'),
(cena(RA((190,70,50)),P('AVISA O BANCO',135,176,.9,VM,28),P('FAZ O BOLETIM',135,256,2.,AZ,27,3),g=('pm',0,1)),'CAIU NO','GOLPE?','Caiu no golpe? Avisa o *banco na *hora, e faz o *boletim!')])
