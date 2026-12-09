"""10 versões animadas do flyer na moldura Plágio (ffmpeg)."""
import subprocess, pathlib, sys
D=pathlib.Path(__file__).parent; F=str(D/'flyer.jpg'); O=D/'versoes'; T=pathlib.Path(sys.argv[1]); T.mkdir(exist_ok=True)
FPS=30
P=dict(full=(0.5,0.5),titulo=(0.5,0.14),rosto=(0.5,0.45),esq=(0.22,0.42),dir=(0.78,0.47),data=(0.3,0.86),end=(0.74,0.84),bx=(0.5,0.93))
def seg(name,z0,z1,a,b,dur,ease='lin',extra=''):
    n=int(dur*FPS); (x0,y0),(x1,y1)=P[a],P[b]
    p=f"(on/{n})" if ease=='lin' else f"(1-pow(1-on/{n},3))" if ease=='out' else f"(pow(on/{n},3))"
    z=f"({z0}+({z1}-{z0})*{p})"; cx=f"({x0}+({x1}-{x0})*{p})"; cy=f"({y0}+({y1}-{y0})*{p})"
    x=f"max(0,min(iw-iw/zoom,iw*{cx}-iw/zoom/2))"; y=f"max(0,min(ih-ih/zoom,ih*{cy}-ih/zoom/2))"
    out=T/f"{name}.mp4"
    vf=f"scale=2544:-2,zoompan=z='{z}':x='{x}':y='{y}':d={n}:s=636x796:fps={FPS}"+(','+extra if extra else '')+",format=yuv420p"
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i',F,'-vf',vf,'-frames:v',str(n),'-c:v','libx264','-crf','16',str(out)],check=True)
    return out
def montar(nome,segs,pos=''):
    lst=T/f"{nome}.txt"; lst.write_text(''.join(f"file '{s}'\n" for s in segs))
    win=T/f"{nome}-win.mp4"
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(lst),'-c','copy',str(win)],check=True)
    fc=f"color=white:s=1080x1350:r={FPS}[bg];[0:v]{pos+',' if pos else ''}noise=alls=10:allf=t[w];[bg][w]overlay=222:277:shortest=1,format=yuv420p"
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(win),'-filter_complex',fc,'-c:v','libx264','-crf','18','-movflags','+faststart',str(O/f"{nome}.mp4")],check=True)
V={}
# 01 cortes secos: cada parte do flyer em close, 1 por batida, e abre inteiro
V['01-cortes-secos']=([seg('a1',2.2,2.4,'titulo','titulo',.8),seg('a2',2.6,2.8,'rosto','rosto',.8),seg('a3',2.4,2.6,'esq','esq',.8),seg('a4',2.4,2.6,'dir','dir',.8),
  seg('a5',2.4,2.6,'data','data',.8),seg('a6',2.4,2.6,'end','end',.8),seg('a7',1.04,1.0,'full','full',4.2)],'')
# 02 zoom soco no rosto e volta
V['02-zoom-soco']=([seg('b1',1,1,'full','full',1.5),seg('b2',1,3,'full','rosto',.5,'in'),seg('b3',3,3.1,'rosto','rosto',1.5),seg('b4',3.1,1,'rosto','full',.6,'out'),seg('b5',1,1.05,'full','full',5.9)],'')
# 03 passeio de cima a baixo
V['03-passeio']=([seg('c1',1.8,1.8,'titulo','rosto',3),seg('c2',1.8,1.8,'rosto','data',3),seg('c3',1.8,1,'data','full',1.5,'out'),seg('c4',1,1.03,'full','full',2.5)],'')
# 04 revelação: começa no olho e abre
V['04-revelacao']=([seg('d1',4,1,'rosto','full',4,'out'),seg('d2',1,1.04,'full','full',6)],'')
# 05 tremor de câmera + flash
V['05-tremor']=([seg('e1',1.08,1.08,'full','full',10)],"crop=600:750:18+14*sin(t*37)+8*sin(t*71):23+12*cos(t*41)+8*sin(t*63),scale=636:796,eq=brightness='if(lt(mod(t,1),0.06),0.35,0)':eval=frame")
# 06 batida: zoom pulsando no ritmo (120 bpm)
V['06-pulso']=([seg('f1',1,1,'full','full',10)],"scale='636*(1+0.06*exp(-mod(t,0.5)*10))':-2:eval=frame,crop=636:796")
# 07 glitch RGB
V['07-glitch']=([seg('g1',1,1.06,'full','full',10)],"split[ga][gb];[gb]rgbashift=rh=18:bh=-18:gv=6[gg];[ga][gg]overlay=enable='lt(mod(t,1.3),0.18)'")
# 08 stop motion (8 quadros/s, cortes tremidos)
V['08-stop-motion']=([seg('h1',1.12,1.2,'full','full',10)],"crop=610:764:'13+9*sin(floor(t*8)*2.1)':'16+9*cos(floor(t*8)*1.7)',scale=636:796")
# 09 slides: título, line-up, data com zoom suave
V['09-slides']=([seg('i1',2,2.2,'titulo','titulo',1.6),seg('i2',2,2.2,'esq','dir',1.6),seg('i3',2,2.2,'rosto','rosto',1.6),seg('i4',2,2.2,'data','end',1.6),seg('i5',1.06,1,'full','full',3.6)],'')
# 10 zoom contínuo profundo + piscadas de preto
V['10-mergulho']=([seg('j1',1,2.5,'full','rosto',6,'in'),seg('j2',1,1,'full','full',4)],"eq=brightness='if(between(t,5.9,6.05),-1,0)':eval=frame")
for nome,(segs,pos) in V.items():
    if len(sys.argv)>2 and nome not in sys.argv[2:]: continue
    if nome=='05-tremor' or nome=='06-pulso' or nome=='07-glitch' or nome=='08-stop-motion' or nome=='10-mergulho':
        montar(nome,segs,pos)
    else: montar(nome,segs)
    print(nome)
