"""Trilha + efeitos da versão ritmo, sincronizados com as notas do jogo.
python3 trilha_ritmo.py notas.json saida.wav [musica.wav offset_s]
Sem música do Teto: chiptune original. Com música: a música entra no lugar da base e os efeitos ficam por cima."""
import numpy as np, wave, json, sys
SR=44100; D=20.0; N=int(SR*D); rng=np.random.default_rng(3)
notas=json.load(open(sys.argv[1])); saida=sys.argv[2]; musica=sys.argv[3] if len(sys.argv)>3 else None
BPM=float(sys.argv[5]) if len(sys.argv)>5 else 128.0
BT=60/BPM; M0=1.6; B=lambda x:M0+x*BT
BUILD,SOLO0,SOLO1,FIMB=B(14),B(16),B(24),B(28); RES=FIMB+0.3; CTA=17.6
base=np.zeros(N); fx=np.zeros(N)
f=lambda m:440*2**((m-69)/12)
def put(buf,t0,sig):
    a=int(t0*SR); n=min(len(sig),N-a)
    if n>0 and a>=0: buf[a:a+n]+=sig[:n]
def tom(dur,freq,kind='sq',dec=3,att=.004):
    n=int(dur*SR); t=np.arange(n)/SR; ph=(t*freq)%1
    w={'sq':np.where(ph<.5,1,-1)*.5,'pl':np.where(ph<.25,1,-1)*.5,'tri':(np.abs(ph*4-2)-1),'saw':(ph*2-1)*.5}[kind]
    return w*np.minimum(1,t/att)*np.exp(-t*dec/max(dur,1e-3))
def ruido(dur,dec): n=int(dur*SR); t=np.arange(n)/SR; return rng.uniform(-1,1,n)*np.exp(-t*dec)
def kick(v=.7): n=int(.2*SR); t=np.arange(n)/SR; fr=48+140*np.exp(-t*38); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*16)*v
def riser(dur,v=.3): n=int(dur*SR); t=np.arange(n)/SR; return rng.uniform(-1,1,n)*(t/dur)**2*v
def varredura(dur,f0,f1,v=.2): n=int(dur*SR); t=np.arange(n)/SR; fr=f0+(f1-f0)*t/dur; return np.sign(np.sin(2*np.pi*np.cumsum(fr)/SR))*v*np.exp(-t*2)
PROG=[(45,[69,72,76,81]),(41,[65,69,72,77]),(48,[67,72,76,79]),(43,[67,71,74,79])]  # Am F C G
def acorde(t): k=int(max(0,(t-M0))/(4*BT))%4; return PROG[k]
# ---------- BASE CHIPTUNE ----------
if not musica:
    for i,m in enumerate([76,72]): put(base,0.1+i*.12,tom(.1,f(m),'sq',2)*.12)          # menu
    put(base,0.45,tom(.08,f(79),'sq',1)*.15); put(base,0.9,tom(.25,f(84),'sq',1)*.18)
    k=0
    while True:
        t=B(k/4); k+=1
        if t>=RES+0.05: break
        bb=(t-M0)/BT; root,_=acorde(t); q=k-1
        star=SOLO0<=t<SOLO1; build=BUILD<=t<SOLO0
        if q%4==0 and (bb<4 or bb>=4): put(base,t,kick(.75 if not build else .5))
        if build and q%2==0: put(base,t,ruido(.05,60)*(.1+.3*(t-BUILD)/(SOLO0-BUILD)))
        if bb>=4 and not build:
            if q%8==4: put(base,t,ruido(.16,20)*.32)                       # palma no 2 e 4
            put(base,t,ruido(.02,170)*(.05 if q%2 else .08))                # chimbal 16
            if star and q%4==2: put(base,t,ruido(.09,25)*.1)               # aberto no contratempo
            nb=root-12+(12 if q%4==2 else 0)
            if star: put(base,t,tom(BT/4*.9,f(nb),'tri',2)*.42)
            elif q%2==0: put(base,t,tom(BT/2*.9,f(nb),'tri',2)*.42)
            put(base,t,tom(BT/4*.6,f(root+24+[0,7,12,7][q%4]),'sq',3)*(.05 if star else .03))
    put(base,BUILD,riser(SOLO0-BUILD,.35)); put(base,BUILD,varredura(SOLO0-BUILD,150,1200,.08))
    for tt in (SOLO0,FIMB): put(base,tt,ruido(1.4,3)*.4); put(base,tt,kick(.9))
    for m in PROG[0][1]: put(base,FIMB,tom(1.6,f(m),'saw',2)*.12)
    # resultado: groove leve; CTA: volta a batida
    k=0
    while True:
        t=RES+0.4+k*BT/2; k+=1
        if t>=D: break
        root=[45,41,48,43][(k//8)%4]
        if t>=CTA and k%2==1: put(base,t,kick(.6))
        put(base,t,tom(BT/2*.9,f(root-12+(12 if k%2 else 0)),'tri',2)*.35)
        put(base,t,ruido(.02,170)*.05)
else:
    import subprocess
    raw=subprocess.run(['ffmpeg','-v','error','-ss',sys.argv[4],'-i',musica,'-t',str(D),'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    s=np.frombuffer(raw,'<i2').astype(float)/32768; s=s[:N]; base[:len(s)]=s*0.8
    base[:int(M0*SR)]*=np.linspace(0,1,int(M0*SR))
# ---------- EFEITOS (sempre) ----------
for k,m in enumerate([72,72,72,84]): put(fx,B(k),tom(.12 if k<3 else .35,f(m),'sq',1.5)*.2)   # 3 2 1 GO
put(fx,M0-0.15,varredura(.18,300,1500,.12))
vistos=set()
for n in notas:
    t=n['t']; _,ch=acorde(t); m=ch[n['l']]+(12 if n.get('st') else 0); dur=max(.12,n.get('d',0) or 0)
    put(fx,t,tom(dur,f(m),'pl' if not n.get('st') else 'sq',1.6 if dur>.2 else 3)*(.09 if musica else .12))
    if n.get('st'): put(fx,t,ruido(.03,120)*.05)
# marcos de combo
ts=[n['t'] for n in notas]
for mk in (10,25,50,75,100,125):
    if mk<=len(ts):
        for i,m in enumerate([84,88,91,96]): put(fx,ts[mk-1]+i*.05,tom(.06,f(m),'sq',1)*.14)
put(fx,BUILD+.1,varredura(.3,1400,200,.15))                       # "SOLO DO TETO!"
put(fx,FIMB,varredura(.6,300,2000,.1))
put(fx,RES+0.6,kick(1.0)); put(fx,RES+0.6,ruido(.5,8)*.35)        # rank S
for i in range(8): put(fx,RES+0.3+i*0.11,tom(.05,f(84+i%3*3),'sq',1)*.07)   # contagem
put(fx,CTA,varredura(.25,1500,300,.12)); put(fx,CTA+0.6,kick(1.0)); put(fx,CTA+0.6,ruido(.35,10)*.4)   # carimbo
out=base+fx; fim=int((D-1.0)*SR); out[fim:]*=np.linspace(1,0,N-fim)
out=out/np.max(np.abs(out))*.9
with wave.open(saida,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes())
print('ok',saida)
