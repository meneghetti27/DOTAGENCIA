"""Serviço: 5 piscinas públicas de POA. Prefeitura/Smel 23 e 29/12/2026: ter a dom, carteirinha, fechadas 31/12 e 1/1, até 28/2/2027."""
from praia import *
def pisc_(t,y=300):
    im=dia(t,230); cidade(im,232,t); d=ImageDraw.Draw(im); d.rectangle((0,228,L,A),fill=(226,214,196)); d.rectangle((0,228,L,230),fill=PT); d.rectangle((0,y-22,L,y),fill=BR); [d.rectangle((x,y-22,x+1,y),fill=(190,200,216)) for x in range(0,L,18)]; a=np.array(im); m=YY>=y; a[m]=(60,190,236); w=m&((YY+(np.sin(XX/9+t*3)*4).astype(int))%26<2); a[w]=(180,238,255); return Image.fromarray(a)
def boia(c): s=novo(90,40); d=ImageDraw.Draw(s); d.ellipse((4,6,86,36),fill=c); d.ellipse((26,13,64,29),fill=(60,190,236)); [d.rectangle((x,8,x+9,16),fill=BR) for x in (18,60)]; return contorno(s,2)
def nada(im,b,x,y,t,c=VM,e=.9): z=b.crop((0,0,b.width,104)); cola(im,z,x,y+math.sin(t*3+x)*4,e,anc='b'); cola(im,boia(c),x,y+math.sin(t*3+x)*4-4,e)
def x1(t):
    q=t>1.65
    if not q: im=raios((250,140,60),(255,160,80),t); sol(im,214,176,t,26); grande(im,gente(t,0,(62,38,32),(90,110,190),0,2),135,226,1.65); d=ImageDraw.Draw(im); [d.rectangle((90+k*18,250+((t*1.2+k/6)%1)*70,93+k*18,256+((t*1.2+k/6)%1)*70),fill=CI) for k in range(6)]; placa(im,'R$ 0,00',62,184,t-.4,BR,VM,22,5); return im
    im=pisc_(t); u=t-1.65; p=min(1,u/.8); b=gente(t,0,(62,38,32),(90,110,190),2,2,braco=1,pernas=True)
    if p<1: cola(im,b,40+p*95,220-math.sin(p*3.14)*70+p*120,.95,p*300,'c')
    else: [ImageDraw.Draw(im).ellipse((135+math.cos(k)*v*70-5,340-abs(math.sin(k*1.7))*90*v+v*v*70-5,135+math.cos(k)*v*70+5,340-abs(math.sin(k*1.7))*90*v+v*v*70+5),fill=BR) for v in [min(1,(u-.8)/.7)] if v<1 for k in range(14)]; nada(im,gente(t,0,(62,38,32),(90,110,190),2,1,braco=1),135,458,t)
    placa(im,'DE GRAÇA!',135,196,t-2.9,AM,PT,34,-4); return im
def x2(t):
    im=pisc_(t,360); T=(('RESTINGA',1.0,VM),('CAVALHADA',1.9,AZ),('PASSO DAS PEDRAS',2.8,(150,90,200)),('CRISTO REDENTOR',4.0,(230,120,40)),('STA. MARIA GORETTI',5.2,(40,140,80)))
    for k,(n,q,c) in enumerate(T): placa(im,n,135+(-1)**k*10,164+k*40,t-q,c,BR,22 if k<2 else 20,(-1)**k*2)
    nada(im,gente(t,3,(40,26,26),VM,2,1,longo=True,braco=1),76,448,t,AM); nada(im,gente(t,1,(30,22,24),AZ,2,1,.5),196,448,t,VM); return im
def x3(t):
    im=pisc_(t); s=novo(200,70); d=ImageDraw.Draw(s)
    for k,c in enumerate('STQQSSD'): d.rounded_rectangle((4+k*28,8,28+k*28,62),4,fill=(170,174,190) if k==0 else VD); d.fontmode='1'; d.text((16+k*28-F(20).getlength(c)/2,20),c,font=F(20),fill=BR)
    cola(im,contorno(s,2),135,190,1.2*max(.01,pop(t-.3))); placa(im,'DE TARDE',135,262,t-1.7,AM,PT,26,-3); nada(im,gente(t,0,(62,38,32),VM,2,1,aces=('oculos',),braco=1),80,456,t,AZ); nada(im,gente(t,2,(30,22,24),VD,2,1,.5),194,462,t,AM); return im
