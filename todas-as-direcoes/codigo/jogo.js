'use strict';
let VW=640,VH=240,HY=156;
const cv=document.getElementById('tela'),g=cv.getContext('2d');g.imageSmoothingEnabled=false;
const $=i=>document.getElementById(i),R=(a,b)=>a+Math.random()*(b-a),cl=(v,a,b)=>v<a?a:v>b?b:v,ap=(v,t,d)=>v<t?Math.min(t,v+d):Math.max(t,v-d);
const I={};let pronto=0;
// ---------- som sintetizado
let ac=null,mudo=false,mestre;
function som(){if(ac)return;const A=window.AudioContext||window.webkitAudioContext;if(!A)return;ac=new A();mestre=ac.createGain();mestre.gain.value=mudo?0:.5;mestre.connect(ac.destination);
  const n=ac.createBuffer(1,ac.sampleRate*4,ac.sampleRate),d=n.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;som.n=n;
  const s=ac.createBufferSource();s.buffer=n;s.loop=true;const f=ac.createBiquadFilter();f.type='lowpass';f.frequency.value=320;const v=ac.createGain();v.gain.value=.09;const o=ac.createOscillator(),og=ac.createGain();o.frequency.value=.09;og.gain.value=160;o.connect(og);og.connect(f.frequency);o.start();s.connect(f);f.connect(v);v.connect(mestre);s.start()}
