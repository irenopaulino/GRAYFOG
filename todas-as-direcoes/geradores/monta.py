import re,json,base64,glob,os
s=open('velho/v24/jogo.js').read();s=s[:s.index('// ---------- mundo')]
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
s=re.sub(r"let VW=640;const .*?;\n","let VW=640;const VH=240;\n",s,count=1)
r("{arrasta:true,analogico:true,oito:true}","{arrasta:true,analogico:true}");r("for(const k of['arrasta','analogico','oito']){","for(const k of['arrasta','analogico']){")
i=s.index("$('op-oito').onclick");s=s[:i]+s[s.index("function menu(v)"):];r2=s
s=open('velho/v24/jogo.js').read();a=s.index("$('op-oito').onclick");b=s.index("function menu(v)");s=s[:a]+s[b:];s=s[:s.index('// ---------- mundo')]
s=re.sub(r"let VW=640;const .*?;\n","let VW=640;const VH=240;\n",s,count=1);r("{arrasta:true,analogico:true,oito:true}","{arrasta:true,analogico:true}");r("for(const k of['arrasta','analogico','oito']){","for(const k of['arrasta','analogico']){");s=s.replace('cabana-opcoes','cabana-dir-opcoes')
r("P1.atk=.14});\n" if s.count("P1.atk=.14});\n")==1 else "estado==='joga')P1.atk=.14","P1.atk=.14});\n" if s.count("P1.atk=.14});\n")==1 else "estado==='joga')P1.atk=.14")
s=s.replace('/r.height*360','/r.height*VH');s+=open('g3/motor.js').read();open('g3/jogo.js','w').write(s)
H=open('/home/user/pixelart/jogo-8dir/index.html').read();H=H[:H.index("<script>const PONTOS=")]
def h(p,b):
    global H
    H,k=re.subn(p,lambda m:b,H,flags=re.S);assert k==1,(k,p)
h(r"<title>.*?</title>","<title>A cabana, todas as direções</title>");h(r'(?<=claude:search" content=").*?(?=")',"Teste jogável em pixel art realista, em português, com câmera inclinada e perspectiva de verdade. Um detetive anda, corre, esquiva, usa faca e mira com laser em qualquer direção contra ondas de zumbis numa clareira na mata. Teclado e mouse ou toque.")
h(r'<button id="op-oito">.*?</button>',"");h(r'<p id="texto">.*?</p><div id="teclas">.*?</div>','<p id="texto">Teste dos zumbis em todas as direções. Aguente as ondas.</p><div id="teclas"><b>WASD ou setas</b><span>andar</span><b>Shift</b><span>correr</span><b>Botão direito ou I</b><span>segurar para mirar com o mouse</span><b>Clique ou J</b><span>faca; atirar, se estiver mirando</span><b>R</b><span>recarregar</span><b>Espaço</b><span>esquivar; na hora do bote, deixa tudo lento</span></div>')
A=','.join("%s:'data:image/png;base64,%s'"%(os.path.basename(f)[:-4],base64.b64encode(open(f,'rb').read()).decode()) for f in sorted(glob.glob('g3/img/*.png')) if 'pinho' not in f)
H=H.replace("</style>","*{-webkit-tap-highlight-color:transparent}</style>",1);H+="<script>const META="+open('g3/img/meta.json').read().replace(' ','')+",OB="+open('g3/img/ob.json').read()+",MATO="+open('g3/mato.json').read()+",ARQ={"+A+"};\n"+s+"</script></body></html>"
os.makedirs('/home/user/pixelart/direcoes',exist_ok=True);open('/home/user/pixelart/direcoes/index.html','w').write(H);print(len(H)//1024,'KB')
