import re,sys,json
H='/tmp/claude-0/s/428869421817/scratchpad/hist/'+sys.argv[1]+'/';OUT=sys.argv[2];m=json.load(open(H+'meta.json'))
s=open('/home/user/fusca/index.html').read()
def R(a,b,cnt=1):
    global s
    assert a in s, 'FALTA '+a[:90]; s=s.replace(a,b,cnt)
R("<title>Fusca no centrinho do Rosa</title>","<title>"+m["title"]+"</title>")
s=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="'+m['desc']+'">',s)
R("#load{position:fixed;inset:0;display:grid;place-items:center;font-size:18px}","""#load{position:fixed;inset:0;display:grid;place-items:center;font-size:18px}
#leg{position:fixed;z-index:5;left:50%;bottom:13%;transform:translateX(-50%);width:min(88vw,760px);text-align:center;font:800 clamp(20px,3.4vmax,40px)/1.18 'Baloo 2',system-ui,sans-serif;color:#fff;
 -webkit-text-stroke:6px #07060c;paint-order:stroke fill;text-shadow:0 4px 18px #000a;opacity:0;transition:opacity .35s;pointer-events:none}
#leg b{color:#a6ff5e}
#fim{position:fixed;z-index:5;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding-top:12vh!important;gap:6px;opacity:0;transition:opacity .6s;pointer-events:none;text-align:center;padding:0 6vw}
#fim h2{margin:0;font:400 clamp(46px,9vmin,110px)/.95 Creepster,'Baloo 2',cursive;color:#a6ff5e;-webkit-text-stroke:3px #0a0612;paint-order:stroke fill;text-shadow:0 0 28px #6bff3a88,0 6px 0 #0a0612;transform:rotate(-3deg)}
#fim p{margin:0;font:800 clamp(16px,2.6vmin,26px)/1.2 'Baloo 2',sans-serif;color:#fff;-webkit-text-stroke:4px #07060c;paint-order:stroke fill}
#fim small{font:600 clamp(12px,1.8vmin,17px) 'Baloo 2',sans-serif;color:#d8ffc0;-webkit-text-stroke:3px #07060c;paint-order:stroke fill;opacity:.9}
#fade{position:fixed;inset:0;background:#000;opacity:0;pointer-events:none}
#rep{position:fixed;right:16px;top:16px;background:#a6ff5e;color:#0b1206}
.cap #rep{display:none}
#ui{display:none}""")
R('<div id="ui"><div><h1>Centrinho do Rosa</h1><small>Imbituba · SC</small></div><button id="rep">Ver de novo</button></div>',
 '<link rel="preconnect" href="https://fonts.gstatic.com"><link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&family=Creepster&display=swap" rel="stylesheet">\n<div id="leg"></div><div id="fim"><h2>'+m['h2']+'</h2><p>'+m['p']+'</p><small>'+m['small']+'</small></div><div id="fade"></div><button id="rep">Ver de novo</button>\n<script>{let a=20251031>>>0;Math.random=()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}</script>')
R("document.body.prepend(r.domElement);document.getElementById('load').remove();","document.body.prepend(r.domElement);document.getElementById('load').remove();\nconst CAP=/[?&]cap/.test(location.search);if(CAP)document.body.classList.add('cap');")
R("const cam=new THREE.PerspectiveCamera(40,W()/H(),0.1,300);","const cam=new THREE.PerspectiveCamera(40,W()/H(),0.1,480);")
a=s.index("// céu cartoon: lua grande e nuvens chapadas");b=s.index("// morro ao fundo + estrelas")
s=s[:a]+open('/tmp/claude-0/s/428869421817/scratchpad/ceu.js').read()+s[b:]
R("const morro=add(new THREE.SphereGeometry(60,32,16,0,Math.PI*2,0,Math.PI/2),M(0x0c1810),0,-28,-150);morro.scale.set(2,1,1);",
  "for(const [x,z,rr,sy] of[[-95,-230,60,.7],[105,-215,62,.6],[-60,-300,40,.8]]){const m=add(new THREE.SphereGeometry(rr,32,16,0,Math.PI*2,0,Math.PI/2),M(0x15301c),x,-2,z);m.scale.y=sy}")
R("est.setAttribute('position',new THREE.Float32BufferAttribute(pts,3));S.add(new THREE.Points(est,new THREE.PointsMaterial({color:0xffffff,size:.5})));",
  "est.setAttribute('position',new THREE.Float32BufferAttribute(pts,3));const estM=new THREE.PointsMaterial({color:0xffffff,size:.5,transparent:true});S.add(new THREE.Points(est,estM));")
R("for(let i=0;i<600;i++)pts.push(rnd(-200,200),rnd(30,120),rnd(-220,-80));","for(let i=0;i<900;i++)pts.push(rnd(-300,300),rnd(25,160),rnd(-380,-120));")
R("const postes=[];","const postes=[],plP=[],conP=[];")
R(" cone(2.6,6.5,0xff9a3c,.45).position.set(x-s*1.6,6.45,z);"," {const c=cone(2.6,6.5,0xff9a3c,.45);c.position.set(x-s*1.6,6.45,z);conP.push(c)}")
R(" const pl=new THREE.PointLight(0xff9a3c,2.2,22,1.6);pl.position.set(x-s*1.6,6.2,z);S.add(pl);}"," const pl=new THREE.PointLight(0xff9a3c,2.2,22,1.6);pl.position.set(x-s*1.6,6.2,z);S.add(pl);plP.push(pl);}")
R("for(const sx of[-1,1]){const c=cone(1.6,11,0xfff0c8,.5,corpo);const c2=cone(.6,9,0xffffff,.35,corpo);",
  "const farC={'-1':[],'1':[]};for(const sx of[-1,1]){const c=cone(1.6,11,0xfff0c8,.5,corpo);const c2=cone(.6,9,0xffffff,.35,corpo);farC[sx].push(c,c2);")
R("for(const sx of[-1,1]){const sp=new THREE.SpotLight(0xfff1cc,6,30,.45,.5,1.2);","const farS={};for(const sx of[-1,1]){const sp=new THREE.SpotLight(0xfff1cc,6,30,.45,.5,1.2);farS[sx]=sp;")
R("particulas(9000,","const garoa=particulas(9000,")
R("particulas(700,","const vaga=particulas(700,")
R("particulas(1500,","const resp=particulas(1500,")
R("// ESTILO CARTOON NA CENA TODA",open(''+H+'praia.js').read()+"// ESTILO CARTOON NA CENA TODA")
a=s.index("// animação");b=s.index("addEventListener('resize'")
import os
EXTRA=open(H+'estudio.js').read() if os.path.exists(H+'estudio.js') else ''
s=s[:a]+open(''+H+'roteiro.js').read()+"\n"+EXTRA+"\n"+s[b:]
R("document.getElementById('rep').addEventListener('click',()=>{t0=performance.now();temAnt=false});","document.getElementById('rep').addEventListener('click',()=>{T0=performance.now();ultimo=null;temAnt=false});")
s=s.replace('#a6ff5e',m['cor']).replace('#6bff3a88',m['cor']+'88');s=s.replace("'YXZ');}}","'YXZ');}return g}",1)
if os.path.exists(H+'head.html'):
    k=s.index('<script src="carro.js"')
    s=s[:k]+open(H+'head.html').read()+s[k:]
open(OUT+'/index.html','w').write(s)
print('ok')