function ruido(t,f,q,v,f2){if(!ac)return;const s=ac.createBufferSource();s.buffer=som.n;const b=ac.createBiquadFilter();b.type='bandpass';b.Q.value=q;b.frequency.setValueAtTime(f,ac.currentTime);if(f2)b.frequency.exponentialRampToValueAtTime(f2,ac.currentTime+t);const a=ac.createGain();a.gain.setValueAtTime(v,ac.currentTime);a.gain.exponentialRampToValueAtTime(.001,ac.currentTime+t);s.connect(b);b.connect(a);a.connect(mestre);s.start(0,Math.random()*3,t+.05)}
function tom(t,f,f2,v,tp='sine',lp=0){if(!ac)return;const o=ac.createOscillator(),a=ac.createGain();o.type=tp;o.frequency.setValueAtTime(f,ac.currentTime);o.frequency.exponentialRampToValueAtTime(f2,ac.currentTime+t);a.gain.setValueAtTime(.001,ac.currentTime);a.gain.linearRampToValueAtTime(v,ac.currentTime+Math.min(.06,t*.2));a.gain.exponentialRampToValueAtTime(.001,ac.currentTime+t);let u=o;if(lp){const b=ac.createBiquadFilter();b.type='lowpass';b.frequency.value=lp;b.Q.value=5;o.connect(b);u=b}u.connect(a);a.connect(mestre);o.start();o.stop(ac.currentTime+t+.05)}
const S={tiro(){ruido(.09,2400,.5,1.3,700);ruido(.5,420,.5,.9,90);tom(.16,190,38,1,'triangle')},seco(){ruido(.04,2600,3,.5)},pente(){ruido(.05,1500,3,.5);tom(.05,300,180,.15,'square',900)},ferrolho(){ruido(.05,2100,3,.6);setTimeout(()=>ruido(.05,1300,3,.7),90)},saca(){ruido(.09,900,1.5,.25,1700)},pega(){tom(.09,520,520,.2,'triangle');setTimeout(()=>tom(.16,780,780,.2,'triangle'),80)},passo:()=>ruido(.07,R(300,460),1.2,.13),golpe:()=>ruido(.2,500,1.5,.4,1900),acerta(){ruido(.13,900,.8,.8,220);tom(.16,130,42,.8)},gemido:v=>tom(R(.7,1.3),R(80,112),R(52,70),v,'sawtooth',R(380,620)),dano(){ruido(.2,420,.8,.7,160);tom(.25,170,70,.5,'triangle')},pulo:()=>ruido(.12,380,1,.2,700),cai:()=>{ruido(.16,170,.8,.7);tom(.18,80,38,.5)},cura(){tom(.3,330,440,.2);setTimeout(()=>tom(.4,495,660,.2),130)},porta(){tom(.9,150,95,.2,'sawtooth',420);ruido(.2,200,1,.5)}};
// ---------- entrada
const K={},P1={};let toque=false;const mapa={ArrowLeft:'e',KeyA:'e',ArrowRight:'d',KeyD:'d',ArrowUp:'c',KeyW:'c',ArrowDown:'b',KeyS:'b',ShiftLeft:'run',ShiftRight:'run',KeyJ:'atk',KeyZ:'atk',Space:'dod',KeyK:'dod',KeyL:'dod',KeyX:'dod',KeyE:'usa',KeyI:'mira',KeyC:'mira',KeyR:'rec',Enter:'ok'};
addEventListener('keydown',e=>{if($('folha').open)return;const k=mapa[e.code];if(!k)return;if(e.target.tagName==='BUTTON'&&(e.code==='Enter'||e.code==='Space'))return;e.preventDefault();som();if(!e.repeat){P1[k]=.14;if(k==='ok'||k==='atk')inicia()}K[k]=1});
// ponteiro do mouse na tela do jogo: aponta o laser; as teclas de cima e baixo tomam o controle de volta
const MX={on:false,x:0,y:0};addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;const r=cv.getBoundingClientRect();MX.x=(e.clientX-r.left)/r.width*VW;MX.y=(e.clientY-r.top)/r.height*VH;MX.on=true});
const SETA={};addEventListener('keydown',e=>{if(e.code.startsWith('Arrow'))SETA[e.code.slice(5)]=1});addEventListener('keyup',e=>{if(e.code.startsWith('Arrow'))SETA[e.code.slice(5)]=0});addEventListener('blur',()=>{for(const k in SETA)SETA[k]=0});
// toque: arrastar na metade direita, ou no próprio botão Atirar, move o ponto da mira
const DEDO={id:null,x:0,y:0,t:0};function puxa(e){if(e.pointerId!==DEDO.id)return;const f=VW/cv.getBoundingClientRect().width,dx=e.clientX-DEDO.x,dy=e.clientY-DEDO.y,dt=Math.max(4,e.timeStamp-DEDO.t),v=Math.hypot(dx,dy)/dt,s=f*(.75+Math.min(1.35,v*1.5));DEDO.x=e.clientX;DEDO.y=e.clientY;DEDO.t=e.timeStamp;if(estado==='joga'&&(K.mira||mirT)){her.ox+=dx*s;her.oy+=dy*s;MX.on=false}}
addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'||DEDO.id!==null)return;const b=e.target.closest&&e.target.closest('button');if(aberto||(b?b.id!=='b1':!OP.arrasta||e.clientX<innerWidth*.42||e.target.closest('#alav,#alav2,#menu,#capa')))return;DEDO.id=e.pointerId;DEDO.x=e.clientX;DEDO.y=e.clientY;DEDO.t=e.timeStamp});
addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')puxa(e)});for(const n of['pointerup','pointercancel'])addEventListener(n,e=>{if(e.pointerId===DEDO.id)DEDO.id=null});
addEventListener('keyup',e=>{const k=mapa[e.code];if(k)K[k]=0});addEventListener('blur',()=>{for(const k in K)K[k]=0});
// opções: as duas miras ligam e desligam; ficam guardadas neste aparelho
const OP={arrasta:true,analogico:true};try{Object.assign(OP,JSON.parse(localStorage.getItem('cabana-dir-opcoes')||'{}'))}catch(_){}
let aberto=false;function opcoes(){document.body.classList.toggle('ana',OP.analogico);for(const k of['arrasta','analogico']){const b=$('op-'+k);b.setAttribute('aria-pressed',OP[k]);b.lastElementChild.textContent=OP[k]?'Ligado':'Desligado'}try{localStorage.setItem('cabana-dir-opcoes',JSON.stringify(OP))}catch(_){}}
for(const k of['arrasta','analogico'])$('op-'+k).onclick=()=>{OP[k]=!OP[k];if(!OP.arrasta&&!OP.analogico)OP[k==='arrasta'?'analogico':'arrasta']=true;opcoes()};
function menu(v){if(v&&estado!=='joga')return;aberto=v;$('menu').hidden=!v;if(v)for(const k in K)K[k]=0}
$('opc').onclick=()=>{som();$('opc').blur();menu(true)};$('volta').onclick=()=>menu(false);addEventListener('keydown',e=>{if(!$('folha').open&&(e.code==='Escape'||e.code==='KeyP'))menu(!aberto)});
// analógico da direita: move a mira; ao soltar, ela fica onde está
const sm={x:0,y:0,id:null,cx:0,cy:0};{const a=$('alav2'),p=$('pino2'),mv2=e=>{if(e.pointerId!==sm.id)return;const r=44;let x=(e.clientX-sm.cx)/r,y=(e.clientY-sm.cy)/r;const m=Math.hypot(x,y);if(m>1){x/=m;y/=m}sm.x=x;sm.y=y;p.style.transform=`translate(${x*r}px,${y*r}px)`};
a.addEventListener('pointerdown',e=>{e.preventDefault();som();const r=a.getBoundingClientRect();sm.id=e.pointerId;sm.cx=r.left+r.width/2;sm.cy=r.top+r.height/2;try{a.setPointerCapture(e.pointerId)}catch(_){}mv2(e)});a.addEventListener('pointermove',mv2);for(const n of['pointerup','pointercancel'])a.addEventListener(n,e=>{if(e.pointerId===sm.id){sm.id=null;sm.x=sm.y=0;p.style.transform=''}})}
addEventListener('contextmenu',e=>e.preventDefault());addEventListener('mouseup',e=>{if(e.button===2)K.mira=MX.bt=0});cv.addEventListener('pointerdown',()=>som());cv.addEventListener('mousedown',e=>{if(e.button===2)K.mira=MX.bt=1;if(e.button===0&&!toque&&estado==='joga')P1.atk=.14});
if(matchMedia('(pointer:coarse)').matches){toque=true;document.body.classList.add('toque')}
const st={x:0,y:0,id:null,cx:0,cy:0},al=$('alav'),pino=$('pino');
addEventListener('touchstart',()=>{if(!toque){toque=true;document.body.classList.add('toque');cabe()}},{passive:true});
al.addEventListener('pointerdown',e=>{som();const r=al.getBoundingClientRect();st.id=e.pointerId;st.cx=r.left+r.width/2;st.cy=r.top+r.height/2;al.setPointerCapture(e.pointerId);mv(e)});
function mv(e){if(e.pointerId!==st.id)return;const r=44;let x=(e.clientX-st.cx)/r,y=(e.clientY-st.cy)/r;const m=Math.hypot(x,y);if(m>1){x/=m;y/=m}st.x=x;st.y=y;pino.style.transform=`translate(${x*r}px,${y*r}px)`}
al.addEventListener('pointermove',mv);for(const n of['pointerup','pointercancel'])al.addEventListener(n,e=>{if(e.pointerId===st.id){st.id=null;st.x=st.y=0;pino.style.transform=''}});
for(const b of document.querySelectorAll('[data-k]'))b.addEventListener('pointerdown',e=>{e.preventDefault();som();P1[b.dataset.k]=.14});
let mirT=false,mirIni=0;
$('bmira').addEventListener('pointerdown',e=>{e.preventDefault();som();if(estado!=='joga')return;mirIni=mirT?-1:performance.now();mirT=!mirT;try{$('bmira').setPointerCapture(e.pointerId)}catch(_){}});
for(const n of['pointerup','pointercancel'])$('bmira').addEventListener(n,()=>{if(mirIni>0&&performance.now()-mirIni>450)mirT=false;mirIni=0});
$('mudo').onclick=()=>{mudo=!mudo;som();if(mestre)mestre.gain.value=mudo?0:.5;$('mudo').textContent=mudo?'Ligar som':'Desligar som';$('mudo').blur()};
// tela cheia, deitada quando o aparelho deixa
const cheia=()=>document.fullscreenElement||document.webkitFullscreenElement;async function telaCheia(){som();$('cheia').blur();try{if(cheia()){await(document.exitFullscreen||document.webkitExitFullscreen).call(document);return}const d=document.documentElement,f=d.requestFullscreen||d.webkitRequestFullscreen;if(!f)throw 0;await f.call(d,{navigationUI:'hide'});try{await screen.orientation.lock('landscape')}catch(_){}}catch(_){$('cheia').textContent='Só abre no navegador';setTimeout(()=>{if(!cheia())$('cheia').textContent='Tela cheia'},3500)}}
$('cheia').onclick=telaCheia;for(const n of['fullscreenchange','webkitfullscreenchange'])document.addEventListener(n,()=>{$('cheia').textContent=cheia()?'Sair da tela cheia':'Tela cheia';cabe()});
/*CASO*/
$('jogar').onclick=()=>{som();inicia()};
$('ondas').onclick=()=>{som();inicia(false)};
// ---------- câmera: projeção ortográfica a 20 graus. 42 pontos = 1 metro
const SA=Math.sin(20*Math.PI/180),CA=Math.cos(20*Math.PI/180),ZO=.70,LX=2300,LZ=1250,MEIO=700,PENTE=8,GR=180/Math.PI,HA=64,FA=32;
let estado='menu',T=0,pausa=0,her,ini=[],part=[],pocas=[],onda=0,abates=0,msgT=0,clar=0,risco=null,entre=0,lento=0,ensinou=false,dicaEsq=false;
const cam={x:1150,z:MEIO};
// A profundidade pertence ao mapa. A câmera só desloca a grade em pixels inteiros.
const larguraMapa=Math.round(LX*ZO),escalaX=larguraMapa/LX;
const telaX=()=>VW/2-Math.round(cam.x*escalaX);
const telaY=()=>HY-Math.round((cam.z-MEIO)*SA*ZO);
// A mesma escala vale para qualquer distância. A mira usa a transformação inversa.
const escalaZ=SA*ZO;
const proj=(x,z,h=0)=>[telaX()+x*escalaX,telaY()+(z-MEIO)*escalaZ-h*CA*ZO,ZO];
const volta=(X,Y,h=0)=>[(X-telaX())/escalaX,MEIO+(Y-telaY()+h*CA*ZO)/escalaZ];
const ang=(x,z)=>(Math.atan2(x,z)*GR+360)%360,dif=(a,b)=>((a-b+540)%360)-180,sx_=a=>Math.sin(a/GR),cz_=a=>Math.cos(a/GR);
// ponto do corpo de alguém (para o lado, altura, para a frente da câmera) na tela
const doCorpo=(e,dx,h,dz)=>{const[X,Y,s]=proj(e.x,e.z);return[X+dx*s,Y+(dz*SA-h*CA)*s,s]};
function aviso(t,s){$('aviso').textContent=t;$('aviso').style.opacity=1;msgT=s}
function fim(t,s,b){$('titulo').textContent=t;$('texto').textContent=s;$('jogar').textContent=b;$('capa').hidden=false;$('capa').classList.add('fim')}
// ---------- mundo
const chao=document.createElement('canvas');chao.width=LX;chao.height=LZ;const dg=chao.getContext('2d');
const mato=(x,z)=>{const r=MATO[cl(z/10|0,0,MATO.length-1)];return(r.charCodeAt(cl(x/10|0,0,r.length-1))-48)/8-3},fora=(x,z)=>x<340||x>1960||mato(x,z)>.55;
const OBJ=[{n:'tronco',x:905,z:610,r:26,l:2.1},{n:'tronco',x:1410,z:800,r:26,l:2.1},{n:'barril',x:1255,z:560,r:14},{n:'barril',x:1290,z:578,r:14},{n:'barril',x:760,z:770,r:14},{n:'caixa',x:1560,z:640,r:22},{n:'poste',x:1080,z:470,r:7},{n:'poste',x:640,z:560,r:7}],CEN=[];
{let q=7;const r=()=>(q=(q*16807)%2147483647)/2147483647;
 for(let z=20;z<1230;z+=42)for(let x=10;x<LX;x+=58){const X=x+r()*46,Z=z+r()*36,d=mato(X,Z),lado=X<300||X>2000,c=r(),t=r(),e=r(),v=r()<.5;if(Z>470&&Z<MEIO+60&&(d>1.5||(lado&&d>.9))&&c<(d<2.6?.72:.42))CEN.push({n:'copa'+(t*2+1|0),x:X,z:Z,e:.95+e*.5,v})}
 for(let i=0;i<4200;i++){const X=r()*LX,Z=140+r()*1080,d=mato(X,Z),t=r(),e=r(),v=r()<.5,c=r();if(d>.3&&d<.95){if(c<.62)CEN.push({n:'moita'+(t*3|0),x:X,z:Z,e:.9+e*.8,v,mole:1})}else if(d>=.95&&d<4){if(c<.3)CEN.push({n:'moita'+(Z<MEIO?[0,1,2,3,3,4,5][t*7|0]:[0,1,2,3,3][t*5|0]),x:X,z:Z,e:.8+e*.6,v,mole:1})}else if(d<.1&&c<.02)CEN.push({n:'moita'+(t*3|0),x:X,z:Z,e:.6+e*.5,v,mole:1})}CEN.sort((a,b)=>a.z-b.z)}
