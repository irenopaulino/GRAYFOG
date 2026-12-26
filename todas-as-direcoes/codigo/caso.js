// Coordenadas dos objetos no desenho de cada andar, em pixels.
Object.assign(ARQ,{fachada:'imagens/fora_fundo.png',sala:'imagens/terreo_fundo.png',
  quarto:'imagens/cima_fundo.png',porao:'imagens/baixo_fundo.png'});
// Cada divisória tem um vão no meio da faixa de piso. O eixo da parede
// acompanha a inclinação das tábuas no desenho original da cabana.
Object.assign(ARQ,{
  sala1:'imagens/terreo_div1.png',sala2:'imagens/terreo_div2.png',
  quarto1:'imagens/cima_div1.png',quarto2:'imagens/cima_div2.png',
  porao2:'imagens/baixo_div2.png',porta:'imagens/cima_folha.png',
  grade:'imagens/terreo_grade.png'
});
const paredes={
  sala:[[297,'sala1'],[507,'sala2']],
  quarto:[[297,'quarto1'],[507,'quarto2']],
  porao:[[213,'porao2']]
};
const eixoParede=(x,z)=>x+5+(213-z)*.35;
const trancada=id=>id==='quarto1'&&!pistas.has('aberta');
function andarNaCasa(dx,dz,passo){
  let x=cl(her.x+dx*passo,42,I[local].width-44);
  let z=cl(her.z+dz*passo*.65,148,201);
  for(const [base,id] of paredes[local]){
    const limite=eixoParede(base,z);
    if(trancada(id)){x=Math.max(343,x);continue}
    if(Math.abs(x-limite)>=10)continue;
    // Segurar esquerda ou direita conduz até a soleira, inclusive no toque.
    if(Math.abs(dx)>.18)z=ap(z,171,passo*.8);
    if(z<164||z>178){
      const anterior=eixoParede(base,her.z);
      if(Math.abs(her.x-anterior)<9.99)z=cl(z,164,178);
      else x=eixoParede(base,z)+(her.x<anterior?-10:10)
    }
  }
  her.x=x;her.z=z
}
function divisorias(x,y,frente){
  for(const [base,id] of paredes[local]){
    const distancia=her.x-eixoParede(base,her.z);
    const parede=I[id];
    // O trecho depois do vão fica atrás do detetive durante a travessia.
    const corte=cl(Math.round(eixoParede(base,her.z)-base)+1,0,parede.width);
    if(!frente){
      g.drawImage(parede,corte,0,parede.width-corte,parede.height,
        x+base+corte,y,parede.width-corte,parede.height);
      if(trancada(id))g.drawImage(I.porta,x+313,y+64)
    }else{
      g.save();
      g.globalAlpha=cl((Math.abs(distancia+8)-6)/24,.24,1);
      g.drawImage(parede,0,0,corte,parede.height,x+base,y,corte,parede.height);
      g.restore()
    }
  }
}
const locais={
  rua:[[246,254,'motel','Examinar o motel'],[535,259,'serraria','Ver a serraria'],[895,255,'cafe','Ler o aviso do café'],[1048,255,'trilha','Seguir para a cabana']],
  sala:[[220,99,'fogo','Lareira'],[179,204,'sair','Sair da cabana'],[356,117,'subir','Subir ao quarto'],[483,121,'descer','Descer ao porão'],[663,87,'radio','Rádio da cozinha']],
  quarto:[[744,81,'foto','Porta-retrato'],[452,122,'voltar','Voltar ao térreo'],[320,90,'porta','Escritório'],[188,44,'mural','Mural do xerife']],
  porao:[[76,110,'voltar','Voltar ao térreo'],[318,84,'papel','Bancada'],[486,110,'forno','Caldeira']]
};
const pistas=new Map();
let historia=false,local='',foco=null;
const portaX=1750,portaZ=564;
function objetivo(){
  if(local==='rua')return her.x>1015?'Estrada da cabana':'Grayfog · Posto à direita →';
  if(!local&&her.x<1420)return '← Cidade · Cabana →';
  if(pistas.has('mural')&&pistas.has('radio')&&local)return 'Confronte as provas no mural';
  if(!local)return 'Cabana do xerife '+(her.x<portaX-45?'→':her.x>portaX+45?'←':'↑');
  if(pistas.has('aberta')&&pistas.has('radio'))return 'Examine o mural no escritório à esquerda';
  if(!pistas.has('foto'))return 'Examine o quarto no andar de cima';
  if(!pistas.has('papel'))return 'Procure a outra metade no porão';
  if(!pistas.has('chave'))return 'Confira a lareira no térreo';
  if(!pistas.has('radio'))return 'Confira o rádio da cozinha';
  return 'Entre no escritório no andar de cima';
}
function limparComandos(){
  for(const k in P1)P1[k]=0;
  for(const k in K)K[k]=0;
  st.x=st.y=0;mirT=false;MX.bt=0;
}
function ler(titulo,texto,opcoes){
  limparComandos();
  $('folhaTitulo').textContent=titulo;
  $('relato').textContent=texto;
  $('respostas').replaceChildren();
  for(const [nome,acao] of opcoes||[['Continuar',()=>{}]]){
    const botao=document.createElement('button');
    botao.textContent=nome;
    botao.onclick=()=>{$('folha').close();limparComandos();acao()};
    $('respostas').append(botao)
  }
  if(!$('folha').open)$('folha').showModal()
}
$('inicio').onclick=()=>{
  menu(false);encerrarCaso();limparComandos();novo();estado='menu';
  fim('Grayfog','O xerife foi assassinado. Investigue a cabana no fim da estrada.','Investigar a cabana');
  $('capa').classList.remove('fim')
};
$('folha').oncancel=limparComandos;
$('caderno').onclick=()=>ler('Caderno de campo',objetivo()+'\n\n'+([...pistas.values()].join('\n\n')||'O xerife foi morto ontem à noite. A cabana está iluminada. Siga pela estrada à direita.'));
$('interagir').onclick=()=>{P1.usa=.2;$('interagir').blur()};
function mudar(destino,x){
  local=destino;
  document.body.classList.toggle('rua',local==='rua');
  cabe();foco=null;limparComandos();
  document.body.classList.toggle('dentro',!!local);
  her.x=x;her.z=local?171:portaZ+48;
  her.vx=her.vz=her.mirou=her.rec=0;her.g=0;her.fase=0;
  poe(her,'idle');her.px=x;her.pz=her.z;
  if(!local){cam.x=x;cam.z=MEIO}
  S.ferrolho()
}
function registrar(id,nome,nota){
  pistas.set(id,nome+' — '+nota);
  ler(nome,nota)
}
function examinar(id,nome){
  switch(id){
    case 'motel':return registrar(id,'Motel','Um recibo preso na porta do quarto 6. O xerife pagou a diária em dinheiro, ontem às 21h40. No campo da placa, alguém escreveu “a pé”.');
    case 'serraria':return registrar(id,'Serraria','O portão está fechado com uma corrente. Do outro lado da cerca, duas marcas de pneu seguem para o moinho.');
    case 'cafe':return registrar(id,'Café','Um aviso na vitrine pede a quem viu uma caminhonete na estrada do moinho ontem, entre 21h e 23h, que ligue para a delegacia.');
    case 'trilha':mudar('',1470);her.z=720;her.g=90;return;
    case 'cidade':return mudar('rua',985);
    case 'entrar':return mudar('sala',180);
    case 'sair':return mudar('',portaX);
    case 'subir':return mudar('quarto',452);
    case 'descer':return mudar('porao',76);
    case 'voltar':return mudar('sala',local==='quarto'?356:483);
    case 'foto':return registrar(id,nome,'Metade de uma fotografia. Reconheço a lareira lá de baixo. No verso, a letra do xerife. “Guardei a outra parte com as ferramentas.”');
    case 'papel':return registrar(id,nome,'Entre as ferramentas, um pedaço de foto. Uma pedra está circulada a lápis. No verso está escrito “quarto”.');
    case 'fogo':
      if(!pistas.has('foto')||!pistas.has('papel'))return ler(nome,'Uma pedra tem marcas de alavanca. Preciso juntar os dois pedaços da foto para descobrir qual delas mover.');
      return registrar('chave',nome,'As duas metades mostram a terceira pedra à esquerda. Atrás dela encontrei a chave do escritório.');
    case 'forno':return ler(nome,'A caldeira está quente. Alguém queimou papéis aqui. Só restaram os grampos.');
    case 'radio':return registrar(id,nome,'Última transmissão gravada, 22h14. “Central, aqui é o xerife. Viatura 06 no moinho. Vou entrar sozinho.”');
    case 'porta':
      if(!pistas.has('chave'))return ler(nome,'Trancado. Há uma marca de fuligem na fechadura.');
      pistas.set('aberta','Escritório aberto com a chave da lareira.');S.ferrolho();return;
    case 'mural':
      pistas.set(id,'Mural — A viatura 06 foi destruída num incêndio há três meses. A placa nunca foi recuperada.');
      if(!pistas.has('radio'))return ler(nome,pistas.get(id)+' Preciso ouvir a gravação do rádio da cozinha.');
      return ler(nome,pistas.get(id)+'\n\nÀs 22h14 o xerife identificou a 06 no moinho. O que não fecha?',[
        ['O rádio estava desligado',()=>ler('Revise a gravação','A central recebeu a transmissão. Confira a data no mural.')],
        ['A viatura já tinha sido destruída',()=>ler('Caso 01 · A placa desaparecida','Alguém usou a identificação da 06 para atrair o xerife. Na foto do moinho, há uma caminhonete com a placa da viatura. Próximo destino: o moinho.',[
          ['Encerrar investigação',()=>{estado='venceu';encerrarCaso();fim('Caso 01 concluído','As provas apontam para o moinho.','Investigar de novo')}],
          ['Continuar explorando',()=>{}]])],
        ['Voltar',()=>{}]])
  }
}
function encerrarCaso(){
  historia=false;local='';document.body.classList.remove('dentro','rua');cabe();
  $('caderno').hidden=$('interagir').hidden=true
}
function investigar(dt){
  if(local){
    const dx=(K.d||0)-(K.e||0)+st.x,dz=(K.b||0)-(K.c||0)+st.y;
    const m=Math.hypot(dx,dz),corre=K.run||Math.hypot(st.x,st.y)>.92;
    const passo=dt*(corre?156:88)/Math.max(1,m);
    her.t+=dt;her.px=her.x;her.pz=her.z;

    if(m>.18){
      if(local==='rua'){
        her.x=cl(her.x+dx*passo*ZO,14,rua.width-14);
        her.z=cl(her.z+dz*passo*.35,148,201)
      }else andarNaCasa(dx,dz,passo);
      her.g=ang(dx,dz);
      pisa(her,corre?'run':'walk',corre?104:65)
    }else poe(her,'idle');
    foco=locais[local].filter(p=>visivel(p)&&Math.abs(p[0]-her.x)<(p[2]==='porta'?39:32))
      .sort((a,b)=>Math.abs(a[0]-her.x)-Math.abs(b[0]-her.x))[0];
  }else if(her.x<1390)foco=[0,0,'cidade','Ir para Grayfog'];
  else foco=Math.abs(her.x-portaX)<48&&Math.abs(her.z-portaZ)<104?[0,0,'entrar','Entrar na cabana']:null;
  $('interagir').hidden=!foco;
  const nome=foco?(toque?'':'E · ')+foco[3]:'';
  if($('interagir').textContent!==nome)$('interagir').textContent=nome;
  const meta='▤ '+objetivo();
  if($('caderno').textContent!==meta)$('caderno').textContent=meta;
  if(foco&&P1.usa>0){P1.usa=0;examinar(foco[2],foco[3])}
  if(local)P1.usa=0
}
function visivel(p){
  return p[2]==='porta'?!pistas.has('aberta'):p[2]!=='mural'||pistas.has('aberta')
}
function brilho(x,y,ativo){
  g.fillStyle='#241d21';g.fillRect(x-3,y-3,7,7);
  g.fillStyle=ativo?'#fffad8':'#e3b66e';g.fillRect(x-2,y,5,1);g.fillRect(x,y-2,1,5)
}
function interior(){
  const fundo=I[local],x=Math.round(cl(VW/2-her.x,Math.min(0,VW-fundo.width),0)),y=Math.round((VH-224)/2);
  g.fillStyle='#17151b';g.fillRect(0,0,VW,VH);
  g.drawImage(fundo,x,y);
  if(local==='quarto'&&!pistas.has('aberta')){
    g.fillStyle='#17151b';g.fillRect(x,y,308,224)
  }
  if(local==='sala')g.drawImage(I.grade,x+416,y+100);
  divisorias(x,y,false);
  const X=x+Math.round(her.x),Y=y+Math.round(her.z);
  g.fillStyle='#18131a99';g.fillRect(X-13,Y-2,26,5);
  const [a,f]=pose(her),[k,m]=quadro('heroi',a,f,her.g);
  cola('heroi',k,m,X,Y,1,0);
  divisorias(x,y,true);
  for(const p of locais[local])if(visivel(p))brilho(x+p[0],y+p[1],p===foco)
}
