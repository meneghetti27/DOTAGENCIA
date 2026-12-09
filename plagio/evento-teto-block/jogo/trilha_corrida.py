"""Trilha da v4 "CORRIDA PRO AFTER" (edição DJ SZIGO).
python3 trilha_corrida.py saida.wav salseiro.wav [queda_s bpm]
A gravação de "Salseiro" (DJ SZIGO e outros; fora do repositório) toca desde o título; o grave (queda_s=4.632) cai na largada (N0).
Depois de 23,09 s da gravação repete os 2 últimos compassos. Efeitos: motor, bipes da largada, ultrapassagens, nitro, freada, torcida, buzina."""
import numpy as np, wave, sys, subprocess
SR=44100; D=28.0; N=int(SR*D); rng=np.random.default_rng(5)
saida, musica = sys.argv[1], sys.argv[2]
OFF=float(sys.argv[3]) if len(sys.argv)>3 else 4.632
BPM=float(sys.argv[4]) if len(sys.argv)>4 else 130.02
BT=60/BPM; N0=OFF; B=lambda x:N0+x*BT
BRK0,NITRO,NITRO1,CHEG,RESR,FIN=B(14),B(16),B(24),B(28),B(32),B(36)
RIV=[B(3),B(6.5),B(10),B(13),B(18.5),B(21.5)]
FALAS=[N0+0.15,B(1.7),B(4.6),B(8.6),BRK0-0.15,NITRO,B(24.3),CHEG+0.25]
f=lambda m:440*2**((m-69)/12)
mus=np.zeros(N); fx=np.zeros(N)
def put(buf,t0,sig):
    a=int(round(t0*SR)); n=min(len(sig),N-a)
    if n>0 and a>=0: buf[a:a+n]+=sig[:n]
def tom(dur,freq,kind='sq',dec=3,att=.004):
    n=int(dur*SR); t=np.arange(n)/SR; ph=(t*freq)%1
    w={'sq':np.where(ph<.5,1,-1)*.5,'saw':(ph*2-1)*.5,'sin':np.sin(2*np.pi*ph)}[kind]
    return w*np.minimum(1,t/att)*np.exp(-t*dec/max(dur,1e-3))
def ruido(dur,dec): n=int(dur*SR); t=np.arange(n)/SR; return rng.uniform(-1,1,n)*np.exp(-t*dec)
def agudo(x): return np.diff(x,prepend=0)
def grave(x,a=0.04):
    y=np.zeros_like(x); acc=0.0
    for i in range(len(x)): acc+=a*(x[i]-acc); y[i]=acc
    return y
def kick(v=.7): n=int(.2*SR); t=np.arange(n)/SR; fr=48+140*np.exp(-t*38); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*16)*v
def riser(dur,v=.3): n=int(dur*SR); t=np.arange(n)/SR; return rng.uniform(-1,1,n)*(t/dur)**2*v
def whoosh(dur,v=.3):
    n=int(dur*SR); t=np.arange(n)/SR; e=np.sin(np.pi*t/dur)**2; return agudo(ruido(dur,0))*e*v
def env(t0,t1,v0,v1):
    a,b=int(t0*SR),int(t1*SR); g=np.ones(N); g[:a]=v0; g[a:b]=np.linspace(v0,v1,max(0,b-a)); g[b:]=v1; return g
