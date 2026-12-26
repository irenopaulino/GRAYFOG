import numpy as np,json
J=json.load(open('r15/som.json'));x=np.fromfile('r15/som.raw',np.int16)/32768;sr=J['sr'];M=J['M'];print('pico',round(J['pico'],2))
db=lambda v:float(round(20*np.log10(np.sqrt((v**2).mean())+1e-9),1));K=list(M)
for a,b in zip(K,K[1:]):
    v=x[int(M[a]*sr):int(M[b]*sr)];F=np.abs(np.fft.rfft(v))**2;f=np.fft.rfftfreq(len(v),1/sr);E=lambda l,h:int(round(100*F[(f>=l)&(f<h)].sum()/F.sum()));H=np.fft.irfft(np.fft.rfft(v)*(f>250),len(v))
    print(a,'rms',db(v),'so acima de 250Hz',db(H),'% <120',E(20,120),'120-500',E(120,500),'500-2k',E(500,2000),'>2k',E(2000,2e4),'por 3s',[db(v[i:i+3*sr]) for i in range(0,len(v)-sr,3*sr)])
v=x[int(3*sr):int(24*sr)];n=8192;S=[np.abs(np.fft.rfft(v[i:i+n]*np.hanning(n))) for i in range(0,len(v)-n,int(.625*sr))];f=np.fft.rfftfreq(n,1/sr);m=(f>250)&(f<1200);print('notas ouvidas',[ 'C C# D D# E F F# G G# A A# B'.split()[int(round(12*np.log2(f[m][s[m].argmax()]/440)+69))%12] for s in S])
