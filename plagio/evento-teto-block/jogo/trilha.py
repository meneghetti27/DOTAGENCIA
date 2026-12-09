"""Trilha chiptune original por versão: python3 trilha.py luta|plataforma|ritmo saida.wav"""
import numpy as np, wave, sys
estilo, saida = sys.argv[1], sys.argv[2]
SR=44100; D=20.0; N=int(SR*D); out=np.zeros(N); rng=np.random.default_rng(7)
f=lambda m:440*2**((m-69)/12)
def note(t0,dur,freq,kind,vol,dec=3):
    a=int(t0*SR); n=min(int(dur*SR),N-a)
    if n<=0 or a<0: return
    t=np.arange(n)/SR; ph=(t*freq)%1
    w={'sq':np.where(ph<.5,1,-1)*.5,'pl':np.where(ph<.25,1,-1)*.5,'tri':(np.abs(ph*4-2)-1),'saw':(ph*2-1)*.5}[kind]
    out[a:a+n]+=w*np.minimum(1,t/0.004)*np.exp(-t*dec/dur)*vol
def noise(t0,dur,vol,dec=30):
    a=int(t0*SR); n=min(int(dur*SR),N-a)
    if n<=0: return
    t=np.arange(n)/SR; out[a:a+n]+=rng.uniform(-1,1,n)*np.exp(-t*dec)*vol
def kick(t0,vol=.6):
    a=int(t0*SR); n=min(int(.18*SR),N-a)
    if n<=0: return
    t=np.arange(n)/SR; fr=50+120*np.exp(-t*40); out[a:a+n]+=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*18)*vol
def sweep(t0,up=False,vol=.2,dur=.3):
    a=int(t0*SR); n=min(int(dur*SR),N-a); t=np.arange(n)/SR
    fr=(200+1400*t/dur) if up else (1200*np.exp(-t*9)+120)
    out[a:a+n]+=np.sign(np.sin(2*np.pi*np.cumsum(fr)/SR))*np.exp(-t*6)*vol
def blips(t0,ms,vol=.15,step=.09):
    for i,mm in enumerate(ms): note(t0+i*step,step*.9,f(mm),'sq',vol,1.5)
if estilo=='luta':
    BPM=128; beat=60/BPM; prog=[45,45,41,43]; inicio=1.6
    lead=[69,72,74,76,74,72,69,67, 69,72,74,79,77,76,74,72]
    blips(.2,[72,72,72],.12,.35); blips(1.15,[84,88,91,96],.18,.06)   # insert coin + crédito
    sfx=[(4.0,'up'),(8.55,'ok'),(9.0,'down'),(9.5,'hit'),(11.0,'up'),(11.8,'hit'),(15.4,'ok'),(15.6,'down'),(17.6,'up')]
elif estilo=='plataforma':
    BPM=140; beat=60/BPM; prog=[48,53,55,48]; inicio=0.4
    lead=[72,76,79,84,79,76,77,79, 72,76,79,81,79,77,76,74]
    sfx=[]
else:
    BPM=128; beat=60/BPM; prog=[45,48,43,50]; inicio=2.0
    lead=[76,0,76,79,0,81,79,76, 74,0,74,76,0,79,76,74]
    sfx=[]
extra=sys.argv[3:]   # tempos de sfx extra no formato tempo:tipo
for e in extra: tt,tp=e.split(':'); sfx.append((float(tt),tp))
bar=beat*4; nb=int(D/bar)+2
for k in range(nb):
    t=inicio+k*bar; r=prog[k%4]
    if t>=D: break
    for i in range(8): note(t+i*beat/2,beat/2*.85,f(r-12 if i%2==0 else r),'tri',.38)
    for i in range(4):
        kick(t+i*beat,.55 if estilo!='plataforma' else .35)
        if estilo=='ritmo': noise(t+i*beat+beat/2,.06,.12,60)
        if i%2==1: noise(t+i*beat,.14,.22,22)
        noise(t+i*beat+beat/4,.02,.04,150); noise(t+i*beat+3*beat/4,.02,.04,150)
    if k>=1:
        for i in range(8):
            mm=lead[(k%2)*8+i]
            if mm: note(t+i*beat/2,beat/2*.8,f(mm+(0 if r not in(41,43) else -2*(i%4==0))),'pl' if estilo!='ritmo' else 'sq',.11)
    for i in range(16): note(t+i*beat/4,beat/4*.6,f(r+24+[0,7,12,7][i%4]),'sq',.035)
for tt,tp in sfx:
    if tp=='up': sweep(tt,True,.18,.35)
    elif tp=='down': sweep(tt,False,.2,.3); noise(tt,.25,.25,14)
    elif tp=='hit': noise(tt,.4,.5,9); kick(tt,.8)
    elif tp=='ok': blips(tt,[79,84,88,91],.16,.05)
    elif tp=='coin': blips(tt,[88,95],.16,.06)
    elif tp=='jump': sweep(tt,True,.12,.15)
    elif tp=='perfect': blips(tt,[84,91],.1,.04)
out[int((D-1.2)*SR):]*=np.linspace(1,0,N-int((D-1.2)*SR))
out=out/np.max(np.abs(out))*.85
with wave.open(saida,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes())
print('ok',saida)
