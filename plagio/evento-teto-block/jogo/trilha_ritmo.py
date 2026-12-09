"""Trilha + efeitos da versão ritmo, sincronizados com as notas do jogo.
python3 trilha_ritmo.py notas.json saida.wav [musica offset_s bpm]
  musica   = áudio da música do Teto (ex.: CULPA DO FUSO, gravado da tela pelo dono; não fica no repositório)
  offset_s = segundo da música que cai em N0 (tempo forte), ex.: 0.777
  bpm      = andamento da música (172.08)
Sem música: chiptune. Com música: menu chiptune + contagem 3-2-1-GO, a música do Teto entra em N0 junto com as notas,
continua mais baixa no resultado/CTA, e os efeitos (batidas percussivas, marcos de combo, BLOCADO, carimbo) ficam por cima."""
import numpy as np, wave, json, sys, subprocess
SR=44100; D=28.0; N=int(SR*D); rng=np.random.default_rng(3)
notas=json.load(open(sys.argv[1])); saida=sys.argv[2]; musica=sys.argv[3] if len(sys.argv)>3 else None
OFF=float(sys.argv[4]) if len(sys.argv)>4 else 0.0
BPM=float(sys.argv[5]) if len(sys.argv)>5 else 172.08
BT=60/BPM; M0=3.2; N0=M0+8*BT; G0=N0-4*BT; B=lambda x:G0+x*BT
BUILD,SOLO0,SOLO1,FIMB=B(24),B(28),B(36),B(36); RES=FIMB+0.3; CTA=21.0
base=np.zeros(N); fx=np.zeros(N)
f=lambda m:440*2**((m-69)/12)
def put(buf,t0,sig):
    a=int(round(t0*SR)); n=min(len(sig),N-a)
    if n>0 and a>=0: buf[a:a+n]+=sig[:n]
def tom(dur,freq,kind='sq',dec=3,att=.004):
    n=int(dur*SR); t=np.arange(n)/SR; ph=(t*freq)%1
    w={'sq':np.where(ph<.5,1,-1)*.5,'pl':np.where(ph<.25,1,-1)*.5,'tri':(np.abs(ph*4-2)-1),'saw':(ph*2-1)*.5,'sin':np.sin(2*np.pi*ph)}[kind]
    return w*np.minimum(1,t/att)*np.exp(-t*dec/max(dur,1e-3))
def ruido(dur,dec): n=int(dur*SR); t=np.arange(n)/SR; return rng.uniform(-1,1,n)*np.exp(-t*dec)
def agudo(sig): return np.diff(sig,prepend=0)          # passa-alta simples
def kick(v=.7): n=int(.2*SR); t=np.arange(n)/SR; fr=48+140*np.exp(-t*38); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*16)*v
def riser(dur,v=.3): n=int(dur*SR); t=np.arange(n)/SR; return rng.uniform(-1,1,n)*(t/dur)**2*v
def varredura(dur,f0,f1,v=.2): n=int(dur*SR); t=np.arange(n)/SR; fr=f0+(f1-f0)*t/dur; return np.sign(np.sin(2*np.pi*np.cumsum(fr)/SR))*v*np.exp(-t*2)
def env(t0,t1,v0,v1):                                   # rampa de volume para a música
    a,b=int(t0*SR),int(t1*SR); g=np.ones(N); g[:a]=v0; g[a:b]=np.linspace(v0,v1,max(0,b-a)); g[b:]=v1; return g
