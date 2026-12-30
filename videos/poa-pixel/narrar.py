"""Reel narrado: junta cenas + voz (com o tempo de cada palavra) + trilha + final com o logo.
Uso: python3 narrar.py REEL folha q saida.png | python3 narrar.py REEL video saida.mp4 | python3 narrar.py REEL capa saida.jpg
Cada REEL.py traz NARRA=(clima,[(função,título1,título2,legenda),...]). Legenda: * destaca; palavra=n engole n palavras faladas (34=4)."""
import sys, json, subprocess, importlib, os
from montar import *
import som
AQV=AQ+'/vozes/'; MARCA='POA EM PIXELS'; LOGO=AQ+'/logos/perfil-poa.png'; FECHO='*Segue a gente, pra ver mais *Porto *Alegre em *pixels!'; PRE,POS=.2,.38
_a={}
def audio(n):
    if n not in _a: _a[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',AQV+n+'.mp3','-f','f32le','-ac','1','-ar',str(som.SR),'-'],capture_output=True,check=True).stdout,'<f4').astype(float)
    return _a[n]
def palavras(n): return [w for w in json.load(open(AQV+n+'.json')) if w[1]>=0]
def monta(nome):
    M=importlib.import_module(nome); clima,cs=M.NARRA; W=palavras(nome); i=0; C=[]
    for f,a,b,leg,*ex in cs+[(fim,'','',FECHO,dict(voz='fim'))]:
        ex=ex[0] if ex else {}; src=ex.get('voz',nome); V=W if src==nome else palavras(src); j=i if src==nome else ex.get('de',0); j0=j; cap=[]
        for tk in leg.split():
            d=tk.startswith('*'); tk=tk.lstrip('*'); q=1
            if '=' in tk: tk,q=tk.rsplit('=',1); q=int(q)
            cap.append([tk,V[j][1],V[j+q-1][2],d]); j+=q
        if src==nome: i=j
        ini=max(0,V[j0][1]-.05); fi=V[j-1][2]+.04
        if j0>0: ini=max(ini,(V[j0-1][2]+V[j0][1])/2)
        if j<len(V): fi=min(fi,(V[j-1][2]+V[j][1])/2)
        pre=ex.get('pre',PRE); dur=max(ex.get('min',2.5),pre+fi-ini+ex.get('pos',POS)); C.append(dict(f=f,a=a,b=b,dur=dur,cap=[(p,x-ini+pre,y-ini+pre,d) for p,x,y,d in cap],src=src,ini=ini,fi=fi,pre=pre,radio=ex.get('radio')))
    assert i==len(W),f'{nome}: {i} palavras usadas de {len(W)}: {[w[0] for w in W[i:i+6]]}'
    # voz contínua: cenas seguidas da mesma gravação tocam o arquivo inteiro, sem corte nem silêncio enxertado
    k=0; B=[]
    while k<len(C):
        g=k
        while g+1<len(C) and C[g+1]['src']==C[k]['src'] and abs(C[g+1]['ini']-C[g]['fi'])<1.5: g+=1
        n=C[k]['src']; V=palavras(n); fimarq=len(audio(n))/som.SR; pri=C[k]['ini']; ult=C[g]['fi']
        de=0 if pri<.6 else pri; ate=fimarq if V[-1][2]-ult<.3 else ult; lim=[de]+[(C[j]['fi']+C[j+1]['ini'])/2 for j in range(k,g)]+[ate]
        for j in range(k,g+1):
            c=C[j]; x0=lim[j-k]; pre=PRE if j==k else 0; desl=c['ini']-c['pre']; c['cap']=[(p,x+desl-x0+pre,y+desl-x0+pre,d) for p,x,y,d in c['cap']]
            c['dur']=lim[j-k+1]-x0+pre+(POS if j==g else 0); c['pre']=pre; c['ini'],c['fi']=x0,lim[j-k+1]
        B.append((k,g,n,de,ate)); k=g+1
    C[-1]['dur']+=.5; C[0]['blocos']=B; return clima,C
def mistura(clima,C,saida):
    tot=sum(c['dur'] for c in C); voz=np.zeros(int(tot*som.SR)+10); fx=np.zeros_like(voz); ini=[]; T=0
    for k,c in enumerate(C):
        ini.append(T); som.bota(fx,som.moeda()*.12 if k==len(C)-1 else som.pulo()*.035,T+.1)
        if k: som.bota(fx,som.troca()*.05,T-.14)
        T+=c['dur']
    for k,g,n,de,ate in C[0]['blocos']:
        x=audio(n)[int(de*som.SR):int(ate*som.SR)].copy(); x*=.12/max(1e-4,np.sqrt(np.mean(x[np.abs(x)>.01]**2)))
        for c in C[k:g+1]:
            if c['radio']: p,q=int((c['ini']-de)*som.SR),int((c['fi']-de)*som.SR); x[p:q]=som.radio(x[p:q])[:len(x[p:q])]*.5
        som.bota(voz,x,ini[k]+PRE)
    # trilha baixa e fixa embaixo da voz; ganho único no fim (loudnorm em 1 passada bombeava o volume)
    m=som.trilha(clima,tot); m=np.pad(m,(0,len(voz)-len(m)))[:len(voz)]*.035; f=int(.7*som.SR); m[-f:]*=np.linspace(1,0,f)
    y=(voz+fx+m)*.8; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(som.SR),'-i','-','-af','volume=6.5dB,alimiter=limit=0.84:attack=3:release=60:level=0,aresample=48000','-ac','2',saida],input=y.astype('<f4').tobytes(),check=True); return tot