const CORJ=['#89363f','#723039','#a04950','#461c27','#5d2430'];
function mancha(x,z,n){for(let i=0;i<n;i++){const r=Math.sqrt(Math.random())*n*.9,a=R(0,6.3),w=2+Math.random()*4|0;dg.fillStyle=CORJ[Math.random()*5|0];dg.fillRect(x+Math.cos(a)*r|0,z+Math.sin(a)*r|0,w,w)}}
function sangue(x,z,y,a,n){for(let i=0;i<n;i++){const k=Math.random(),v=k<.15?-R(10,50):R(20,k>.8?200:125),b=a+R(-22,22);part.push({x:x+R(-3,3),z:z+R(-3,3),y:y+R(-8,8),vx:sx_(b)*v,vz:cz_(b)*v,vy:R(-20,k>.7?140:90),c:CORJ[Math.random()*5|0],s:k>.95?3:k>.65?2:1,v:2,sg:1})}}
function poca(x,z,rr){pocas.push({x,z,rr,r:3,p:0,o:[R(0,6),R(0,6)]})}
function cresce(dt){for(const p of pocas){if(p.r>=p.rr)continue;p.r=Math.min(p.rr,p.r+(p.rr*1.15-p.r)*2*dt);if((p.r|0)===p.p)continue;p.p=p.r|0;for(const[c,m]of[['#4a0c13',0],['#74121a',4]]){dg.fillStyle=c;for(let j=-p.r;j<=p.r;j+=2){const A=Math.acos(cl(j/p.r,-1,1)),w=Math.sin(A)*p.r*(.85+.13*Math.sin(j*.35+p.o[0])+.1*Math.sin(j*.13+p.o[1]))-m;if(w>1)dg.fillRect(p.x-w|0,p.z+j|0,w*2|0,2)}}}}
function poeira(x,z,n){for(let i=0;i<n;i++)part.push({x:x+R(-7,7),z:z+R(-5,5),y:1,vx:R(-20,20),vy:R(6,26),vz:R(-14,14),c:Math.random()<.5?'#dcb088':'#cbb084',s:1,v:.4,po:1})}
function ente(n,x,z,o){return Object.assign({n,x,z,vx:0,vz:0,g:0,a:'idle',t:0,f:0,hp:3,inv:0,fl:0,cd:R(.3,1),ger:R(2,6),fase:Math.random(),vivo:true},o)}
function poe(e,a){if(e.a!==a||a==='atk'||a==='tiro'){e.a=a;e.t=0;e.f=0;e.hit=0}}
// Pequenos grupos de pixels desenhados no terreno, com os índices de chao.png.
// A semente fixa mantém cada marca no mesmo lugar ao reiniciar.
function detalhesDoChao(){
  const terra=['#86684e','#a68561','#be9d72','#cfb082','#ddc092','#e8cea3'];
  const indice=new Map(terra.map((c,i)=>[parseInt(c.slice(1,3),16),i]));
  const dados=dg.getImageData(0,0,LX,LZ).data;
  let semente=710;
  const sorte=n=>((semente=Math.imul(semente,1664525)+1013904223>>>0)/4294967296*n)|0;
  for(let i=0;i<5900;i++){
    const x=sorte(LX),z=sorte(LZ),p=(z*LX+x)*4;
    const tom=indice.get(dados[p]);
    if(tom===undefined||dados[p]<=dados[p+1])continue;
    const largura=4+sorte(25);
    dg.fillStyle=terra[Math.max(0,tom-1-sorte(2))];
    dg.fillRect(x,z,largura,4);
    dg.fillRect(x+largura+3,z-3,2+sorte(3),4);
    dg.fillStyle=terra[Math.min(5,tom+1)];
    dg.fillRect(x+1,z-3,Math.ceil(largura/2),3);
  }
  // Dois sulcos interrompidos seguem a curva da estrada.
  for(let x=0;x<LX;x+=3){
    const centro=697+26*Math.sin(x/230)+14*Math.sin(x/97+1);
    for(const lado of [-1,1]){
      const z=Math.round(centro+lado*54);
      if(sorte(5)){
        dg.fillStyle=terra[2];dg.fillRect(x,z,3,9);
        dg.fillStyle=terra[1];dg.fillRect(x,z+2,3,3);
        dg.fillStyle=terra[5];dg.fillRect(x,z+10,3,3);
      }
    }
  }
  for(let i=0;i<1150;i++){
    const x=sorte(LX),z=360+sorte(640),w=2+sorte(6);
    if(mato(x,z)>0)continue;
    dg.fillStyle='#775f52';dg.fillRect(x,z,w+2,4);
    dg.fillStyle='#a68a6f';dg.fillRect(x,z-3,w,5);
    dg.fillStyle='#efd7af';dg.fillRect(x,z-3,Math.ceil(w/2),3)
  }
}
function preparaTerreno(){
  dg.drawImage(I.chao,0,0);
  detalhesDoChao();
  const pixels=dg.getImageData(0,0,LX,LZ),d=pixels.data;
  const tons=cores('aa906f bea580 d0b690 d8c09a dfc69e e6cfa8 39454a 49595a 60706a 78867b 919d8d a4ae99 b7c1a8');
  const tabela=[];
  [134,166,190,207,221,232,50,64,80,96,112,130,150].forEach((r,i)=>tabela[r]=tons[i]);
  for(let i=0;i<d.length;i+=4){
    const cor=tabela[d[i]];
    if(cor){d[i]=cor[0];d[i+1]=cor[1];d[i+2]=cor[2]}
  }
  dg.putImageData(pixels,0,0);
  const fundo=document.createElement('canvas');
  fundo.width=LX;fundo.height=LZ;
  fundo.getContext('2d').drawImage(chao,0,0);
  I.chao=fundo;
}
function novo(){dg.drawImage(I.chao,0,0);her=ente('heroi',1150,720,{hp:6,max:6,g:40,pente:PENTE,ox:90,oy:-20,calmo:0,coice:0,fase:0,bal:[0,0]});ini=[];part=[];pocas=[];onda=abates=0;entre=1.2;lento=pausa=0;mirT=false;cam.x=1150;cam.z=MEIO}
function inicia(caso=true){if(!pronto||estado==='joga')return;encerrarCaso();novo();pistas.clear();historia=caso;
  estado='joga';$('capa').hidden=true;
  if(historia){her.x=cam.x=1510;her.g=90;$('caderno').hidden=false;investigar(0)}
  $('aviso').style.opacity=0;limparComandos()}
function solta(){onda++;const n=Math.min(11,2+onda*1.6|0);let k=0,v=0;while(k<n&&v++<900){const x=her.x+R(-620,620),z=R(380,1010);if(fora(x,z)||mato(x,z)<-.6&&Math.abs(x-her.x)<430||Math.hypot(x-her.x,z-her.z)<250)continue;const m=Math.random()<.4;ini.push(ente(m?'morta':'morto',x,z,{hp:m?2:3,vel:(m?R(44,54):R(27,35))+Math.min(onda,6),g:ang(her.x-x,her.z-z)}));k++}S.gemido(.5);aviso('Onda '+onda,1.8)}
// ---------- corpo no chão
function move(e,dt){let x=e.x+e.vx*dt,z=e.z+e.vz*dt,b=false;for(const o of OBJ){const L=o.l||1,c=o.l?.91:1,s=o.l?.41:0,ex=x-o.x,ez=z-o.z,u=(ex*c+ez*-s*-1)/L,w=ex*-s+ez*c,r=o.r+9,d=Math.hypot(u,w);if(d<r&&d>0){const k=r/d,U=u*k*L,W=w*k;x=o.x+U*c-W*s;z=o.z+U*s+W*c;b=true}}
  if(historia&&Math.abs(x-portaX)<159&&z<portaZ)z=portaZ;
  if(fora(x,z)){b=true;if(!fora(x,e.z))z=e.z;else if(!fora(e.x,z))x=e.x;else{x=e.x;z=e.z;if(historia&&Math.abs(x-portaX)<159&&z<portaZ)z=portaZ;
  if(fora(x,z)){const a=ang(1150-x,MEIO-z);x+=sx_(a)*90*dt;z+=cz_(a)*90*dt}}}
  e.x=x;e.z=z;return b}
