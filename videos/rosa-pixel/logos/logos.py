"""Fotos de perfil da página ROSA EM PIXELS (Praia do Rosa, Imbituba). Grade 160 ampliada. Uso: python3 logos.py
Forma do lugar tirada de foto: baía em meia-lua, costão com pedras no fundo, morro verde, lagoa atrás da areia, casinhas de telha."""
import sys,os; AQR=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(AQR,'../../poa-pixel/logos')); sys.path.insert(0,os.path.join(AQR,'../../poa-pixel'))
from logos3 import *
RO1,RO2,RO3=(255,120,170),(230,70,130),(255,178,206); VE1,VE2,VE3=(60,150,84),(36,108,72),(104,190,96); MR1,MR2=(40,120,190),(96,190,230); AR1,AR2=(250,222,164),(226,192,132); PD,PD2=(120,104,120),(84,72,92)
CEU=[(84,60,170),(226,84,150),(255,140,120),(255,214,130)]
def G(n=160): grade(n); return n
def baia(im,y=84,lagoa=True):
    """Vista do alto do morro: costão no fundo, mar, meia-lua de areia e lagoa."""
    s=novo(160,160); d=ImageDraw.Draw(s)
    d.rectangle((0,y,160,160),fill=MR1)
    d.polygon([(66,y+3),(74,y-6),(88,y-10),(100,y-9),(112,y-18),(126,y-24),(138,y-18),(148,y-7),(158,y+3)],fill=VE2); d.polygon([(74,y-5),(88,y-9),(100,y-8),(112,y-17),(126,y-23),(120,y-12),(104,y-4),(86,y-3)],fill=VE1)
    for x,w in ((132,9),(142,10),(151,9)): d.rectangle((x,y-1,x+w,y+4),fill=PD); d.rectangle((x,y-1,x+w-4,y),fill=(170,152,164))
    r=random.Random(4)
    for _ in range(13): x=r.randrange(70,150); yy=r.randrange(y+9,y+34); d.rectangle((x,yy,x+r.randrange(6,18),yy+1),fill=MR2)
    d.polygon([(66,y+2),(40,y+8),(30,y+20),(36,y+34),(60,y+46),(100,y+54),(160,y+58),(160,160),(0,160),(0,y+2)],fill=BR)
    d.polygon([(62,y+3),(35,y+9),(24,y+20),(30,y+36),(56,y+50),(98,y+58),(160,y+62),(160,160),(0,160),(0,y+3)],fill=AR1)
    d.polygon([(0,y-14),(18,y-10),(40,y-1),(46,y+3),(24,y+9),(14,y+22),(20,y+40),(44,y+55),(40,160),(0,160)],fill=VE1); d.polygon([(0,y-14),(18,y-10),(40,y-1),(26,y+2),(8,y+2),(0,y+12)],fill=VE3); d.polygon([(0,y+22),(12,y+30),(28,y+50),(20,160),(0,160)],fill=VE2)
    im.paste(contorno(s,2).crop((2,2,162,162)) if contorno(s,2).width>160 else contorno(s,2),(0,0),contorno(s,2).crop((2,2,162,162)) if contorno(s,2).width>160 else contorno(s,2)); return im
def nome(im,y=0,t=44,c=BR,c2=AM): cola(im,letra('ROSA',t,c,3,2),80,110); cola(im,letra('EM PIXELS',cabe('EM PIXELS',30,88),c2,2,2),80,135); return im
def pr(s,k): return s.resize((int(s.width*k),int(s.height*k)),0)
def baleia(w=1):
    """Baleia-franca: sem nadadeira nas costas, calos brancos na cabeça, boca arqueada."""
    s,d=S(128,96); C,C1,C2=(58,66,104),(92,104,150),(40,44,76)
    d.polygon([(100,54),(114,30),(108,16),(120,22),(126,14),(126,34),(118,52),(104,72)],fill=C)
    d.polygon([(6,54),(10,36),(26,24),(56,20),(84,28),(104,48),(108,66),(92,84),(20,86),(8,74)],fill=C); d.polygon([(10,40),(26,25),(56,21),(82,28),(60,28),(30,32),(16,44)],fill=C1)
    d.polygon([(8,60),(20,62),(34,56),(46,46),(50,50),(40,64),(26,72),(9,74)],fill=C2); d.polygon([(9,74),(26,72),(44,66),(74,78),(66,86),(20,86)],fill=(214,220,236))
    for x,y,a,b in ((8,40,9,6),(20,28,9,6),(33,24,8,5),(12,64,6,4)): d.rectangle((x,y,x+a,y+b),fill=(240,232,214)); d.rectangle((x+2,y+b-2,x+a-2,y+b),fill=(206,190,176))
    d.rectangle((50,44,60,55),fill=BR); d.rectangle((52,47,57,55),fill=PT); d.rectangle((55,48,56,49),fill=BR); d.rectangle((62,56,68,59),fill=RO1); d.polygon([(62,70),(84,68),(74,90),(62,86)],fill=C2); return contorno(s,3)
