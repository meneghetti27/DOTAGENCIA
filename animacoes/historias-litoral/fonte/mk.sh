cd /tmp/claude-0/s/428869421817/scratchpad/hist/arvoredo && python3 - <<'PY'
acab=open('acab.js').read();part=open('part.js').read();corpo=open('roteiro_corpo.js').read()
head="// ===== A ILHA PROIBIDA (Arvoredo): roteiro (40 s) =====\nconst V=(x,y,z)=>new THREE.Vector3(x,y,z);\nconst cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{const k=cl((x-a)/(b-a));return k*k*(3-2*k)},lerp=(a,b,k)=>a+(b-a)*k,ease=x=>x<.5?2*x*x:1-(-2*x+2)**2/2;\n"
open('roteiro.js','w').write(head+acab+corpo.replace('<<PART>>',part))
casa=open('texturas_casa.js').read()
open('praia.js','w').write(open('praia_base.js').read()+casa+open('praia_ilha.js').read()+open('praia_ilha2.js').read()+open('praia_fundo.js').read())
PY
cd .. && cd .. && python3 build.py arvoredo /home/user/arvoredo && cp hist/arvoredo/gente.js /home/user/arvoredo/
