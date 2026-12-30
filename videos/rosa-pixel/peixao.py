"""Lenda do peixe gigante da Lagoa do Meio."""
from rosa import *
PS=lambda t,b=1,o=1,br=0: gente(t,1,(60,50,50),(90,130,190),b,o,.2,braco=br,aces=('chapeu','bigode'))
def x1(t):
    im=lagoa(t); placa(im,'LAGOA DO MEIO',135,150,t-1.6,PLV,BR,22,-2); [ImageDraw.Draw(im).arc((135-r,300-r//4,135+r,300+r//4),0,360,fill=(170,230,230)) for r in (int(t*30)%60+6,int(t*30+30)%60+6)]; trio(im,t,1,1); return im
def x2(t):
    im=degrade([(40,120,140),(20,70,100),(10,34,60)],0,A); d=ImageDraw.Draw(im); [d.ellipse((x+math.sin(t*2+x)*3,(y-t*30)%340+110,x+6+math.sin(t*2+x)*3,(y-t*30)%340+116),outline=(170,230,240)) for x,y in ((30,40),(90,200),(170,90),(230,260),(210,20))]; q=ease(t,.6,1.8); cola(im,peixe(t),135,226,.5+q*1.0); placa(im,'GIGANTE!',135,306,t-2.4,VM,BR,26,-3); trio(im,t,1,2); return im
def x3(t):
    im=lagoa(t); w=30+abs(math.sin(t*2))*70; s=novo(int(w*2)+20,30); d=ImageDraw.Draw(s); d.rectangle((14,12,w*2+6,18),fill=AM); d.polygon([(2,15),(16,4),(16,26)],fill=AM); d.polygon([(w*2+18,15),(w*2+4,4),(w*2+4,26)],fill=AM); cola(im,contorno(s,2),135,230); placa(im,'DEPENDE...',135,160,t-1.2,BR,PT,26,-3); fig(im,PS(t,2,1,1),135,372,t); return im
def x4(t):
    im=lagoa(t); q=t>2.6; placa(im,'SEGUNDA' if not q else 'QUARTA',70,146,t if not q else t-2.5,AM if q else BR,PT,22,-4); cola(im,peixe(t),150,216 if not q else 214,.42 if not q else 1.05,0); cola(im,barco(),150,306,1.1) if q else 0; fig(im,PS(t,2 if int(t*6)%2 else 1,1,1),70,374,t); fig(im,TU(t,0 if not q else 1,1 if not q else 2),200,376,t,1); return im
def x5(t):
    im=lagoa(t); placa(im,'SÁBADO',62,136,t,VM,BR,22,-4); x=250-min(t,2.6)*36; cola(im,caiaque(),max(x,190) if t<2.6 else 210,250,1) if t<3.0 else 0; cola(im,peixe(t),110,232,1.35); placa(im,'NHAC!',200,170,t-2.8,AM,PT,30,6); cola(im,churras(t),232,470,.9,0,'b'); fig(im,PS(t,2,2,1),70,374,t); fig(im,TU(t,0,2),156,376,t,1); return im
def x6(t):
    im=lagoa(t); y=150+min(88,max(0,t-1.5)*120); cola(im,cel(t,9,'FOTO',AZ),135,y+20,.72,t*60 if t>1.5 else 0); d=ImageDraw.Draw(im); im2=agua(im,296,t,(50,140,150),(110,200,200),340); placa(im,'TCHIBUM!',190,280,t-2.5,CI,PT,22,5); fig(im,PS(t,0,2),70,374,t); fig(im,MI(t,0,1),200,376,t,1); return im
def x7(t):
    im=lagoa(t); s=trofeu(); cola(im,s,135,226,1.3,math.sin(t*3)*5); placa(im,'MAIOR MENTIROSO',135,320,t-1.6,AM,PT,18,-2); [fig(im,g,(44,135,226)[k],378,t,k) for k,g in enumerate((TU(t,1,1),PS(t,2,1,1),SOG(t,0,1)))]; return im
NARRA=('misterio',[(x1,'A LAGOA ATRÁS','DO ROSA','Atrás da Praia do *Rosa tem uma *lagoa: a *Lagoa do *Meio.'),(x2,'O PEIXE','GIGANTE','E a *lenda diz que lá no *fundo mora um peixe *gigante!'),(x3,'DE QUE','TAMANHO?','De que *tamanho? Aí depende de quem *conta.'),(x4,'CADA DIA','CRESCE MAIS','Na *segunda, era do tamanho de um *braço. Na *quarta, já era do tamanho do *barco.'),(x5,'DEPOIS DO','CHURRASCO...','No *sábado, depois do *churrasco, engoliu um *caiaque!'),(x6,'E A','FOTO?','*Foto, ninguém tem. O *celular sempre cai na *água, né?'),(x7,'QUEM É','NA TUA FAMÍLIA?','E na tua *família, quem é o maior *mentiroso de pescaria?')])
