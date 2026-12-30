# Trilha sonora sintetizada da Ilha do Arvoredo (40 s): mar calmo à noite, vento, motor de popa, ondas no costão,
# zumbido do farol, mergulho, mundo abafado embaixo d'água com canto de baleia, gaivotas e mar no amanhecer.
import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf, sys
SR=44100; D=40.0; N=int(SR*D); t=np.arange(N)/SR; rng=np.random.default_rng(1883)
def bp(x,lo,hi,o=2): return sg.sosfilt(sg.butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sg.sosfilt(sg.butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sg.sosfilt(sg.butter(o,f,'high',fs=SR,output='sos'),x)
def env(a,b,fi=.3,fo=.3):
    e=np.zeros(N);i0,i1=int(a*SR),int(b*SR);e[i0:i1]=1
    k=int(fi*SR); e[i0:i0+k]*=np.linspace(0,1,k)
    k=int(fo*SR); e[max(0,i1-k):i1]*=np.linspace(1,0,min(k,i1))
    return e
def sm(x,s=.25): k=int(s*SR); return np.convolve(x,np.ones(k)/k,'same')
agua=sm(env(25.4,35.6,.02,.02),.05)          # embaixo d'água
manha=sm(env(35.6,40,.02,.02),.05)
fora=1-agua
L=np.zeros(N); Rr=np.zeros(N)

# mar calmo: marulho grave + chiado das marolas, ondas no costão mais fortes perto das pedras (planos 1 e 4)
w=rng.standard_normal(N); mar=lp(w,420)*1.0+bp(w,600,3500)*.22
on=np.zeros(N)
for s in np.arange(0,40,3.1):
    s=max(0,s+rng.uniform(-.4,.4)); i=int(s*SR); n=min(int(2.8*SR),N-i)
    if n>0: on[i:i+n]+=np.sin(np.linspace(0,np.pi,n))**2*rng.uniform(.5,1)
perto=sm(env(5.2,10.2,.4,.4)+env(20.2,25.4,.4,.4),.3)
mar*=(.3+on*(.6+perto*.8))*fora*(1-.35*manha)
L+=mar*.2; Rr+=np.roll(mar,900)*.2
# estouro das ondas nas pedras
for s in (6.3,8.4,21.0,22.7,24.3):
    i=int(s*SR); n=int(1.6*SR); x=np.arange(n)/SR; b=(lp(rng.standard_normal(n),900)*.8+bp(rng.standard_normal(n),1500,6000)*.3)*np.exp(-x*2.4)*(1-np.exp(-x*40))
    L[i:i+n]+=b*.35; Rr[i:i+n]+=np.roll(b,600)*.3

# vento noturno
w=rng.standard_normal(N); vento=np.zeros(N)
for c0,sp in((300,.11),(520,.19)):
    c=c0*(1+.3*np.sin(2*np.pi*sp*t+c0))
    for a in range(0,N,SR//4):
        b=min(N,a+SR//4); f=float(c[a]); vento[a:b]+=bp(w[max(0,a-2000):b],f*.85,f*1.15,1)[-(b-a):]*.5
alto=sm(env(10.2,20.2,.3,.3),.3)   # no platô do farol venta mais
vento=lp(vento,1400)*(.5+.4*np.sin(2*np.pi*.06*t))*fora*(.6+alto*.8)*(1-.5*manha)
L+=vento*.3; Rr+=np.roll(vento,1500)*.3

# motor de popa (planos 0 e 1): pulsos graves que desaceleram até a marcha lenta
mot=sm(env(0,10.4,.05,1.2),.2)+sm(env(20.2,25.4,.4,.4),.2)*.45
fr=np.where(t<10,30-12*np.clip(t/10,0,1),16)
ph=np.cumsum(fr)/SR
puls=np.maximum(0,np.sin(2*np.pi*ph))**6
motor=bp(puls*(1+.3*rng.standard_normal(N)),60,900)*.5+bp(sg.sawtooth(2*np.pi*ph*4),90,500)*.05
L+=motor*mot*.35; Rr+=motor*mot*.32

# farol: zumbido elétrico baixo e o sopro do facho passando (a cada ~3 s)
hum=(np.sin(2*np.pi*60*t)*.5+np.sin(2*np.pi*120*t)*.3+np.sin(2*np.pi*180*t)*.1)
fp=sm(env(10.2,20.2,.3,.3),.3)
L+=lp(hum,300)*fp*.05; Rr+=lp(hum,300)*fp*.05
for s in np.arange(1.2,36,2.99):
    i=int(s*SR); n=int(1.1*SR); x=np.arange(n)/SR; sw=bp(rng.standard_normal(n),400,2400)*np.sin(np.pi*x/x[-1])**3*.18
    k=fora[i]*(1-manha[i])*(.5+fp[i]*.8); L[i:i+n]+=sw*k; Rr[i:i+n]+=np.roll(sw,400)*k

# janela batendo no vento (casas vazias, plano 3)
for s in (16.4,17.9,19.3):
    i=int(s*SR); n=int(.35*SR); x=np.arange(n)/SR; k=bp(rng.standard_normal(n),200,2500)*np.exp(-x*30)+np.sin(2*np.pi*140*x)*np.exp(-x*25)*.5
    L[i:i+n]+=k*.25; Rr[i:i+n]+=k*.15

# drone de mistério (ré menor, com 2ª menor no meio)
dr=np.zeros(N)
for fq,a in((73.4,.5),(110,.3),(146.8,.15),(155.6,.08)):
    dr+=np.sin(2*np.pi*fq*t+np.sin(2*np.pi*.09*t)*2)*a
dr=lp(dr,500)*(.35+.65*sm(env(4,25.4,4,.1),.5))*fora*(1-manha)
L+=dr*.2; Rr+=dr*.2
# pulsação grave quando a lanterna revela as gravuras
i=int(20.4*SR); n=int(5*SR); x=np.arange(n)/SR; bat=np.sin(2*np.pi*48*x)*(np.maximum(0,np.sin(2*np.pi*.9*x))**8)*.6
L[i:i+n]+=bat*.35; Rr[i:i+n]+=bat*.35

# mergulho (25,4): tchibum + bolhas subindo
i=int(25.35*SR); n=int(2.2*SR); x=np.arange(n)/SR
spl=(bp(rng.standard_normal(n),300,7000)*np.exp(-x*7)+lp(rng.standard_normal(n),300)*np.exp(-x*3))*.8
bol=np.zeros(n)
for k in range(60):
    j=int(rng.uniform(0,1.8)*SR); m=int(.05*SR)
    if j+m<n: f=rng.uniform(500,1600); xx=np.arange(m)/SR; bol[j:j+m]+=np.sin(2*np.pi*f*xx*(1+xx*12))*np.exp(-xx*60)*rng.uniform(.2,.6)
L[i:i+n]+=spl+bol*.5; Rr[i:i+n]+=spl+np.roll(bol,300)*.5
# embaixo d'água: ronco abafado, estalos de camarão, o "vidro" da termoclina
w=rng.standard_normal(N); sub=lp(w,180)*1.4+lp(np.roll(w,7777),60)*1.2
est=np.zeros(N); idx=rng.integers(0,N,6000); est[idx]=rng.uniform(.1,.6,len(idx)); est=hp(est,3000)*.4
L+=(sub*.25+est*.12)*agua; Rr+=(np.roll(sub,500)*.25+np.roll(est,211)*.12)*agua
# canto da baleia: gemidos longos subindo e descendo (baleia-franca: chamadas graves "upcall")
for s,d,f0,f1 in ((27.4,2.4,90,210),(30.4,1.8,140,95),(32.2,2.6,70,180),(34.6,1.2,160,240)):
    i=int(s*SR); n=int(d*SR); x=np.arange(n)/SR; f=f0+(f1-f0)*(x/d)**1.3+6*np.sin(2*np.pi*5*x)
    c=np.sin(2*np.pi*np.cumsum(f)/SR)+.35*np.sin(2*np.pi*np.cumsum(f*2.01)/SR)+.12*np.sin(2*np.pi*np.cumsum(f*3.02)/SR)
    c=lp(c,900)*np.sin(np.pi*x/d)**1.5*.5
    # eco da água
    e=np.zeros(n+int(.9*SR)); e[:n]+=c
    for dl,g in ((.21,.45),(.47,.3),(.83,.18)): k=int(dl*SR); e[k:k+n]+=c*g
    m=min(len(e),N-i); L[i:i+m]+=e[:m]*.55; Rr[i:i+m]+=np.roll(e,700)[:m]*.55
# pad sereno embaixo d'água (lá maior suspenso)
pad=sum(np.sin(2*np.pi*f*t+np.sin(2*np.pi*.2*t+f))*a for f,a in ((220,.3),(277.2,.2),(329.6,.2),(493.9,.08)))
L+=lp(pad,1200)*agua*.07; Rr+=lp(pad,1200)*agua*.07

# amanhecer: gaivotas, mar aberto mais claro, acorde que resolve
for s in (36.0,36.9,37.4,38.6,39.1):
    i=int(s*SR); n=int(.55*SR); x=np.arange(n)/SR; f=2300-1400*(x/x[-1])+300*np.sin(2*np.pi*14*x)
    g=np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/x[-1])**2*(.5+.5*np.sin(2*np.pi*22*x))
    g=bp(g+bp(rng.standard_normal(n),2000,5000)*.15,900,5000)*.28
    pan=rng.uniform(.3,1); L[i:i+n]+=g*pan; Rr[i:i+n]+=g*(1.3-pan)
ac=sum(np.sin(2*np.pi*f*t)*a for f,a in ((146.8,.3),(220,.25),(293.7,.2),(370,.15),(440,.1)))
L+=lp(ac,1500)*sm(env(35.6,40,1.2,1.2),.3)*.12; Rr+=lp(ac,1500)*sm(env(35.6,40,1.2,1.2),.3)*.12
w=rng.standard_normal(N); L+=bp(w,300,2500)*manha*.04; Rr+=bp(np.roll(w,999),300,2500)*manha*.04

fade=np.minimum(1,t/1.0)*np.minimum(1,(D-t)/1.5)
st=np.stack([L*fade,Rr*fade],1); st=np.tanh(st*1.3); st/=np.max(np.abs(st))*1.12
wf.write(sys.argv[1],SR,(st*32767).astype(np.int16)); print('ok')
