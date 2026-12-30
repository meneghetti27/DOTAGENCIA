"""Telefones de emergência e bandeiras dos guarda-vidas (CBMSC, via NSC Total)."""
from rosa import *
LI=(150,90,200)
def num(im,n,nome,t,c,x=135):
    placa(im,n,135,190,t-.05,c,BR,64,-4); placa(im,nome,135,276,t-.8,BR,PT,24,3)
def x1(t): im=baia(t,1); cola(im,cel(t,20,'SALVA!',VM),135,220,.95,int(math.sin(t*10)*3)); trio(im,t,1,2); return im
def x2(t): im=raios((190,50,40),(216,70,50),t,135,200); num(im,'193','BOMBEIROS',t,VM); trio(im,t,0,1); return im
def x3(t): im=raios((230,140,60),(240,160,76),t,135,200); num(im,'192','SAMU',t,(230,80,40)); trio(im,t,0,1); return im
def x4(t): im=raios((40,60,130),(56,80,156),t,135,200); num(im,'190','POLÍCIA',t,AZ); fig(im,pm(t,0,1),80,376,t); fig(im,TU(t,0,1),194,376,t,1); return im
def band(im,x,y,c,t,e=1.):
    s=novo(130,170); d=ImageDraw.Draw(s); d.rectangle((14,8,21,166),fill=(180,186,206)); P=[(21,14)]+[(21+k*12,14+int(math.sin(t*6+k*.8)*4)) for k in range(1,9)]; d.polygon(P+[(a,b+62) for a,b in P[::-1]],fill=c); cola(im,contorno(s,2),x,y,e,0,'b')
def bd(c,s,cp,b=0,o=1,n=0):
    def f(t): im=baia(t,n); band(im,140,322,c,t,1.15); placa(im,s,150,290 if len(s)<13 else 292,t-.45,cp,BR if sum(cp)<420 else PT,22 if len(s)<13 else 18,-3); trio(im,t,b,o); return im
    return f
def x5(t): im=baia(t); [band(im,46+k*46,310+k%2*10,c,t+k,.55) for k,c in enumerate((VD,AM,VM,LI,(40,40,56)))]; placa(im,'E AS CORES?',135,170,t-.4,AM,PT,26,-3); trio(im,t,1,1); return im
def x11(t): im=baia(t,1); xis(im,160,262,t-.8,52); placa(im,'MAR À NOITE',135,160,t-.3,VM,BR,26,-3); trio(im,t,0,1); return im
def x12(t):
    im=baia(t,1); s=novo(70,90); d=ImageDraw.Draw(s); d.ellipse((6,4,64,62),fill=VM); d.polygon([(12,46),(58,46),(35,86)],fill=VM); d.ellipse((23,20,47,44),fill=BR); cola(im,contorno(s,2),76,210+int(abs(math.sin(t*4))*-8),1.1); s=novo(90,50); d=ImageDraw.Draw(s); d.rounded_rectangle((4,6,78,44),5,fill=BR); d.rectangle((78,18,86,32),fill=BR); d.rectangle((9,11,9+min(64,int(t*18)),39),fill=VD); cola(im,contorno(s,2),196,206,pop(t-1.9) if t>1.9 else .01); placa(im,'PONTO DE ENCONTRO',135,284,t-.5,AM,PT,20,-3); trio(im,t,2,1); return im
def x13(t): im=chuva(cinza(t),t); placa(im,'24 A 48 HORAS',135,170,t-1.2,AM,PT,26,-3); placa(im,'FORA DO MAR',135,280,t-1.9,VM,BR,22,3); [fig(im,capa(t,c,0,1),x,380,t,k) for k,(c,x) in enumerate(((AM,70),(RO1,200)))]; return im
def x14(t): im=baia(t,1); fogos(im,t,[(60,150,46),(206,140,50),(130,190,40)]); placa(im,'193 · 192 · 190',135,272,t-.3,VM,BR,26,-3); trio(im,t,2,1,br=1); return im
NARRA=('festa',[(x1,'VIRADA NO ROSA','SALVA ISSO!','Vai passar a *virada no *Rosa? *Salva esses *números!',),(x2,'BOMBEIROS','LIGA 193','*193:=5 *bombeiros.',dict(min=1.4)),(x3,'AMBULÂNCIA','LIGA 192','*192:=5 *SAMU, a *ambulância.',dict(min=1.4)),(x4,'POLÍCIA','LIGA 190','*190:=3 *polícia.',dict(min=1.4)),
(x5,'BANDEIRAS','DA PRAIA','Agora, as *bandeiras da praia.',dict(min=1.4)),(bd(VD,'RISCO BAIXO',VD,2),'BANDEIRA','VERDE','*Verde: risco *baixo.',dict(min=1.2)),(bd(AM,'ATENÇÃO',AM,0),'BANDEIRA','AMARELA','*Amarela: *atenção.',dict(min=1.2)),(bd(VM,'NÃO ENTRA!',VM,1,2),'BANDEIRA','VERMELHA','*Vermelha: *não entra no mar!',dict(min=1.2)),
(bd(LI,'ÁGUA-VIVA',LI,1,2),'BANDEIRA','LILÁS','*Lilás: tem *água-viva.',dict(min=1.2)),(bd((40,40,56),'SEM GUARDA-VIDAS',(40,40,56),0,1),'BANDEIRA','PRETA','E a *preta: o posto tá *sem *guarda-vidas.',dict(min=1.2)),
(x11,'DE MADRUGADA,','FICA NA AREIA','Por isso, *nada de banho de mar na *madrugada!'),(x12,'COMBINA','COM A TURMA','Marca um *ponto de *encontro com a turma, e carrega a *bateria.'),(x13,'CHOVEU','FORTE?','Choveu *forte? Espera *um ou *dois *dias pra entrar na água.'),(x14,'SALVA','E MANDA','*Salva aí, e manda no *grupo da virada!')])
