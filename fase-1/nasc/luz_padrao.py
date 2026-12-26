# PADRAO DE LUZ DO GRAYFOG. Um comodo novo so informa onde estao as fontes; as formas saem daqui.
import numpy as np
H,W=318,705;yy,xx=np.mgrid[0:H,0:W].astype(float)
RETOS=('chao','parede','lado','tapete','lareira','soleira','viga')
def claridade(a_,M,D,x0,nivel=None):
    """luz fria no chao (janela, alcapao ou porta em x0): plana perto da fonte, tabua a tabua para a frente, e some no escuro numa curva so"""
    if nivel is None:nivel=float(np.percentile(a_[M],80))
    fil=np.zeros((H,W))
    for k in np.unique(D[M]):m=M&(D==k);fil[m]=np.median(yy[m])
    d=np.hypot((xx-x0)/212.,(yy-225)/90.)
    return np.where(M,nivel*(1-.38*np.clip((fil-196)/110.,0,1))*2.**(-3.8*np.clip((d-1)/.85,0,1)),a_)
def tapete(a_,M,x0,nivel=.034):
    """tapete: um tom so, escurecendo de leve longe da fonte"""
    return np.where(M,nivel*2.**(-1.2*np.clip((np.abs(xx-x0)-140)/200.,0,1)),a_)
def sombra(a_,M,x0,x1,y0,y1):
    """movel solto no chao: sombra deitada para o mesmo lado da luz da janela"""
    u=xx-(yy-y0)*.75;return np.where(M&(yy>y0)&(yy<y1)&(u>x0)&(u<x1),a_*.30,a_)
def lampada(eh,pont,x,y,fx,fy,raio=1.,movel=()):
    """cor quente: redonda em volta da lampada na parede, poca oval no chao embaixo; o movel que segura a lampada fica de uma cor so"""
    mv=eh(*movel) if movel else 0
    d=np.where(eh('chao','tapete'),np.hypot((xx-fx)/(124.*raio),(yy-fy)/(43.*raio)),np.hypot((xx-x)/((98.+110*mv)*raio),(yy-y)/((88.+60*mv)*raio)))
    v=np.clip((1.08-d)/.85,0,1);return np.where(eh(*RETOS,*movel),pont(v*4)/4,np.round(v*4)/4)
