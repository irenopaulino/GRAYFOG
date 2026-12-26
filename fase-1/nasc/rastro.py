# descobre quais arquivos o jogo e a pintura dos comodos realmente abrem
import sys,os,runpy
V=set();R=os.path.realpath('..')
def h(e,a):
    if e=='open' and isinstance(a[0],(str,bytes)):
        p=os.path.realpath(os.fsdecode(a[0]))
        if p.startswith(R) and os.path.isfile(p) and '__pycache__' not in p:V.add(p)
sys.addaudithook(h);sys.path.insert(0,'.')
alvo=sys.argv[1]
if alvo=='pagina':runpy.run_path('pagina45.py',run_name='__main__')
else:
    q=alvo;s=open('sala43.py' if q.startswith('sala') else 'comodo43.py').read()
    if q.startswith('sala'):s=s[:s.index("if __name__=='__main__'")]
    import numpy as np
    G={'__name__':'x'};exec(compile(s,'x','exec'),G);G['B4']=np.full((318,705),.5)
    G['monta'](0.) if q.startswith('sala') else G['monta'](q)
open(f'rastro_{alvo}.txt','w').write('\n'.join(sorted(V)))
M={os.path.realpath(m.__file__) for m in list(sys.modules.values()) if getattr(m,'__file__',None)};M={m for m in M if m.startswith(R) and m.endswith('.py')}
open(f'rastro_{alvo}.txt','a').write('\n'+'\n'.join(sorted(M)))