// o passo sai da distância andada no chão: o pé apoiado fica parado
const PAL={},hx_=v=>[1,3,5].map(i=>parseInt(v.substr(i,2),16)),pal=(n,v,...c)=>{const C=c.map(hx_);PAL[n]={c:C,v,b:C.map(u=>[u[0]*.42+6|0,u[1]*.36+5|0,u[2]*.44+12|0])}};
PAL.heroi={c:META.heroi.p,v:0,b:META.heroi.p.map(u=>[u[0]*.42+6|0,u[1]*.36+5|0,u[2]*.44+12|0])};
PAL.morto={c:META.morto.p,v:0,b:META.morto.p.map(u=>[u[0]*.42+6|0,u[1]*.36+5|0,u[2]*.44+12|0])};
PAL.morta={c:META.morta.p,v:0,b:META.morta.p.map(u=>[u[0]*.42+6|0,u[1]*.36+5|0,u[2]*.44+12|0])};
pal('barril',0,'#241a18','#4a3022','#75492c','#a0693c','#c99257','#5a3a26','#3a2a24');pal('caixa',0,'#241a18','#4a3325','#775338','#a57a4f','#cfa671','#8c2424','#d8cfae');pal('tronco',0,'#1c171a','#33261f','#543d2c','#7a5b3e','#a8845a','#d2b483');pal('poste',0,'#1f191a','#3a2a22','#5e4431','#86654a','#7e2b26','#c04a38','#52606a','#8b9a9c','#d8cfae');
pal('moita',1,'#2c3a3c','#465a50','#66785c','#8b9a6c','#b3b785');pal('copa',1,'#1f1e28','#2b2f38','#3b4a52','#54686c','#728680');
// A folha original define os índices. A referência define a cor exibida.
const cores = lista=>lista.split(' ').map(hex=>hx_('#'+hex));
const tonsZumbi='1b161c 392128 582d34 785451 a07063 cd9081 efb39a 1d1920 383038 642731 983f49';
const pintura={
  heroi:META.heroi.p,
  morto:cores('292326 453638 675047 8e7460 '+tonsZumbi),
  morta:cores('2a2229 49363e 674950 93696b '+tonsZumbi),
  copa:cores('201f28 252630 333942 425359 556561'),
  moita:cores('24232b 415157 687970 92a090 b7c1a8'),
  poste:cores('251c21 392c2a 533d31 725340 853638 c77759 525356 94938a e8dabb'),
  barril:cores('251e23 40302c 634839 94654d ca8e65 523b30 372829'),
  caixa:cores('251e23 40302c 634839 94654d ca8e65 89383b e8dabb'),
  tronco:cores('211e24 382d2c 514039 725746 97755d c6a583')
};
const CICLO={walk:61.39,run:104,anda:61.39,morto:44.51,morta:39.53};
function pisa(e,a,cic,s=1){const D=Math.min(6,Math.hypot(e.x-(e.px??e.x),e.z-(e.pz??e.z)));e.fase=(e.fase+s*D/cic+1)%1;poe(e,a)}
const DUR=[.055,.08,.055,.05,.05,.09,.09],DZ=[.16,.17,.16,.16,.24],DM=[.1,.1,.1,.11,.13,.16,.2,.22],DH=[.1,.11,.12,.13,.12,.13,.14,.16];
const bote=h=>ini.find(z=>z.vivo&&z.a==='atk'&&!z.hit&&(z.f===2||(z.f===1&&z.t>.07))&&Math.hypot(z.x-h.x,z.z-h.z)<52);
function heroi(dt){const h=her;h.t+=dt;h.inv=Math.max(0,h.inv-dt);h.fl=Math.max(0,h.fl-dt);h.esp=Math.max(0,(h.esp||0)-dt);h.cdd=Math.max(0,(h.cdd||0)-dt);h.tt=Math.max(0,(h.tt||0)-dt);h.coice=ap(h.coice,0,(24+h.coice*9)*dt);
  if(h.a==='die'){let t=h.t,f=0;while(f<8&&t>DH[f])t-=DH[f++];if(f===5&&h.f!==5){S.cai();poeira(h.x,h.z,8)}h.f=f;h.vx=ap(h.vx,0,200*dt);h.vz=ap(h.vz,0,200*dt);move(h,dt);if(h.t>1.6&&!h.poca){h.poca=1;poca(h.x+sx_(h.g)*24,h.z+cz_(h.g)*24,22)}if(h.t>2.8){estado='morreu';fim('Você morreu',`Onda ${onda}, ${abates} abatidos.`,'Jogar de novo')}return}
  let ix=(K.d?1:0)-(K.e?1:0)+st.x,iz=(K.b?1:0)-(K.c?1:0)+st.y;const mira=K.mira||mirT;if(mira){if((SETA.Left||SETA.Right)&&!st.x)ix=0;if((SETA.Up||SETA.Down)&&!st.y)iz=0}let m=Math.hypot(ix,iz);if(m<.18)ix=iz=m=0;if(m>1){ix/=m;iz/=m;m=1}const para=m?ang(ix,iz):h.g;
  if(h.a==='hurt'){h.f=h.t>.1?1:0;h.vx=ap(h.vx,0,260*dt);h.vz=ap(h.vz,0,260*dt);if(h.t>.3)poe(h,'idle');move(h,dt);return}
  if(h.a==='dod'){const v=205*(1-h.t*1.4);h.vx=sx_(h.gd)*v;h.vz=cz_(h.gd)*v;h.px=h.x;h.pz=h.z;move(h,dt);if(h.t>.3){poe(h,'idle');h.cdd=.35}return}
  if(P1.dod>0&&!h.cdd){P1.dod=0;const z=bote(h);h.gd=m?para:(h.g+180)%360;if(!mira)h.g=h.gd;h.rec=0;if(z){lento=1.5;h.contra=z;h.gd=m?para:ang(h.x-z.x,h.z-z.z);h.g=ang(z.x-h.x,z.z-h.z);if(toque)mirT=true}poe(h,'dod');h.inv=Math.max(h.inv,z?.7:.3);S.pulo();poeira(h.x,h.z,8);return}
  if(h.a==='atk'){if(h.t>DUR[h.f]){h.t-=DUR[h.f];h.f++;if(h.f===3){S.golpe();h.vx=sx_(h.g)*110;h.vz=cz_(h.g)*110}if(h.f===4)corta(h);if(h.f>6){h.f=6;poe(h,'idle')}}if(h.a==='atk'){h.vx=ap(h.vx,0,420*dt);h.vz=ap(h.vz,0,420*dt);move(h,dt);return}}
  if(h.rec>0){h.rec-=dt;if(h.rec<.45&&h.r1===1){h.r1=2;S.pente()}if(h.rec<=0){h.pente=PENTE;S.ferrolho()}}else if(P1.rec>0){P1.rec=0;recarrega(h)}
  if(mira&&!h.mirou){S.saca();if(!MX.bt)MX.on=false;h.calmo=0;const s=proj(h.x,h.z)[2];h.ox=sx_(h.g)*130*s;h.oy=(cz_(h.g)*130*SA-HA*CA)*s;if(h.contra&&h.contra.vivo&&lento>0){const q=doCorpo(h.contra,0,70,0),b=proj(h.x,h.z);h.ox=q[0]-b[0];h.oy=q[1]-b[1];h.calmo=1;MX.on=false}h.contra=null;if(!ensinou){ensinou=true;aviso(toque?(OP.arrasta?'Arraste na direita para mirar':'Mire com o analógico da direita'):'O laser segue o mouse. WASD anda',3)}}
  h.mirou=mira?(h.mirou||0)+dt:0;if(mira)aponta(h,dt);
  if(mira&&P1.atk>0&&h.mirou>.13&&!(h.rec>0)&&!h.esp){P1.atk=0;if(h.pente>0)atira(h);else{S.seco();recarrega(h)}}
  if(!mira&&P1.atk>0){P1.atk=0;h.rec=0;if(m)h.g=para;poe(h,'atk');h.vx=h.vz=0;return}
  const ocup=mira||h.rec>0,corre=!ocup&&m&&(K.run||Math.hypot(st.x,st.y)>.92),re=ocup&&m&&Math.abs(dif(para,h.g))>100,v=ocup?(re?32:42):corre?152:66,f=m?620:380;
  h.vx=ap(h.vx,ix*v,f*dt);h.vz=ap(h.vz,iz*v,f*dt);
  if(!mira&&m){const d=dif(para,h.g);h.g=(h.g+cl(d,-900*dt,900*dt)+360)%360}
  h.px=h.x;h.pz=h.z;move(h,dt);const an=Math.hypot(h.x-h.px,h.z-h.pz)/dt,f0=h.fase;
  if(ocup){if(an>5){let l=ang(h.vx,h.vz),s=1;if(Math.abs(dif(l,h.g))>95){l=(l+180)%360;s=-1}h.gp=l;pisa(h,'anda',CICLO.anda,s)}else poe(h,'mira')}
  else if(an>95)pisa(h,'run',CICLO.run);else if(an>5)pisa(h,'walk',CICLO.walk);else poe(h,'idle');
  if(an>5&&((f0+.75)%1*2|0)!==((h.fase+.75)%1*2|0)){S.passo();if(an>95)poeira(h.x,h.z,2)}}
