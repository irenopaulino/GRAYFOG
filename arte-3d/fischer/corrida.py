"""corrida de verdade: pé pisa perto do corpo, joelho dobra, e entre um passo e outro os dois pés saem do chão"""
import math,numpy as np
from passo import sola2,pts
AP=.41 # parte do ciclo com o pé no chão
def curva(K,t):
    K=np.array(K,float);x,y=K[:,0],K[:,1];d=np.gradient(y,x);i=int(np.clip(np.searchsorted(x,t,'right')-1,0,len(x)-2));w=x[i+1]-x[i];u=(t-x[i])/w
    return (2*u**3-3*u*u+1)*y[i]+(u**3-2*u*u+u)*w*d[i]+(3*u*u-2*u**3)*y[i+1]+(u**3-u*u)*w*d[i+1]
class Corre:
    def __init__(s,corpo):
        s.m=sola2(corpo);s.x0=s.x(s.pe(-35,15,-12));s.x1=s.x(s.pe(30,13,48));s.S=(s.x0-s.x1)/AP
        s.a=s.apoio(0);s.b=s.apoio(1);s.H0,s.H1=-s.baixo(s.a),-s.baixo(s.b)
    pe=staticmethod(lambda h,k,m:(h,k,m-h-k))
    def x(s,p):return pts(s.m,*p)[1][1]
    def baixo(s,p):return min(q[0] for q in pts(s.m,*p))
    def apoio(s,u):
        k=curva([(0,15),(.2,27),(.42,34),(.7,25),(1,13)],u);m=curva([(0,-12),(.14,0),(.5,1),(.72,14),(1,48)],u);alvo=s.x0+(s.x1-s.x0)*u;a,b=-60,60.
        for _ in range(34):
            c=(a+b)/2
            if s.x(s.pe(c,k,m))>alvo:a=c
            else:b=c
        return s.pe((a+b)/2,k,m)
    def perna(s,q):
        if q<=AP:return s.apoio(q/AP)
        a,b=s.a,s.b;q=.34+(q-AP)*.66/(1-AP);A_=.34
        return tuple(curva(K,q) for K in([(A_,b[0]),(.42,28),(.54,4),(.66,-30),(.79,-60),(.91,-56),(1,a[0])],[(A_,b[1]),(.42,30),(.54,78),(.66,104),(.79,92),(.91,46),(1,a[1])],[(A_,b[2]),(.45,30),(.58,10),(.78,-2),(.92,-1),(1,a[2])]))
    def par(s,t): # L pisa em t=.25; devolve pernas e altura do quadril
        q=(t-.25)%1;r=(q+.5)%1;l,d=s.perna(q),s.perna(r);z=q%.5
        if z<=AP:H=-s.baixo(l if q<.5 else d)
        else:u=(z-AP)/(.5-AP);H=s.H1+(s.H0-s.H1)*u+.75*4*u*(1-u)
        return l,d,H
_m={}
def corre(corpo):
    k=repr(sorted(corpo.items()))
    if k not in _m:_m[k]=Corre(corpo)
    return _m[k]
def quadril(corpo):
    from passo import molde,rig
    V=molde(corpo);_,b,j,_w=rig();return float(V[j[b['upperleg01.L']['head']]].mean(0)[1])
