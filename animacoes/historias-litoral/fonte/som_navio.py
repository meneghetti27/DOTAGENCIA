# Trilha sonora sintetizada do navio fantasma (40 s): chuva, vento, mar, trovões nos tempos dos raios,
# batida nas pedras, rangidos, drone sombrio e golpe no susto dos fantasmas.
import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf, sys
SR=44100; D=40.0; N=int(SR*D); t=np.arange(N)/SR; rng=np.random.default_rng(1879)
def bp(x,lo,hi,o=2): return sg.sosfilt(sg.butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sg.sosfilt(sg.butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sg.sosfilt(sg.butter(o,f,'high',fs=SR,output='sos'),x)
def env(a,b,fi=.3,fo=.3):
    e=np.zeros(N);i0,i1=int(a*SR),int(b*SR);e[i0:i1]=1
    k=int(fi*SR); e[i0:i0+k]*=np.linspace(0,1,k) if i0+k<=N else 1
    k=int(fo*SR); e[max(0,i1-k):i1]*=np.linspace(1,0,min(k,i1))
    return e
def sm(x,s=.25): k=int(s*SR); return np.convolve(x,np.ones(k)/k,'same')
dentro=sm(env(20.6,30.2,.05,.05),.12)          # cabine
fora=1-dentro
hoje=sm(env(34.6,40,.05,.05),.2)
L=np.zeros(N); Rr=np.zeros(N)

# chuva: estéreo, aberta fora, abafada no teto dentro
for ch,seed in((0,1),(1,2)):
    w=np.random.default_rng(seed).standard_normal(N)
    chuva=bp(w,900,9000)*.10*fora + lp(w,700)*.16*dentro
    gotas=np.zeros(N); idx=np.random.default_rng(seed+10).integers(0,N,9000); gotas[idx]=np.random.default_rng(seed+20).uniform(.2,1,len(idx))
    chuva+=hp(gotas,2500)*.25*fora
    (L if ch==0 else Rr)[:]+=chuva

# vento uivando: ruído com banda que passeia
w=rng.standard_normal(N); vento=np.zeros(N)
for c0,sp in((260,.13),(420,.21),(650,.08)):
    c=c0*(1+.35*np.sin(2*np.pi*sp*t+c0))
    for a in range(0,N,SR//4):
        b=min(N,a+SR//4); f=float(c[a]); vento[a:b]+=bp(w[max(0,a-2000):b],f*.85,f*1.15,1)[-(b-a):]*.5
vento=lp(vento,1500)*(.6+.4*np.sin(2*np.pi*.07*t))*(fora*.9+dentro*.35)*(1-.5*hoje)
L+=vento*.35; Rr+=np.roll(vento,1300)*.35

# mar: ondas quebrando (rugido grave com envelope a cada ~2,7 s)
w=rng.standard_normal(N); mar=lp(w,500)*1.0+bp(w,500,2500)*.25
on=np.zeros(N)
for k,s in enumerate(np.arange(0,40,2.7)):
    s=max(0,s+rng.uniform(-.3,.3)); i=int(s*SR); n=int(2.4*SR); n=min(n,N-i)
    if n>0: on[i:i+n]+=np.sin(np.linspace(0,np.pi,n))**2*rng.uniform(.6,1)
mar*=(.25+on)*(fora*1+dentro*.25); L+=mar*.18; Rr+=np.roll(mar,800)*.18

# trovões: estalo + rolamento grave, com atraso conforme a distância
RAIOS=[(.15,1.3),(2.75,1),(4.5,1.2),(7.2,.6),(14.62,1.2),(16.4,.6),(19.2,.5),(29.0,1.6),(36.3,.8)]
for tt,I in RAIOS:
    i=int((tt+.05)*SR); n=min(int(4.5*SR),N-i)
    if n<=0: continue
    x=np.arange(n)/SR; w=rng.standard_normal(n)
    estalo=hp(w,1200)*np.exp(-x*18)*.8
    rol=lp(np.cumsum(rng.standard_normal(n))*.02,160)*(1-np.exp(-x*6))*np.exp(-x*.9)*(1+.6*np.sin(2*np.pi*1.7*x)*np.sin(2*np.pi*.6*x))
    rol=rol/np.max(np.abs(rol)+1e-9)
    th=(estalo+rol*.9)*I*(1-.55*dentro[i])
    L[i:i+n]+=th*.55; Rr[i:i+n]+=np.roll(th,500)*.55

# batida nas pedras (14,62): pancada surda + madeira estalando + gemido do casco
i=int(14.62*SR); n=int(3.2*SR); x=np.arange(n)/SR
thud=np.sin(2*np.pi*48*x*(1-x*.15))*np.exp(-x*3.2)*1.2
crack=np.zeros(n)
for k in range(28):
    j=int(rng.uniform(0,.9)**2*SR); m=int(.03*SR); crack[j:j+m]+=hp(rng.standard_normal(m),900)*np.exp(-np.arange(m)/SR*120)*rng.uniform(.3,1)
f=95+25*np.sin(2*np.pi*.9*x); geme=sg.sawtooth(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*.8)*.18; geme=bp(geme,120,900)
batida=thud+crack*.9+geme
L[i:i+n]+=batida*.6; Rr[i:i+n]+=batida*.6

# rangidos de madeira (no navio e na cabine)
def range_(s,dur=.9,f0=180,amp=.12):
    i=int(s*SR); n=int(dur*SR); x=np.arange(n)/SR
    f=f0*(1+.25*np.sin(2*np.pi*(1.5/dur)*x))+rng.uniform(-20,20)
    puls=(sg.square(2*np.pi*np.cumsum(f*.12)/SR,.2)+1)/2
    r=bp(sg.sawtooth(2*np.pi*np.cumsum(f)/SR)*puls,250,2200)*np.sin(np.pi*x/dur)**1.5*amp
    L[i:i+n]+=r; Rr[i:i+n]+=r*.7
for s in (11.8,13.0,17.8,19.6,21.0,22.6,24.4,25.9,27.6,31.0,32.6):range_(s,rng.uniform(.6,1.3),rng.uniform(140,260))

# drone sombrio (lá, mi, si bemol) que cresce até os fantasmas e some no final
dr=np.zeros(N)
for fq,a in((55,.5),(82.4,.3),(116.5,.18),(110.2,.2)):
    dr+=np.sin(2*np.pi*fq*t+np.sin(2*np.pi*.11*t)*2)*a
dr=lp(dr,400)*(.25+.75*sm(env(9,30,6,.2),.5))*(1-.7*hoje)
sub=lp(rng.standard_normal(N),90)*3*sm(env(26,29,2.5,.05),.2)   # tensão antes do susto
L+=dr*.22+sub*.12; Rr+=dr*.22+sub*.12

# susto dos fantasmas (28,95): silêncio de 0,3 s antes, golpe de cluster + sopro reverso
gap=1-.85*sm(env(28.6,28.95,.05,.02),.03)
L*=gap; Rr*=gap
i=int(28.95*SR); n=int(2.6*SR); x=np.arange(n)/SR
cl=sum(np.sin(2*np.pi*f*x)*.2 for f in (220,233,311,329,466))+hp(rng.standard_normal(n),2000)*.2*np.exp(-x*6)
stg=cl*np.exp(-x*1.4)*(1-np.exp(-x*60))
L[i:i+n]+=stg*.6; Rr[i:i+n]+=stg*.6
i=int(27.5*SR); n=int(1.45*SR); x=np.arange(n)/SR
L[i:i+n]+=bp(rng.standard_normal(n),300,3000)*(x/x[-1])**3*.25; Rr[i:i+n]+=bp(rng.standard_normal(n),300,3000)*(x/x[-1])**3*.25

# fade de entrada/saída e normalização
fade=np.minimum(1,t/1.2)*np.minimum(1,(D-t)/1.5)
st=np.stack([L*fade,Rr*fade],1); st=np.tanh(st*1.3); st/=np.max(np.abs(st))*1.12
wf.write(sys.argv[1],SR,(st*32767).astype(np.int16)); print('ok')