# ── final: logo ──
_lg=None
def logo():
    global _lg
    if _lg is None:
        z=Image.open(LOGO).convert('RGBA').resize((160,160),0); m=Image.new('L',(160,160),0); ImageDraw.Draw(m).ellipse((0,0,159,159),fill=255); s=novo(180,180); d=ImageDraw.Draw(s); d.ellipse((2,2,177,177),fill=BR); d.ellipse((7,7,172,172),fill=PT); s.paste(z,(10,10),m); _lg=contorno(s,2)
    return _lg
def fim(t):
    im=degrade([(66,54,150),(196,84,150),(250,130,96)],0,480); a=np.array(im); an=np.arctan2(YY-196,XX-135)+t*.3; m=np.floor(an/(math.pi/10))%2==0; a[m]=np.clip(a[m]*1.13+6,0,255); im=Image.fromarray(a.astype('uint8')); d=ImageDraw.Draw(im); r=random.Random(3)
    for k in range(34): x=r.randrange(L); y=(r.randrange(A)+t*r.randrange(40,90))%A; w=r.randrange(2,5); d.rectangle((x+math.sin(t*3+k)*4,y,x+w+math.sin(t*3+k)*4,y+w),fill=[AM,CI,BR,VM,VD][k%5])
    cola(im,logo(),135,190+int(math.sin(t*3)*2),pop(t+.12,.3)); placa(im,'SEGUE A GENTE!',135,306,t-.35,AM,PT,26,-3)
    for k,(p,x) in enumerate(zip(GAU(t,2 if int(t*6)%3 else 1,1),(40,135,231))): fig(im,p,x,388,t,k*2)
    return im
_C=[]
def quadro(T):
    t=T; i=0
    while i<len(_C)-1 and t>=_C[i]['dur']: t-=_C[i]['dur']; i+=1
    c=_C[i]; im=c['f'](t).convert('RGB'); titulo(im,c['a'],c['b'],t); legenda(im,c['cap'],t)
    if i<len(_C)-1: z=txt(MARCA,11,BR,b=1,sombra=0); cola(im,z,135,30)
    if t>c['dur']-TR and i<len(_C)-1: cortina(im,(t-c['dur']+TR)/TR,[AM,VM,CI][i%3])
    elif t<TR and i: descortina(im,None,t/TR,[AM,VM,CI][(i-1)%3])
    return acaba(im)
def principal():
    nome,modo=sys.argv[1:3]; clima,cc=monta(nome); _C[:]=cc
    if modo=='folha':
        q=float(sys.argv[3]); T=0; fs=[]
        for c in cc: fs.append(quadro(T+c['dur']*q)); T+=c['dur']
        g=Image.new('RGB',(L*6,A*((len(fs)+5)//6))); [g.paste(Image.fromarray(x),(i%6*L,i//6*A)) for i,x in enumerate(fs)]; g.save(sys.argv[4])
    elif modo=='capa': Image.fromarray(quadro(min(cc[0]['dur']-.4,2.2))).resize((1080,1920),0).save(sys.argv[3],quality=88)
    else:
        w='/tmp/'+nome+'.wav'; tot=mistura(clima,cc,w); from multiprocessing import Pool
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {L}x{A} -r 30 -i - -i {w} -vf scale=1080:1920:flags=neighbor -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart {sys.argv[3]}'.split(),stdin=subprocess.PIPE)
        with Pool(4) as po:
            for q in po.imap(quadro,[n/30 for n in range(round(tot*30))],8): p.stdin.write(q.tobytes())
        p.stdin.close(); p.wait(); print(nome,round(tot,1),'s')
if __name__=='__main__': principal()
