cd /tmp/claude-0/s/428869421817/scratchpad/hist/barra && python3 - <<'PY'
acab=open('acab.js').read();part=open('part.js').read();corpo=open('roteiro_corpo.js').read()
head="// ===== A MARÉ DA BARRA (Barra da Lagoa): roteiro (60 s) =====\nconst V=(x,y,z)=>new THREE.Vector3(x,y,z);\nconst cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{const k=cl((x-a)/(b-a));return k*k*(3-2*k)},lerp=(a,b,k)=>a+(b-a)*k,ease=x=>x<.5?2*x*x:1-(-2*x+2)**2/2;\n"
open('roteiro.js','w').write(head+acab+corpo.replace('<<PART>>',part))
base=open('praia_base.js').read().replace('A ILHA PROIBIDA (Arvoredo, SC)','A MARÉ DA BARRA (Barra da Lagoa, Florianópolis)')
open('praia.js','w').write(base+open('texturas_casa.js').read()+open('barra_terra.js').read()+open('barra_vila.js').read()+open('barra_fundo.js').read())
PY
mkdir -p /home/user/barra && cd .. && cd .. && python3 build.py barra ${OUT:-/home/user/barra} && cp hist/barra/gente.js ${OUT:-/home/user/barra}/ && cp /home/user/arvoredo/hdri.js /home/user/arvoredo/carro.js ${OUT:-/home/user/barra}/
