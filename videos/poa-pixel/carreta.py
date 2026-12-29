"""História: Porto Alegre a Tramandaí em 8 dias de carreta de boi. Fontes na legenda."""
import pecas
from pecas import *
CA=pecas.carreta
def campo(t,noi=0,y=300,v=20):
    im=noite(t,y) if noi else dia(t,y); d=ImageDraw.Draw(im); q=int(t*v); [d.ellipse(((k*110-q)%440-130,y-40,(k*110-q)%440+30,y+60),fill=(40,60,80) if noi else (130,190,110)) for k in range(4)]; d.rectangle((0,y,L,A),fill=(44,66,70) if noi else (120,176,92)); d.rectangle((0,y+14,L,y+44),fill=(90,76,80) if noi else (214,176,122)); [d.rectangle(((k*40-q*2)%320-20,y+26+k%2*8,(k*40-q*2)%320-8,y+28+k%2*8),fill=(70,60,70) if noi else (184,146,100)) for k in range(8)]; return im
VO=lambda t,k,b=1,o=1,br=0: gente(t,(0,0,1,0)[k%4],[(62,38,32),(196,150,80),(30,22,24),(210,210,216)][k%4],[(180,150,110),(200,120,130),(110,130,160),(150,130,160)][k%4],b,o,k*.4,braco=br,aces=[('chapeu','bigode'),(),('boina',),('oculos',)][k%4],longo=k%2==1)
def x1(t): im=dia(t,290); asfalto(im,290,t,0,180); [cola(im,carro([AM,VM,AZ,BR][k],'',0),20+k*76,330+int(math.sin(t*20+k)),.8,anc='b') for k in range(4)]; placa(im,'FREEWAY PARADA',135,186,t-.4,(40,140,80),BR,24,-2); placa(im,'BIII! BIII!',150,240,t-1.2,AM,PT,22,4); fig(im,gente(t,0,(62,38,32),VM,1,2),135,376,t*3); return im
def x2(t):
    im=campo(t); comboio(im,74,342,t,0,1.0); placa(im,'POA A TRAMANDAÍ',135,170,t-1.0,BR,PT,21,-2); 
    if t>3.2: placa(im,'8 DIAS!',135,216,t-3.3,VM,BR,38,-4)
    cola(im,VO(t,0,1,2),90,376,1,0,'t'); cola(im,VO(t,1,1,2),182,376,1,0,'t'); return im
def x3(t): im=raios((230,160,80),(244,178,98),t); cola(im,pecas.boi(t,0),120,264,2.3); placa(im,'1 BOI-POWER',135,156,t-.6,AM,PT,26,-4); fig(im,VO(t,0,2,1,1),135,378,t*2); return im
def x4(t): im=campo(t); comboio(im,60,318,t,0,.75); comboio(im,40+0,378-14,t+1,1,.95) if False else None; cola(im,CA(t+1,1),214,344,.95,0,'b'); placa(im,'FAMÍLIA',64,204,t-1.8,BR,PT,20,3); placa(im,'COMIDA',208,214,t-3.4,AM,PT,22,-3); [cola(im,VO(t,k,2),44+k*61,382,.85,0,'t') for k in range(4)]; return im
def x5(t):
    im=campo(t,1,300,0); lua(im,216,156); cola(im,casa((220,180,130),luz=1) if False else casa((220,180,130)),70,318,.95,0,'b'); cola(im,CA(0),204,326,.85,0,'b'); d=ImageDraw.Draw(im); [d.polygon([(135-q,346),(135,346-h-int(math.sin(t*9+q)*4)),(135+q,346)],fill=c) for q,h,c in ((14,34,(255,130,40)),(8,20,(255,230,120)))]; [cola(im,txt('Z',16+k*5,BR),180+((t*.5+k/3)%1)*30,250-((t*.5+k/3)%1)*50) for k in range(3)]; placa(im,'POUSO NA FAZENDA',110,180,t-.8,BR,PT,18,-3); [cola(im,VO(t,k,0,0),60+k*75,380,.9,0,'t') for k in range(3)]; return im
def x6(t): im=praia(t,mar=MA2); placa(im,'RECEITA MÉDICA',135,170,t-1.4,BR,PT,24,-2); placa(im,'1 BANHO DE MAR',135,212,t-2.6,CI,PT,22,3); s=novo(50,50); d=ImageDraw.Draw(s); d.rectangle((18,4,32,46),fill=VM); d.rectangle((4,18,46,32),fill=VM); cola(im,contorno(s,2),46,272,1.1,math.sin(t*4)*6) if t>1.4 else None; [cola(im,VO(t,k,1),56+k*80,376,.95,0,'t') for k in range(3)]; return im
def x7(t): im=campo(t); comboio(im,84,340,t,0,1.05); placa(im,'ATÉ OS ANOS 20',135,184,t-1.0,(240,226,190),(80,50,40),26,-3); fig(im,VO(t,2,2),70,376,t*2); fig(im,VO(t,3,2),200,376,t*2,1); return im
def x8(t):
    im=campo(t); comboio(im,60,322,t,0,.8); [placa(im,z,x,y,t-q,c,PT,s,r) for z,x,y,q,c,s,r in (('DIA 1: PAI?',72,174,.8,BR,17,-3),('DIA 4: PAAAI?',180,206,1.5,AM,17,3),('DIA 8: JÁ TÁ CHEGANDO?',135,250,2.7,VM,17,-2))]; cola(im,VO(t,0,0,0),90,376,1.05,0,'t'); cola(im,gente(t,0,(62,38,32),AM,1,2,.4,braco=1),190,398+int(abs(math.sin(t*8))*-6),.8,0,'t'); return im
def x9(t): im=campo(t); comboio(im,84,336,t,0,1.0); placa(im,'ENCARAVA?',84,182,t-.5,AM,PT,26,4); placa(im,'OU FICAVA?',184,232,t-1.5,CI,PT,24,-4); fig(im,VO(t,0,1,1,1),70,376,t*2); fig(im,VO(t,1,1,2),200,376,t*2,1); return im
NARRA=('festa',[(x1,'TU RECLAMA','DA FREEWAY?','Tu *reclama da *freeway? Então escuta *essa!'),(x2,'ERAM','8 DIAS!','Antigamente, de *Porto *Alegre até *Tramandaí, eram *8=1 *dias de viagem.'),(x3,'E SABE','DE QUÊ?','De *carreta de *boi!'),(x4,'IA TODO','MUNDO JUNTO','Ia todo mundo em *comboio: umas carretas com a *família, outras com a *comida.'),(x5,'E DE','NOITE?','De noite, dormiam nas *fazendas do caminho.'),(x6,'E PRA QUE','TUDO ISSO?','E sabe por que eles iam? Por *saúde! *Banho de *mar era *tratamento.'),
(x7,'DUROU','BASTANTE','E isso durou até os *anos *20!=1'),(x8,'AGORA','IMAGINA...','Agora imagina: *oito *dias ouvindo: *pai, já tá *chegando?'),(x9,'E TU,','ENCARAVA?','E tu: *encarava, ou ficava em *casa?')])
