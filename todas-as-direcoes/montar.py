"""Junta codigo/ e imagens/ em um arquivo só: index.html. Uso: python3 montar.py"""
import base64,os,re
P=os.path.dirname(os.path.abspath(__file__));L=lambda n:open(os.path.join(P,n),encoding='utf-8').read()
js=L('codigo/dados.js')+L('codigo/jogo.js').replace('/*CASO*/',L('codigo/caso.js')+'\n'+L('codigo/rua.js'))
js=re.sub(r"'imagens/(\w+)\.png'",lambda m:"'data:image/png;base64,"+base64.b64encode(open(os.path.join(P,'imagens',m[1]+'.png'),'rb').read()).decode()+"'",js)
open(os.path.join(P,'index.html'),'w',encoding='utf-8').write(L('codigo/pagina.html').replace('/*JOGO*/',js))
print('index.html pronto')