def jato(im,x,y):
    d=ImageDraw.Draw(im)
    for a,b,w in ((0,0,3),(0,-6,3),(-5,-12,4),(5,-12,4),(-10,-15,4),(10,-15,4),(-14,-11,3),(14,-11,3),(-16,-5,3),(16,-5,3)): d.rectangle((x+a-w-1,y+b-w-1,x+a+w+1,y+b+w+1),fill=PT)
    for a,b,w in ((0,0,3),(0,-6,3),(-5,-12,4),(5,-12,4),(-10,-15,4),(10,-15,4),(-14,-11,3),(14,-11,3),(-16,-5,3),(16,-5,3)): d.rectangle((x+a-w+1,y+b-w+1,x+a+w-1,y+b+w-1),fill=(190,236,255))
def rosaflor(R=40,cara=True,oculos=False):
    s,d=S(2*R+20,2*R+20); c=R+10
    for k in range(6): a=k*1.047-.5; x,y=c+math.cos(a)*R*.56,c+math.sin(a)*R*.56; q=R*.46; d.ellipse((x-q,y-q,x+q,y+q),fill=RO2 if k%2 else RO1)
    d.ellipse((c-R*.62,c-R*.62,c+R*.62,c+R*.62),fill=RO1); d.arc((c-R*.62,c-R*.62,c+R*.62,c+R*.62),190,300,fill=RO3,width=3)
    if oculos:
        y=c-7; d.rectangle((c-23,y,c+23,y+4),fill=PT)
        for x in (-20,3): d.rectangle((c+x,y,c+x+17,y+12),fill=PT); d.rectangle((c+x+3,y+3,c+x+6,y+6),fill=CI); d.rectangle((c+x+7,y+6,c+x+9,y+8),fill=CI)
    elif cara:
        for x in (-14,4): d.rectangle((c+x,c-9,c+x+10,c+3),fill=BR); d.rectangle((c+x+4,c-6,c+x+8,c+3),fill=PT)
    d.rectangle((c-9,c+9,c+9,c+16),fill=(110,24,60)); d.rectangle((c-8,c+9,c+8,c+11),fill=BR); return contorno(s,3)
def prancha(h=104,c=BR,f=RO1): s,d=S(36,h+4); d.ellipse((4,2,31,h),fill=c); d.rectangle((16,4,19,h-2),fill=f); d.rectangle((6,int(h*.32),29,int(h*.42)),fill=f); d.rectangle((6,int(h*.46),29,int(h*.5)),fill=AM); return contorno(s,2)
def fusca(c=(110,206,222)):
    """Fusca azul-claro com prancha no teto (foto dos anos 80)."""
    s,d=S(120,84); E=tuple(int(v*.76) for v in c); d.rounded_rectangle((10,42,110,66),11,fill=c); d.pieslice((26,16,94,76),180,360,fill=c); d.rectangle((26,44,94,50),fill=c); d.pieslice((33,23,87,70),180,360,fill=(36,56,96)); d.rectangle((57,22,62,47),fill=c); d.rectangle((24,45,96,48),fill=E); d.polygon([(40,34),(46,29),(50,29),(42,42),(38,42)],fill=(150,214,240))
    for x in (30,90): d.ellipse((x-16,46,x+16,78),fill=E); d.ellipse((x-12,54,x+12,78),fill=PT); d.ellipse((x-6,60,x+6,72),fill=(226,230,240))
    d.rectangle((102,48,110,55),fill=(255,236,150)); d.rectangle((8,48,12,55),fill=VM); d.rectangle((2,62,14,66),fill=(226,230,240)); d.rectangle((106,62,118,66),fill=(226,230,240))
    s=contorno(s,2); z=novo(s.width,s.height+22); z.paste(s,(0,22),s); q=novo(104,30); e=ImageDraw.Draw(q); e.polygon([(4,16),(16,8),(80,8),(98,2),(92,12),(80,18),(16,20)],fill=BR); e.polygon([(16,20),(12,28),(24,20)],fill=RO2); e.polygon([(40,8),(54,8),(54,19),(40,20)],fill=RO1); e.rectangle((60,8,64,18),fill=AM); q=contorno(q,2); f=ImageDraw.Draw(z); [f.rectangle((x,34,x+4,44),fill=PT) for x in (42,76)]; z.paste(q,(10,14),q); return z
def surfista(): return boneco(0,(240,200,96),(40,120,190),2,1,False,(),longo=True)
def onda(im,y=96,c=MR1,c2=MR2):
    """Onda em caracol da esquerda para a direita."""
    s=novo(160,160); d=ImageDraw.Draw(s); d.polygon([(0,160),(0,y-30),(18,y-52),(44,y-64),(72,y-60),(90,y-44),(94,y-28),(84,y-36),(70,y-38),(60,y-26),(62,y-8),(80,y+8),(112,y+16),(160,y+14),(160,160)],fill=c)
    d.polygon([(0,y-12),(16,y-36),(40,y-48),(58,y-46),(46,y-32),(44,y-10),(58,y+12),(84,y+26),(60,y+30),(24,y+18),(0,y+20)],fill=c2)
    for x,yy,w in ((84,y-28,8),(90,y-36,7),(82,y-46,7),(70,y-56,7),(56,y-62,7),(40,y-60,6),(78,y-34,6)): d.ellipse((x-w,yy-w,x+w,yy+w),fill=BR)
    im.paste(contorno(s,2),(0,0),contorno(s,2)); return im
