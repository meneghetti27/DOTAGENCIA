"""Trilha 8-bit e efeitos, tudo sintetizado aqui (sem direito autoral de ninguém)."""
import numpy as np
SR=44100
def nota(m): return 440*2**((m-69)/12)
def quad(f,d,duty=.5,v=1,dec=6):
    t=np.arange(int(d*SR))/SR; e=np.exp(-t*dec)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.01); return np.where((t*f)%1<duty,1.,-1.)*e*v
def tri(f,d,v=1): t=np.arange(int(d*SR))/SR; e=np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02); return (2*np.abs(2*((t*f)%1)-1)-1)*e*v
def ruido(d,v=1,dec=60,s=1): t=np.arange(int(d*SR))/SR; return np.random.default_rng(s).uniform(-1,1,len(t))*np.exp(-t*dec)*v
def bota(a,x,t):
    i=int(t*SR); n=min(len(x),len(a)-i)
    if n>0 and i>=0: a[i:i+n]+=x[:n]
def baixa(x,n): return np.convolve(x,np.ones(n)/n,'same')
CLIMA=dict(festa=(138,[(60,0),(67,0),(69,1),(65,0)],1),liso=(112,[(60,0),(65,0),(62,1),(67,0)],1),misterio=(92,[(57,1),(53,0),(60,0),(52,1)],0),triste=(100,[(57,1),(65,0),(60,0),(55,0)],1),bola=(126,[(60,0),(65,0),(67,0),(60,0)],1))
def trilha(clima,dur):
    bpm,ac,bat=CLIMA[clima]; b=60/bpm; a=np.zeros(int(dur*SR)+SR); r=np.random.default_rng(7); n=0; t=0
    while t<dur:
        k=n//16%4; r0,men=ac[k]; esc=[0,3 if men else 4,7,12]; p=n%16
        if p%2==0 or clima!='misterio': bota(a,quad(nota(r0+12+esc[[0,2,1,3,2,1,3,2][p%8]]),b/4*.95,.25,.16,9),t)
        if p%4==0: bota(a,tri(nota(r0-12+(7 if p==12 else 0)),b*.8,.42),t)
        if n//64%2 and p in (0,3,6,8,11,14): bota(a,quad(nota(r0+24+esc[(p*3+k)%4]),b/2.2,.5,.12,5),t)
        if bat:
            if p%8==0: x=np.arange(int(.12*SR))/SR; bota(a,np.sin(2*np.pi*(150*x*np.exp(-x*9)))*np.exp(-x*26)*.6,t)
            if p%8==4: bota(a,ruido(.1,.22,38),t)
            if p%2==0: bota(a,ruido(.03,.08,160,3),t)
        n+=1; t+=b/4
    return baixa(a[:int(dur*SR)],3)
def pulo(): return np.concatenate([quad(520,.05,.5,.5,8),quad(780,.09,.5,.5,14)])
def troca():
    t=np.arange(int(.24*SR))/SR; x=np.random.default_rng(2).uniform(-1,1,len(t)); return baixa(x,9)*np.sin(np.pi*t/.24)**2*1.1
def moeda(): return np.concatenate([quad(988,.07,.5,.5,4),quad(1319,.3,.5,.5,9)])
def radio(x):
    f=np.fft.rfft(x); k=np.fft.rfftfreq(len(x),1/SR); f[(k<420)|(k>2900)]=0; y=np.fft.irfft(f,len(x)); y=np.tanh(y/max(1e-6,np.abs(y).max())*2.6)*.6; return y+np.random.default_rng(1).normal(0,.012,len(x))
