"""O Rosa é Garopaba ou Imbituba? (lote de 1/1/2027)."""
from pecas_jan import *
NARRA=('festa',[(cena(B,P('GAROPABA?',88,170,.6,AZ,26),P('IMBITUBA?',180,236,1.3,LJ,26,3),g=('trio',1,2)),'O ROSA É DE','QUAL CIDADE?','A Praia do Rosa é *Garopaba, ou *Imbituba?'),
(cena(RA((60,120,190)),P('GAROPABA!',135,200,.6,AZ,36),g=('trio',2,1,1)),'MUITA GENTE','DIZ...','Muita gente responde: *Garopaba!'),
(cena(RA((60,120,190)),P('GAROPABA',135,200,-1,AZ,36),X(135,204,.4,44),P('IMBITUBA!',135,286,1.,VD,32),g=('trio',0,2)),'ERROU!','É IMBITUBA','*Errou. O Rosa é *Imbituba.'),
(cena(FI,lambda im,t:verde(im,'GAROPABA',135,180,t-.3,28),g=('trio',1,1)),'DE ONDE VEM','A CONFUSÃO?','Mas a confusão tem *motivo: *Garopaba tá logo ali do *lado.'),
(cena(BC,lambda im,t:cola(im,onibus(t),135,320,.9,0,'b'),g=('trio',1,1)),'ATÉ O ÔNIBUS','SAI DE LÁ','Até ônibus pra *Porto *Alegre a gente pega *lá.'),
(cena(MO,P('PRAIA VERMELHA',140,170,.8,VM,24),P('JÁ É GAROPABA',150,236,1.7,AZ,22,3),g=('dupla',1,2)),'E PASSANDO','O MORRO...','E passando o morro do *Norte, a *Praia *Vermelha já é apontada como *Garopaba.'),
(cena(RA((130,90,60)),S(lambda t:papel_lei(),135,226,0,1.1),P('EM ANÁLISE',135,310,1.4,AM,24),g=('nada',)),'E A DIVISA','VAI MUDAR?','E tem um *projeto na Assembleia pra corrigir a *divisa das duas. Ainda tá em *análise.'),
(cena(B,P('CONFESSA',135,176,.6,AM,30),g=('trio',2,1)),'TU TAMBÉM','ERRAVA?','Confessa: tu também *errava?')])