def p1(): G(); im=fundo(CEU); sol(im,108,34,24); baia(im,58); return nome(im)
def p2(): G(); im=fundo(CEU); sol(im,116,36,20); d=ImageDraw.Draw(im); agua(im,80,MR1,MR2); cola(im,pr(baleia(),.84),80,64); jato(im,70,30); d=ImageDraw.Draw(im); d.rectangle((0,94,160,160),fill=MR1); [d.rectangle((x,97+(x%3)*3,x+16,98+(x%3)*3),fill=MR2) for x in (4,30,62,92,124,146)]; return nome(im)
def p3(): G(120); im=raios(fundo([(70,196,206)]),(98,214,220),60,56); cola(im,rosaflor(46,oculos=True),60,58); return im
def p4(): G(); im=fundo(CEU); sol(im,46,46,28); d=ImageDraw.Draw(im); d.polygon([(60,82),(96,52),(124,40),(160,46),(160,90),(60,90)],fill=VE2); d.polygon([(76,72),(100,54),(124,42),(130,46),(108,62),(96,76)],fill=VE1); agua(im,74,MR1,MR2); d=ImageDraw.Draw(im); d.rectangle((0,84,160,160),fill=AR1); d.rectangle((0,83,160,85),fill=BR); cola(im,fusca(),80,52); return nome(im,132,42)
def p5(): G(); im=fundo([(60,150,226),(150,220,250)]); sol(im,124,38,16); onda(im,80); cola(im,rosaflor(24,oculos=True),102,68); return nome(im)
def p6(): G(); im=raios(fundo([RO1]),(255,146,186),80,66); cola(im,prancha(104,BR,(70,196,206)),112,58,1,12); cola(im,pr(surfista(),1.1),66,76); return nome(im,130,44)
def p7():
    G(); im=fundo([(18,16,54),(56,40,120),(150,64,140)]); a=np.array(im); r=random.Random(9)
    for _ in range(50): a[r.randrange(66),r.randrange(160)]=BR
    im=Image.fromarray(a); sol(im,52,28,14,(250,240,200),(150,120,180)); baia(im,58); d=ImageDraw.Draw(im); x,y=98,130
    return nome(im,128,46,RO3,AM)
def p8(): G(120); im=fundo(CEU); sol(im,60,48,30); agua(im,74,MR1,MR2); s,d=S(90,70); C,C1=(58,66,104),(92,104,150); d.polygon([(38,70),(40,44),(32,30),(12,22),(2,6),(24,8),(38,18),(45,26),(52,18),(66,8),(88,6),(78,22),(58,30),(50,44),(52,70)],fill=C); d.polygon([(4,7),(24,9),(38,19),(45,28),(36,26),(16,18)],fill=C1); cola(im,contorno(s,3),60,60); d=ImageDraw.Draw(im); d.rectangle((0,92,120,120),fill=MR1); d.ellipse((34,86,86,98),fill=BR); d.rectangle((0,95,120,120),fill=MR1); cola(im,letra('ROSA',28,BR,2,2),60,98); return im
NOMES=['A baía vista do morro','Baleia-franca','Rosa braba','Fusca na areia','Surfando de óculos','Surfista do Rosa','A baía de noite','Rabo da baleia']
if __name__=='__main__':
    ims=[f() for f in (p1,p2,p3,p4,p5,p6,p7,p8)]
    for i,im in enumerate(ims): k=-(-1080//im.width); im.convert('RGB').resize((im.width*k,)*2,0).save(f'perfil-{i+1}.png')
    g=Image.new('RGB',(1900,1290),(250,248,252)); d=ImageDraw.Draw(g); f=ImageFont.truetype(AQR+'/../../poa-pixel/dados/Jersey15-Regular.ttf',40)
    for i,im in enumerate(ims):
        x,y=40+(i%4)*465,40+(i//4)*625
        for t,dx,dy in ((425,0,0),(72,60,500),(44,146,514)):
            k=im.convert('RGB').resize((1080,1080),0).resize((t,t),Image.LANCZOS); m=Image.new('L',(t*4,t*4),0); ImageDraw.Draw(m).ellipse((0,0,t*4-1,t*4-1),fill=255); g.paste(k,(x+dx,y+dy),m.resize((t,t),Image.LANCZOS))
        n=f'{i+1}. {NOMES[i]}'; d.text((x+212-f.getlength(n)/2,y+440),n,font=f,fill=(27,20,54)); d.text((x+204,y+518),'tamanho no feed',font=f.font_variant(size=26),fill=(110,100,140))
    g.save('visao-geral.png')
