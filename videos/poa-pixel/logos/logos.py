"""10 opções de logo/foto de perfil. Grade 120x120 ampliada 9x (1080). Uso: python3 logos.py"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pixel import *
N=120; LJ=(255,122,72); RX=(66,54,150); RS=(214,84,140); VDE=(24,92,72); CZ,CZ2,CZ3=(140,130,140),(100,90,106),(178,168,176)
Y,X=np.mgrid[0:N,0:N]; B=np.tile(BAY,(30,30))
def fundo(cs):
    if len(cs)==1: return Image.new('RGB',(N,N),cs[0])
    c=np.array(cs,float); p=np.clip(Y/N,0,.9999)*(len(cs)-1); i=np.floor(p).astype(int); i=np.minimum(i+((p-i)>B),len(cs)-1); return Image.fromarray(c[i].astype('uint8'))
POR=[RX,RS,LJ,AM]
def raios(im,c,cx=60,cy=60,n=16):
    a=np.array(im); an=np.arctan2(Y-cy,X-cx); a[np.floor(an/(2*math.pi/n))%2==0]=c; return Image.fromarray(a)
def letra(s,tam,cor,b=3,som=3): return txt(s,tam,cor,b=b,sombra=som)
def S(w=N,h=N): s=novo(w,h); return s,ImageDraw.Draw(s)
def agua(im,y,c=(34,84,170),c2=(110,170,240)):
    d=ImageDraw.Draw(im); d.rectangle((0,y,N,N),fill=c); d.rectangle((0,y,N,y+1),fill=PT); r=random.Random(2)
    for i in range(16): x=r.randrange(-6,N); w=r.randrange(5,16); yy=y+5+r.randrange(N-y); d.rectangle((x,yy,x+w,yy+1),fill=c2)
def quero(bravo=True):
    """Cabeça do quero-quero de perfil, 84x84."""
    s,d=S(96,92)
    d.polygon([(8,8),(14,6),(40,20),(36,30)],fill=PT); d.polygon([(2,20),(8,17),(38,26),(34,36)],fill=PT)          # penacho
    d.polygon([(28,20),(38,13),(56,13),(66,22),(69,34),(69,54),(76,92),(14,92),(20,64),(24,46)],fill=CZ); d.polygon([(28,20),(24,46),(20,64),(14,92),(27,92),(33,60),(35,30)],fill=CZ2); d.rectangle((40,15,55,18),fill=CZ3)
    d.polygon([(58,40),(69,36),(69,54),(76,92),(46,92),(48,66),(54,56)],fill=PT); d.rectangle((62,24,70,40),fill=BR)
    d.polygon([(69,30),(90,35),(93,39),(88,43),(69,43)],fill=(240,96,70)); d.polygon([(69,38),(92,39),(88,43),(69,43)],fill=(190,58,52)); d.polygon([(84,34),(90,35),(93,39),(88,43),(84,42)],fill=PT)
    d.rectangle((44,24,61,40),fill=(222,44,56)); d.rectangle((47,27,59,38),fill=BR); d.rectangle((53,29,59,36),fill=PT); d.rectangle((55,30,56,31),fill=BR)
    if bravo: d.polygon([(41,20),(45,18),(64,28),(64,32),(60,32)],fill=PT)
    return contorno(s,2)
def boina(w=56,c=(40,42,54)):
    s,d=S(w+4,24); d.rectangle((2,10,w+1,20),fill=c); d.rectangle((9,5,w-7,10),fill=c); d.rectangle((w//2-2,1,w//2+3,5),fill=c); d.rectangle((9,7,max(10,w//2-6),9),fill=(84,86,104)); return contorno(s,2)
def chamine(h=84):
    s,d=S(44,h+6); d.polygon([(8,h),(14,6),(30,6),(36,h)],fill=(214,122,86)); d.polygon([(8,h),(14,6),(18,6),(16,h)],fill=(244,166,118)); d.polygon([(29,h),(27,6),(30,6),(36,h)],fill=(160,82,72)); d.rectangle((11,3,33,11),fill=BR); d.rectangle((12,19,32,26),fill=VM); return contorno(s,2)
def l1():
    im=raios(fundo([AM]),(255,218,100),60,64); cola(im,quero(),64,76); return im
def l2():
    im=fundo(POR)
    s,d=S(100,80); C,C1,C2=(168,108,64),(200,140,88),(124,76,48)
    d.rounded_rectangle((12,18,84,80),8,fill=C); d.rectangle((18,20,76,24),fill=C1); d.rectangle((12,8,26,24),fill=C); d.rectangle((70,8,84,24),fill=C); d.rectangle((16,12,22,22),fill=C2); d.rectangle((74,12,80,22),fill=C2)
    d.rounded_rectangle((24,40,72,80),6,fill=C1); d.rectangle((34,44,62,54),fill=(70,44,40)); d.rectangle((38,46,42,50),fill=PT); d.rectangle((54,46,58,50),fill=PT); d.rectangle((47,54,49,62),fill=(70,44,40)); d.rectangle((40,62,56,64),fill=(70,44,40)); d.rectangle((43,65,53,70),fill=BR); d.rectangle((48,65,48,70),fill=C2)
    for x in (19,65): d.rectangle((x,28,x+12,37),fill=BR); d.rectangle((x+4,30,x+9,37),fill=PT); d.rectangle((x-1,26,x+13,29),fill=C2)
    cola(im,contorno(s,2),60,64); cola(im,boina(58,VM),60,25); d=ImageDraw.Draw(im); agua(im,96); d.rectangle((22,99,98,100),fill=(170,210,250)); d.rectangle((30,104,90,105),fill=(170,210,250)); return im
def l3():
    im=raios(fundo([(30,140,90)]),(44,164,104),60,66); s,d=S(90,104); C,C1,C2=(142,82,44),(190,122,72),(100,56,34)
    d.line((54,30,74,4),fill=(214,218,232),width=5); d.line((70,5,82,5),fill=(214,218,232),width=5)
    d.ellipse((10,34,72,98),fill=C); d.rectangle((16,30,66,48),fill=C); d.pieslice((10,34,72,98),-50,80,fill=C2); d.ellipse((10,36,62,94),fill=C); d.rectangle((17,52,21,72),fill=C1); d.rectangle((23,45,27,49),fill=C1)
    d.rectangle((12,26,70,34),fill=(226,228,238)); d.rectangle((12,32,70,34),fill=(160,166,190)); d.polygon([(16,26),(24,17),(44,14),(60,20),(66,26)],fill=(120,196,70)); d.rectangle((26,19,40,21),fill=(176,232,110))
    for x in (24,44): d.rectangle((x,54,x+13,68),fill=BR); d.rectangle((x+5,57,x+11,66),fill=PT); d.rectangle((x+8,58,x+10,60),fill=BR)
    d.rectangle((29,74,53,84),fill=(96,24,40)); d.rectangle((30,74,52,77),fill=BR); d.rectangle((36,81,46,84),fill=(226,90,96)); cola(im,contorno(s,3),66,60); return im
def l4():
    im=fundo(POR); s,d=S(); d.ellipse((14,44,74,104),fill=(255,232,140)); [d.rectangle((x,68,x+4,77),fill=PT) for x in (34,50)]; d.rectangle((39,81,49,83),fill=(190,80,60)); cola(im,contorno(s,2,(226,96,80)),60,60)
    cola(im,nuvem(34,(255,190,176),(228,132,156)),30,30); cola(im,chamine(88),84,56); agua(im,96); d=ImageDraw.Draw(im)
    for k,w in enumerate((46,34,22)): d.rectangle((44-w//2,100+k*6,44+w//2,102+k*6),fill=(255,206,110))
    return im
def l5():
    im=fundo([(28,24,72),RX,RS]); z=letra('P',60,BR,3,4); a=letra('A',60,BR,3,4); cola(im,z,30,59); cola(im,a,91,59)
    s,d=S(50,60); d.ellipse((8,12,40,44),fill=AM); cola(im,contorno(s,3),60,65); d=ImageDraw.Draw(im); [d.rectangle((x,52,x+3,59),fill=PT) for x in (53,64)]; d.rectangle((56,63,64,65),fill=(180,70,50))
    agua(im,82); 
    for k,w in enumerate((34,24,14)): d.rectangle((60-w//2,87+k*7,60+w//2,89+k*7),fill=(255,206,110))
    return im
def l6():
    im=raios(fundo([(44,112,214)]),(62,136,236),60,56); s,d=S(90,112); d.ellipse((6,4,84,82),fill=VM); d.polygon([(11,58),(79,58),(45,108)],fill=VM); d.arc((10,8,80,78),180,280,fill=(255,120,126),width=4); d.ellipse((17,15,73,71),fill=BR)
    m=Image.new('L',(90,112),0); ImageDraw.Draw(m).ellipse((19,17,71,69),fill=255); c=fundo([RX,RS,LJ,AM]).resize((56,56),0).convert('RGBA'); g=novo(90,112); g.paste(c,(17,15)); e=ImageDraw.Draw(g); e.ellipse((24,34,50,60),fill=(255,236,150)); q=chamine(62); q=q.resize((int(q.width*.62),int(q.height*.62)),0); g.paste(q,(44,20),q); e.rectangle((17,59,73,73),fill=(34,84,170)); e.rectangle((17,58,73,59),fill=PT); e.rectangle((28,63,44,64),fill=(255,206,110)); s.paste(g,(0,0),m); cola(im,contorno(s,3),60,60); return im
def l7():
    im=fundo([VM]); im=raios(im,(238,74,86),60,60); s,d=S(112,92); d.rounded_rectangle((9,10,101,66),8,fill=BR); d.polygon([(24,64),(48,64),(26,84)],fill=BR); d.rectangle((11,61,99,64),fill=(214,214,224)); s=contorno(s,3); cola(im,s,62,62); cola(im,letra('BAH!',42,AM,2,2),61,53); return im
def l8():
    im=fundo([(58,160,236),(150,220,250)]); b=boneco(0,(92,56,36),VD,2,1,False,('boina','lenco'),olhar=(1,-1)); b=b.crop((2,2,74,92)); s=b.resize((int(b.width*1.5),int(b.height*1.5)),0) if 0 else b
    # redesenhado maior
    s,d=S(110,120); P,P2,C=(244,192,150),(212,150,116),(92,56,36)
    d.rectangle((14,96,94,120),fill=VD); d.polygon([(26,92),(82,92),(66,110),(54,114),(42,110)],fill=(230,40,52)); d.polygon([(52,108),(42,120),(66,120)],fill=(190,26,44))
    d.rectangle((22,30,86,94),fill=P); d.rectangle((22,86,86,94),fill=P2); d.rectangle((22,30,86,42),fill=C); d.rectangle((22,30,30,60),fill=C); d.rectangle((78,30,86,60),fill=C)
    d.rectangle((33,50,49,68),fill=PT); d.rectangle((35,52,47,66),fill=BR); d.rectangle((40,54,46,62),fill=PT); d.rectangle((59,60,75,63),fill=PT); d.rectangle((57,57,60,60),fill=PT); d.rectangle((32,44,50,47),fill=C); d.rectangle((58,47,76,50),fill=C)
    d.rectangle((26,71,33,75),fill=(236,124,112)); d.rectangle((75,71,82,75),fill=(236,124,112)); d.rectangle((52,62,57,70),fill=P2); d.rectangle((38,74,70,86),fill=(96,24,40)); d.rectangle((40,74,68,78),fill=BR)
    B1=(40,42,54); d.rectangle((14,18,94,34),fill=B1); d.rectangle((24,10,84,18),fill=B1); d.rectangle((50,5,58,10),fill=B1); d.rectangle((22,14,48,17),fill=(84,86,104)); cola(im,contorno(s,3),62,64); return im
def l9():
    im=fundo([(24,20,66)]); a=np.array(im); r=random.Random(4)
    for _ in range(26): a[r.randrange(N),r.randrange(N)]=(150,140,220)
    im=Image.fromarray(a); cola(im,letra('PIXEL',cabe('PIXEL',44,82),BR,3,3),60,42); cola(im,letra('ALEGRE',cabe('ALEGRE',44,90),AM,3,3),60,70); d=ImageDraw.Draw(im)
    for x,y in ((36,90),(40,94),(44,98),(48,100),(52,102),(56,102),(60,102),(64,102),(68,100),(72,98),(76,94),(80,90)): d.rectangle((x,y,x+4,y+4),fill=LJ)
    return im
def l10():
    im=fundo([VDE]); im=raios(im,(32,112,86),60,50); cola(im,letra('POA',cabe('POA',60,84),AM,3,4),60,84); cola(im,querochero(0),58,71,1,anc='b'); return im
NOMES=['Quero-quero invocado','Capivara do Guaíba','Cuia feliz','Gasômetro no pôr do sol','POA com sol no O','Pin da cidade','Bah!','Gaúcho piscando','Pixel Alegre','Quero-quero no POA']
if __name__=='__main__':
    ims=[f() for f in (l1,l2,l3,l4,l5,l6,l7,l8,l9,l10)]
    for i,im in enumerate(ims): im.convert('RGB').resize((1080,1080),0).save(f'logo-{i+1:02d}.png')
    W,H=1900,1130; g=Image.new('RGB',(W,H),(250,248,252)); d=ImageDraw.Draw(g); f=ImageFont.truetype(AQ+'/dados/Jersey15-Regular.ttf',34)
    for i,im in enumerate(ims):
        x,y=30+(i%5)*374,40+(i//5)*545
        def red(t): k=im.convert('RGB').resize((1080,1080),0).resize((t,t),Image.LANCZOS); m=Image.new('L',(t*4,t*4),0); ImageDraw.Draw(m).ellipse((0,0,t*4-1,t*4-1),fill=255); return k,m.resize((t,t),Image.LANCZOS)
        k,m=red(330); g.paste(k,(x+7,y),m); k,m=red(64); g.paste(k,(x+7,y+410),m); n=f'{i+1}. {NOMES[i]}'; d.text((x+172-f.getlength(n)/2,y+346),n,font=f,fill=(27,20,54)); k,m=red(40); g.paste(k,(x+90,y+422),m)
        d.text((x+146,y+424),'tamanho no feed',font=f.font_variant(size=24),fill=(110,100,140))
    g.save('visao-geral.png')