function recarrega(h){if(h.pente>=PENTE||h.rec>0)return;h.rec=1.3;h.r1=1;S.pente();part.push({x:h.x+sx_(h.g)*14,z:h.z+cz_(h.g)*14,y:42,vx:0,vy:0,vz:0,c:'#23242b',s:3,v:1,capsula:1})}
function aponta(h,dt){const a=h.ox,b=h.oy,[X,Y,s]=proj(h.x,h.z),kx=(SETA.Right?1:0)-(SETA.Left?1:0),ky=(SETA.Down?1:0)-(SETA.Up?1:0);
  if(kx||ky){MX.on=false;h.seg=(h.seg||0)+dt;const v=(27+175*Math.min(1,h.seg/.5)**1.6)*dt;h.ox+=kx*v;h.oy+=ky*v}else h.seg=0;
  {const m=Math.hypot(sm.x,sm.y);if(m>.2){MX.on=false;const g=ang(sm.x,sm.y),d=cl(m*190,70,190),q=[sx_(g)*d*s,(cz_(g)*d*SA-HA*CA)*s],k=Math.min(1,12*dt);h.ox+=(q[0]-h.ox)*k;h.oy+=(q[1]-h.oy)*k}}
  if(MX.on){const k=Math.min(1,20*dt);h.ox+=(MX.x-X-h.ox)*k;h.oy+=(MX.y-Y-h.oy)*k}
  h.ox=cl(h.ox,4-X,VW-4-X);h.oy=cl(h.oy,4-Y,VH-4-Y);
  const v=Math.hypot(h.ox-a,h.oy-b)/dt,an=Math.hypot(h.vx,h.vz)>8;h.calmo=cl(h.calmo+(v>60?-2.2:v>20?.1:an?(h.calmo>.45?-1.2:.5):.95)*dt,0,1);
  const D=cl(Math.hypot(h.ox,h.oy+34),34,200),q=(.3+1.5*(1-h.calmo)**1.4)/GR*D;h.bal=[q*(Math.sin(T*1.6+2)*.6+Math.sin(T*3.9)*.3),q*(Math.sin(T*2.1)*.62+Math.sin(T*4.7+1.3)*.34)];
  const L=laser(h);if(L.g!==null)h.g=(h.g+cl(dif(L.g,h.g),-1100*dt,1100*dt)+360)%360}
// o laser sai do cano e vai para onde o corpo aponta de verdade, no plano do chão; não existe mira torta
function boca(h){return doCorpo(h,sx_(h.g)*FA,HA,cz_(h.g)*FA)}
function laser(h){const[X,Y]=proj(h.x,h.z),px=X+h.ox+h.bal[0],py=Y+h.oy+h.bal[1]-h.coice;let alvo=null,parte='';
  for(const z of [...ini].sort((a,b)=>b.z-a.z)){if(!z.vivo)continue;const p=toca(z,px,py);if(p){alvo=z;parte=p;break}}
  let g=null;if(alvo)g=ang(alvo.x-h.x,alvo.z-h.z);else{const w=volta(px,py,HA),ex=w[0]-h.x,ez=w[1]-h.z;if(Math.hypot(ex,ez)>14)g=ang(ex,ez)}
  const vx=sx_(h.g),vz=cz_(h.g);let hit=null,best=760;for(const z of ini){if(!z.vivo)continue;const ex=z.x-h.x,ez=z.z-h.z,t=ex*vx+ez*vz,l=Math.abs(ex*vz-ez*vx);if(t>4&&t<best&&l<(z===alvo?14:9)){best=t;hit=z}}
  const b=boca(h);let X1,Y1,t=best;if(hit){if(hit===alvo){X1=px;Y1=py}else{parte='tronco';const q=doCorpo(hit,0,58,0);X1=q[0];Y1=q[1]}}else{parte='';for(t=FA;t<760&&mato(h.x+vx*t,h.z+vz*t)<.9;t+=6);const q=proj(h.x+vx*t,h.z+vz*t,HA);X1=q[0];Y1=q[1]}
  return{g,px,py,x0:b[0],y0:b[1],x1:X1,y1:Y1,z:hit,p:parte,t}}
function atira(h){const L=laser(h);h.pente--;h.esp=.34;clar=.07;h.tt=.13;S.tiro();h.calmo=0;h.coice=cl(Math.hypot(L.px-L.x0,L.py-L.y0)*.1,5,15);h.vx-=sx_(h.g)*22;h.vz-=cz_(h.g)*22;const c=cz_(h.g),s=sx_(h.g);
  part.push({x:h.x+s*22,z:h.z+c*22,y:HA,vx:-c*R(28,50),vz:s*R(28,50),vy:R(70,110),c:'#dcb060',s:2,v:1.4,capsula:1});for(let i=0;i<6;i++)part.push({x:h.x+s*FA,z:h.z+c*FA,y:HA,vx:s*R(4,40),vz:c*R(4,40),vy:R(4,22),c:i%2?'#b6b8ac':'#8f938c',s:i%3?1:2,v:R(.25,.6),po:1});
  risco={a:[L.x0,L.y0,L.x1,L.y1],v:.05};if(L.z)fere(L.z,L.p==='cabeca'?9:1,h.g,L.p==='cabeca'?68:L.p==='perna'?26:50,1,L.p)}