# ---------- música ----------
raw=subprocess.run(['ffmpeg','-v','error','-i',musica,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
full=np.frombuffer(raw,'<i2').astype(float)/32768; full=full/np.max(np.abs(full))*.85
def trecho(a,b):
    x=full[int(round(a*SR)):int(round(b*SR))].copy(); k=int(.008*SR); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k); return x
C=4*BT; partes=[trecho(0,OFF+10*C)]; laco=trecho(OFF+8*C,OFF+10*C)
while sum(map(len,partes))<N: partes.append(laco)
s=np.concatenate(partes)[:N]; mus[:len(s)]=s
mus*=env(CHEG+1.2,CHEG+1.6,1,.62)*env(FIN,FIN+0.2,1,1.25)
# ---------- motor (segue a velocidade do jogo) ----------
def vel(t):
    if t<N0: return 0
    if t<N0+1.2: return 60*(1-(1-(t-N0)/1.2)**3)
    if t<BRK0: return 60
    if t<NITRO: return 60-8*min(1,(t-BRK0)/0.3)
    if t<NITRO1: return 52+43*(1-(1-min(1,(t-NITRO)/0.35))**3)
    if t<CHEG: return 95-20*min(1,(t-NITRO1)/0.5)
    return 75*(1-min(1,(t-CHEG)/1.3))**3
tt=np.arange(N)/SR; vv=np.array([vel(x) for x in tt[::441]]); vv=np.repeat(vv,441)[:N]
rev=np.zeros(N)
for k in range(4):                                   # acelerando na contagem
    a=int((N0-(4-k)*BT)*SR); n=int(.35*SR); rev[a:a+n]+=np.sin(np.linspace(0,np.pi,n))*25
fr=32+vv*1.1+rev; fr[tt<1.2]=0; ph=np.cumsum(fr)/SR
mot=(np.where((ph%1)<.5,1,-1)*.5+((ph*2)%1-.5)*.6)
mot=grave(mot,0.06)*np.where(tt<1.2,0,1)*np.where(tt>CHEG+1.5,np.maximum(0,1-(tt-CHEG-1.5)/0.5),1)
fx+=mot*np.where(tt<N0,0.22,0.12)
# ---------- efeitos ----------
put(fx,0.12,tom(.08,f(84),'sq',1)*.25); put(fx,0.24,tom(.2,f(91),'sq',1)*.25)        # título
for i,tb in enumerate((1.45,1.62)): put(fx,tb,tom(.14,f(58),'sq',2)*.35+tom(.14,f(65),'sq',2)*.25)   # buzina fom-fom
for k in range(1,4): put(fx,N0-(4-k)*BT,tom(.16,440,'sq',1.5)*.35)                  # bipes da largada
put(fx,N0,tom(.45,880,'sq',1.2)*.38)
put(fx,N0,agudo(ruido(.6,5))*.35); put(fx,N0,kick(.8))                              # arrancada
for to in RIV: put(fx,to-0.25,whoosh(.45,.55))                                      # ultrapassagens
for tb in FALAS: put(fx,tb,tom(.04,f(96),'sq',1)*.12); put(fx,tb+.06,tom(.04,f(100),'sq',1)*.12)   # rádio da copiloto
put(fx,BRK0,riser(NITRO-BRK0,.35))
put(fx,NITRO,kick(1.0)); put(fx,NITRO,whoosh(.9,.7)); put(fx,NITRO,ruido(1.0,4)*.25)  # nitro
put(fx,CHEG-0.05,agudo(ruido(1.0,2.5))*.3)                                           # freada / drift
put(fx,CHEG+0.2,grave(ruido(1.8,1.2),0.15)*1.4)                                      # torcida
for i,tb in enumerate((CHEG+0.4,CHEG+0.58)): put(fx,tb,tom(.15,f(58),'sq',2)*.32+tom(.15,f(65),'sq',2)*.22)
for i in range(6): put(fx,CHEG+1.3+i*0.15,tom(.04,f(88+i%3*3),'sq',1)*.08)          # linhas do resultado
put(fx,RESR,kick(1.0)); put(fx,RESR,ruido(.5,8)*.35)                                 # BLOCADO
put(fx,FIN,whoosh(.4,.45)); put(fx,FIN+0.5,kick(1.0)); put(fx,FIN+0.5,ruido(.35,10)*.4)   # tela final / SYMPLA
out=mus+fx; fim=int((D-1.5)*SR); out[fim:]*=np.linspace(1,0,N-fim)
out=np.tanh(out*1.25)/np.tanh(1.25); out=out/np.max(np.abs(out))*.95
with wave.open(saida,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes())
print('ok',saida)