def cart(): 
    s=novo(170,110); d=ImageDraw.Draw(s); d.rounded_rectangle((4,4,166,106),10,fill=BR); d.rounded_rectangle((4,4,166,32),10,fill=AZ); d.fontmode='1'; d.text((85-F(17).getlength('CARTEIRINHA')/2,6),'CARTEIRINHA',font=F(17),fill=BR); d.rectangle((14,42,62,96),fill=(180,220,250)); b=boneco(0,(62,38,32),VM,2,1).crop((8,4,68,80)).resize((44,54),0); s.paste(b,(16,42),b); [d.rectangle((72,48+k*16,150-k*14,53+k*16),fill=(170,176,196)) for k in range(3)]; return contorno(s,2)
def x4(t): im=raios((30,130,170),(36,146,190),t); cola(im,cart(),135,254,1.4*max(.01,pop(t-.4)),math.sin(t*3)*3); placa(im,'NA PRÓPRIA UNIDADE',135,404,t-2.0,AM,PT,19,-3); return im
def x5(t):
    im=raios((60,60,130),(72,72,148),t); T=(('IDENTIDADE',.3),('CPF',1.2),('COMPROVANTE DE RESIDÊNCIA',2.2),('FOTO 3X4',4.0),('OFICINA DE SEGURANÇA',6.2))
    for k,(n,q) in enumerate(T):
        y=166+k*40; ok=t>q; d=ImageDraw.Draw(im); d.rectangle((14,y-18,L-14,y+18),fill=PT); d.rectangle((16,y-16,L-16,y+16),fill=BR if ok else (120,124,160)); d.rectangle((24,y-10,44,y+10),fill=PT); d.rectangle((26,y-8,42,y+8),fill=(60,200,90) if ok else (90,94,130))
        if ok: d.line((29,y,33,y+5,40,y-5),fill=BR,width=3)
        d.fontmode='1'; f=15 if len(n)>22 else 19; d.text((54,y-F(f).size*.62),n,font=F(f),fill=PT if ok else (80,84,120))
    return im
def x6(t):
    im=raios((130,30,40),(150,40,50),t)
    for k,(a,b) in enumerate((('DEZ','31'),('JAN','1'))): s=novo(84,84); e=ImageDraw.Draw(s); e.rectangle((4,6,80,80),fill=BR); e.rectangle((4,6,80,26),fill=VM); e.fontmode='1'; e.text((42-F(16).getlength(a)/2,5),a,font=F(16),fill=BR); e.text((42-F(44).getlength(b)/2,22),b,font=F(44),fill=PT); cola(im,contorno(s,2),76+k*118,216,1.3*max(.01,pop(t-.7-k*.8)),(-1)**k*4)
    placa(im,'FECHADO!',135,312,t-2.6,AM,PT,40,-4); fig(im,gente(t,0,(62,38,32),(255,150,60),0,2),135,392,t); return im
def x7(t):
    im=pisc_(t); placa(im,'ATÉ 28/2',135,190,t-.3,AM,PT,38,-4); nada(im,gente(t,0,(62,38,32),VM,2,1,braco=1),50,456,t,AM); nada(im,gente(t,3,(40,26,26),VD,2,1,.5,longo=True),135,466,t,VM); nada(im,gente(t,2,(30,22,24),AZ,2,1,1,braco=1),220,456,t,AZ); return im
NARRA=('festa',[(x1,'PISCINA','DE GRAÇA!','Tá *liso e com *calor? Porto Alegre tem piscina pública de *graça!'),(x2,'SÃO','CINCO','São *cinco: *Restinga, *Cavalhada, *Passo das *Pedras, *Cristo *Redentor, e *Santa Maria *Goretti.'),(x3,'TERÇA A','DOMINGO','Tem *banho *livre de *terça a *domingo, de *tarde.'),(x4,'PRECISA DE','CARTEIRINHA','Só que precisa de *carteirinha. Tu faz lá na *unidade mesmo!'),
(x5,'LEVA','ISSO AQUI','Leva *identidade, *CPF, comprovante de *residência, e uma *foto *3x4.=3 E participa de uma *oficina de segurança.'),(x6,'ATENÇÃO','PRO FERIADO','*Atenção: dia *trinta *e *um, e dia *primeiro, tá tudo *fechado!'),(x7,'MANDA PRA QUEM','TÁ DERRETENDO','Vai até *vinte *e *oito de *fevereiro. *Manda pra quem tá *derretendo!')])