function corta(h){for(const z of ini)if(z.vivo){const D=Math.hypot(z.x-h.x,z.z-h.z);if(D<58&&(D<18||Math.abs(dif(ang(z.x-h.x,z.z-h.z),h.g))<58))fere(z,1,h.g,50,0,'')}}
function fere(z,n,a,alt,tiro,p){z.hp-=n;z.fl=.09;const mo=z.hp<=0,f=tiro?(mo?95:55):mo?175:155;z.vx=sx_(a)*f;z.vz=cz_(a)*f;z.g=(a+180)%360;z.dura=p==='perna'?.75:.34;S.acerta();sangue(z.x,z.z,alt,a,mo?(p==='cabeca'?36:24):13);pausa=p==='cabeca'?.12:tiro?.06:.09;if(mo){z.vivo=false;abates++;if(lento>.3)lento=.3;poe(z,'die');S.gemido(.25)}else poe(z,'hurt')}
function zumbi(z,dt){const h=her;z.t+=dt;z.fl=Math.max(0,z.fl-dt);const frea=k=>{z.vx=ap(z.vx,0,k*dt);z.vz=ap(z.vz,0,k*dt);move(z,dt)};
  if(z.a==='die'){let t=z.t,f=0;while(f<7&&t>DM[f])t-=DM[f++];if(f===5&&z.f!==5){S.cai();poeira(z.x,z.z,8);mancha(z.x-sx_(z.g)*22,z.z-cz_(z.g)*22,9)}z.f=f;frea(190);if(f===7&&!z.poca){z.poca=1;poca(z.x-sx_(z.g)*30,z.z-cz_(z.g)*30,R(15,22))}return}
  if(z.a==='hurt'){frea(340);if(z.t>z.dura){poe(z,'idle');z.cd=Math.max(z.cd,.3)}return}
  const dx=h.x-z.x,dz=h.z-z.z,D=Math.hypot(dx,dz)||1;
  if(z.a==='atk'){if(z.t>DZ[z.f]){z.t-=DZ[z.f];z.f++;if(z.f===3){z.vx=sx_(z.g)*120;z.vz=cz_(z.g)*120}if(z.f>4){z.f=4;poe(z,'idle');z.cd=R(.8,1.5);z.vx=z.vz=0;return}}frea(300);
    if(z.f===3&&!z.hit&&D<40&&Math.abs(dif(ang(dx,dz),z.g))<50&&h.inv<=0&&h.a!=='die'){z.hit=1;h.hp--;h.inv=1.1;h.fl=.1;h.rec=0;h.vx=sx_(z.g)*130;h.vz=cz_(z.g)*130;h.g=(z.g+180)%360;S.dano();pausa=.08;sangue(h.x,h.z,56,z.g,h.hp<=0?26:14);poe(h,h.hp<=0?'die':'hurt');if(h.hp>0&&!dicaEsq){dicaEsq=true;aviso(toque?'Aperte Esquiva na hora do bote':'Espaço na hora do bote: esquiva',3)}}return}
  if(h.a==='die'){poe(z,'idle');return}
  z.cd-=dt;if((z.ger-=dt)<0){z.ger=R(4,9);S.gemido(.2)}if(D<35&&z.cd<=0&&ini.filter(q=>q.vivo&&q.a==='atk').length<2){z.g=ang(dx,dz);poe(z,'atk');S.gemido(.3);return}
  let tx=0,tz=0;if(D>27){tx=dx/D;tz=dz/D}if(z.cd>.25&&D<48){tx*=-.6;tz*=-.6}for(const q of ini)if(q!==z&&q.vivo){const ex=z.x-q.x,ez=z.z-q.z,r=Math.hypot(ex,ez);if(r<30&&r>0){tx+=ex/r*.7;tz+=ez/r*.7}}
  if(z.desv>0){z.desv-=dt;tx+=-dz/D*z.dl;tz+=dx/D*z.dl}
  const r=Math.hypot(tx,tz);z.g=(z.g+cl(dif(ang(dx,dz),z.g),-190*dt,190*dt)+360)%360;
  if(r>.25){z.vx=ap(z.vx,tx/r*z.vel,160*dt);z.vz=ap(z.vz,tz/r*z.vel,160*dt);z.px=z.x;z.pz=z.z;if(move(z,dt)&&!(z.desv>0)){z.desv=.9;z.dl=Math.random()<.5?1:-1}pisa(z,'walk',CICLO[z.n])}else{z.vx=z.vz=0;poe(z,'idle')}}
function passo(dt){if(aberto||$('folha').open)return;T+=dt;if(msgT>0){msgT-=dt;if(msgT<=0)$('aviso').style.opacity=0}clar=Math.max(0,clar-dt);if(risco&&(risco.v-=dt)<=0)risco=null;if(pausa>0){pausa-=dt;return}if(estado!=='joga')return;
  if(local){investigar(dt);return}
  heroi(dt);
  if(historia){investigar(dt);if(local)return}
  const real=dt;if(lento>0){lento-=dt;dt*=.3}for(const z of ini)zumbi(z,dt);
  if(!historia&&!ini.some(z=>z.vivo)&&her.a!=='die'){entre-=dt;if(entre<=0){entre=2;if(ini.length>30)ini.splice(0,ini.length-30);solta()}}
  cresce(dt);for(const p of part){p.v-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;p.vy-=(p.po?40:420)*dt;if(p.y<=0){if(p.capsula&&!p.q){p.q=1;p.y=.1;p.vy=38;p.vx*=.4;p.vz*=.4;continue}p.v=0;if(!p.po){dg.fillStyle=p.c;const w=p.s+(p.sg?Math.random()*3|0:0);dg.fillRect(p.x|0,p.z|0,w+1,w+1)}}}part=part.filter(p=>p.v>0);dt=real;for(const k in P1)P1[k]=Math.max(0,P1[k]-dt);
  // Zona livre para pequenos passos e recuo. Girar e mirar não movem o mapa.
  const margem=Math.min(48,VW*.12)/escalaX;
  const limite=VW/(2*escalaX);
  cam.x=cl(cl(cam.x,her.x-margem,her.x+margem),limite,LX-limite);
  cam.z=Math.min(cl(cam.z,her.z-70,her.z+135),LZ-Math.ceil((VH-HY)/escalaZ));
  hud()}
let hudA='';function hud(){const m=!!(K.mira||mirT),t=[her.pente,her.rec>0,m,her.hp].join();if(t===hudA)return;hudA=t;$('vida').style.width=her.hp/her.max*100+'%';$('pente').textContent=her.rec>0?'..':her.pente;$('res').textContent='∞';$('pente').classList.toggle('vazio',her.pente<=2);document.body.classList.toggle('mirando',m);$('b1').textContent=m?'Atirar':'Golpe';$('b2').textContent='Recar\u00adregar';$('bmira').textContent=m?'Baixar':'Mirar'}
// ---------- desenho
// pixel art de verdade: no tamanho final cada ponto escolhe uma cor de rampa curta, ponto solto some e a beirada ganha contorno
const CX=new Map(),PM={};const nivel=s=>Math.max(4,Math.round(s*50));
function peca(n,k,lv,fl){const id=n+k+'_'+lv+fl;let c=CX.get(id);if(c)return c;const ob=k<0,r=ob?[0,0,I[n].width,I[n].height,...OB[n]]:META[n].r[k],[x,y,w,h,ax,ay]=r,f=lv/50/(ob?OB[n][2]:1.25),P=PAL[ob?n.replace(/[0-9]/,''):n],tintaFinal=pintura[ob?n.replace(/[0-9]/,''):n],veg=P.v,W=Math.max(1,Math.round(w*f))+2,H=Math.max(1,Math.round(h*f))+2,np=P.c.length;
  c=document.createElement('canvas');c.width=W;c.height=H;const q=c.getContext('2d',{willReadFrequently:true});q.imageSmoothingEnabled=!veg;q.imageSmoothingQuality='high';q.drawImage(I[n],x,y,w,h,1,1,W-2,H-2);const D=q.getImageData(0,0,W,H),d=D.data,M=PM[n]||(PM[n]=new Map()),A=new Uint8Array(W*H).fill(255);c.m=new Uint8Array(W*H);
  for(let i=0,j=0;j<A.length;i+=4,j++){if(d[i+3]<118)continue;c.m[j]=1;const key=(d[i]<<16)|(d[i+1]<<8)|d[i+2];let b=M.get(key);if(b===undefined){let v=1e9;const R=d[i],G=d[i+1],B=d[i+2],l=R*.3+G*.6+B*.1;for(let t=0;t<np;t++){const u=P.c[t],L=u[0]*.3+u[1]*.6+u[2]*.1,e=(l-L)**2*1.3+((R-G)-(u[0]-u[1]))**2*3+((B-G)-(u[2]-u[1]))**2*3;if(e<v){v=e;b=t}}M.set(key,b)}A[j]=b}
  // limpeza: ponto sem vizinho igual assume a cor que mais aparece em volta
  for(let z=0;z<(veg||!ob?1:2);z++){const O=A.slice();for(let Y=1;Y<H-1;Y++)for(let X=1;X<W-1;X++){const j=Y*W+X,a=O[j];if(a===255)continue;let ig=0,me=a,mc=0;const V=[j-1,j+1,j-W,j+W,j-W-1,j-W+1,j+W-1,j+W+1];for(let t=0;t<8;t++)if(O[V[t]]===a)ig+=t<4?2:1;if(ig>=(z?3:2))continue;for(const v of V){const b=O[v];if(b===255)continue;let n=0;for(const u of V)if(O[u]===b)n++;if(n>mc){mc=n;me=b}}if(mc>1)A[j]=me}}
  for(let Y=0;Y<H;Y++)for(let X=0;X<W;X++){const j=Y*W+X,i=j*4,a=A[j];if(a===255){d[i+3]=0;continue}let u=tintaFinal[a];
    if(!veg&&(A[j-1]===255||A[j+1]===255||A[j+W]===255||A[j-W]===255||Y===0||X===0))u=(ob||n==='heroi')?P.b[a]:P.b[0];if(fl)u=[233,220,192];d[i]=u[0];d[i+1]=u[1];d[i+2]=u[2];d[i+3]=255}
  q.putImageData(D,0,0);c.ax=ax*f+1;c.ay=ay*f+1;c.fr=f;if(CX.size>3200){let i=0;for(const k of CX.keys()){CX.delete(k);if(++i>700)break}}CX.set(id,c);return c}
