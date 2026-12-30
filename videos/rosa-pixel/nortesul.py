"""Rosa Norte x Rosa Sul (Garopaba Trip; fogos via SCTODODIA)."""
from cenas import *
NARRA=('festa',[(cena(mapa_(''),P('NORTE',196,150,.8,AZ,26,3),P('SUL',196,290,1.7,LJ,28,-3)),'VIRADA NO ROSA','NORTE OU SUL?','*Virada no *Rosa: Rosa *Norte, ou Rosa *Sul?'),
(cena(BN,FG_(),P('NORTE TEM FOGOS',135,264,1.1,AZ,25),g=('trio',2,1,1)),'ROSA','NORTE','Rosa *Norte: é lá que a prefeitura anunciou *fogos!'),
(cena(MN,P('MORRO',90,164,.4,VM,30),P('CARRO LONGE',164,232,1.3,AM,24,3),g=('trio',0,1)),'MAS TEM','SUBIDA','Mas tem *morro, e o *carro fica *longe.'),
(cena(B,S(lambda t:gsol(),62,322,0,.9,0,'b'),lambda im,t:cola(im,carro(LJ,'',0),190,318,.9,0,'b'),P('MAIS ESTRUTURA',150,160,.9,LJ,23),g=('trio',2,1)),'ROSA','SUL','Rosa *Sul: mais *estrutura, e estacionamento *perto da areia.'),
(cena(B,P('LOTA!',84,166,.4,VM,34),P('FORA DA LISTA',160,240,1.6,AM,24,3),g=('trio',0,1)),'SÓ QUE','ELE LOTA','Só que ele *lota, e a praia *não tá na lista dos fogos.'),
(cena(mapa_(''),P('FOGOS',84,150,.3,AZ,28,3),FG_((210,170,36))),'QUER VER','OS FOGOS?','Quer ver os *fogos? *Norte.',dict(min=1.6)),
(cena(mapa_(''),P('MENOS CAMINHADA',150,284,.3,LJ,21,-3)),'QUER ANDAR','MENOS?','Quer *caminhar *menos? *Sul.',dict(min=1.6)),
(cena(LG,S(lambda t:caiaque(),135,286,0,1.2,0,'c',4),P('BEM NO MEIO',135,160,1.,VD,26)),'E NO MEIO','LAGOA DO MEIO','E no meio dos dois, a *Lagoa do *Meio.'),
(cena(mapa_(''),P('TIME NORTE',176,150,.6,AZ,24,3),P('TIME SUL',180,286,1.4,LJ,24,-3),g=('trio',1,1,1)),'E TU,','QUAL TIME?','E tu: time *Norte, ou time *Sul?')])