# ---------- MENU (antes da contagem) ----------
for i,m in enumerate([78,73]): put(base,0.15+i*.12,tom(.1,f(m),'sq',2)*.28)
for tt,m in ((0.9,81),(1.5,83),(2.0,81)): put(base,tt,tom(.07,f(m),'sq',1)*.3)        # cursor andando
put(base,2.2,tom(.3,f(85),'sq',1)*.36); put(base,2.32,tom(.3,f(90),'sq',1)*.3)          # confirma
put(base,2.3,riser(M0-2.3,.28))
if musica:
    raw=subprocess.run(['ffmpeg','-v','error','-i',musica,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    full=np.frombuffer(raw,'<i2').astype(float)/32768; full=full/np.max(np.abs(full))*.85
    # a gravação só tem ~16 s com batida: 5 compassos de 8 tempos a partir de OFF e depois loop dos 2 últimos (troca no tempo forte)
    def trecho(a,b):
        x=full[int(round(a*SR)):int(round(b*SR))].copy(); k=int(.008*SR); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k); return x
    C=8*BT; partes=[trecho(OFF,OFF+5*C)]; laco=trecho(OFF+3*C,OFF+5*C)
    while sum(map(len,partes))<(D-N0)*SR: partes.append(laco)
    s=np.concatenate(partes)
    mus=np.zeros(N); a=int(N0*SR); mus[a:a+len(s)]=s[:N-a]
    # resultado e CTA: a música continua, mais baixa, para os efeitos aparecerem
    mus*=env(RES,RES+0.25,1,.5)*env(CTA,CTA+0.2,1,1.15)
    base+=mus
    # fecha a contagem com um prato invertido entrando na música
    put(base,N0-0.5,riser(.5,.25))
else:
    PROG=[(42,[66,69,73,78]),(38,[62,66,69,74]),(45,[64,69,73,76]),(40,[64,68,71,76])]
    k=0
    while True:
        t=B(4+k/2); k+=1
        if t>=RES+0.05: break
        q=k-1; root=PROG[(q//16)%4][0]; star=SOLO0<=t<SOLO1; build=BUILD<=t<SOLO0
        if build:
            if q%2==0: put(base,t,ruido(.05,60)*(.1+.3*(t-BUILD)/(SOLO0-BUILD)))
            continue
        if q%8==0 or q%8==5: put(base,t,kick(.75))
        if q%8==4: put(base,t,ruido(.16,20)*.32)
        put(base,t,ruido(.02,170)*(.05 if q%2 else .08))
        put(base,t,tom(BT/2*.9,f(root-12+(12 if q%4==2 else 0)),'tri',2)*.42)
        if star: put(base,t,tom(BT/2*.6,f(root+24+[0,7,12,7][q%4]),'sq',3)*.05)
    put(base,BUILD,riser(SOLO0-BUILD,.35))
    for tt in (SOLO0,FIMB): put(base,tt,ruido(1.4,3)*.4); put(base,tt,kick(.9))
# ---------- EFEITOS (sempre) ----------
for k,m in enumerate([78,78,78,90]): put(fx,M0+k*2*BT,tom(.1 if k<3 else .3,f(m),'sq',1.5)*.4); put(fx,M0+k*2*BT,kick(.5))   # 3 2 1 GO
put(fx,M0-0.15,varredura(.18,300,1500,.25))
for n in notas:                                           # batida de acerto: percussiva (não briga com o tom da música)
    t=n['t']
    put(fx,t,agudo(ruido(.03,140))*.16)
    put(fx,t,tom(.025,2600 if not n.get('st') else 3400,'sin',4)*.05)
    if n.get('st'): put(fx,t+.01,agudo(ruido(.08,40))*.07)  # brilho das notas estrela
ts=[n['t'] for n in notas]
for mk in (10,25,50,75,100,125):                          # marcos de combo (arpejo em fá# menor, tom da música)
    if mk<=len(ts):
        for i,m in enumerate([78,81,85,90]): put(fx,ts[mk-1]+i*.045,tom(.07,f(m),'sq',1)*.09)
put(fx,BUILD+.1,varredura(.3,1400,200,.13))               # "SOLO DO TETO!"
put(fx,BUILD,riser(SOLO0-BUILD,.18))
put(fx,SOLO0,ruido(1.0,4)*.22); put(fx,SOLO0,kick(.6))    # entrada do solo
put(fx,FIMB,varredura(.6,300,2000,.08)); put(fx,FIMB,ruido(1.2,3)*.25); put(fx,FIMB,kick(.7))   # FULL COMBO
for i in range(8): put(fx,RES+0.3+i*0.11,tom(.04,f(90+i%3*3),'sq',1)*.06)   # contagem dos números
put(fx,RES+0.6,kick(1.0)); put(fx,RES+0.6,ruido(.5,8)*.35)                  # BLOCADO
put(fx,CTA,varredura(.25,1500,300,.12)); put(fx,CTA+0.6,kick(1.0)); put(fx,CTA+0.6,ruido(.35,10)*.4)   # carimbo SYMPLA
out=base+fx; fim=int((D-1.5)*SR); out[fim:]*=np.linspace(1,0,N-fim)
out=np.tanh(out*1.25)/np.tanh(1.25)                       # limitador suave: a música fica na frente
out=out/np.max(np.abs(out))*.95
with wave.open(saida,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes())
print('ok',saida)