// a mesma vista serve para os dois lados, espelhada
const vista=(a,v)=>{const n=(v-1)*2,k=Math.round(a/360*n)%n;return k<v?[k,false]:[n-k,true]};
const quadro=(n,a,f,g)=>{const q=META[n][a],[j,m]=vista((g+360)%360,q[2]);return[q[0]+Math.min(f,q[1]-1)*q[2]+j,m]};
function pose(e){let a=e.a,f=e.f;if(a==='walk'||a==='run'||a==='anda')f=e.fase*META[e.n][a][1]|0;else if(a==='idle')f=e===her?0:(e.t*1.4|0)%META[e.n].idle[1];else if(a==='dod'){a='run';f=1}return[a,f]}
function toca(z,px,py){const[X,Y,s]=proj(z.x,z.z),[a,f]=pose(z),[k,m]=quadro(z.n,a,f,z.g),c=peca(z.n,k,nivel(s),0);let u=px-X;if(m)u=-u;u=Math.round(u+c.ax);const v=Math.round(py-Y+c.ay);let ok=false;for(let j=-1;j<=1&&!ok;j++)for(let i=-1;i<=1;i++){const x=u+i,y=v+j;if(x>=0&&y>=0&&x<c.width&&y<c.height&&c.m[y*c.width+x]){ok=true;break}}if(!ok)return'';const r=v/c.ay;return r<.2?'cabeca':r>.62?'perna':'tronco'}
function cola(n,k,m,X,Y,s,fl,y0=-999,y1=999,xs=null){const c=peca(n,k,nivel(s),fl),f=c.fr*1.25,a=Math.max(0,Math.round(c.ay+y0*f)),b=Math.min(c.height,Math.round(c.ay+y1*f));if(b<=a)return;g.save();g.translate(Math.round(X),Math.round(Y));if(m)g.scale(-1,1);if(xs){const x0=Math.max(0,Math.round(c.ax+xs[0]*f)),x1=Math.min(c.width,Math.round(c.ax+xs[1]*f));if(x1>x0)g.drawImage(c,x0,a,x1-x0,b-a,x0-Math.round(c.ax),a-Math.round(c.ay),x1-x0,b-a)}else g.drawImage(c,0,a,c.width,b-a,-Math.round(c.ax),a-Math.round(c.ay),c.width,b-a);g.restore()}
const CINT=-37;
function sombra(e){const[X,Y,s]=proj(e.x,e.z);if(e.a==='die'&&e.f>3)return;g.fillStyle='#927961';const r=15*s,q=Math.round(r*SA);for(let j=-q;j<=q;j++){const w=Math.round(r*Math.sqrt(1-(j/(q+.5))**2));g.fillRect(Math.round(X)-w,Math.round(Y)+j,w*2,1)}}
function corpo(e){const[X,Y,s]=proj(e.x,e.z);if(X<-90||X>VW+90||Y<-20||Y>VH+120)return;const he=e===her,fl=!he&&e.fl>0?1:0;
  // Uma margem de um grau evita alternar duas vistas na fronteira da mira.
  if(he){
    const passo=(e.a==='mira'||e.a==='anda')?360/64:360/16;
    if(e.vista===undefined||Math.abs(dif(e.g,e.vista))>passo/2+1)
      e.vista=Math.round(e.g/passo)*passo
  }
  if(he&&(e.a==='mira'||e.a==='anda')){const a=e.rec>0?'rec':e.mirou<.09?'saca':e.tt>0?'tiro':'mira',f=a==='rec'?cl((1.3-e.rec)/1.3*4|0,0,3):a==='saca'?(e.mirou/.045|0):0,[k,m]=quadro('heroi',a,f,e.vista);if(e.a==='anda'){const[k2,m2]=quadro('heroi','anda',e.fase*12|0,e.gp);cola('heroi',k2,m2,X,Y,s,fl,CINT)}else cola('heroi',k,m,X,Y,s,fl,CINT);cola('heroi',k,m,X,Y,s,fl,-999,CINT);return}
  const[a,f]=pose(e),[k,m]=quadro(e.n,a,f,he?e.vista:e.g);cola(e.n,k,m,X,Y,s,fl)}
const TI=new Map();function tinta(n,lv,k){const c=peca(n,-1,lv,0);if(!k)return c;const id=n+lv+'t'+k;let t=TI.get(id);if(t)return t;t=document.createElement('canvas');t.width=c.width;t.height=c.height;const q=t.getContext('2d');q.drawImage(c,0,0);q.globalCompositeOperation='source-atop';q.globalAlpha=[0,.09,.26,.48,.68,.83][k];q.fillStyle=k>2?'#b8c8b6':'#83968b';q.fillRect(0,0,t.width,t.height);t.ax=c.ax;t.ay=c.ay;if(TI.size>500)TI.clear();TI.set(id,t);return t}
function coisa(o){if(historia&&Math.abs(o.x-portaX)<182&&o.z<portaZ+50)return;if(o.mole&&o.z<430)return;const[X,Y,s]=proj(o.x,o.z),lv=nivel(s*(o.e||1)),k=cl(Math.round((MEIO-o.z-265)/60),0,5),i0=I[o.n],f=lv/50/OB[o.n][2],w0=i0.width*f;if(X-w0>VW||X+w0<0||Y-i0.height*f>VH||Y<0)return;const c=tinta(o.n,lv,k),w=c.width,h=c.height,x=Math.round(X)-Math.round(o.v?w-c.ax:c.ax),y=Math.round(Y)-Math.round(c.ay);
  if(o.r&&o.n!=='poste'){g.fillStyle='#927961';const r=o.r*(o.l||1)*s*.98,q=Math.round(o.r*s*SA*.95);for(let j=-q;j<=q;j++){const u=Math.round(r*Math.sqrt(1-(j/(q+.5))**2));g.fillRect(Math.round(X)-u+2,Math.round(Y)+j+1,u*2,1)}}
  if(o.v){g.save();g.translate(x+w,y);g.scale(-1,1);g.drawImage(c,0,0);g.restore()}else g.drawImage(c,x,y)}
