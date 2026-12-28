"""Monta qualquer reel: cada roteiro só define CENAS e chama rodar(CENAS)."""
import sys, subprocess
from ovni import *
_C=[]
def _prep(C): _C[:]=[(*c[:4],pal(c[4],c[1])) for c in C]
def quadro_de(T):
    t=T; i=0
    while i<len(_C)-1 and t>=_C[i][1]: t-=_C[i][1]; i+=1
    f,dur,a,b,p=_C[i]; im=f(t).convert('RGB'); titulo(im,a,b,t); legenda(im,p,t)
    if t>dur-TR and i<len(_C)-1: cortina(im,(t-dur+TR)/TR,[AM,VM,CI][i%3])
    elif t<TR and i: descortina(im,None,t/TR,[AM,VM,CI][(i-1)%3])
    return acaba(im)
def rodar(C):
    _prep(C); dur=sum(c[1] for c in C)
    if sys.argv[1]=='folha':
        q=float(sys.argv[2]); T=0; fs=[]
        for c in C: fs.append(quadro_de(T+c[1]*q)); T+=c[1]
        g=Image.new('RGB',(L*5,A*((len(fs)+4)//5))); [g.paste(Image.fromarray(x),(i%5*L,i//5*A)) for i,x in enumerate(fs)]; g.save(sys.argv[3])
    else:
        from multiprocessing import Pool
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {L}x{A} -r 30 -i - -vf scale=1080:1920:flags=neighbor -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -movflags +faststart {sys.argv[2]}'.split(),stdin=subprocess.PIPE)
        with Pool(4) as po:
            for q in po.imap(quadro_de,[n/30 for n in range(round(dur*30))],8): p.stdin.write(q.tobytes())
        p.stdin.close(); p.wait(); print(round(dur,1),'s')
