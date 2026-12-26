import numpy as np,sys
q=sys.argv[1];s=open('sala43.py' if q=='sala' else 'comodo43.py').read()
if q=='sala':s=s[:s.index("if __name__=='__main__'")]
G={'__name__':'x'};exec(compile(s,'x','exec'),G);G['B4']=np.full((318,705),.5);a=(G['monta'](0.) if q=='sala' else G['monta'](q))[0];print(q,a.shape,round(float(a.mean()),4))
