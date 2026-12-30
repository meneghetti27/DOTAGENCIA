"""Salva vozes/NOME.mp3 e NOME.json a partir do retorno do ElevenLabs guardado no histórico da sessão. Uso: python3 baixar_vozes.py historico.jsonl NOME=session_id ..."""
import sys,json,re,subprocess
alvo=dict(a.split('=')[::-1] for a in sys.argv[2:]); ok=set()
def acha(o):
    if isinstance(o,dict):
        for v in o.values(): yield from acha(v)
    elif isinstance(o,list):
        for v in o: yield from acha(v)
    elif isinstance(o,str) and '"words":[' in o and '"all_completed":true' in o:
        try: yield json.loads(o)
        except ValueError: pass
for l in open(sys.argv[1]):
    if 'all_completed' not in l: continue
    for d in acha(json.loads(l)):
        n=alvo.get(d.get('session_id'))
        if not n or n in ok: continue
        m=d['media'][0]; w=[]; dentro=False
        for x in m['words']:
            t=x['text']
            if t.startswith('['): dentro=True
            if not dentro: w.append([t,x['start'],x['end']])
            if t.endswith(']'): dentro=False
        subprocess.run(['curl','-sSf','-m','60','-o',f'vozes/{n}.mp3',m['master_url']],check=True); json.dump(w,open(f'vozes/{n}.json','w'),ensure_ascii=False); ok.add(n); print(n,len(w),w[0][0],m['duration_secs'])
print('faltam',set(alvo.values())-ok)
