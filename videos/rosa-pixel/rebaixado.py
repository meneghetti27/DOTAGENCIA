"""Humor: carro rebaixado contra o morro do Rosa."""
from rosa import *
DN=lambda t,b=1,o=1,br=0: gente(t,0,(30,22,24),(40,40,60),b,o,0,braco=br,aces=('oculos','bigode'))
def x1(t):
    im=baia(t); cola(im,baixo(VM,t),135,330,1.35,0,'b'); placa(im,'REBAIXADO',135,146,t-2.2,AM,PT,26,-4); fig(im,DN(t,2,1,1),135,376,t); return im
def x2(t):
    im=br(t,170); cola(im,baixo(VM,t),135,324,1.3,0,'b'); placa(im,'O REI DA BR',135,160,t-.5,AM,PT,26,-3); fig(im,DN(t,2,1,1),135,376,t); return im
def x3(t):
    im=morro(t); x=30+min(t,1.2)*50; cola(im,baixo(VM,t),x+10,ry(x)+14,1,23,'b'); placa(im,'MORRO DO ROSA',150,140,t-.3,PLV,BR,18,0); fig(im,DN(t,0,2),70,384,t); return im
def x4(t):
    im=morro(t); q=t>1.9; x=120 if not q else 176; d=ImageDraw.Draw(im); d.ellipse((64,ry(80)-12,114,ry(80)+16),fill=PT); d.ellipse((66,ry(80)-10,112,ry(80)+14),fill=(240,200,60)); d.ellipse((192,ry(210)-2,240,ry(210)+18),fill=PT); cola(im,baixo(VM,0),x+int(math.sin(t*40)*1.5),ry(x)+16+(8 if q else 0),1,23 if not q else 12,'b')
    placa(im,'CRÉÉÉC!',76,160,t-1.0,VM,BR,24,-6) if not q else placa(im,'FICOU!',84,160,t-2.0,AM,PT,30,-5); fig(im,DN(t,1,2),70,384,t*2); return im
def x5(t):
    im=morro(t); cola(im,baixo(VM,0),140,ry(140)+20,1,20,'b'); n=min(6,1+int(t*2.6)); G=[TU,MI,JO,SOG,TU,MI]; [cola(im,G[k](t,1,1,k%2),24+k*45,384+k%2*10+int(abs(math.sin(t*6+k))*-4),.86,0,'t') for k in range(n)]; placa(im,f'{n} PALPITES' if n>1 else '1 PALPITE',84,150,t,BR,PT,20,-3); return im
def x6(t):
    im=raios((230,140,60),(240,160,76),t); 
    for k,(g,s,c,ini) in enumerate(((JO,'ACELERA!',VM,.0),(TU,'BOTA PEDRA!',AM,1.0),(SOG,'REZA!',CI,2.5))):
        if t>ini-.1: placa(im,s,(80,186,135)[k],(150,200,256)[k],t-ini,c,PT if k else BR,(24,20,30)[k],(-4,3,-3)[k]); fig(im,g(t,2 if int(t*7)%2 else 1,2,1),(44,226,135)[k],376,t,k)
    return im
def x7(t):
    im=morro(t); cola(im,baixo(VM,0),150,ry(150)+20,1,20,'b'); cola(im,cachorro(t),62,464,1.15,0,'b'); placa(im,'AU!',76,176,t-1.0,AM,PT,34,-6)
    if t>1.7: [cola(im,g(t,1,2,1),150+k*44,390-int(abs(math.sin(t*8+k))*10),.8,0,'t') for k,g in enumerate((TU,JO,MI))]
    return im
def x8(t):
    im=morro(t); x=130+min(t,2)*60; cola(im,baixo(VM,t),x,ry(x)+12-int(abs(math.sin(t*9))*5),1,23,'b'); placa(im,'ERA SÓ PESO!',112,150,t-1.0,AM,PT,24,-4); trio(im,t,1,2,384); return im
def x9(t):
    im=raios(RO1,RO2,t); cola(im,baixo(VM,t),135,230,1.5,math.sin(t*4)*3); cola(im,cachorro(t),70,460,1.2,0,'b'); fig(im,DN(t,0,1),190,376,t); return im
NARRA=('festa',[(x1,'VIRADA NO ROSA','DE CARRO BAIXO','*Virada no *Rosa, e o cara resolveu vir de carro *rebaixado!'),(x2,'','','Na *BR, ele era o *rei.'),(x3,'AÍ VEIO','O MORRO','Aí chegou no *morro do *Rosa.'),(x4,'LOMBADA','E BURACO','Primeira lombada: *raspou. Primeiro buraco: *ficou!'),(x5,'CHEGOU A','COMISSÃO','Em *dois minutos, já tinha *seis pessoas dando *palpite.'),(x6,'TODO MUNDO É','MECÂNICO','Um manda *acelerar, outro manda calçar com uma *pedra, e a tia manda *rezar!'),(x7,'AÍ VEIO','UM CACHORRO','Aí veio um *cachorro, latiu uma vez, todo mundo *saiu do carro,'),(x8,'SUBIU','SOZINHO!','e ele subiu *sozinho! Era só *peso!'),(x9,'MARCA O AMIGO','DO CARRO BAIXO','Marca o amigo do carro *baixo!')])