// Fundo em coordenadas inteiras do mapa. Desenhado só no carregamento.
const mataFundo=document.createElement('canvas');
function desenhaMata(){
  mataFundo.width=larguraMapa;mataFundo.height=310;
  const ctx=mataFundo.getContext('2d');
  let seed=301;
  const sorte=n=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296*n)|0;
  const bloco=(cor,x,y,w,h)=>{
    ctx.fillStyle=cor;
    ctx.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h))
  };
  function pinheiro(x,y,h,cor,luz){
    const topo=y-h,raio=Math.max(1,Math.floor(h/46));
    bloco(cor,x,topo,1,h);
    for(let i=1;i<=raio;i++)bloco(cor,x-i,topo+i*h/(raio+1),2*i+1,h-i*h/(raio+1));
    // Ramos em andares, com pontas irregulares e tufos de agulhas.
    for(let j=3;j<h*.86;j+=Math.max(4,Math.round(h*.047))+sorte(4)){
      for(const lado of [-1,1]){
        const largura=Math.floor((2+j*.32)*(.71+sorte(43)/100));
        const origem=topo+j+sorte(6),queda=sorte(5)+largura*.28;
        for(let i=0;i<largura;i++){
          const t=i/largura,a=x+lado*i;
          const b=origem+queda*t-6*t*t+sorte(2);
          const peso=1+Math.floor((largura-i)*.14);
          bloco(cor,a,b,1,peso+1);
          if(i%3===0){
            const ponta=1+sorte(5),agulhas=2+sorte(5);
            for(let v=0;v<agulhas;v++){
              bloco(cor,a+lado*v,b+v*.55-ponta,1,ponta+1+sorte(3))
            }
            if(!sorte(3))bloco(luz,a,b-ponta,2+sorte(3),1)
          }
        }
      }
    }
  }
  bloco('#b8c8b6',0,0,larguraMapa,226);
  for(let x=0;x<larguraMapa;x+=3){
    const y=79+11*Math.cos(x/82)+4*Math.cos(x/23)+sorte(4);
    bloco('#91a498',x,y,3,19+sorte(3));
  }
  for(const [y,altura,passo,sombra,luz] of [
    [156,51,10,'#91a498','#91a498'],[177,65,15,'#728880','#71867f'],
    [203,77,24,'#506167','#556668'],[226,94,39,'#404f55','#46585a']
  ]){
    if(y<210){
      for(let x=0;x<larguraMapa;x+=2){
        const limite=y-10+Math.round(5*Math.sin(x/21+y)+3*Math.sin(x/7))+sorte(5);
        bloco(sombra,x,limite,2,226-limite);
      }
    }
    for(let x=0;x<larguraMapa;x+=passo+sorte(passo)){
      const base=y+sorte(9);
      pinheiro(x,base,altura+sorte(altura*.55),sombra,luz);

    }
  }
  // Descontinuidades entre grupos de troncos deixam a névoa visível.
  for(let x=35;x<larguraMapa;x+=154){
    for(let i=0;i<2;i++)pinheiro(x+sorte(26),226+sorte(6),161+sorte(70),'#23232b','#384047')
  }
  // Capim em touceiras com sombra, lâminas inclinadas e pontas secas.
  for(let x=0;x<larguraMapa;x++){
    const base=218+Math.round(3*Math.sin(x/19)+2*Math.sin(x/7));
    bloco('#404f55',x,base-5,1,8);
    bloco('#64746c',x,base,1,5+sorte(4));
    bloco('#879581',x,base+4,1,4+sorte(3))
  }
  for(let i=0;i<1650;i++){
    const x=sorte(larguraMapa),y=219+sorte(14)+Math.round(4*Math.sin(x/19));
    const altura=4+sorte(10),escura=sorte(4);
    bloco('#465650',x-3,y,7,1);
    for(let j=-2;j<=2;j++){
      const h=altura-sorte(4)-Math.abs(j);
      const cor=['#334247','#495c52','#718370','#94a284'][escura];
      for(let k=0;k<h;k++){
        const a=x+j+j*k*.29;
        bloco(k===h-1&&!sorte(3)?'#c5bf94':cor,a,y-k,1,1)
      }
    }
  }
}
function piso(){
  const x=telaX(),origem=telaY();
  g.fillStyle='#b8c8b6';g.fillRect(0,0,VW,VH);
  for(let y=0;y<VH;y++){
    const b=(origem-y-.5)/escalaZ,z=MEIO-b;
    if(z<0||z>=LZ)continue;
    g.drawImage(chao,0,Math.floor(z),LX,1,x,y,larguraMapa,1);
    if(b>260){
      g.globalAlpha=cl(Math.round((b-260)/420*6)/6,0,.8);
      g.fillStyle='#91a395';g.fillRect(0,y,VW,1);g.globalAlpha=1
    }
  }
  g.drawImage(mataFundo,x,origem-300);
}
function pontilha(x0,y0,x1,y1){const n=Math.hypot(x1-x0,y1-y0)|0,dx=(x1-x0)/n,dy=(y1-y0)/n;g.fillStyle='#ff2f22';for(let i=1;i<n;i++){g.globalAlpha=cl(.55-.22*i/n+(Math.sin(i*.37+T*5)+Math.sin(i*.11-T*3.1))*.09,.2,.8);g.fillRect(Math.round(x0+dx*i),Math.round(y0+dy*i),1,1)}g.globalAlpha=1}
function desenha(){
  if(estado==='menu'){desenhaRua(true);return}
  if(local==='rua'){desenhaRua();return}
  if(local){interior();return}
  piso();if(!her)return;
  if(historia){
    const [x,y]=proj(portaX,portaZ);
    g.drawImage(I.fachada,Math.round(x)-113,Math.round(y)-159,249,160);
    brilho(Math.round(x),Math.round(y)-27,!!foco)
  }
  const mi=(K.mira||mirT)&&(her.a==='mira'||her.a==='anda')&&!(her.rec>0)&&her.mirou>.09,L=mi?laser(her):null,atras=cz_(her.g)<-.2,luz=()=>{if(L)pontilha(L.x0,L.y0,L.x1,L.y1);if(clar>0){const b=doCorpo(her,sx_(her.g)*FA,HA+8,cz_(her.g)*FA),x=Math.round(b[0]+sx_(her.g)*3),y=Math.round(b[1]+cz_(her.g)*2),r=clar>.035?5:3;for(const[c,q]of[['#e8893a',r],['#ffd27a',r-2],['#fff4d8',r-4]])if(q>0)for(let i=-q;i<=q;i++){const w=Math.round((q-Math.abs(i))*R(.7,1.3));g.fillStyle=c;g.fillRect(x-w,y+i,w*2+1,1)}}};
  for(const e of[...ini,her])sombra(e);
  const Q=[...ini.map(e=>({z:e.a==='die'&&e.f>4?e.z-26:e.z,e})),...OBJ,{z:her.z,e:her}].sort((a,b)=>a.z-b.z);let j=0;for(const o of Q){while(j<CEN.length&&CEN[j].z<=o.z)coisa(CEN[j++]);if(o.e){if(o.e===her&&atras)luz();corpo(o.e);if(o.e===her&&!atras)luz()}else coisa(o)}while(j<CEN.length)coisa(CEN[j++]);
  for(const p of part){const q=proj(p.x,p.z,p.y),w=Math.max(1,Math.round(p.s*q[2]));g.fillStyle=p.c;g.fillRect(Math.round(q[0]),Math.round(q[1]),w,w)}
  if(risco){const[a,b,c,d]=risco.a,n=Math.ceil(Math.hypot(c-a,d-b)/3);for(let i=0;i<n;i++)if((i*7)%5>1){const k=i/n;g.fillStyle=k<.3?'#fff0c0':'#e3c98f';g.fillRect(Math.round(a+(c-a)*k),Math.round(b+(d-b)*k),2,1)}}
  if(L){if(L.z){const x=Math.round(L.x1),y=Math.round(L.y1);g.fillStyle='#ff2f22';g.fillRect(x-1,y-1,3,3);g.fillStyle='#ffe3da';g.fillRect(x,y,1,1)}const x=Math.round(L.px),y=Math.round(L.py),k=2+Math.round((1-her.calmo)*4);for(const[w,a,o]of[['#1a1518',.7,1],['#fff1dc',1,0]]){g.globalAlpha=a;g.fillStyle=w;const q=(X,Y,l,m)=>g.fillRect(x+X-o,y+Y-o,l+2*o,m+2*o);q(-k-3,0,3,1);q(k+1,0,3,1);q(0,-k-3,1,3);q(0,k+1,1,3)}g.globalAlpha=1}
  if(lento>0){const v=cl(lento*4,0,1);g.fillStyle=`rgba(38,62,92,${.22*v})`;g.fillRect(-9,-9,VW+18,VH+18)}}
function cabe(){const w=innerWidth,h=innerHeight;
  VH=w<h?Math.min(348,Math.max(224,Math.round(144*h/w))):224;
  if(local==='rua'&&w>=h)VH=Math.min(300,Math.max(224,Math.floor(550*h/w)));
  HY=Math.max(143,VH-94);
  const q=cl(Math.round(VH*w/h/2)*2,144,550);if(q!==VW||cv.width!==q||cv.height!==VH){VW=q;cv.width=q;cv.height=VH;g.imageSmoothingEnabled=false}const e=Math.min(w/VW,h/VH);$('palco').style.width=Math.ceil(VW*e)+'px';$('palco').style.height=Math.ceil(VH*e)+'px'}
addEventListener('resize',cabe);cabe();
let ult=0,acu=0;function laco(t){const d=Math.min(.1,(t-ult)/1000);ult=t;acu+=d;while(acu>=1/60){passo(1/60);acu-=1/60}desenha();requestAnimationFrame(laco)}
Promise.all(Object.entries(ARQ).map(([n,u])=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>{I[n]=i;ok()};i.onerror=no;i.src=u}))).then(()=>{preparaRua();desenhaMata();preparaTerreno();novo();pronto=1;$('jogar').disabled=false;$('jogar').textContent='Investigar a cabana';requestAnimationFrame(t=>{ult=t;laco(t)})}).catch(()=>{$('texto').textContent='Não consegui carregar as imagens. Recarregue a página.'});
opcoes();window.__jogo={proj,volta,laser,boca,toca,cam,K,P1,MX,CX,OBJ,fora,passo,desenha,novo,ente,dif,ang,CICLO,vista,quadro,doCorpo,HA,mira(v){mirT=v},peca,nivel,pose,get e(){return{estado,her,ini,onda,abates}},get VW(){return VW},set ini(v){ini=v},set entre(v){entre=v},set her(v){her=v}};
