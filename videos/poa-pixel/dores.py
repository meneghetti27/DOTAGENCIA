"""Reel: a lenda da praga da Igreja das Dores. Tom respeitoso; lenda dita como lenda."""
from kit import *
from bairros import noite
CR,CR2=(240,230,206),(206,190,164)
def igreja(torre=1.,luz=0,and_=0):
    """Fachada: 2 torres, frontão e escadaria. torre 0..1 = altura das torres."""
    s=novo(210,300); d=ImageDraw.Draw(s); base=220; j=AM if luz else (70,80,120)
    h=int(120*torre)
    for x in (24,140):
        if h>8:
            y=112-h; d.rectangle((x,y+min(34,h//3),x+46,112),fill=CR); d.rectangle((x+36,y+min(34,h//3),x+46,112),fill=CR2)
            if torre>.95: d.polygon([(x-2,y+36),(x+23,y-2),(x+48,y+36)],fill=(120,130,160)); d.polygon([(x+23,y-2),(x+48,y+36),(x+30,y+36)],fill=(90,98,128)); d.rectangle((x+22,y-12,x+24,y),fill=AM); d.rectangle((x+18,y-8,x+28,y-6),fill=AM)
            if h>70: d.rectangle((x+14,82-h//3,x+32,108-h//3+8),fill=j); d.ellipse((x+14,74-h//3,x+32,92-h//3),fill=j)
    d.rectangle((20,112,190,base),fill=CR); d.rectangle((176,112,190,base),fill=CR2); d.rectangle((16,108,194,114),fill=CR2)
    d.polygon([(66,110),(105,74),(144,110)],fill=CR); d.ellipse((96,88,114,106),fill=j); d.rectangle((103,58,107,76),fill=AM); d.rectangle((98,63,112,66),fill=AM)
    for x in (36,92,148): d.rectangle((x,126,x+26,156),fill=j); d.ellipse((x,118,x+26,136),fill=j); d.rectangle((x+12,122,x+14,156),fill=CR2)
    for x in (36,92,148): d.rectangle((x,176,x+26,base),fill=(112,66,48)); d.ellipse((x,166,x+26,186),fill=(112,66,48))
    for k in range(9): d.rectangle((14-k*1,base+k*8,196+k*1,base+k*8+7),fill=(214,208,204) if k%2 else (180,172,172))
    if and_:
        for x in (22,62,148,188): d.line((x,112-h-10,x,base),fill=MR,width=3)
        for y in range(max(6,112-h),base,30): d.line((16,y,72,y),fill=MR,width=3); d.line((138,y,194,y),fill=MR,width=3)
    return contorno(s,2)
def jos(t,b=0,o=1,ol=(0,-2),e=0): return boneco(3,(30,22,24),(214,204,184),b,o,pisc(t,e),olhar=ol)
def x1(t):
    im=noite(t,480); lua(im,226,136); im=im.convert('RGB'); a=np.array(im); im=Image.fromarray(a); cola(im,igreja(1,1),135,478,1.12,anc='b')
    if int(t*5)%9==3: im=Image.fromarray(np.clip(np.array(im).astype(int)+70,0,255).astype('uint8'))
    placa(im,'UMA PRAGA?!',135,430,t-1.7,VM,BR,30,-4); return im
def x2(t):
    im=dia(t,480); d=ImageDraw.Draw(im); cola(im,igreja(max(.08,ease(t,0,5)*.12),0,1),135,440,1,anc='b'); d=ImageDraw.Draw(im); d.rectangle((0,438,L,A),fill=(150,110,80)); placa(im,'1807',135,158,t-2.2,AM,PT,44,-4)
    for k,x in enumerate((46,224)): b=gente(t,(0,2)[k],(62,38,32),((130,110,90),(110,120,150))[k],0,1,k,braco=int(t*4+k)%2); fig(im,b,x,376,t*2,k)
    return im
def x3(t):
    im=noite(t,480); im=escuro(im,.9); cola(im,igreja(.12,0,1),135,360,.9,anc='b'); d=ImageDraw.Draw(im); d.rectangle((0,358,L,A),fill=(70,54,60)); placa(im,'A LENDA',62,150,t-.1,(150,90,200),BR,26,4); placa(im,'JOSINO',200,190,t-1.2,AM,PT,28,-4); placa(im,'ACUSADO DE ROUBO',135,300,t-3.9,VM,BR,20,-3); fig(im,jos(t,0,1),135,372,t*.5); return im
def x4(t):
    a=np.array(degrade([(20,18,46),(40,34,74)])).astype(float); m=np.abs(XX-135)<26+(YY-90)*.2; a[m]=a[m]*.7+np.array((250,230,170))*.3; im=Image.fromarray(a.astype('uint8')); grande(im,jos(t,1 if t<2 else 0,1,(0,-3)),135,206,1.7); placa(im,'SOU INOCENTE!',135,168,t-.6,BR,PT,28,-3); placa(im,'CONDENADO',135,404,t-3.2,VM,BR,30,3); return im
def x5(t):
    im=degrade([(40,16,50),(120,40,60)],0,480); d=ImageDraw.Draw(im); r=random.Random(int(t*3))
    if int(t*6)%5==0: x=r.randrange(40,230); p=[(x,110)]; [p.append((p[-1][0]+r.randrange(-20,20),p[-1][1]+24)) for _ in range(5)]; d.line(p,fill=BR,width=3)
    cola(im,igreja(.12,0,1),135,350,.8,anc='b'); d=ImageDraw.Draw(im); d.rectangle((0,348,L,A),fill=(54,34,52)); placa(im,'NUNCA VÃO VER',135,146,t-1.6,BR,PT,26,3); placa(im,'AS TORRES PRONTAS!',135,184,t-2.4,VM,BR,23,-3); fig(im,jos(t,1,1,(0,-4)),135,372,t); return im
def x6(t):
    q=int(t*1.6)%2; im=dia(t,480) if q==0 else noite(t,480); cola(im,igreja(.12,0,1),135,366,1,anc='b'); d=ImageDraw.Draw(im); d.rectangle((0,364,L,A),fill=(120,96,84)); n=min(1897,1835+int(max(0,t-.4)*16)); placa(im,'PAROU!',62,154,t-.4,VM,BR,30,5); placa(im,str(n),206,150,t-1.2,AM,PT,32,-3)
    x=(t*70)%330-30; b=boneco(1,(30,22,24),(150,60,60),0,1,pisc(t),('chapeu','lenco'),pernas=True); fig(im,b,x,368,t*2,0,.75); b=boneco(0,(190,190,200),(90,100,140),0,1,pisc(t,1),pernas=True); fig(im,b,(x+150)%330-30,368,t*2,1,.75); return im
def x7(t):
    im=degrade([(250,170,110),(255,224,160)],0,480); sol(im,226,150,t,18); p=.12+.88*ease(t,.2,2); cola(im,igreja(1 if p>.96 else p),135,440,1.05,anc='b'); d=ImageDraw.Draw(im); d.rectangle((0,438,L,A),fill=(190,150,110)); placa(im,'QUASE 100 ANOS',135,414,t-2.0,AM,PT,28,-3); return im
def x8(t):
    im=dia(t,480); cola(im,igreja(1),135,312,.62,anc='b'); d=ImageDraw.Draw(im)
    for k in range(14): y=310+k*13; e=k*4; d.rectangle((48-e,y,222+e,y+12),fill=(222,216,212) if k%2 else (190,182,182)); d.rectangle((48-e,y,222+e,y+1),fill=PT)
    p=(t*.28)%1; b=gente(t,0,(62,38,32),VM,1,1,costas=True,pernas=True); cola(im,b,64,476-p*30,.78,anc='b'); b=gente(t+1,1,(30,22,24),VD,1,2,pernas=True,longo=True); fig(im,b,212,366,t*2,1,.78); placa(im,'65 DEGRAUS',137,424,t-1.0,AM,PT,20,-3); placa(im,'DUAS TORRES',66,150,t-2.6,BR,PT,17,4); return im
def x9(t):
    im=raios((70,44,110),(84,54,128),t,135,260); cola(im,igreja(1,1),135,366,.74,anc='b'); placa(im,'PRAGA?',56,176,t-.2,VM,BR,26,5); placa(im,'COINCIDÊNCIA?',196,304,t-.9,CI,PT,20,-4)
    for k,(p,x) in enumerate(((0,44),(3,135),(1,226))): fig(im,gente(t,p,[(62,38,32),(40,26,26),(150,90,50)][k],[VD,(230,90,140),AZ][k],1,2 if k==1 else 1,k*.5,longo=k==1),x,384,t*2,k)
    return im
NARRA=('misterio',[(x1,'A PRAGA','DA IGREJA','Dizem que uma *igreja de Porto Alegre levou uma *praga.'),(x2,'IGREJA','DAS DORES','A obra da Igreja das *Dores começou em *1807.=4'),(x3,'CONTA','A LENDA...','Conta a *lenda que *Josino, um homem escravizado que trabalhava ali, foi acusado de *roubo.'),
(x4,'ELE JUROU','INOCÊNCIA','Ele jurou que era *inocente. E mesmo assim, foi *condenado à morte.'),(x5,'E DEIXOU','UM AVISO','Antes de morrer, ele *avisou: vocês *nunca vão ver as *torres prontas!'),(x6,'E A OBRA','PAROU','E a obra *parou. Passou *guerra, passou gente, e nada das *torres.'),
(x7,'SÓ TERMINOU','EM 1904','A igreja só ficou *pronta quase *100 anos depois.'),(x8,'TÁ LÁ','ATÉ HOJE','Hoje ela tem *65=3 *degraus, e duas *torres enormes.'),(x9,'E AÍ?','COMENTA!','*Praga, ou *coincidência? Comenta!')])
