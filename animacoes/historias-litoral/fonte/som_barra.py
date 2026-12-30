# Trilha sonora sintetizada de "A maré da Barra" (60 s): canal à noite, ponte rangendo, dia nublado com gaivotas,
# o grito do olheiro, arrastão com peixe batendo, drone que cresce, passos da procissão, mergulho, a coisa no fundo,
# fuga pela ponte e o amanhecer com o acorde final.
import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf, sys
SR=44100; D=60.0; N=int(SR*D); t=np.arange(N)/SR; rng=np.random.default_rng(1936)
def bp(x,lo,hi,o=2): return sg.sosfilt(sg.butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sg.sosfilt(sg.butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sg.sosfilt(sg.butter(o,f,'high',fs=SR,output='sos'),x)
def env(a,b,fi=.3,fo=.3):
    e=np.zeros(N);i0,i1=int(a*SR),min(N,int(b*SR));e[i0:i1]=1
    k=int(fi*SR); e[i0:i0+k]*=np.linspace(0,1,k)
    k=int(fo*SR); e[max(0,i1-k):i1]*=np.linspace(1,0,min(k,i1))
    return e
from scipy.ndimage import uniform_filter1d
def sm(x,s=.25): return uniform_filter1d(x,int(s*SR),mode='nearest')
def put(sig,s,g=1,pan=.5):
    i=int(s*SR); n=min(len(sig),N-i)
    if n>0: L[i:i+n]+=sig[:n]*g*(1-pan)*2*.7; R[i:i+n]+=sig[:n]*g*pan*2*.7
L=np.zeros(N); R=np.zeros(N)
agua=sm(env(33,44,.02,.02),.05); fora=1-agua
noite=sm(env(0,5.5,.01,.02)+env(22,33,.02,.02)+env(44,50,.02,.02),.05)
dia=sm(env(5.5,22,.02,.02),.05); aman=sm(env(50,60,.02,.02),.05)
# mar: no canal à noite só o marulho baixo; de dia ondas na praia; manhã mais aberto
w=rng.standard_normal(N); mar=lp(w,380)+bp(w,600,3000)*.2
on=np.zeros(N)
for s in np.arange(0,60,3.4):
    s=max(0,s+rng.uniform(-.5,.5)); i=int(s*SR); n=min(int(3*SR),N-i)
    if n>0: on[i:i+n]+=np.sin(np.linspace(0,np.pi,n))**2*rng.uniform(.5,1)
mar*=(.25+on*(.25*noite+.9*dia+.6*aman))*fora
L+=mar*.2; R+=np.roll(mar,800)*.2
# vento de inverno (dia)
w=rng.standard_normal(N); ven=bp(w,250,1600)*(.6+.4*np.sin(2*np.pi*.11*t)+.3*np.sin(2*np.pi*.27*t+1))
L+=ven*(dia*.06+aman*.03+noite*.02); R+=np.roll(ven,1500)*(dia*.06+aman*.03+noite*.02)
# grilos à noite
cr=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>.3)*(np.sin(2*np.pi*.9*t)>-.2)
L+=bp(cr,3800,4800)*noite*.012*(1-sm(env(24.5,33,.5,.2),.3)); R+=np.roll(bp(cr,3800,4800),3000)*noite*.01
# drone grave que cresce a história toda
dr=sum(np.sin(2*np.pi*f*t+p)*a for f,a,p in ((41.2,.5,0),(55,.35,1),(61.7,.22,2),(82.4,.15,3)))
cresce=np.clip((t-14)/30,0,1)**1.5
L+=lp(dr,300)*(.04+.14*cresce)*(1-aman*.7); R+=lp(np.roll(dr,500),300)*(.04+.14*cresce)*(1-aman*.7)
# ponte pênsil rangendo + passos nas tábuas (plano 0 calmo, plano 8 correndo)
def rangido(n):
    x=np.arange(n)/SR; f=180+90*np.sin(2*np.pi*1.3*x)+rng.uniform(-30,30)
    s=sg.sawtooth(2*np.pi*np.cumsum(f)/SR)*(1+.5*rng.standard_normal(n)); return bp(s,300,1800)*np.sin(np.pi*x/x[-1])**2
for s in (1.2,3.6,45.0,46.6,48.1): put(rangido(int(rng.uniform(.6,1.0)*SR)),s,.05,rng.uniform(.3,.7))
def passo(tab=True,g=1):
    n=int(.12*SR); x=np.arange(n)/SR; b=rng.standard_normal(n)*np.exp(-x*60)
    return (bp(b,90,900)*1.2+bp(b,1500,4000)*.3 if tab else bp(b,200,2500))*g
for s in np.arange(.3,5.4,.52): put(passo(),s,.18,.45)
for s in np.arange(44.2,50,.27): put(passo(),s+rng.uniform(-.02,.02),.3,.5)
# respiração ofegante na fuga
for s in np.arange(44.4,50,.62):
    n=int(.35*SR); x=np.arange(n)/SR; put(bp(rng.standard_normal(n),500,2600)*np.sin(np.pi*x/x[-1])**2,s,.08,.5)
# gaivotas de dia e de manhã
def gaivota(n):
    x=np.arange(n)/SR; f=2200-1300*(x/x[-1])+260*np.sin(2*np.pi*13*x)
    g=np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/x[-1])**2*(.5+.5*np.sin(2*np.pi*21*x))
    return bp(g,900,5000)
