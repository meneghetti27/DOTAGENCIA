"""Leva 2: 10 variações do Gasômetro (logos 11 a 20). Uso: python3 logos2.py"""
from logos import *
NAV=(20,18,60); OU=(255,206,110)
def sol(im,cx,cy,r,c=(255,232,140),b=(226,96,80),cara=False):
    s,d=S(2*r+8,2*r+8); d.ellipse((4,4,2*r+4,2*r+4),fill=c)
    if cara: [d.rectangle((r+4+x,r-4,r+8+x,r+5),fill=PT) for x in (-11,7)]; d.rectangle((r-1,r+9,r+9,r+11),fill=(190,80,60))
    cola(im,contorno(s,2,b) if b else s,cx,cy)
def brilho(im,cx,y,ws=(46,34,22),c=OU):
    d=ImageDraw.Draw(im)
    for k,w in enumerate(ws): d.rectangle((cx-w//2,y+k*6,cx+w//2,y+2+k*6),fill=c)
def base(im,cx,y): cola(im,chamine(88),cx,y-40)
def rosto(d,cx,y,k=1):
    for x in (-10,4): d.rectangle((cx+x,y,cx+x+7,y+10),fill=BR); d.rectangle((cx+x+3,y+3,cx+x+6,y+9),fill=PT)
    d.rectangle((cx-7,y+16,cx+7,y+22),fill=(96,24,40)); d.rectangle((cx-6,y+16,cx+6,y+18),fill=BR)
def torre(w=46,h=96):
    s,d=S(w+20,h+10); a,b=8,w+8; d.polygon([(a,h),(a+6,8),(b-6,8),(b,h)],fill=(214,122,86)); d.polygon([(a,h),(a+6,8),(a+12,8),(a+9,h)],fill=(244,166,118)); d.polygon([(b-10,h),(b-13,8),(b-6,8),(b,h)],fill=(160,82,72)); d.rectangle((a+2,4,b-2,15),fill=BR); return s,d
def g1():   # noite
    im=fundo([(14,12,44),(40,34,104),(96,60,150)]); a=np.array(im); r=random.Random(9)
    for _ in range(30): a[r.randrange(80),r.randrange(N)]=BR
    im=Image.fromarray(a); s,d=S(); d.ellipse((20,22,58,60),fill=(250,240,200)); d.ellipse((32,16,68,52),fill=(0,0,0,0)); cola(im,s,60,60); base(im,80,96); agua(im,96,(20,40,110),(70,110,200)); brilho(im,40,100,c=(250,240,200)); d=ImageDraw.Draw(im); d.rectangle((79,1+9,82,13),fill=VM); return im
def g2():   # sol gigante e chaminé no meio
    im=fundo(POR); sol(im,60,60,40); cola(im,chamine(84),60,55); agua(im,96); brilho(im,60,100,(60,42,24)); return im
def g3():   # chaminé personagem
    im=raios(fundo([(255,150,84)]),(255,176,104),60,60); s,d=torre(48,110); d.rectangle((13,24,51,34),fill=VM); rosto(d,32,48); cola(im,contorno(s,3),60,70); return im
def g4():   # chaminé gaúcha
    im=raios(fundo([(44,160,150)]),(66,186,172),60,60); s,d=torre(48,110); rosto(d,32,34); d.rectangle((12,62,52,70),fill=VM); d.polygon([(22,70),(42,70),(32,86)],fill=(190,26,44)); cola(im,contorno(s,3),60,76); cola(im,boina(62),60,25); return im
def usina():
    s,d=S(104,46); d.rectangle((2,14,101,45),fill=(236,220,196)); d.rectangle((2,14,101,17),fill=BR); d.rectangle((24,4,74,14),fill=(236,220,196)); d.rectangle((24,4,74,6),fill=BR); d.rectangle((2,40,101,45),fill=(190,168,150))
    for x in range(8,98,12): d.rectangle((x,22,x+6,36),fill=(70,60,110)); d.rectangle((x,22,x+6,25),fill=OU)
    return contorno(s,2)
def g5():   # usina inteira
    im=fundo(POR); sol(im,42,50,24); cola(im,chamine(84),84,54); cola(im,usina(),58,78); agua(im,98); brilho(im,46,102,(50,34)); return im
def g6():   # quero-quero na frente do sol
    im=fundo(POR); sol(im,48,56,34); cola(im,chamine(88),90,56); q=querochero(0); agua(im,96); cola(im,q,46,98,1,anc='b'); return im
def g7():   # capivara nadando
    im=fundo(POR); sol(im,38,46,24); cola(im,chamine(88),88,56); agua(im,90); s,d=S(70,44); C,C1,C2=(168,108,64),(200,140,88),(124,76,48)
    d.rounded_rectangle((14,10,56,44),5,fill=C); d.rectangle((14,4,22,14),fill=C); d.rectangle((48,4,56,14),fill=C); d.rectangle((17,7,19,12),fill=C2); d.rectangle((51,7,53,12),fill=C2); d.rounded_rectangle((21,24,49,44),4,fill=C1); d.rectangle((27,26,43,32),fill=(70,44,40))
    for x in (18,44): d.rectangle((x,16,x+7,22),fill=BR); d.rectangle((x+3,17,x+5,22),fill=PT)
    cola(im,contorno(s,2),46,80); d=ImageDraw.Draw(im); d.rectangle((0,98,N,N),fill=(34,84,170)); d.rectangle((18,98,74,99),fill=(170,210,250)); d.rectangle((26,104,66,105),fill=(170,210,250)); d.rectangle((40,110,84,111),fill=(110,170,240)); return im
def g8():   # sol + POA
    im=fundo([(28,24,72),RX,RS]); sol(im,42,44,22); cola(im,chamine(70),82,46); agua(im,78); cola(im,letra('POA',42,BR,3,3),60,88); return im
def g9():   # cuia com a chaminé de bomba
    im=raios(fundo([(30,140,90)]),(44,164,104),60,70); c=chamine(54).rotate(-14,Image.NEAREST,expand=True); cola(im,c,74,39); s,d=S(86,70); C,C1,C2=(142,82,44),(190,122,72),(100,56,34)
    d.ellipse((8,2,76,68),fill=C2); d.ellipse((8,2,70,66),fill=C); d.rectangle((14,2,70,22),fill=C); d.rectangle((10,2,74,11),fill=(226,228,238)); d.rectangle((10,9,74,11),fill=(160,166,190)); d.rectangle((15,28,19,46),fill=C1)
    for x in (26,45): d.rectangle((x,26,x+12,39),fill=BR); d.rectangle((x+5,29,x+10,37),fill=PT)
    d.rectangle((32,46,52,54),fill=(96,24,40)); d.rectangle((33,46,51,49),fill=BR); s=contorno(s,3); e,k=S(70,20); k.ellipse((3,2,64,32),fill=(120,196,70)); cola(im,contorno(e,2),59,54); cola(im,s,60,82); return im
def g10():  # emblema de 3 cores
    a=np.array(fundo([NAV])); im=Image.fromarray(a); d=ImageDraw.Draw(im); d.ellipse((7,7,112,112),fill=LJ); d.ellipse((11,11,108,108),fill=NAV); d.ellipse((24,30,80,86),fill=LJ)
    for y in range(62,90,7): d.rectangle((20,y,84,y+2),fill=NAV)
    d.polygon([(74,90),(78,22),(94,22),(98,90)],fill=NAV); d.polygon([(77,88),(81,24),(91,24),(95,88)],fill=(255,240,214)); d.rectangle((78,22,94,28),fill=(255,240,214)); d.rectangle((80,33,92,37),fill=LJ); d.rectangle((24,88,96,90),fill=(255,240,214))
    for y,w in ((95,48),(101,26)): d.rectangle((60-w//2,y,60+w//2,y+2),fill=LJ)
    return im
NOMES=['Gasômetro à noite','Sol gigante','Chaminé feliz','Chaminé gaúcha','Usina inteira','Com o quero-quero','Com a capivara','Com POA','Chaminé no mate','Emblema 3 cores']
if __name__=='__main__':
    ims=[f() for f in (g1,g2,g3,g4,g5,g6,g7,g8,g9,g10)]
    for i,im in enumerate(ims): im.convert('RGB').resize((1080,1080),0).save(f'logo-{i+11}.png')
    g=Image.new('RGB',(1900,1130),(250,248,252)); d=ImageDraw.Draw(g); f=ImageFont.truetype(AQ+'/dados/Jersey15-Regular.ttf',34)
    for i,im in enumerate(ims):
        x,y=37+(i%5)*374,40+(i//5)*545
        for t,dx,dy in ((330,0,0),(64,0,410),(40,83,422)):
            k=im.convert('RGB').resize((1080,1080),0).resize((t,t),Image.LANCZOS); m=Image.new('L',(t*4,t*4),0); ImageDraw.Draw(m).ellipse((0,0,t*4-1,t*4-1),fill=255); g.paste(k,(x+dx,y+dy),m.resize((t,t),Image.LANCZOS))
        n=f'{i+11}. {NOMES[i]}'; d.text((x+165-f.getlength(n)/2,y+346),n,font=f,fill=(27,20,54)); d.text((x+139,y+424),'tamanho no feed',font=f.font_variant(size=24),fill=(110,100,140))
    g.save('visao-geral-2.png')
