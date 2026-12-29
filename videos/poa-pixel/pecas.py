"""Peças novas: celular, troféu, carreta e boi, boto, jacaré, velas, nuvem de chão."""
from praia import *
from bairros import noite
CZ1,CZ2=(116,140,170),(170,190,210)
def cel(t,pc,linha='',cor=AZ):
    """Celular com bateria e um mapinha/linha de texto."""
    s=novo(120,190); d=ImageDraw.Draw(s); d.rounded_rectangle((4,4,116,186),14,fill=(36,38,58)); d.rectangle((12,16,108,172),fill=(236,238,246) if pc>0 else (14,14,22))
    if pc>0:
        d.rectangle((12,16,108,36),fill=cor); d.rectangle((72,20,98,31),fill=PT); d.rectangle((98,23,101,28),fill=PT); d.rectangle((74,22,74+max(2,int(22*pc/20)),29),fill=(250,70,60)); d.fontmode='1'; d.text((18,15),f'{pc}%',font=F(16),fill=BR)
        for k in range(4): d.line((12,60+k*22,108,48+k*26),fill=(206,212,226),width=3)
        for k in range(3): d.line((30+k*30,36,24+k*32,130),fill=(206,212,226),width=3)
        d.ellipse((50,76,70,96),fill=VM); d.polygon([(52,90),(68,90),(60,106)],fill=VM); d.ellipse((56,82,64,90),fill=BR)
        d.rectangle((12,134,108,172),fill=BR); f=18 if len(linha)<9 else 14; d.text((60-F(f).getlength(linha)/2,142),linha,font=F(f),fill=PT)
    return contorno(s,2)
def trofeu(): s=novo(90,110); d=ImageDraw.Draw(s); d.arc((4,12,34,50),90,270,fill=AM,width=6); d.arc((56,12,86,50),270,90,fill=AM,width=6); d.polygon([(18,8),(72,8),(62,60),(28,60)],fill=AM); d.polygon([(24,12),(34,12),(36,54),(31,54)],fill=(255,240,170)); d.rectangle((40,60,50,82),fill=(220,160,40)); d.rectangle((24,82,66,102),fill=(110,60,50)); return contorno(s,2)
def boi(t,k=0):
    s=novo(100,76); d=ImageDraw.Draw(s); c,c2=((226,216,206),(180,160,150)) if k else ((166,104,66),(126,76,50)); p=int(math.sin(t*7+k)*3); d.rectangle((14,24,72,54),fill=c); [d.rectangle((x+q,54,x+9+q,70),fill=c2) for x,q in ((18,p),(34,-p),(52,p),(62,-p))]; d.rectangle((66,14,92,42),fill=c); d.rectangle((84,28,97,42),fill=(236,190,176)); d.rectangle((78,20,83,26),fill=PT); d.polygon([(68,14),(62,2),(74,12)],fill=BR); d.polygon([(84,14),(92,2),(90,14)],fill=BR); d.line((14,28,6,46+p),fill=c2,width=4); d.rectangle((64,18,68,46),fill=MR); return contorno(s,2)
def carreta(t,carga=0):
    s=novo(130,120); d=ImageDraw.Draw(s); d.rounded_rectangle((8,8,112,70),26,fill=(236,226,200)); d.rectangle((8,46,112,76),fill=(150,92,58)); [d.line((x,12,x,46),fill=(206,192,160),width=2) for x in (34,60,86)]; d.rectangle((6,72,128,78),fill=(110,66,44))
    if carga: [d.ellipse((x,34,x+20,56),fill=c) for x,c in ((18,(240,170,60)),(40,(200,60,50)),(62,(90,170,80)),(84,(240,220,120)))]
    cx,cy,R=56,86,26; d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=(110,66,44)); d.ellipse((cx-R+6,cy-R+6,cx+R-6,cy+R-6),fill=(196,176,140)); [d.line((cx,cy,cx+math.cos(q+t*1.6)*22,cy+math.sin(q+t*1.6)*22),fill=(110,66,44),width=4) for q in [k*1.047 for k in range(6)]]; d.ellipse((cx-6,cy-6,cx+6,cy+6),fill=PT); return contorno(s,2)
def comboio(im,x,y,t,carga=0,e=1.): cola(im,carreta(t,carga),x,y,e,0,'b'); cola(im,boi(t,1),x+92*e,y-4,.85*e,0,'b'); cola(im,boi(t+.4,0),x+112*e,y+6,.9*e,0,'b')
def boto(t,cara=0): 
    s=novo(130,80); d=ImageDraw.Draw(s); r=int(math.sin(t*6)*5); d.polygon([(6,20+r),(24,36),(8,56+r)],fill=CZ1); d.ellipse((16,18,104,62),fill=CZ1); d.ellipse((30,42,98,64),fill=CZ2); d.polygon([(52,20),(68,4),(74,22)],fill=(90,112,142)); d.rounded_rectangle((92,34,126,48),6,fill=CZ1); d.line((98,46,122,46),fill=PT,width=2); d.ellipse((82,28,93,39),fill=BR); d.rectangle((87,31,91,36),fill=PT); d.polygon([(60,56),(50,74),(74,60)],fill=(90,112,142))
    if cara: d.rectangle((62,52,84,70),fill=BR); d.rectangle((62,52,84,56),fill=AZ); d.rectangle((66,59,72,66),fill=CZ1); d.line((66,52,74,40,80,52),fill=VM,width=2)
    return contorno(s,2)
def jacare(t):
    s=novo(170,60); d=ImageDraw.Draw(s); r=int(math.sin(t*4)*4); d.polygon([(4,24+r),(56,18),(56,44)],fill=(70,120,60)); d.rounded_rectangle((44,14,118,46),10,fill=(80,136,66)); [d.polygon([(x,16),(x+6,6),(x+12,16)],fill=(56,98,48)) for x in range(48,110,13)]; d.rectangle((108,20,164,34),fill=(80,136,66)); d.rectangle((108,34,160,42),fill=(110,160,86)); [d.polygon([(x,34),(x+3,39),(x+6,34)],fill=BR) for x in range(122,158,8)]; d.rectangle((108,10,122,22),fill=(80,136,66)); d.rectangle((112,13,119,20),fill=(250,220,80)); d.rectangle((115,14,117,20),fill=PT); return contorno(s,2)
def vela(im,x,y,t,h=26,k=0): d=ImageDraw.Draw(im); f=int(math.sin(t*14+k*2)*1.5); d.rectangle((x-4,y-h,x+4,y),fill=(250,240,214)); d.rectangle((x+2,y-h,x+4,y),fill=(214,196,160)); d.polygon([(x+f,y-h-13),(x+4,y-h-4),(x,y-h),(x-4,y-h-4)],fill=(255,170,60)); d.rectangle((x-1+f,y-h-7,x+1+f,y-h-2),fill=(255,244,190))