for s in (6.0,9.6,12.1,15.4,51.0,52.0,56.5,58.2): put(gaivota(int(.5*SR)),s,.12,rng.uniform(.25,.75))
# o grito do olheiro "Tainha!" (voz sintetizada por formantes, duas sílabas e eco no morro)
def grito():
    n=int(1.25*SR); x=np.arange(n)/SR
    f0=np.where(x<.35,260+60*x/.35,np.where(x<.5,330-40*(x-.35)/.15,300-90*np.clip((x-.5)/.75,0,1)))
    f0=f0*(1+.012*np.sin(2*np.pi*5.5*x))
    src=sg.sawtooth(2*np.pi*np.cumsum(f0)/SR)+.15*rng.standard_normal(n)
    a1=np.clip(x/.05,0,1)*(x<.32); a2=np.clip((x-.4)/.04,0,1)*np.exp(-np.clip(x-.9,0,9)*5)*(x>.4)
    sil1=bp(src,650,1150,3)+bp(src,1100,1500,2)*.5   # "tai"
    sil2=bp(src,700,1300,3)+bp(src,2200,2900,2)*.35 # "nha"
    ch=bp(rng.standard_normal(n),3000,6500)*np.exp(-x*60)*.8  # "t"
    return (sil1*a1+sil2*a2+ch)*.9
gr=grito(); put(gr,7.4,.5,.4); put(lp(gr,2000),7.9,.15,.7); put(lp(gr,1500),8.5,.06,.3)
# arrastão: corda rangendo, peixe batendo na água (muitos respingos curtos)
for s in np.arange(11.0,16.5,.025):
    if rng.random()<.45:
        n=int(.06*SR); x=np.arange(n)/SR; put(bp(rng.standard_normal(n),1200,7000)*np.exp(-x*70),s,.06+.06*(s-11)/5.5,rng.uniform(.2,.8))
for s in (11.6,13.2,14.7): put(rangido(int(.8*SR)),s,.04,.6)
# estalo seco quando os velhos viram a cabeça juntos (19.4) e quando a procissão aparece (24.8)
def sting(f=55,dur=2.5):
    n=int(dur*SR); x=np.arange(n)/SR
    b=lp(rng.standard_normal(n),180)*np.exp(-x*3)*3+np.sin(2*np.pi*f*x*(1-.15*x/dur))*np.exp(-x*1.4)
    hi=sum(np.sin(2*np.pi*fr*x) for fr in (1244,1318,1396))*np.exp(-x*1.2)*.08
    return b+hi
