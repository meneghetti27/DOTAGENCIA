"""Leva 3: símbolos reais de POA, desenhados a partir de fotos (logos 21 a 26). Uso: python3 logos3.py"""
from logos2 import *
O1,O2,O3,O4=(255,196,120),(244,150,76),(206,104,54),(255,226,170); JN=(62,40,72)
B1,B2,B3,B4=(74,98,92),(120,150,134),(42,58,60),(170,196,172)     # bronze
import logos
def grade(n):
    logos.N=n; logos.Y,logos.X=np.mgrid[0:n,0:n]; logos.B=np.tile(BAY,(n//4+1,n//4+1))[:n,:n]
def usina_real():
    s,d=S(112,112); g=108
    d.polygon([(47,58),(50,8),(58,8),(61,58)],fill=(226,136,84)); d.polygon([(47,58),(50,8),(52,8),(50,58)],fill=O1); d.polygon([(57,58),(55,8),(58,8),(61,58)],fill=(164,82,62))
    d.rectangle((48,5,60,9),fill=(122,58,54)); d.rectangle((49,3,59,5),fill=(226,136,84))
    d.rectangle((6,46,18,58),fill=O2); d.rectangle((6,46,9,58),fill=O1); d.rectangle((12,54,72,62),fill=O1); [d.rectangle((x,57,x+2,59),fill=JN) for x in range(16,66,5)]
    d.polygon([(4,70),(12,62),(70,62),(66,70)],fill=(150,96,96)); d.rectangle((3,70,66,g),fill=O2); d.rectangle((3,70,66,72),fill=O4)
    for x in range(7,60,9): d.rectangle((x-3,73,x-2,g),fill=O1); d.rectangle((x,76,x+3,86),fill=JN); d.rectangle((x,90,x+3,100),fill=JN)
    d.polygon([(60,g),(60,70),(70,57),(70,50),(74,46),(78,46),(82,50),(82,57),(92,70),(92,g)],fill=O1); d.line((60,70,70,57,70,50,74,46,78,46,82,50,82,57,92,70),fill=O4,width=1); d.ellipse((73,54,79,62),fill=JN); d.ellipse((74,56,78,60),fill=O4)
    d.rectangle((62,78,106,g),fill=O2); d.rectangle((61,76,107,79),fill=O4); d.polygon([(66,76),(76,71),(86,76)],fill=O1)
    for x in (66,73,80): d.rectangle((x,85,x+3,95),fill=JN); d.rectangle((x+1,84,x+2,84),fill=JN)
    for x in (89,95,101): d.rectangle((x,83,x+2,88),fill=JN); d.rectangle((x,93,x+2,99),fill=JN)
    d.rectangle((86,80,87,g),fill=O1); d.rectangle((3,g-3,106,g),fill=O3); return contorno(s,2)
def agua_reflexo(im,y,cx,w):
    agua(im,y); d=ImageDraw.Draw(im)
    for k in range(4): ww=w-k*14; d.rectangle((cx-ww//2,y+4+k*5,cx+ww//2,y+5+k*5),fill=(255,170,96) if k%2 else OU)
def lacador(ped=True):
    s,d=S(100,126)
    for k in (0,3): d.ellipse((17+k,60+k,34,92-k),outline=B2 if k else B1,width=2)
    d.line((20,86,19,102),fill=B1,width=2); d.line((32,90,31,104),fill=B2,width=2)
    d.polygon([(38,80),(54,82),(52,108),(40,108)],fill=B1); d.polygon([(58,82),(74,78),(76,108),(64,108)],fill=B1); d.polygon([(48,82),(54,82),(52,108),(48,108)],fill=B3); d.polygon([(70,80),(74,78),(76,108),(71,108)],fill=B3)
    d.rectangle((36,106,52,112),fill=B3); d.rectangle((64,106,80,112),fill=B3)
    d.polygon([(27,38),(34,38),(33,62),(26,64),(24,58)],fill=B1); d.rectangle((24,58,32,66),fill=B2)
    d.polygon([(62,32),(69,31),(73,45),(77,53),(74,58),(68,55),(66,46)],fill=B1); d.line((69,33,73,46),fill=B2,width=2); d.rectangle((69,48,76,56),fill=B2)
    d.polygon([(38,19),(54,18),(65,22),(70,33),(61,36),(59,48),(34,48),(33,39),(25,39),(28,27)],fill=B1); d.polygon([(28,27),(38,19),(44,19),(36,30),(35,46),(33,39),(25,39)],fill=B2); d.polygon([(60,21),(65,22),(70,33),(64,35)],fill=B3); d.line((44,20,48,28,54,19),fill=B4,width=2); d.rectangle((47,28,48,40),fill=B3)
    d.rectangle((33,46,60,50),fill=B3); d.polygon([(34,50),(60,50),(72,82),(42,86),(36,66)],fill=B2); d.polygon([(54,50),(60,50),(72,82),(65,83)],fill=B1); d.line((42,80,71,76),fill=B3,width=1)
    for x in range(43,72,4): d.rectangle((x,80,x+1,86),fill=B4)
    d.polygon([(40,4),(52,3),(54,12),(51,18),(43,19),(39,13)],fill=B2); d.rectangle((38,3,53,6),fill=B3); d.rectangle((37,7,54,9),fill=VM); d.polygon([(42,19),(54,18),(49,29)],fill=VM); d.rectangle((37,9,40,18),fill=B3); d.rectangle((44,11,46,12),fill=PT); d.rectangle((50,11,52,12),fill=PT); d.rectangle((44,15,52,16),fill=B3)
    if ped: d.rectangle((26,112,88,125),fill=(196,180,190)); d.rectangle((26,112,88,114),fill=BR)
    return contorno(s,2)
def h1(): grade(135); im=fundo(POR); sol(im,98,56,20); cola(im,usina_real(),65,61); agua_reflexo(im,113,66,70); return im
def h2(): grade(144); im=fundo(POR); sol(im,72,66,48); cola(im,lacador(),70,78); return im
def h3():
    grade(160); im=fundo(POR); sol(im,70,56,34); cola(im,usina_real(),96,76); agua(im,128); d=ImageDraw.Draw(im); d.ellipse((-20,124,110,200),fill=(44,120,72)); d.arc((-20,124,110,200),180,360,fill=PT,width=2); cola(im,lacador(False),48,86); return im
def busto():
    s,d=S(110,116)
    d.polygon([(2,116),(8,92),(32,80),(78,80),(102,92),(108,116)],fill=B1); d.polygon([(2,116),(8,92),(32,80),(38,84),(18,96),(14,116)],fill=B2); d.polygon([(34,60),(76,60),(78,86),(32,86)],fill=B3)
    d.polygon([(30,78),(80,78),(70,94),(56,100),(40,94)],fill=VM); d.polygon([(50,94),(62,94),(68,114),(56,108),(44,114)],fill=(190,26,44))
    d.polygon([(26,16),(38,6),(72,6),(84,16),(86,52),(84,66),(26,66),(24,52)],fill=B3); d.polygon([(30,24),(80,24),(80,58),(70,74),(40,74),(30,58)],fill=B2); d.polygon([(66,24),(80,24),(80,58),(70,74),(62,74),(68,58)],fill=B1)
    d.rectangle((24,20,86,29),fill=VM); d.rectangle((24,20,86,22),fill=(255,110,110)); d.polygon([(84,22),(98,18),(96,26),(102,34),(84,30)],fill=(190,26,44))
    d.polygon([(33,34),(51,38),(51,42),(33,38)],fill=PT); d.polygon([(77,34),(59,38),(59,42),(77,38)],fill=PT)
    for x in (37,60): d.rectangle((x,42,x+12,48),fill=BR); d.rectangle((x+4,42,x+8,48),fill=PT)
    d.rectangle((52,42,57,56),fill=B4); d.rectangle((52,56,60,58),fill=B3); d.polygon([(38,66),(44,59),(55,61),(66,59),(72,66),(68,66),(55,65),(42,66)],fill=PT); d.rectangle((49,69,61,70),fill=B3); return contorno(s,3)
def h4(): grade(120); im=raios(fundo([(255,150,84)]),(255,178,104),60,56); cola(im,busto(),60,66); return im
def h5():  # frontão da usina com POA
    grade(120); im=fundo([(40,110,214),(110,190,250)]); s,d=S(124,124)
    d.polygon([(74,60),(78,8),(92,8),(97,60)],fill=(226,136,84)); d.polygon([(74,60),(78,8),(82,8),(79,60)],fill=O1); d.polygon([(90,60),(87,8),(92,8),(97,60)],fill=(164,82,62)); d.rectangle((75,6,95,12),fill=(122,58,54)); s=contorno(s,2); cola(im,s,60,64)
    s,d=S(140,100); d.polygon([(14,100),(14,46),(34,46),(34,36),(62,12),(78,12),(106,36),(106,46),(126,46),(126,100)],fill=O2); d.line((14,47,34,47,34,37,62,13,78,13,106,37,106,47,126,47),fill=O4,width=4)
    d.ellipse((62,20,78,40),fill=O4); d.ellipse((65,23,75,37),fill=JN); 
    for x in (30,106): d.rectangle((x,50,x+5,100),fill=O1)
    d.rectangle((34,74,106,77),fill=O4)
    for x in (42,62,82): d.rectangle((x,82,x+14,100),fill=JN); d.rectangle((x+6,82,x+7,100),fill=O1); d.rectangle((x,90,x+14,91),fill=O1)
    for x in (18,114): d.rectangle((x,58,x+8,76),fill=JN); d.rectangle((x,84,x+8,100),fill=JN)
    cola(im,contorno(s,2),60,72); cola(im,letra('POA',34,BR,2,2),60,76); return im
def h6(): grade(160); im=fundo(POR); sol(im,60,66,50); cola(im,usina_real(),108,76); agua(im,128); cola(im,busto(),60,106); return im
NOMES=['Usina de verdade','Laçador no sol','Laçador + usina','Laçador de perto','Frontão com POA','Laçador na frente da usina']
if __name__=='__main__':
    ims=[f() for f in (h1,h2,h3,h4,h5,h6)]
    for i,im in enumerate(ims): k=-(-1080//im.width); im.convert('RGB').resize((im.width*k,im.width*k),0).save(f'logo-{i+21}.png')
    g=Image.new('RGB',(1500,1300),(250,248,252)); d=ImageDraw.Draw(g); f=ImageFont.truetype(AQ+'/dados/Jersey15-Regular.ttf',38)
    for i,im in enumerate(ims):
        x,y=45+(i%3)*490,40+(i//3)*630
        for t,dx,dy in ((430,0,0),(64,60,510),(40,143,522)):
            k=im.convert('RGB').resize((1080,1080),0).resize((t,t),Image.LANCZOS); m=Image.new('L',(t*4,t*4),0); ImageDraw.Draw(m).ellipse((0,0,t*4-1,t*4-1),fill=255); g.paste(k,(x+dx,y+dy),m.resize((t,t),Image.LANCZOS))
        n=f'{i+21}. {NOMES[i]}'; d.text((x+215-f.getlength(n)/2,y+446),n,font=f,fill=(27,20,54)); d.text((x+200,y+526),'tamanho no feed',font=f.font_variant(size=24),fill=(110,100,140))
    g.save('visao-geral-3.png')