put(sting(),19.35,.45,.5); put(sting(49,3),24.75,.45,.5); put(sting(41,3),52.9,.5,.5)
# passos da procissão (muitos, na areia) e o splash de cada um entrando na água
for s in np.arange(24.8,33,.19): put(passo(False),s+rng.uniform(-.05,.05),.12,rng.uniform(.3,.7))
for i in range(12):
    s=27.6+i*.42+2.9; n=int(.7*SR); x=np.arange(n)/SR
    put((lp(rng.standard_normal(n),1200)*np.exp(-x*6)+bp(rng.standard_normal(n),2000,6000)*np.exp(-x*12)*.3),s,.12,rng.uniform(.3,.7))
# mergulho de corte (33)
n=int(1.6*SR); x=np.arange(n)/SR; put(lp(rng.standard_normal(n),900)*np.exp(-x*2.5)*(1-np.exp(-x*30)),32.9,.35,.5)
# embaixo d'água: abafado, bolhas, batimento
w=rng.standard_normal(N); L+=lp(w,220)*agua*.35; R+=lp(np.roll(w,700),220)*agua*.35
for s in np.arange(33.2,44,.11):
    if rng.random()<.5:
        n=int(.05*SR); x=np.arange(n)/SR; fb=rng.uniform(300,900)*(1+x*14)
        put(np.sin(2*np.pi*np.cumsum(fb)/SR)*np.exp(-x*80),s,.05,rng.uniform(.2,.8))
for s in np.arange(36,44,.85):
    for d,g in ((0,1),(.18,.6)):
        n=int(.25*SR); x=np.arange(n)/SR; put(np.sin(2*np.pi*48*x)*np.exp(-x*18),s+d,.35*g*(.5+(s-36)/16),.5)
# o olho abre: rugido grave + coro dissonante
n=int(5*SR); x=np.arange(n)/SR
rug=lp(rng.standard_normal(n),140)*(np.clip(x/1.2,0,1))*np.exp(-np.clip(x-2.5,0,9)*.9)*4+np.sin(2*np.pi*(30+6*np.sin(2*np.pi*.7*x))*x)*np.clip(x/1.5,0,1)*.8
put(rug,39.5,.4,.5)
coro=sum(np.sin(2*np.pi*f*t+np.sin(2*np.pi*(5+i)*t)*.4) for i,f in enumerate((220,233.1,277.2,311.1,330)))
L+=lp(coro,1800)*sm(env(39.6,44,1.5,.3),.2)*.05; R+=lp(np.roll(coro,1200),1800)*sm(env(39.6,44,1.5,.3),.2)*.05
# olhos na água: sussurros (plano 8)
w=rng.standard_normal(N); sus=bp(w,1500,5000)*(.5+.5*np.sin(2*np.pi*3.1*t))*(.5+.5*np.sin(2*np.pi*.7*t))
L+=sus*sm(env(47.3,50,.6,.3),.2)*.05; R+=np.roll(sus,2300)*sm(env(47.3,50,.6,.3),.2)*.05
# guelras abrindo (53): estalo molhado
for s in (53.1,53.45,53.8):
    n=int(.3*SR); x=np.arange(n)/SR; put(bp(rng.standard_normal(n),300,2500)*np.exp(-x*14)*(1+np.sin(2*np.pi*35*x)),s,.25,.5)
# fim: acorde menor e batida do título (57)
ac=sum(np.sin(2*np.pi*f*t)*a for f,a in ((55,.4),(110,.3),(130.8,.25),(164.8,.2),(196,.1)))
L+=lp(ac,1200)*sm(env(55.5,60,1.2,1.2),.3)*.18; R+=lp(ac,1200)*sm(env(55.5,60,1.2,1.2),.3)*.18
put(sting(36,3),57.0,.6,.5)
fade=np.minimum(1,t/.8)*np.minimum(1,(D-t)/1.5)
st=np.stack([L*fade,R*fade],1); st=np.tanh(st*1.4); st/=np.max(np.abs(st))*1.12
wf.write(sys.argv[1],SR,(st*32767).astype(np.int16)); print('ok')
