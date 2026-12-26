'use strict';
let VW=640;let LW=2400;const VH=360,CH0=232,Z0=26,ZM=70,FW=124,FH=104,AX=62,AY=96;
const cv=document.getElementById('tela'),g=cv.getContext('2d');g.imageSmoothingEnabled=false;
const $=i=>document.getElementById(i),R=(a,b)=>a+Math.random()*(b-a),cl=(v,a,b)=>v<a?a:v>b?b:v,ap=(v,t,d)=>v<t?Math.min(t,v+d):Math.max(t,v-d);
const I={},CORTE={"baixo_div2": [522, 0], "baixo_fundo": [309, 0], "cima_cad": [184, 112], "cima_div1": [312, 0], "cima_div2": [522, 0], "cima_folha": [328, 64], "cima_fundo": [15, 0], "cima_grade": [430, 77], "fora_fundo": [0, 0], "terreo_div1": [312, 0], "terreo_div2": [522, 0], "terreo_fundo": [15, 0], "terreo_grade": [431, 100], "terreo_mesa": [650, 122], "terreo_polt": [110, 93], "teto_fundo": [35, 8]};let pronto=0;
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
addEventListener('keydown',e=>{const k=mapa[e.code];if(!k)return;if(e.target.tagName==='BUTTON'&&(e.code==='Enter'||e.code==='Space'))return;e.preventDefault();som();if(!e.repeat){if(lendo){if(performance.now()-leT>250&&(k==='usa'||k==='ok'||k==='atk'))fecha();return}P1[k]=.14;if(k==='ok'||k==='atk')inicia()}K[k]=1});
// ponteiro do mouse na tela do jogo: aponta o laser; as teclas de cima e baixo tomam o controle de volta
const MX={on:false,x:0,y:0};addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;const r=cv.getBoundingClientRect();MX.x=(e.clientX-r.left)/r.width*VW;MX.y=(e.clientY-r.top)/r.height*360;MX.on=true});
const SETA={};addEventListener('keydown',e=>{if(e.code.startsWith('Arrow'))SETA[e.code.slice(5)]=1});addEventListener('keyup',e=>{if(e.code.startsWith('Arrow'))SETA[e.code.slice(5)]=0});addEventListener('blur',()=>{for(const k in SETA)SETA[k]=0});
// toque: arrastar na metade direita, ou no próprio botão Atirar, move o ponto da mira
const DEDO={id:null,x:0,y:0,t:0};function puxa(e){if(e.pointerId!==DEDO.id)return;const f=VW/cv.getBoundingClientRect().width,dx=e.clientX-DEDO.x,dy=e.clientY-DEDO.y,dt=Math.max(4,e.timeStamp-DEDO.t),v=Math.hypot(dx,dy)/dt,s=f*(.75+Math.min(1.35,v*1.5));DEDO.x=e.clientX;DEDO.y=e.clientY;DEDO.t=e.timeStamp;if(estado==='joga'&&(K.mira||mirT)){her.ox+=dx*s;her.oy+=dy*s;MX.on=false}}
addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'||DEDO.id!==null)return;const b=e.target.closest&&e.target.closest('button');if(aberto||(b?b.id!=='b1':!OP.arrasta||e.clientX<innerWidth*.42||e.target.closest('#alav,#alav2,#menu,#capa')))return;DEDO.id=e.pointerId;DEDO.x=e.clientX;DEDO.y=e.clientY;DEDO.t=e.timeStamp});
addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')puxa(e)});for(const n of['pointerup','pointercancel'])addEventListener(n,e=>{if(e.pointerId===DEDO.id)DEDO.id=null});
addEventListener('keyup',e=>{const k=mapa[e.code];if(k)K[k]=0});addEventListener('blur',()=>{for(const k in K)K[k]=0});
// opções: as duas miras ligam e desligam; ficam guardadas neste aparelho
const OP={arrasta:true,analogico:true};try{Object.assign(OP,JSON.parse(localStorage.getItem('cabana-opcoes')||'{}'))}catch(_){}OP.oito=false;
let aberto=false;function opcoes(){document.body.classList.toggle('ana',OP.analogico);for(const k of['arrasta','analogico']){const b=$('op-'+k);b.setAttribute('aria-pressed',OP[k]);b.lastElementChild.textContent=OP[k]?'Ligado':'Desligado'}try{localStorage.setItem('cabana-opcoes',JSON.stringify(OP))}catch(_){}}
for(const k of['arrasta','analogico'])$('op-'+k).onclick=()=>{OP[k]=!OP[k];if(!OP.arrasta&&!OP.analogico)OP[k==='arrasta'?'analogico':'arrasta']=true;opcoes()};
function menu(v){if(v&&estado!=='joga')return;aberto=v;$('menu').hidden=!v;if(v)for(const k in K)K[k]=0}
$('opc').onclick=()=>{som();$('opc').blur();menu(true)};$('volta').onclick=()=>menu(false);addEventListener('keydown',e=>{if(e.code==='Escape'||e.code==='KeyP'){if(lendo)fecha();else menu(!aberto)}});
// analógico da direita: move a mira; ao soltar, ela fica onde está
const sm={x:0,y:0,id:null,cx:0,cy:0};{const a=$('alav2'),p=$('pino2'),mv2=e=>{if(e.pointerId!==sm.id)return;const r=44;let x=(e.clientX-sm.cx)/r,y=(e.clientY-sm.cy)/r;const m=Math.hypot(x,y);if(m>1){x/=m;y/=m}sm.x=x;sm.y=y;p.style.transform=`translate(${x*r}px,${y*r}px)`};
a.addEventListener('pointerdown',e=>{e.preventDefault();som();const r=a.getBoundingClientRect();sm.id=e.pointerId;sm.cx=r.left+r.width/2;sm.cy=r.top+r.height/2;try{a.setPointerCapture(e.pointerId)}catch(_){}mv2(e)});a.addEventListener('pointermove',mv2);for(const n of['pointerup','pointercancel'])a.addEventListener(n,e=>{if(e.pointerId===sm.id){sm.id=null;sm.x=sm.y=0;p.style.transform=''}})}
addEventListener('contextmenu',e=>e.preventDefault());addEventListener('mouseup',e=>{if(e.button===2)K.mira=MX.bt=0});cv.addEventListener('pointerdown',()=>som());cv.addEventListener('mousedown',e=>{if(e.button===2)K.mira=MX.bt=1;if(e.button===0&&!toque&&estado==='joga'&&!lendo)P1.atk=.14});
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
$('jogar').onclick=()=>{som();inicia()};$('jogar2').onclick=()=>{som();inicia(1)};
// ---------- mundo
let estado='menu',T=0,cam=0,tremor=0,pausa=0,her,ini,part,cena,ponto=70,msgT=0,curou=[],abates=0,portaA=0,ondaF=0;
const PORTA={x:2195,z:3};let decal=document.createElement('canvas');decal.width=LW;decal.height=124;let dg=decal.getContext('2d');const DEC0=decal,minF=x=>x<2002?0:x>2128&&x<2262?26:9;
const OBJ=[{n:'tronco',x:610,z:34,hw:38,hd:8,h:15,ox:50,oy:39},{n:'barril',x:1010,z:10,hw:15,hd:5,h:33,ox:15,oy:31},{n:'barril',x:1042,z:17,hw:15,hd:5,h:33,ox:15,oy:31},{n:'tronco',x:1420,z:54,hw:38,hd:8,h:15,ox:50,oy:39},{n:'barril',x:1965,z:6,hw:15,hd:5,h:33,ox:15,oy:31},{n:'corpo',x:865,z:26,ox:36,oy:18},{n:'corpo',x:1660,z:50,ox:36,oy:18},{n:'caixa',x:1180,z:12,hw:22,hd:6,h:40,ox:24,oy:43,cura:1},{n:'caixa',x:1840,z:62,hw:22,hd:6,h:40,ox:24,oy:43,cura:1}];
const BALAS=[{x:560,z:12},{x:955,z:62},{x:1350,z:8},{x:1590,z:62}],PENTE=8;
let guarda=null,dicaEsq=false,ensinou=false;
const COPAS=[['copa2',-150],['copa1',-52],['copa3',310],['copa1',392],['copa2',470],['copa2',820],['copa1',905],['copa3',985],['copa3',1270],['copa1',1352],['copa2',1440],['copa3',1690],['copa2',2050],['copa1',2170]];
const HORDA=[['morto',430,40,'idle'],['morto',760,20,'idle'],['morta',900,58,'chao'],['morto',1080,48,'idle'],['morta',1290,20,'idle'],['morto',1330,62,'chao'],['morto',1530,30,'idle'],['morta',1610,58,'idle'],['morto',1700,14,'chao'],['morto',1760,44,'idle']];
const CORS=['#5a1c26','#7d2030','#3a1218','#94424d'];
function ente(n,x,z,o={}){return Object.assign({n,x,z,y:0,vx:0,vz:0,vy:0,d:-1,a:'idle',t:0,f:0,hp:3,inv:0,fl:0,cd:R(.2,1),ger:R(2,6),vivo:true},o)}
function novo(x){CA=null;LW=2400;decal=DEC0;dg=decal.getContext('2d');$('itens').textContent='';her=ente('heroi',x,40,{d:1,hp:6,max:6,ox:150,oy:-66,calmo:0,coice:0});const G=x>70&&guarda?guarda:{pente:PENTE,res:2,pegas:[]};her.pente=G.pente;her.res=G.res;her.pegas=[...G.pegas];mirT=false;part=[];lento=0;pocas=[];tremor=pausa=0;portaA=0;ondaF=0;dg.clearRect(0,0,LW,124);curou=[];abates=0;
  ini=HORDA.filter(h=>h[1]>x+120).map(([n,X,z,a])=>ente(n,X,z,{hp:n==='morta'?2:3,a:a==='chao'?'chao':'idle',dorme:true,d:Math.random()<.5?1:-1,vis:OP.oito&&a!=='chao'?[0,1,1,2,2,3,4][Math.random()*7|0]:2,vel:n==='morta'?R(46,54):R(25,33)}));
  for(const o of OBJ)if(o.n==='corpo')mancha(o.x,o.z,26);cam=cl(x-VW*.4,0,LW-VW)}
function mancha(x,z,n){for(let i=0;i<n;i++){const r=Math.sqrt(Math.random())*n*.7,a=R(0,6.3);dg.fillStyle=CORS[Math.random()*3|0];dg.globalAlpha=.8;dg.fillRect(Math.round(x+Math.cos(a)*r),Math.round(Z0+z+Math.sin(a)*r*.22),2+Math.random()*7|0,1+(Math.random()<.3))}dg.globalAlpha=1}
// jato: leque de gotas para longe do golpe, com umas grossas e um respingo de volta
const CORJ=['#8f1a20','#74141c','#a8262a','#561018','#66131b'];
function sangue(x,z,y,d,n){n=Math.round(n*1.15);for(let i=0;i<n;i++){const k=Math.random(),v=k<.15?-R(10,60):R(20,k>.8?210:130);part.push({x:x+R(-3,3),z:z+R(-3,5),y:y+R(-9,9),vx:d*v,vy:R(-20,k>.7?150:95),vz:R(-16,16),c:CORJ[Math.random()*5|0],s:k>.95?3:k>.65?2:1,v:2,sg:1})}}
// poça: cresce devagar embaixo do corpo, com borda irregular
let pocas=[];
function poca(x,z,rr){pocas.push({x,z:Math.min(z+2,ZM+4),rr,r:3,p:0,o:[R(0,6),R(0,6),R(0,6)]})}
function cresce(dt){for(const p of pocas){if(p.r>=p.rr)continue;p.r=Math.min(p.rr,p.r+(p.rr*1.15-p.r)*2.2*dt);if((p.r|0)===p.p)continue;p.p=p.r|0;const al=Math.max(2,p.r*.2|0);
  for(let j=-al;j<=al;j++){const b=Math.sqrt(1-(j/(al+.6))**2),w=q=>Math.round(p.r*b*(.82+.13*Math.sin(j*1.3+p.o[q])+.1*Math.sin(j*.6+p.o[2]))),l=w(0),m=w(1),X=Math.round(p.x),Y=Math.round(Z0+p.z+j);
    dg.fillStyle='#4a0c13';dg.fillRect(X-l,Y,l+m,1);if(Math.abs(j)<al&&l+m>8){dg.fillStyle='#74121a';dg.fillRect(X-l+3,Y,l+m-6,1)}if(j===-(al>>1)&&m>9){dg.fillStyle='#a8252a';dg.fillRect(X-(l*.45|0),Y,(l*.5|0)+2,1)}}}}
function poeira(x,z,n){for(let i=0;i<n;i++)part.push({x:x+R(-7,7),z,y:1,vx:R(-22,22),vy:R(6,26),vz:0,c:Math.random()<.5?'#dcb088':'#cbb084',s:1,v:.35,po:1})}
function inicia(direto){if(!pronto||lendo)return;if(estado==='morreu'&&CA&&!CA.fora){voltaCasa();$('capa').hidden=true;return}if(direto===1&&(estado==='menu'||estado==='venceu')){novo(70);ini=[];ondaF=2;her.x=PORTA.x;$('capa').hidden=true;entraCasa();return}if(estado==='menu'||estado==='morreu'||estado==='venceu'){if(estado==='venceu')ponto=70;novo(ponto);estado='joga';$('capa').hidden=true;aviso('Chegue vivo à cabana',3.4)}}
function salva(p){ponto=p;guarda={pente:her.pente,res:her.res,pegas:[...her.pegas]}}
function aviso(s,t){$('aviso').textContent=s;$('aviso').style.opacity=1;msgT=t}
function fim(t,s,b){$('titulo').textContent=t;$('texto').textContent=s;$('jogar').textContent=b;$('capa').hidden=false;$('capa').classList.add('fim');$('jogar2').hidden=estado!=='venceu'}
let poe=function(e,a){if(e.a!==a){e.a=a;e.t=0;e.f=0;e.hit=0}};
function solido(e,nx,nz){for(const o of OBJ){if(!o.hw||e.y>o.h-3)continue;if(Math.abs(nx-o.x)<o.hw+5&&Math.abs(nz-o.z)<o.hd+2)return o}return null}
function move(e,dt){if(CA&&!CA.fora)return moveCasa(e,dt);const nx=cl(e.x+e.vx*dt,16,LW-20),nz=cl(e.z+e.vz*dt,Math.min(e.z,minF(e.x)),ZM);if(e.z<minF(e.x))e.z=ap(e.z,minF(e.x),110*dt);const preso=solido(e,e.x,e.z);if(preso&&preso.hw){e.z+=(e.z<preso.z&&preso.z>10?-1:1)*60*dt;e.z=cl(e.z,0,ZM);if(e.z===0||e.z===ZM)e.x+=(e.x<preso.x?-1:1)*60*dt;return false}let b=false;if(!solido(e,nx,e.z))e.x=nx;else b=true;if(!solido(e,e.x,nz))e.z=nz;else b=true;return b}
const DUR={atk:[.07,.09,.06,.05,.12,.13],zatk:[.16,.17,.16,.16,.24],die:[.1,.1,.1,.1,9]};
// morte do herói: joelhos batem no 7, larga o machado no 3 e tomba de frente no 14
const MQ=[.05,.06,.07,.07,.07,.07,.06,.09,.09,.17,.12,.07,.06,.05,.05,.07],LARGA=.18;
function morre_(h,dt){h.tq=(h.t<=dt*1.01?0:h.tq||0)+dt;if(h.tq<1&&(h.gt=(h.gt||0)-dt)<0){h.gt=.13;part.push({x:h.x+h.d*R(6,12),z:h.z+R(-1,3),y:(h.tq<.4?56:36)+R(-3,3),vx:h.d*R(0,30),vy:R(-10,25),vz:R(-5,8),c:CORJ[Math.random()*5|0],s:Math.random()<.4?2:1,v:2,sg:1})}let t=h.tq,f=0;while(f<16&&t>MQ[f])t-=MQ[f++];
  if(f>=7&&h.f<7){S.cai();tremor=Math.max(tremor,2);poeira(h.x,h.z,4);mancha(h.x+h.d*8,h.z,8)}
  if(f>=14&&h.f<14){S.cai();tremor=4;poeira(h.x+h.d*20,h.z,9);mancha(h.x+h.d*26,h.z,11);poca(h.x+h.d*24,h.z,19)}h.f=f}
// machado cai girando, quica uma vez e fica deitado na frente do corpo
function solto(e,x,y){const t=e.tq-LARGA;if(t<0)return;const q=.26,b=.16;let h,a,dx=22+Math.min(t,.5)*26;if(t<q){const u=t/q;h=24*(1-u*u);a=.72+u*.5}else if(t<q+b){const u=(t-q)/b;h=5*4*u*(1-u);a=1.22-u*1.14}else{h=0;a=.08}
  const M=META.heroi.solto[0];g.save();g.translate(x+e.d*Math.round(dx),y+4-Math.round(h));if(e.d<0)g.scale(-1,1);g.rotate(a);g.drawImage(I.heroi,M%10*FW,(M/10|0)*FH,FW,FH,-SX,-SY,FW,FH);g.restore()}
const SX=58,SY=54;
function heroi(dt){const h=her;if(CA&&!CA.fora&&naEscada(h,dt))return;h.inv=Math.max(0,h.inv-dt);h.fl=Math.max(0,h.fl-dt);h.t+=dt;
  let ix=(K.d?1:0)-(K.e?1:0)+st.x,iz=(K.b?1:0)-(K.c?1:0)+st.y;const m=Math.hypot(ix,iz);if(m>1){ix/=m;iz/=m}if(m<.18)ix=iz=0;const corre=K.run||Math.hypot(st.x,st.y)>.92,ar=h.y>0||h.vy>0;
  if(h.a==='die'){morre_(h,dt);h.vx=ap(h.vx,0,200*dt);h.vz=0;move(h,dt);if(h.f===16&&h.t>1.95&&estado==='joga'){estado='morreu';fim('Você morreu',''+(CA&&!CA.fora?'Você volta para a entrada da cabana, com o que já achou.':'Você volta do último ponto alcançado.')+'','Tentar de novo')}return}
  if(h.a==='hurt'){h.f=Math.min(5,h.t/.05|0);h.vx=ap(h.vx,0,260*dt);h.vz=0;if(h.t>.3)poe(h,'idle')}
  else if(perfeita(h,ar)){}
  else if(mirando(h,ix,iz,ar,dt)){}
  else if(h.a==='dod'){h.vx=h.dx*190*(1-h.t*1.5);h.vz=h.dz*105;if(h.t>.3){poe(h,'idle');h.cdd=.35}}
  else if(h.a==='atk'){const D=DUR.atk;if(h.t>D[h.f]){h.t-=D[h.f];h.f++;if(h.f===3){S.golpe();if(!ar)h.vx=h.d*165}if(h.f>5){poe(h,'idle');if(P1.atk>0){P1.atk=0;if(ix)h.d=ix>0?1:-1;poe(h,'atk');h.f=1}}}
    if(h.f===4&&h.a==='atk')bate(ar);if(!ar){h.vx=ap(h.vx,0,420*dt);h.vz=ap(h.vz,0,420*dt)}}
  else{const v=corre?152:66,contra=Math.abs(ix)>.15&&ix*h.vx<0,solta=!ix&&!iz;
    // peso: ao soltar ou inverter, o corpo ainda carrega o embalo por um instante
    const ac_=ar?260:contra?500:solta?370:620;h.vx=ap(h.vx,ix*v,ac_*dt);h.vz=ap(h.vz,iz*v*.62,(ar?260:solta?230:620)*dt);if(Math.abs(ix)>.15&&(ar||Math.abs(h.vx)<30||ix*h.vx>0))h.d=ix>0?1:-1;
    // 8 direções: 0 frente, 1 e 3 diagonais, 2 lado, 4 costas
    if(OP.oito&&(ix||iz)){const q=Math.atan2(Math.abs(ix),iz)*180/Math.PI,v=h.vis??2;if(Math.abs(q-v*45)>28)h.vis=cl(Math.round(q/45),0,4)}
    const vel=h.trava>.07?0:Math.hypot(h.vx,h.vz*1.5);
    if(ar)poe(h,'jump'),h.f=h.vy>0?0:1;else if(vel>90)pisa(h,'run');else if(vel>6)pisa(h,'walk');else{poe(h,'idle');h.f=(h.t*4.5|0)%8}
    if(P1.atk>0){P1.atk=0;poe(h,'atk')}
    else if(P1.dod>0&&!ar&&!(h.cdd>0)){P1.dod=0;h.dx=ix||iz?ix:-h.d;h.dz=iz;poe(h,'dod');h.inv=Math.max(h.inv,.3);S.pulo();poeira(h.x,h.z,7)}}
  h.cdd=Math.max(0,(h.cdd||0)-dt);
  if(h.y>0||h.vy>0){h.y+=h.vy*dt;h.vy-=540*dt;if(h.y<=0){h.y=0;h.vy=0;S.passo();poeira(h.x,h.z,6)}}
  // encostado num obstáculo: para de correr no lugar
  const x0_=h.x,z0_=h.z;move(h,dt);if(ondaF===1)h.x=Math.max(h.x,1890);h.trava=Math.hypot(h.vx,h.vz)>20&&Math.hypot(h.x-x0_,h.z-z0_)<dt*10?(h.trava||0)+dt:0;
  if(CA&&!CA.fora){usaCasa(h);return}
  // usar: caixa de mantimentos e porta
  let dica='';for(const o of OBJ)if(o.cura&&!curou.includes(o)&&Math.abs(o.x-h.x)<44&&Math.abs(o.z-h.z)<24){dica='Abrir caixa';if(P1.usa>0){P1.usa=0;if(h.hp<h.max){h.hp=Math.min(h.max,h.hp+3);curou.push(o);S.cura();aviso('Curativo: você recuperou vida',2)}else aviso('Você já está com a vida cheia',1.6)}}
  BALAS.forEach((o,i)=>{if(!h.pegas.includes(i)&&Math.abs(o.x-h.x)<30&&Math.abs(o.z-h.z)<15){dica='Pegar balas';if(P1.usa>0){P1.usa=0;h.pegas.push(i);h.res+=3;S.pega();aviso('3 balas de pistola',1.6)}}});
  if(ondaF===2&&Math.abs(PORTA.x-h.x)<34&&h.z<44){dica='Entrar na cabana';if(P1.usa>0){P1.usa=0;S.porta();estado='saindo';portaA=.01}}
  const b=$('usar');b.textContent=dica.split(' ')[0];b.setAttribute('aria-label',dica||'Ação');b.hidden=!dica;$('dica').textContent=toque||!dica?'':'E: '+dica.toLowerCase();
  if(h.x>1120&&ponto<1120)salva(1120),aviso('Ponto salvo',1.4);
  if(h.x>1950&&!ondaF){ondaF=1;salva(1880);for(const [n,x,z] of [['morto',2330,50],['morta',2375,24],['morto',2290,66],['morto',1880,20],['morta',1870,60]])ini.push(ente(n,x,z,{hp:n==='morta'?2:3,vel:n==='morta'?52:R(29,36),d:x>h.x?-1:1,a:'idle'}));S.gemido(.5);setTimeout(()=>S.gemido(.5),300);aviso('Eles cercaram a cabana',2.6)}
  if(ondaF===1&&!ini.some(z=>z.vivo&&z.x>1780)){ondaF=2;aviso('A porta está livre. Entre!',3)}}
function deitado(z){return z.a==='chao'||z.a==='derr'||z.a==='ergue'}
// ---- mira viva: o laser é um raio na tela e a bala pega no primeiro ponto do desenho que ele encosta
const MASC={};function masc(n){if(MASC[n])return MASC[n];const c=document.createElement('canvas');c.width=I[n].width;c.height=I[n].height;const q=c.getContext('2d',{willReadFrequently:true});q.drawImage(I[n],0,0);const d=q.getImageData(0,0,c.width,c.height).data,m=new Uint8Array(c.width*c.height);for(let i=0;i<m.length;i++)m[i]=d[i*4+3]>0?1:0;return MASC[n]={m,w:c.width}}
function pose(e){let a=e.a,f=e.f;if(a==='atk')f=e===her?f*3+Math.min(2,e.t/DUR.atk[f]*3|0):f*2+(e.t>DUR.zatk[f]/2?1:0);if(a==='dod'){a='run';f=2}if(a==='tiro'&&clar>0)a='mira';if(a==='chao'||a==='ergue'||a==='derr')a='die';return[a,f]}
function cabeca(z){const[a,f]=pose(z),L8=folha8(z,a)&&PONTOS[z.n+'8'][a+z.vis],L=L8||PONTOS[z.n][a];if(!L)return null;const p=L[L8?(a==='idle'?f>>1:f)%L.length:Math.min(f,L.length-1)];return[z.x+z.d*(p[0]-AX),CH0+Z0+z.z+p[1]+6-AY]}
// folha das outras direções: devolve nome da folha, início e quantidade de quadros
function folha8(z,a){return OP.oito&&z!==her&&(z.vis??2)!==2&&META[z.n+'8']&&META[z.n+'8'][a+z.vis]}
function toca(z,X,Y){const[a,f]=pose(z),lx=Math.round((X-(z.x-(a==='die'&&f>3?z.d*18:0)))*z.d+AX),ly=Math.round(Y-(CH0+Z0+z.z)+AY);if(lx<0||ly<0||lx>=FW||ly>=FH)return null;const M8=folha8(z,a),M=M8||META[z.n][a],k=M[0]+(M8?(a==='idle'?f>>1:f)%M[1]:Math.min(f,M[1]-1)),q=masc(M8?z.n+'8':z.n);const lin=((k/10|0)*FH+ly)*q.w+k%10*FW;if(!q.m[lin+lx]){if(!OP.oito||deitado(z)||ly<AY-42)return null;let e=0,r=0;for(let i=1;i<9;i++){e|=q.m[lin+lx-i];r|=q.m[lin+lx+i]}if(!e||!r)return null}
  if(deitado(z))return'chao';const c=cabeca(z);if(c&&Math.hypot(X-c[0],Y-c[1])<7.5)return'cabeca';return ly>AY-31?'perna':'corpo'}
function cano(g){const u=cl((60-g)/5,0,23),i=Math.min(22,u|0),k=u-i,A=PONTOS.cano[i],B=PONTOS.cano[i+1];return[A[0]+(B[0]-A[0])*k,A[1]+(B[1]-A[1])*k]}
// inclinação que faz a linha do cano passar pelo ponto (dx para a frente, dy acima do chão)
function inclina(dx,dy){if(dx<110){let b=999,m=0;for(let g=-55;g<=60;g+=.5){const c=cano(g),X=dx-c[0],Y=dy-c[1],e=Math.hypot(X,Y)<4?50:Math.abs(((Math.atan2(Y,X)*180/Math.PI-g+540)%360)-180);if(e<b){b=e;m=g}}return m}let w=Math.atan2(dy-66,dx)*180/Math.PI;for(let i=0;i<5;i++){const c=cano(cl(w,-55,60));w=Math.atan2(dy-c[1],Math.max(5,dx-c[0]))*180/Math.PI}return cl(w,-55,60)}
// de frente, de costas e nas diagonais: o corpo vira para o zumbi que está sob a mira; sem ninguém, para onde a mira está em volta dele
// sem zumbi sob a mira, o ponto gira em volta dele: nunca entra no corpo, e o laser sai na linha do cano
function fora(h){if(h.foco&&h.foco.vivo)return h.ox;const k=h.oy+58,m=Math.max(48,14+(k>0?k*.95:-k*.62));return h.d*Math.max(h.d*h.ox,m)}
function vira(h){const px=h.x+h.ox,py=CH0+Z0+h.z+h.oy;let A=null,m=1;for(const z of ini){if(!z.vivo)continue;const k=z===h.foco?1.5:1,b=CH0+Z0+z.z,t=deitado(z)||z.a==='derr'?26:78,u=Math.abs(px-z.x)/(17*k),w=Math.abs(py-(b-t/2))/((t/2+7)*k),q=Math.max(u,w);if(q<m){m=q;A=z}}h.foco=A;
  const dx=A?Math.abs(A.x-h.x):Math.abs(fora(h)),dz=A?(A.z-h.z)*1.5:h.oy+58,g=Math.atan2(dx,dz)*180/Math.PI,v=h.vis??2;if(Math.abs(g-v*45)>29)h.vis=cl(Math.round(g/45),0,4);if(!A)h.vis=cl(h.vis??2,1,3);
  if(h.vis===undefined)h.vis=2;
  // o braço sobe ou desce até o cano ficar na linha do laser; se nesse lado do corpo não der, vira para o lado em que dá
  const v0=h.vis,d0=h.d,u=h.uv||[v0,d0];let mm=null;for(const d of A?[d0,-d0]:[d0])for(const q of A?[0,1,2,3,4]:[1,2,3]){h.d=d;const n=torto(h,q),c=Math.max(0,n[0]-3)*1.6+7*Math.abs(q-v0)+(d!==d0?9:0)-(q===u[0]&&d===u[1]?5:0);if(!mm||c<mm[0])mm=[c,q,d,n]}
  h.vis=mm[1];h.d=mm[2];h.uv=[mm[1],mm[2]];h.cego=mm[3][0]>10;
  if(h.vis!==2){const k=h.q8,n=mm[3];if(k===undefined||h.v8!==h.vis||h.vis===4||erro8(h,h.vis,k)>n[0]+2.2)h.q8=n[1];h.v8=h.vis}}
// quantos graus o cano da pose k fica fora da linha até a mira
function erro8(h,v,k){const c=PONTOS.cano8[v][k],X=h.d*fora(h)-c[0],Y=-h.oy-c[1],r=Math.hypot(X,Y);if(v===4&&-h.oy<c[1]+4)return 60;if(r<7)return 12;let e=Math.atan2(Y,X)*180/Math.PI-c[2];e=Math.abs(((e+540)%360)-180);return e}
function torto(h,v){if(v===2){const X=h.d*fora(h),g=inclina(X,-h.oy),c=cano(g);return[Math.abs(Math.atan2(-h.oy-c[1],X-c[0])*180/Math.PI-g),12]}if(v===4&&-h.oy<84)return[11,11];let b=[999,11];for(let k=0;k<23;k++){const e=erro8(h,v,k);if(e<b[0])b=[e,k]}return b}
function laser8(h){const chao=CH0+Z0+h.z,b=h.bal||[0,0],px=h.x+fora(h)+b[0],py=chao+h.oy+b[1]-h.coice,c=PONTOS.cano8[h.vis][h.q8??11],x0=h.x+h.d*c[0],y0=chao-c[1],fundo=h.vis>2;
  let ux=px-x0,uy=py-y0,D=Math.hypot(ux,uy);if(D<6){ux=h.vis%4?h.d*.7:0;uy=fundo?-1:1;D=Math.max(6,D);const m=Math.hypot(ux,uy);ux/=m;uy/=m}else{ux/=D;uy/=D}
  const g=Math.atan2(-uy,ux*h.d)*180/Math.PI,V=ini.filter(z=>z.vivo&&Math.abs(z.x-h.x)<560).sort((a,b)=>b.z-a.z);let alvo=null,cab=false;for(const z of V){const q=toca(z,px,py);if(q){alvo=z;cab=q==='cabeca';break}}
  const piso=Math.min(CH0+Z0+ZM+6,Math.max(chao+18,py+3)),R_=(X,Y,t,o)=>({x0,y0,px,py,x:X,y:Y,g,t,...o});let t=0;
  if(alvo&&(h.cego||D<16))return R_(px,py,D,{z:alvo,p:toca(alvo,px,py)}); // encostado: a bala pega onde a mira está

  for(;t<560;t++){const X=x0+ux*t,Y=y0+uy*t;if(X<cam||X>cam+VW||Y<0)break;
    if(!alvo&&fundo&&t>=D)return R_(X,Y,t,py>CH0+6?{chao:1}:{});if(!fundo&&Y>piso)return R_(X,Y,t,{chao:1});
    for(const z of V){if(alvo?z!==alvo&&Math.abs(z.z-(h.z+(alvo.z-h.z)*cl(t/D,0,1)))>11:fundo?z.z>h.z+3:z.z<h.z-3)continue;const p=toca(z,X,Y);if(p&&!(z===alvo&&(cab&&p!=='cabeca'||t<D-9))&&!(!alvo&&z===h.foco&&t<D-9))return R_(X,Y,t,{z,p})}}
  return R_(x0+ux*t,y0+uy*t,t,{})}
function laser(h){if(OP.oito&&(h.vis??2)!==2)return laser8(h);const chao=CH0+Z0+h.z,b=h.bal||[0,0],px=h.x+(OP.oito?fora(h):h.ox)+b[0],py=chao+h.oy+b[1]-h.coice,g=inclina((px-h.x)*h.d,chao-py),c=cano(g),r=g*Math.PI/180,ux=Math.cos(r)*h.d,uy=-Math.sin(r),x0=h.x+h.d*c[0],y0=chao-c[1],piso=Math.min(CH0+Z0+ZM+6,Math.max(chao+18,py+3));
  const V=ini.filter(z=>z.vivo&&Math.abs(z.x-h.x)<560).sort((a,b)=>b.z-a.z);
  // o ponto está em cima de alguém: a bala vai até ele, na profundidade dele, e só para em quem estiver mesmo no caminho
  let alvo=null,cab=false;for(const z of V){const q=toca(z,px,py);if(q){alvo=z;cab=q==='cabeca';break}}const D=Math.max(1,Math.hypot(px-x0,py-y0));let t=-22;
  for(;t<560;t++){const X=x0+ux*t,Y=y0+uy*t;if(X<cam||X>cam+VW||Y<0)break;if(Y>piso||t>0&&paredeNoTiro(h,x0,X,Y))return{x0,y0,px,py,x:X,y:Y,g,t,chao:1};for(const z of V){if(alvo&&z!==alvo&&Math.abs(z.z-(h.z+(alvo.z-h.z)*cl(t/D,0,1)))>11)continue;const p=toca(z,X,Y);if(p&&!(z===alvo&&cab&&p!=='cabeca'))return{x0,y0,px,py,x:X,y:Y,g,t,z,p}}}
  return{x0,y0,px,py,x:x0+ux*t,y:y0+uy*t,g,t}}
// a mão: treme mais quando mexe, anda, atira ou apanha, e firma se segurar parado
function aponta(h,dt){const a=h.ox,b=h.oy;
  const sx=(SETA.Right?1:0)-(SETA.Left?1:0),sy=(SETA.Down?1:0)-(SETA.Up?1:0);if(sx||sy){MX.on=false;h.seg=(h.seg||0)+dt;const v=(22+190*Math.min(1,h.seg/.5)**1.6)*dt;h.ox+=sx*v;h.oy+=sy*v}else h.seg=0;
  // na câmera lenta a mira acompanha a cabeça dele, até o jogador mexer nela
  if(h.contra){const q=lento>0&&h.contra.vivo&&!MX.on&&!sx&&!sy&&DEDO.id===null&&sm.id===null&&cabeca(h.contra);if(q){h.ox=q[0]-h.x;h.oy=q[1]-CH0-Z0-h.z}else h.contra=null}
  // curva: pouco inclinado move devagar para acertar a cabeça; em cima de um zumbi a mira freia um pouco
  {const m=Math.hypot(sm.x,sm.y);if(m>.12){MX.on=false;const u=(m-.12)/.88,v=(18+300*u**1.8)*(laser(h).z?.6:1)*dt/m;h.ox+=sm.x*v;h.oy+=sm.y*v}}
  if(MX.on){const k=Math.min(1,16*dt);h.ox+=cl((MX.x+cam-h.x-h.ox)*k,-900*dt,900*dt);h.oy+=cl((MX.y-CH0-Z0-h.z-h.oy)*k,-900*dt,900*dt)}
  h.ox=cl(h.ox,cam+6-h.x,cam+VW-6-h.x);h.oy=cl(h.oy,8-CH0-Z0-h.z,ZM+10-h.z);
  if(Math.abs(h.ox)>(OP.oito&&(h.vis??2)%4===0?16:7)&&(h.ox>0?1:-1)!==h.d)h.d=h.ox>0?1:-1;if(OP.oito)vira(h);
  const v=Math.hypot(h.ox-a,h.oy-b)/dt,anda=Math.hypot(h.vx,h.vz)>8;h.calmo=cl(h.calmo+(v>70?-2.2:v>25?.1:anda?(h.calmo>.45?-1.2:.5):.95)*dt,0,1);h.coice=ap(h.coice,0,(24+h.coice*9)*dt);
  const D=cl(Math.hypot(h.ox,h.oy+66),60,320),q=(.28+1.35*(1-h.calmo)**1.4)*Math.PI/180*D,o=Math.sin(T*2.1)*.62+Math.sin(T*4.7+1.3)*.34+Math.sin(T*12.7+.4)*.2,l=Math.sin(T*1.6+2)*.6+Math.sin(T*3.9)*.3;h.bal=[q*l*.8,q*o];
  if(OP.oito&&(h.vis??2)!==2){h.qm=12;return}
  const u=(60-laser(h).g)/5;if(h.qm===undefined||Math.abs(u-h.qm)>.62)h.qm=cl(Math.round(u),0,23)}
// anda devagar com a arma apontada; de costas é mais lento. As pernas avançam ou voltam pela distância andada
function passeia(h,ix,iz,dt,pode){const A=OP.oito?(h.vis??2)*Math.PI/4:Math.PI/2,fx=Math.sin(A)*h.d,fz=Math.cos(A),f=pode?(ix*fx+iz*fz<-.15?30:40):0;h.vx=ap(h.vx,ix*f,(f?300:420)*dt);h.vz=ap(h.vz,iz*f*.75,(f?300:420)*dt);
  const dx=h.x-(h.ax??h.x),dz=(h.z-(h.az??h.z))*1.5;h.ax=h.x;h.az=h.z;const D=Math.min(4,Math.hypot(dx,dz));h.anda=Math.hypot(h.vx,h.vz)>6;if(!h.anda){h.fm=.27;return}
  const p=h.fm??.27;h.fm=(p+(dx*fx+dz*fz<-.02?-1:1)*D/CICLO.walk+1)%1;if(((p+.75)%1*2|0)!==((h.fm+.75)%1*2|0))S.passo()}
// esquiva perfeita: apertar Esquiva na hora do bote deixa tudo lento e a mira já vai para a cabeça dele
let lento=0;
function bote(h){return ini.find(z=>z.vivo&&z.a==='atk'&&!z.hit&&(z.f===2||(z.f===1&&z.t>.07))&&Math.abs(z.x-h.x)<48&&Math.abs(z.z-h.z)<14)}
function perfeita(h,ar){if(!(P1.dod>0)||ar||h.a==='hurt'||h.a==='die'||h.a==='dod')return false;const z=bote(h);if(!z)return false;P1.dod=0;h.contra=z;h.d=z.x>h.x?1:-1;h.dx=-h.d*.8;h.dz=h.z>ZM/2?-.7:.7;poe(h,'dod');h.inv=Math.max(h.inv,.7);lento=1.5;S.pulo();poeira(h.x,h.z,9);if(toque)mirT=true;return true}
function mirando(h,ix,iz,ar,dt){
  const quer=(K.mira||mirT)&&!ar,na=h.a==='mira'||h.a==='tiro'||h.a==='rec'||h.a==='saca';
  if(!na){if(P1.rec>0&&!ar&&h.a!=='atk'&&h.a!=='dod'){P1.rec=0;if(recarrega(h))return true}
    if(!quer||h.a==='atk'||h.a==='dod')return false;poe(h,'saca');if(!MX.bt)MX.on=false;{const o=[[95,24],[95,24],[150,-64],[90,-150],[90,-150]][OP.oito?h.vis??2:2];h.ox=h.d*o[0];h.oy=o[1]}h.foco=null;h.uv=null;h.q8=11;h.calmo=h.coice=0;h.bal=[0,0];h.qm=12;h.anda=false;h.ax=h.x;h.az=h.z;h.fm=.27;{const q=h.contra&&h.contra.vivo&&lento>0&&cabeca(h.contra);if(q){h.ox=q[0]-h.x;h.oy=q[1]-CH0-Z0-h.z;h.d=h.ox>0?1:-1;h.calmo=1;MX.on=false}else h.contra=null}S.saca();if(!ensinou){ensinou=true;aviso(toque?(OP.arrasta?'Arraste na direita para mirar':'Mire com o analógico da direita'):'Mouse ou setas miram. WASD anda',3.4)}}
  // quem mira com as setas anda com WASD; as setas não movem o corpo aqui
  if(SETA.Left||SETA.Right){if(!st.x)ix=0}if(SETA.Up||SETA.Down){if(!st.y)iz=0}
  passeia(h,ix,iz,dt,h.a!=='saca');
  if(P1.dod>0&&!(h.cdd>0)){P1.dod=0;mirT=false;h.dx=ix||iz?ix:-h.d;h.dz=iz;poe(h,'dod');h.inv=Math.max(h.inv,.3);S.pulo();poeira(h.x,h.z,7);return true}
  if(h.a==='saca'){h.f=Math.min(4,h.t/.034|0);if(h.t>.165)(poe(h,'mira'),h.f=h.qm??12);return true}
  if(h.a==='rec'){h.f=Math.min(7,h.t/.18|0);if(h.t>.36&&!h.r1){h.r1=1;S.pente();part.push({x:h.x+h.d*14,z:h.z,y:42,vx:h.d*8,vy:0,vz:4,c:'#23242b',s:3,v:1,po:0,capsula:1})}if(h.t>.95&&h.r1===1){h.r1=2;S.pente()}
    if(h.t>1.4){const n=Math.min(PENTE-h.pente,h.res);h.pente+=n;h.res-=n;S.ferrolho();h.calmo=0;poe(h,quer?'mira':'idle')}return true}
  aponta(h,dt);if(h.a==='tiro'){h.f=h.qt;if(h.t>.2){(poe(h,'mira'),h.f=h.qm??12);h.f=h.qm}return true}
  h.f=h.qm;if(!quer){poe(h,'idle');return false}
  if((P1.rec>0)){P1.rec=0;recarrega(h);return true}
  if(P1.atk>0){P1.atk=0;if(h.pente<=0){S.seco();if(h.res>0)recarrega(h);else aviso('Sem munição. Use a faca',1.6)}else atira(h)}
  return true}
function recarrega(h){if(h.pente>=PENTE)return false;if(h.res<=0){S.seco();aviso('Você não tem mais balas',1.6);return false}h.r1=0;poe(h,'rec');return true}
function atira(h){h.pente--;const L=laser(h),bx=L.x0,by=L.y0,alto=CH0+Z0+h.z-by;poe(h,'tiro');h.f=h.qt=h.qm;h.fogo=L;S.tiro();tremor=Math.max(tremor,3.5);clar=.06;h.vx=-h.d*22;h.calmo=0;h.coice=cl(Math.hypot(L.px-L.x0,L.py-L.y0)*.12,9,30);h.oy-=2;
  part.push({x:OP.oito&&h.vis!==2?bx:h.x+h.d*24,z:h.z,y:alto+2,vx:-h.d*R(28,55),vy:R(70,110),vz:R(4,14),c:'#dcb060',s:2,v:1.4,capsula:1});for(let i=0;i<7;i++)part.push({x:bx,z:h.z,y:alto,vx:h.d*R(4,40),vy:R(4,22),vz:0,c:i%2?'#b6b8ac':'#8f938c',s:i%3?1:2,v:R(.25,.6),po:1});
  for(const q of ini)if(q.dorme&&q.a!=='chao'&&Math.abs(q.x-h.x)<330&&alvoZ(q)[2])q.dorme=false;
  if(L.t>4)risco={x0:bx,y0:by,x1:L.x,y1:L.y,v:.05};
  if(L.z){const p=L.p,z=L.z;fere(z,p==='cabeca'?9:p==='chao'?2:1,{tiro:1,alt:p==='perna'?2:p==='cabeca'?0:1,fim:p==='cabeca',hx:L.x,hy:CH0+Z0+z.z-L.y})}
  else if(L.chao)poeira(L.x,L.y-CH0-Z0,9)}
let clar=0,risco=null;
// herói: a animação avança pela distância que o corpo andou de verdade, assim o pé apoiado não escorrega
const CICLO={walk:61.39,run:104};
function pisa(h,a){const D=Math.hypot(h.x-(h.px??h.x),(h.z-(h.pz??h.z))*1.5);h.px=h.x;h.pz=h.z;const p=h.fase??.02;h.fase=(p+Math.min(D,6)/CICLO[a])%1;poe(h,a);h.f=h.fase*24|0;
  if(((p+.75)%1*2|0)!==((h.fase+.75)%1*2|0)){S.passo();if(a==='run')poeira(h.x-h.d*6,h.z,2)}}
// zumbi: um ciclo é o passo grande da perna boa mais o arrasto da ruim, contado pela distância andada
const MANCO={morto:44.51,morta:39.53};
function manca(e){const D=Math.hypot(e.x-(e.px??e.x),e.z-(e.pz??e.z));e.px=e.x;e.pz=e.z;e.fase=((e.fase??Math.random())+Math.min(D,3)/MANCO[e.n])%1;poe(e,'walk');e.f=e.fase*24|0}
function bate(ar){const h=her;for(const z of ini){if(!z.vivo||z.a==='chao'||z.ult===h.gid)continue;const dx=(z.x-h.x)*h.d;if(dx>-10&&dx<38&&Math.abs(z.z-h.z)<14){z.ult=h.gid;fere(z,ar||deitado(z)?2:1)}}}
function fere(z,n,o={}){const chao=deitado(z);z.hp-=n;z.dorme=false;z.fl=.09;if(!chao)z.d=her.x>z.x?1:-1;if(OP.oito&&!chao){const q=Math.atan2(Math.abs(her.x-z.x),(her.z-z.z)*1.5)*180/Math.PI;z.vis=cl(Math.round(q/45),0,4);z.gx=Math.sin(q/57.3)*z.d;z.gz=Math.cos(q/57.3)}const d=her.d,alt=chao?6:48,morre=z.hp<=0;if(!chao)z.vx=d*(o.tiro?(morre?95:55):morre?180:155);z.vz=0;
  sangue(o.tiro?o.hx+d*3:z.x+d*4,z.z,o.tiro?o.hy:alt,d,o.fim?40:morre?26:14);S.acerta();pausa=o.fim?.13:o.tiro?(morre?.1:.065):morre?.15:.1;tremor=Math.max(tremor,o.tiro?(morre?5:3):morre?6.5:4.5);if(!o.tiro){her.vx*=.25;if(!chao)poeira(z.x-d*6,z.z,5)}
  if(morre){z.vivo=false;if(lento>.3)lento=.3;abates++;poe(z,'die');z.tq=0;if(chao){z.f=FIMQ;mancha(z.x-z.d*18,z.z,9);poca(z.x-z.d*14,z.z,R(13,18))}S.gemido(o.fim?.12:.35)}
  else if(chao){if(z.a==='chao')poe(z,'ergue')}
  else if(o.tiro&&o.alt===2){(poe(z,'derr'),z.tq=0);z.vx=0;S.gemido(.35)}
  else poe(z,'hurt')}
// queda do zumbi: 13 quadros, costas batem no 9 e o resto é o corpo assentando
const TQ=[.055,.05,.05,.05,.05,.045,.045,.04,.04,.05,.06,.075],CAIU=9,FIMQ=12;
function tomba(z,dt){z.tq=(z.tq||0)+dt;let t=z.tq,f=0;while(f<FIMQ&&t>TQ[f])t-=TQ[f++];if(f>=CAIU&&z.f<CAIU){S.cai();poeira(z.x-z.d*16,z.z,8);tremor=Math.max(tremor,2);z.f=f;return true}z.f=f;return false}
// o zumbi vira devagar para onde anda; parado, vira para o detetive
function giraZ(z,vx,vz,dt){if(!OP.oito){z.vis=2;return}const m=Math.hypot(vx,vz*1.5);if(m<4)return;const k=Math.min(1,dt*5);z.gx=(z.gx??z.d)+(vx/m-(z.gx??z.d))*k;z.gz=(z.gz??0)+(vz*1.5/m-(z.gz??0))*k;
  z.gt=(z.gt||0)-dt;if(z.gt>0)return;const g=Math.atan2(Math.abs(z.gx),z.gz)*180/Math.PI,v=z.vis??2,d=z.d;if(Math.abs(g-v*45)>30)z.vis=cl(Math.round(g/45),0,4);if(Math.abs(z.gx)>(z.vis%4?.12:.3))z.d=z.gx>0?1:-1;if(z.vis!==v||z.d!==d)z.gt=.2}
function zumbi(z,dt){const h=her;z.t+=dt;z.fl=Math.max(0,z.fl-dt);
  if(z.a==='die'){if(z.f<FIMQ&&tomba(z,dt)){mancha(z.x-z.d*22,z.z,9);poca(z.x-z.d*14,z.z,R(13,18))}z.vx=ap(z.vx,0,240*dt);z.vz=0;move(z,dt);return}
  const[tX_,tZ_,junto]=alvoZ(z),dx=tX_-z.x,dz=tZ_-z.z,D=Math.abs(dx);z.ger-=dt;if(z.ger<0&&D<360&&z.a!=='chao'){z.ger=R(3,8);S.gemido(cl(.32-D/1300,.04,.3))}
  if(z.a==='derr'){tomba(z,dt);if(z.t>2.3){poe(z,'ergue');z.f=FIMQ;S.gemido(.35)}return}
  if(z.a==='chao'){z.f=FIMQ;if(D<105){poe(z,'ergue');S.gemido(.4)}return}
  if(z.a==='ergue'){z.f=Math.max(0,FIMQ-(z.t/.85*13|0));if(z.t>.85){z.dorme=false;poe(z,'idle')}return}
  if(z.a==='hurt'){z.vx=ap(z.vx,0,340*dt);move(z,dt);if(z.t>.34)poe(z,'idle'),z.cd=Math.max(z.cd,.3);return}
  if(z.a==='atk'){const Q=DUR.zatk;if(z.t>Q[z.f]){z.t-=Q[z.f];z.f++;if(z.f===3)z.vx=z.d*120;if(z.f>4){poe(z,'idle');z.cd=R(.8,1.5);z.vx=0;return}}z.vx=ap(z.vx,0,300*dt);z.vz=0;move(z,dt);
    if(z.f===3&&!z.hit&&dx*z.d>-8&&dx*z.d<40&&Math.abs(dz)<12&&h.y<20&&h.inv<=0&&h.a!=='die'){z.hit=1;h.hp--;h.inv=1.1;h.fl=.1;h.vx=z.d*130;h.d=-z.d;S.dano();tremor=6;pausa=.08;sangue(h.x,h.z,56,z.d,h.hp<=0?26:15);poe(h,h.hp<=0?'die':'hurt');if(h.hp>0&&!dicaEsq){dicaEsq=true;aviso(toque?'Aperte Esquiva na hora do bote':'Espaço na hora do bote: esquiva',3)}}return}
  if(z.dorme){z.f=(z.t*4|0)%8;if(junto&&D<210&&h.a!=='die')z.dorme=false,S.gemido(.35);return}
  if(h.a==='die'){poe(z,'idle');z.f=(z.t*4|0)%8;return}
  z.cd-=dt;const atac=ini.filter(q=>q.vivo&&q.a==='atk').length,perto=junto&&D<31&&Math.abs(dz)<8;if(D>4&&(perto||!OP.oito))z.d=dx>0?1:-1;if(perto){z.vis=2;z.gx=z.d;z.gz=0}
  if(perto&&z.cd<=0&&atac<2){poe(z,'atk');S.gemido(.3);return}
  let tx=junto?dx-Math.sign(dx)*26:dx,tz=dz;if(z.cd>.25&&D<70)tx=dx-Math.sign(dx)*48;
  for(const q of ini)if(q!==z&&q.vivo&&q.a!=='chao'){const ex=z.x-q.x,ez=(z.z-q.z)*2,r=Math.hypot(ex,ez);if(r<26&&r>0){tx+=ex/r*30;tz+=ez/r*14}}
  if(z.desv>0){z.desv-=dt;tz=z.dl*30}
  const r=Math.hypot(tx,tz*1.3);if(r>5){z.vx=ap(z.vx,tx/r*z.vel,160*dt);z.vz=ap(z.vz,tz/r*z.vel*.75,160*dt);manca(z);giraZ(z,z.vx,z.vz,dt);if(move(z,dt)&&!(z.desv>0)){z.desv=.7;z.dl=z.z>ZM/2?-1:1}}else{z.vx=z.vz=0;poe(z,'idle');giraZ(z,dx,dz,dt);z.f=(z.t*4|0)%8}}
const VIRA={idle:1,walk:1,run:1,mira:1,tiro:1,saca:1,rec:1};let gid=0;const poe0=poe;poe=function(e,a){if(e===her?!VIRA[a]:a!=='idle'&&a!=='walk'&&a!=='hurt'){e.vis=2;if(e!==her){e.gx=e.d;e.gz=0}}if(e===her&&a==='atk')e.gid=++gid;poe0(e,a)};
function passo(dt){if(aberto||lendo)return;T+=dt;if(msgT>0){msgT-=dt;if(msgT<=0)$('aviso').style.opacity=0}
  clar=Math.max(0,clar-dt);if(risco&&(risco.v-=dt)<=0)risco=null;tremor=Math.max(0,tremor-dt*16);if(pausa>0){pausa-=dt;return}
  if(estado==='saindo'){portaA+=dt;const h=her,k=Math.min(1,dt*7);if(h.z>-6||Math.abs(PORTA.x-h.x)>2){const dx=(PORTA.x-h.x)*k;h.x+=dx;h.z=ap(h.z,-7,46*dt);h.y=cl((26-h.z)*.5,0,12);anim(h,46*dt)}if(portaA>1.25)entraCasa();return}
  if(estado!=='joga')return;heroi(dt);if(estado!=='joga')return;const real=dt;if(lento>0){lento-=dt;dt*=.3}for(const z of ini)zumbi(z,dt);
  cresce(dt);for(const p of part){p.v-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;p.vy-=(p.po?40:420)*dt;if(p.y<=0&&p.capsula&&!p.q){p.q=1;p.y=.1;p.vy=38;p.vx*=.4;continue}if(p.y<=0){p.v=0;if(!p.po){dg.fillStyle=p.c;dg.fillRect(p.x|0,Z0+p.z|0,p.s+(Math.random()*3|0)+(p.sg?p.s:0),p.s>2?2:1)}}}part=part.filter(p=>p.v>0);
  dt=real;for(const k in P1)P1[k]=Math.max(0,P1[k]-dt);
  const a=cl(her.x-VW*.5+her.d*56+her.vx*.25,ondaF===1&&!(CA&&!CA.fora)?Math.min(1760,LW-VW):0,LW-VW);cam+=(a-cam)*Math.min(1,dt*3.2);if(CA&&!CA.fora)passaCasa(dt);$('vida').style.width=her.hp/her.max*100+'%';hud()}
let hudA='';function hud(){const m=!!(K.mira||mirT),t=her.pente+'|'+her.res+'|'+m+'|'+her.pente;if(t===hudA)return;hudA=t;$('pente').textContent=her.pente;$('res').textContent=her.res;$('pente').classList.toggle('vazio',her.pente<=2);document.body.classList.toggle('mirando',m);$('b1').textContent=m?'Atirar':'Golpe';$('b2').textContent=m?'Recar\u00adregar':'Pular';$('bmira').textContent=m?'Baixar':'Mirar'}
// ---------- desenho
function lamina(i,x,y){const w=i.width;for(let a=-Math.round(x);a<VW;a+=w)g.drawImage(i,a,y)}
const BR={};function clarao(n){if(BR[n])return BR[n];const c=document.createElement('canvas');c.width=I[n].width;c.height=I[n].height;const q=c.getContext('2d');q.drawImage(I[n],0,0);q.globalCompositeOperation='source-in';q.fillStyle='#e9dcc0';q.fillRect(0,0,c.width,c.height);return BR[n]=c}
function desenhaCorpo(im,sx,sy,P,f){const CINT=f<0?60:52;if(P<0){g.drawImage(im,sx,sy,FW,FH,-AX,-AY,FW,FH);return}const q=(x,y,w,h,X=sx,Y=sy)=>g.drawImage(im,X+x,Y+y,w,h,x-AX,y-AY,w,h);
  q(0,CINT,FW,FH-CINT,P%10*FW,(P/10|0)*FH);q(0,0,FW,CINT);if(f<0)return;q(76,CINT,FW-76,20);q(0,CINT,53,14);if(f>17)q(68,CINT,8,9)}
function boneco(e,cx){const[a,f]=pose(e);const F8=e.n+'8',o8=OP.oito&&(e.vis??2)!==2&&!!(META[F8]&&META[F8][a+e.vis]),M=o8?META[F8][a+e.vis]:META[e.n][a],k=M[0]+(o8?(a==='idle'?f>>1:a==='mira'||a==='tiro'?e.q8??11:f)%M[1]:Math.min(f,M[1]-1)),sx=k%10*FW,sy=(k/10|0)*FH,x=Math.round(e.x-cx-(a==='die'&&e!==her&&f>3?e.d*18:0)),y=Math.round(CH0+Z0+e.z-e.y);if(x<-90||x>VW+90)return;
  const deit=a==='die'&&f>(e===her?13:7),cai=a==='die'&&f>(e===her?6:3)&&!deit,w=deit?38:cai?(e===her?24:14+f*2):cl(17-e.y*.15,8,17),yy=Math.round(CH0+Z0+e.z);g.fillStyle=e.semS||estado==='saindo'&&e===her?'rgba(0,0,0,0)':'rgba(35,28,34,.42)';const s0=e!==her&&(deit||cai)?e.d*19:0;g.fillRect(x-w+s0|0,yy-1,w*2|0,2);g.fillRect(x-w*.7+s0|0,yy-2,w*1.4|0,4);
  if(e===her&&e.inv>0&&e.a!=='dod'&&e.a!=='die'&&e.a!=='hurt'&&(T*16|0)%2)return;g.save();g.translate(x,y);if(e.d<0)g.scale(-1,1);const P=e===her&&e.anda&&(e.a==='mira'||e.a==='tiro'||e.a==='rec')?(o8?META.heroi8['anda'+e.vis]:META.heroi.anda)[0]+(e.fm*24|0):-1;desenhaCorpo(I[o8?F8:e.n],sx,sy,P,o8?-1:f);if(e.fl>0){g.globalAlpha=.45;desenhaCorpo(clarao(o8?F8:e.n),sx,sy,P,o8?-1:f);g.globalAlpha=1}g.restore();if(e===her&&a==='die')solto(e,x,y)}
const nev=[];function fazNevoa(){for(let k=0;k<2;k++){const c=document.createElement('canvas');c.width=900;c.height=60;const q=c.getContext('2d');q.fillStyle=k?'#9fb3a4':'#b6c7b4';for(let x=0;x<900;x+=3){const a=(Math.sin(x/900*12.566+k)+Math.sin(x/900*31.416+2*k)+Math.sin(x/900*69.12))*.17+.5;const h=Math.round(a*17)*2;for(let j=0;j<h;j+=2){q.globalAlpha=.05+.10*(1-j/h);q.fillRect(x,30-h/2+j,3,2)}}nev.push(c)}}
// o laser e o clarão ficam atrás do corpo quando ele está de costas
function raio(c){if(her.a!=='mira')return;const L=laser(her);if(OP.oito&&her.cego&&her.foco){ponto_(c,L);return}
    g.fillStyle='#ff2f22';const dx=L.x-L.x0,dy=L.y-L.y0,n=L.t|0;for(let i=1;i<n;i++){const k=i/n,po=Math.sin(i*.37+T*5)+Math.sin(i*.11-T*3.1);g.globalAlpha=cl(.42-.16*k+po*.09,.12,.7);g.fillRect(Math.round(L.x0+dx*k-c),Math.round(L.y0+dy*k),1,1)}g.globalAlpha=1;ponto_(c,L)}
function ponto_(c,L=laser(her)){g.fillStyle='#ff2f22';
    if(L.z||L.chao){const x=Math.round(L.x-c),y=Math.round(L.y),b=(T*22|0)%3;g.globalAlpha=.3;g.fillRect(x-2,y-1,5,3);g.fillRect(x-1,y-2,3,5);g.globalAlpha=1;g.fillRect(x-1,y-(b?1:0),3,b?3:2);g.fillStyle='#ffe3da';g.fillRect(x,y,1,1)}g.globalAlpha=1}
function brilho(c){if(clar>0&&her.fogo){const h=her,q=h.fogo,L=(w,a,q)=>g.fillRect(a,-q,w,q*2);g.save();g.translate(Math.round(q.x0-c)+h.d*3,Math.round(q.y0));g.scale(h.d,1);g.rotate(-q.g*Math.PI/180);g.fillStyle='#e8893a';L(13,0,3);L(5,3,6);g.fillStyle='#ffd77a';L(10,0,2);L(4,2,4);g.fillStyle='#fff8e0';L(6,0,1);g.restore();const x=Math.round(q.x0-c)+h.d*3,y=Math.round(q.y0);g.globalCompositeOperation='lighter';for(const r of [34,25,17,10]){g.fillStyle='rgba(255,170,80,.055)';for(let j=-r;j<r;j+=3){const w=Math.round(Math.sqrt(r*r-j*j)/3)*3;g.fillRect(x-w,y+j,w*2,3)}}g.globalCompositeOperation='source-over'}}
function efeitos(c,costas){
  for(const p of part){g.fillStyle=p.c;{const X=Math.round(p.x-c),Y=Math.round(CH0+Z0+p.z-p.y);g.fillRect(X,Y,p.s,p.s);if(p.sg&&p.s>1)g.fillRect(X-Math.sign(p.vx),Y+(p.vy>30?1:p.vy<-60?-1:0),p.s,p.s-1)}}
  if(risco){const q=risco,n=Math.ceil(Math.hypot(q.x1-q.x0,q.y1-q.y0)/3);for(let i=0;i<n;i++)if((i*7)%5>1){const k=i/n;g.fillStyle=k<.3?'#fff0c0':'#e3c98f';g.fillRect(Math.round(q.x0+(q.x1-q.x0)*k-c),Math.round(q.y0+(q.y1-q.y0)*k),3,1)}}
  if(!costas)brilho(c);
  // laser: linha fraca com poeira passando, ponto forte onde encosta
  if(her.a==='mira'){const L=laser(her);her.mira=L;{const x=Math.round(L.px-c),y=Math.round(L.py),k=3+Math.round((1-her.calmo)*5);for(const[w,a,o]of[['#1a1518',.7,1],['#fff1dc',1,0]]){g.globalAlpha=a;g.fillStyle=w;const q=(X,Y,l,m)=>g.fillRect(x+X-o,y+Y-o,l+2*o,m+2*o);q(-k-4,0,4,1);q(k+1,0,4,1);q(0,-k-4,1,4);q(0,k+1,1,4)}g.globalAlpha=1}
  if(!costas)raio(c)}
}
function lentidao(){
  if(lento>0){const v=cl(lento*4,0,1);g.fillStyle=`rgba(38,62,92,${.2*v})`;g.fillRect(0,0,VW,VH);for(let i=0;i<6;i++){g.fillStyle=`rgba(16,20,30,${.13*v})`;const k=(6-i)*9;g.fillRect(0,0,VW,k);g.fillRect(0,VH-k,VW,k);g.fillRect(0,0,k*2,VH);g.fillRect(VW-k*2,0,k*2,VH)}}
}
// ---------- a casa por dentro: três andares em corte. X e fundo em metros; 42 px por metro
const AP=224,PB=60,mX=(x,z)=>(x-PB+(z+12)*.3913)/42,pX=(X,z)=>PB+42*X-(z+12)*.3913,mD=z=>(z+12)/23,zD=d=>d*23-12;
let CA=null,FORA=null,lendo=null,leT=0;const VAO=[1.62,2.6];
// salas de cada andar e móveis que barram: [x0,x1,fundo0,fundo1]
const ANDAR=[
 {salas:[[0,7],[7,12],[12,19]],div:[[7,'div1','folha'],[12,'div2']],mov:[[.3,1.8,0,.5],[2.4,4.75,0,1.1],[3.3,3.9,0,1.85],[5.25,6.7,0,.75],[5.95,6.65,.9,1.5],[7.7,8.75,0,.55],[9.05,10.85,0,1.22],[12.3,12.95,0,.6],[13.1,15.3,0,1.15],[16.15,17.35,0,.6],[17.6,18.9,0,.72]],sol:[['cad',1.75],['grade',1.14]]},
 {salas:[[0,7],[7,12],[12,19]],div:[[7,'div1'],[12,'div2']],mov:[[.45,1.05,0,.85],[1.65,2.85,.9,2.05],[3.7,5.8,0,1.2],[5.95,6.85,0,.55],[7.5,9.1,0,1.15],[9.05,10.85,0,1.22],[12.25,13.15,0,.8],[13.3,16.1,0,.8],[16.2,17.3,0,.8],[17.4,18.65,0,.75],[15.1,16.9,1.85,2.85],[14.6,15.1,2.1,2.6]],sol:[['grade',1.14],['polt',2.0],['mesa',2.8]]},
 {salas:[[7,12],[12,19]],div:[[12,'div2']],mov:[[7.5,10.8,0,1.15],[11.1,11.8,0,.65],[12.6,14.6,0,.85],[14.9,16.6,0,.55],[17.0,18.25,0,1.25]],sol:[]}];
const tem=k=>CA.f.has(k),acha=k=>CA.f.add(k);
function balasCasa(k,n){acha(k);her.res+=n;S.pega();return n+' balas de pistola.'}
// o que dá para examinar. ver(): some ou muda conforme o que já foi feito
const PTS=[[
 {k:'porta',X:7.1,d:2.1,y:225,nome:'Abrir porta',ver:()=>!tem('aberta'),txt(){if(tem('chave')){acha('aberta');S.ferrolho();setTimeout(S.porta,200);return'A chave serviu. A porta está aberta.'}S.seco();return'Trancada. Precisa de uma chave.'}},
 {k:'foto1',X:16.5,d:.3,y:203,nome:'Ver porta-retrato',txt(){if(tem('foto1'))return'O porta-retrato está vazio.';acha('foto1');S.pega();return'Metade de uma foto rasgada. Mostra uma lareira de pedra.'+(tem('foto2')?JUNTA:' Falta a outra metade.')}},
 {k:'guarda',X:18.2,d:.6,y:165,nome:'Ver guarda-roupa',txt:()=>tem('guarda')?'Só cabides.':'Numa caixa de sapato, '+balasCasa('guarda',3)},
 {k:'cama',X:14.2,d:.9,y:225,nome:'Ver cama',txt:()=>'A cama está feita. Nada debaixo dela.'},
 {k:'comoda',X:8.2,d:.4,y:215,nome:'Ver cômoda',txt:()=>'Gavetas vazias.'},
 {k:'mural',X:3.3,d:.6,y:165,nome:'Ver mural',txt(){acha('mural');CA.fim=1;return'Um mapa do condado de Grey Fog, cinco fotos e linha vermelha ligando tudo. Era nisso que o detetive trabalhava.'}},
 {k:'maquina',X:4.45,d:1.0,y:212,nome:'Ver mesa',txt:()=>'Uma folha em branco na máquina de escrever. A lâmpada ainda está acesa.'},
 {k:'arquivo',X:5.8,d:.6,y:180,nome:'Ver arquivo',txt:()=>tem('arquivo')?'Pastas e mais pastas.':'Atrás das pastas, '+balasCasa('arquivo',4)},
 {k:'livros',X:1.05,d:.5,y:180,nome:'Ver estante',txt:()=>'Livros de investigação, todos gastos de tanto usar.'}],[
 {k:'sair',X:4.4,d:3.4,y:330,r:30,porta:1,nome:'Sair da cabana',faz:()=>saiCasa()},
 {k:'casaco',X:.75,d:.7,y:170,nome:'Ver casaco',txt:()=>'Um casaco e um chapéu. Os bolsos estão vazios.'},
 {k:'lareira',X:4.75,d:1.0,y:215,nome:'Ver lareira',txt(){if(tem('chave'))return'O buraco atrás da pedra está vazio.';if(tem('foto1')&&tem('foto2')){acha('chave');S.pega();return'A pedra marcada na foto está solta. Atrás dela tem uma chave.'}return tem('foto1')||tem('foto2')?'É a lareira da foto. Sem a outra metade, não dá para saber o que procurar.':'Apagada. As pedras parecem firmes.'}},
 {k:'livros2',X:6.35,d:.5,y:190,nome:'Ver estante',txt:()=>'Livros velhos cheios de pó.'},
 {k:'gelo',X:12.75,d:.7,y:190,nome:'Ver geladeira',txt:()=>'Desligada e vazia.'},
 {k:'pia',X:14.7,d:.7,y:220,nome:'Ver armário da pia',txt:()=>tem('pia')?'Só panos velhos.':'Atrás dos panos, '+balasCasa('pia',3)},
 {k:'fogao',X:16.75,d:.7,y:215,nome:'Ver fogão',txt:()=>'Frio.'},
 {k:'caixas',X:18.0,d:.7,y:215,nome:'Ver caixas',txt(){if(her.hp>=her.max)return'Tem um curativo aqui. Você não precisa dele agora.';if(tem('caixas'))return'Não sobrou nada útil.';acha('caixas');her.hp=Math.min(her.max,her.hp+3);S.cura();return'Um curativo. Você recuperou vida.'}}],[
 {k:'foto2',X:13.7,d:.7,y:205,nome:'Ver bancada',txt(){if(tem('foto2'))return'Ferramentas e uma caixa vermelha, vazia.';acha('foto2');S.pega();return'Metade de uma foto rasgada, com uma pedra circulada a caneta.'+(tem('foto1')?JUNTA:' Falta a outra metade.')}},
 {k:'vidros',X:15.75,d:.5,y:195,nome:'Ver prateleira',txt:()=>'Potes de conserva.'},
 {k:'caldeira',X:17.6,d:1.2,y:190,nome:'Ver caldeira',txt:()=>'Está acesa e esquenta o porão inteiro.'},
 {k:'lata',X:10.6,d:1.2,y:215,ver:()=>false}]];
const JUNTA=' As duas metades se encaixam: é a lareira da sala, com uma pedra marcada.';
// escadas: pé em 7,5 m, topo em 10,8 m, 128 px de subida
const PE=7.5,TOPO=10.8,ZE=2.3;
const ESC=[{de:1,para:0,nome:'Subir escada'},{de:2,para:1,nome:'Subir escada'},{de:0,para:1,nome:'Descer escada'},{de:1,para:2,nome:'Descer escada'}];
const salaDe=(k,x,z)=>{const X=mX(x,z),q=ANDAR[k].salas;for(let i=0;i<q.length;i++)if(X<q[i][1])return i;return q.length-1};
function aberta(k,D){return D[2]!=='folha'||tem('aberta')}
function livre(e,x,z){const X=mX(x,z),d=mD(z),A=ANDAR[CA.k],s=A.salas;if(X<s[0][0]+.3||X>18.7)return false;for(const D of A.div)if(Math.abs(X-D[0])<.26&&!(aberta(CA.k,D)&&d>VAO[0]&&d<VAO[1]))return false;for(const m of A.mov)if(X>m[0]-.12&&X<m[1]+.12&&d>m[2]-.05&&d<m[3]+.06)return false;return true}
function moveCasa(e,dt){const nx=e.x+e.vx*dt,nz=cl(e.z+e.vz*dt,0,ZM);if(!livre(e,e.x,e.z)){e.z=cl(e.z+50*dt,0,ZM);if(e.z>=ZM)e.x+=(e.x<440?1:-1)*50*dt;return false}let b=false;const z0=e.z;
  if(livre(e,nx,e.z))e.x=nx;else{b=true;const X=mX(nx,e.z),D=ANDAR[CA.k].div.find(D=>Math.abs(X-D[0])<.3);
    // encostou na parede perto da porta: escorrega até o vão
    if(D&&aberta(CA.k,D)&&Math.abs(e.vx)>8){const m=zD((VAO[0]+VAO[1])/2),v=Math.min(70,Math.abs(e.vx))*dt,z=ap(e.z,m,v),x=pX(mX(e.x,e.z),z);if(livre(e,x,z)){e.x=x;e.z=z;b=false}}
    else if(Math.abs(e.vx)>8&&!D){const z=e.z+48*dt;if(z<ZM&&!e.vz&&livre(e,e.x,z)&&mD(e.z)<1.7){e.z=z;b=false}}}
  // a conta do fundo sai da posição já corrigida pelo vão da porta
  {const z2=e.z!==z0?cl(e.z+Math.max(0,e.vz*Math.sign(e.z-z0))*Math.sign(e.z-z0)*dt,0,ZM):nz;const x2=pX(mX(e.x,e.z),z2);if(livre(e,e.x,z2))e.z=z2;else if(livre(e,x2,z2)){e.x=x2;e.z=z2}else b=true}return b}
// para onde o zumbi vai: se o detetive está em outro cômodo, procura a porta
function alvoZ(z){if(!CA)return[her.x,her.z,true];const a=salaDe(CA.k,z.x,z.z),b=salaDe(CA.k,her.x,her.z);if(a===b)return[her.x,her.z,true];const D=ANDAR[CA.k].div[b>a?a:a-1];if(!aberta(CA.k,D))return[z.x,z.z,false];const m=zD(2.1);return[pX(D[0],m)+(b>a?1:-1)*(Math.abs(z.z-m)<9?60:-6),m,false]}
function paredeNoTiro(h,x0,X,Y){if(!CA)return false;for(const D of ANDAR[CA.k].div){const p=pX(D[0],h.z);if((x0-p)*(X-p)<=0){const d=mD(h.z);if(!(aberta(CA.k,D)&&d>1.5&&d<2.7&&Y>CH0+Z0+h.z-90))return true}}return false}
function troca(k){CA.ini[CA.k]=ini.filter(z=>z.vivo||z.a==='die');CA.k=k;ini=CA.ini[k];decal=CA.dec[k];dg=decal.getContext('2d');part=[];pocas=[];risco=null}
function entraCasa(){const h=her;if(!CA||CA.fora){FORA={ini,decal,x:h.x};if(!CA){CA={k:1,f:new Set(),ini:[[],[],[]],dec:[0,1,2].map(()=>{const c=document.createElement('canvas');c.width=880;c.height=124;return c}),luz:[[0,0,0],[0,0,0],[0,0]],visto:[[0,0,0],[0,0,0],[0,0]]};CA.ini[2]=[ente('morto',pX(16.6,40),40,{hp:3,vel:32,d:-1,dorme:true,vis:2})]}}CA.fora=0;CA.k=1;LW=880;ini=CA.ini[1];decal=CA.dec[1];dg=decal.getContext('2d');part=[];pocas=[];risco=null;portaA=0;estado='joga';mirT=false;
  h.y=0;h.vx=h.vz=0;h.z=62;h.x=pX(4.4,62);h.px=h.pz=h.ax=h.az=undefined;h.esc=null;h.d=-1;poe(h,'idle');CA.cy=AP;CA.luz[1][0]=.2;CA.g={hp:h.hp,pente:h.pente,res:h.res};cam=cl(h.x-VW*.5,0,LW-VW);aviso('A cabana do detetive',2.6)}
function saiCasa(){const h=her;CA.ini[CA.k]=ini;CA.fora=1;LW=2400;ini=FORA.ini;decal=FORA.decal;dg=decal.getContext('2d');part=[];pocas=[];risco=null;S.porta();h.x=PORTA.x;h.z=30;h.vx=h.vz=0;h.px=h.pz=undefined;ondaF=2;cam=cl(h.x-VW*.5,0,LW-VW)}
function voltaCasa(){const q=CA.g;her=ente('heroi',0,40,{d:1,hp:6,max:6,ox:150,oy:-66,calmo:0,coice:0,pente:Math.max(4,q.pente),res:her.res,pegas:her.pegas});CA.ini[CA.k]=ini;for(const L of CA.ini)for(const z of L)if(z.vivo){z.hp=3;poe(z,'idle');z.dorme=true}CA.fora=0;const f=FORA;entraCasa();FORA=f}
function fala(t,s){lendo={t,s};leT=performance.now();const f=$('fala');f.children[0].textContent=t;f.children[1].textContent=s;f.children[2].textContent=toque?'Toque para continuar':'E para continuar';f.hidden=false;for(const k in K)if(k!=='mira')K[k]=0}
function fecha(){lendo=null;$('fala').hidden=true;for(const k in P1)P1[k]=0;if(CA&&CA.fim===1){CA.fim=2;estado='venceu';fim('Você achou o escritório','O detetive juntou tudo isso antes de morrer. Esta parte termina aqui.','Jogar de novo')}}
$('fala').addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();if(performance.now()-leT>250)fecha()});
// andando na escada: o corpo segue os degraus e a câmera acompanha
function naEscada(h,dt){const q=h.esc;if(!q)return false;const sobe=q.para<q.de,v=(K.run||Math.hypot(st.x,st.y)>.92?92:60)*dt;
  if(q.f===0){const X=sobe?PE+.02:TOPO+.02,tx=pX(X,ZE),D=Math.hypot(tx-h.x,(ZE-h.z)*1.5);if(D>2){const k=Math.min(1,v*1.3/D);const dx=(tx-h.x)*k;h.x+=dx;h.z+=(ZE-h.z)*k;if(Math.abs(dx)>.1)h.d=dx>0?1:-1;anim(h,v)}else{q.f=1;q.u=0;h.d=sobe?1:-1}}
  else if(q.f===1){q.u=Math.min(1,q.u+v/134);const a=sobe?q.u:1-q.u;h.x=pX(PE+(TOPO-PE)*a,ZE);h.z=ZE;h.alt=128*a;CA.cy=AP*(q.de+(q.para-q.de)*q.u*q.u*(3-2*q.u));anim(h,v*1.25);if(q.u>=.5&&CA.k===q.de)troca(q.para);if(q.u>=1){q.f=2;q.t=0}}
  else{const tx=pX(sobe?TOPO+.4:PE,sobe?26:22),tz=sobe?26:22,D=Math.hypot(tx-h.x,(tz-h.z)*1.5);if(D>2){const k=Math.min(1,v*1.3/D);h.x+=(tx-h.x)*k;h.z+=(tz-h.z)*k;anim(h,v)}else{h.esc=null;h.alt=0;h.vx=h.vz=0;h.px=h.pz=h.ax=h.az=undefined;poe(h,'idle')}}
  return true}
function anim(h,v){const p=h.fase??.02;h.fase=(p+v/61)%1;poe(h,'walk');h.f=h.fase*24|0;if(((p+.75)%1*2|0)!==((h.fase+.75)%1*2|0))S.passo()}
function usaCasa(h){const s=salaDe(CA.k,h.x,h.z),X=mX(h.x,h.z),d=mD(h.z);CA.visto[CA.k][s]=1;CA.foco=null;let m=1e9,dica='',F=null;
  if(h.a!=='mira'&&h.a!=='tiro'&&h.a!=='rec'&&h.a!=='die'){
  for(const e of ESC)if(e.de===CA.k){const ex=e.para<e.de?PE-.1:TOPO+.35,q=Math.hypot(X-ex,(d-.9)*.6);if(q<.85&&q<m){m=q;F=e}}
  for(const p of PTS[CA.k]){if(p.ver&&!p.ver())continue;if(!p.porta&&salaDe(CA.k,pX(p.X,20),20)!==s)continue;const q=Math.hypot(X-p.X,Math.max(0,d-p.d-.5)*.7);if(q<.75&&q+.05<m&&(!p.porta||d>2.9)){m=q;F=p;}}}
  if(F){dica=F.nome;CA.foco=F;if(P1.usa>0&&h.a!=='hurt'){P1.usa=0;if(F.para!==undefined){h.esc={...F,f:0};$('usar').hidden=true;$('dica').textContent='';h.vx=h.vz=0;mirT=false}else if(F.faz)F.faz();else{const t=F.txt();acha('l'+F.k);fala(F.nome.replace(/^(Ver|Abrir) /,'').replace(/^./,c=>c.toUpperCase()),t)}}}
  if(h.esc)return;const b=$('usar');b.textContent=dica.split(' ')[0];b.setAttribute('aria-label',dica||'Ação');b.hidden=!dica;$('dica').textContent=!dica?'':toque?dica:'E: '+dica.toLowerCase()}
function passaCasa(dt){if(!her.esc)CA.cy+=(CA.k*AP-CA.cy)*Math.min(1,dt*6);const s=salaDe(CA.k,her.x,her.z);CA.luz.forEach((L,k)=>L.forEach((v,i)=>{const a=k===CA.k&&i===s?1:CA.visto[k][i]?.5:.05;L[i]=ap(v,a,dt*2.2)}));
  const t=[tem('foto1')&&tem('foto2')?'Foto inteira':tem('foto1')||tem('foto2')?'Metade de foto':'',tem('chave')?'Chave':''].filter(Boolean).join(' · ');if($('itens').textContent!==t)$('itens').textContent=t}
// sombra do cômodo: mesmo recorte da sala, em preto
const SOMB={};function sombra(k,i){const id=k+'_'+i;if(SOMB[id])return SOMB[id];const[a,b]=ANDAR[k].salas[i],c=document.createElement('canvas');c.width=Math.round(42*(b-a))+42;c.height=AP;const q=c.getContext('2d');q.fillStyle='#0c0b10';const n=ANDAR[k].salas.length-1===i;
  for(let y=0;y<AP;y++){const Y=y+130,l=Y<=130?0:Math.min(38,Math.round((Y-130)*.3913)),r=n?(Y<246?-4:Math.min(38,Math.round((Y-246)*.3913))-4):l;q.fillRect(40-l,y,42*(b-a)+l-r,1)}return SOMB[id]=c}
function andarPor(k,c,oy){const N=['cima','terreo','baixo'][k],A=ANDAR[k],im=(n)=>{const o=CORTE[n];g.drawImage(I[n],o[0]-c,130+oy+o[1])};im(N+'_fundo');g.drawImage(CA.dec[k],c,0,VW,124,0,CH0+oy,VW,124);
  const E=[...(k===CA.k?ini:CA.ini[k]).map(z=>[z.z-(z.vivo?0:6),salaDe(k,z.x,z.z),()=>boneco(z,c)])];const h=her,q=h.esc;
  if(!q||q.f!==1){if(k===CA.k)E.push([h.z,salaDe(k,h.x,h.z),()=>boneco(h,c)])}
  else{const cima=Math.min(q.de,q.para),baixo=cima+1;if(k===cima||k===baixo)E.push([ZE,CA.k===2&&k===2?0:1-(k===2),()=>{g.save();g.beginPath();if(k===cima)g.rect(0,-400,VW,400+272);else g.rect(0,130,VW,400);g.clip();h.y=k===cima?h.alt-128:h.alt;h.semS=1;boneco(h,c);h.semS=0;h.y=0;g.restore()}])}
  for(const[n,d]of A.sol)E.push([zD(d),salaDe(k,CORTE[N+'_'+n][0]+20,20),()=>im(N+'_'+n)]);
  E.sort((a,b)=>a[1]-b[1]||a[0]-b[0]);g.save();g.translate(0,oy);oy=0;let i=0;
  for(let s=0;s<A.salas.length;s++){for(;i<E.length&&E[i][1]===s;i++)E[i][2]();const D=A.div.find(D=>D[0]===A.salas[s][1]);if(D){im(N+'_'+D[1]);if(D[2]&&!tem('aberta'))im(N+'_'+D[2])}}
  g.restore()}
function desenhaCasa(){const tx=Math.round((Math.random()-.5)*tremor*1.4),ty=Math.round((Math.random()-.5)*tremor),c=Math.round(cam)+tx,cy=Math.round(CA.cy);g.save();g.translate(0,ty);
  // lá fora, atrás da casa: a mesma mata da estrada
  const f=AP-cy;g.fillStyle='#b6c7b4';g.fillRect(0,-8,VW,VH+16);if(f>-260){lamina(I.longe,c*.16,f-6);lamina(I.meio1,c*.3,f-20);lamina(I.meio2,c*.5,f-58);g.fillStyle='#56696a';g.fillRect(0,f+196,VW,70)}
  if(cy<AP){const o=CORTE.teto_fundo;g.drawImage(I.teto_fundo,o[0]-c,12-cy+o[1])}
  {const y=Math.max(-8,f+262);g.fillStyle='#1b191e';g.fillRect(0,y,VW,VH-y+16);g.fillStyle='#242127';for(let j=0;j<16;j++)for(let i=0;i<7;i++){const X=(i*157+j*83)%900-c,Y=f+274+j*22;if(Y>y)g.fillRect(X,Y,18+(i*j*7)%34,3)}}
  for(let k=0;k<3;k++){const oy=k*AP-cy;if(oy>250||oy<-230-130)continue;andarPor(k,c,oy)}
  for(let k=0;k<3;k++)ANDAR[k].salas.forEach((s,i)=>{const v=1-CA.luz[k][i];if(v<.01)return;g.globalAlpha=v*.97;g.drawImage(sombra(k,i),PB+42*s[0]-40-c,130+k*AP-cy);g.globalAlpha=1});
  g.save();g.translate(0,CA.k*AP-cy);efeitos(c,false);
  // ponto claro no que ainda não foi visto neste cômodo
  if(!her.esc){const s=salaDe(CA.k,her.x,her.z);for(const p of PTS[CA.k]){if(p.porta||p.ver&&!p.ver()||tem('l'+p.k)&&p!==CA.foco)continue;if(salaDe(CA.k,pX(p.X,20),20)!==s)continue;const X=Math.round(pX(p.X,zD(p.d))-c),Y=Math.round(p.y+Math.sin(T*3+p.X)*1.4);g.fillStyle='#17151b';g.fillRect(X-2,Y-3,5,7);g.fillRect(X-3,Y-2,7,5);g.fillStyle=p===CA.foco?'#fff0b8':'#d9b070';g.fillRect(X-1,Y-2,3,5);g.fillRect(X-2,Y-1,5,3)}}
  g.restore();g.restore();lentidao()}
function desenha(){if(CA&&!CA.fora){desenhaCasa();return}const tx=Math.round((Math.random()-.5)*tremor*1.4),ty=Math.round((Math.random()-.5)*tremor),c=Math.round(cam)+tx;g.save();g.translate(0,ty);
  g.fillStyle='#b6c7b4';g.fillRect(0,-8,VW,40);g.fillStyle='#8fa293';g.fillRect(0,200,VW,60);{const x=-Math.round(c*.014),w=I.ceu.width;g.drawImage(I.ceu,x,12);if(x+w<VW){g.save();g.translate(x+2*w,12);g.scale(-1,1);g.drawImage(I.ceu,0,0);g.restore()}}
  lamina(I.longe,c*.16,-6);lamina(nev[0],(T*5+c*.2)%900,176);lamina(I.meio1,c*.3,-20);lamina(nev[1],(T*8+c*.36)%900,192);lamina(I.meio2,c*.5,-58);
  for(const [n,x] of COPAS){const X=Math.round(x*.86+40-c*.82);if(X<VW&&X>-400)g.drawImage(I[n],X,CH0+18-I[n].height)}
  lamina(nev[0],(T*11+c*.8)%900,206);g.drawImage(I.chao,c,0,VW,140,0,CH0-16,VW,140);g.drawImage(decal,c,0,VW,124,0,CH0,VW,124);g.drawImage(I.poste,500-c,CH0+24-298);g.drawImage(I.poste,1590-c,CH0+24-298);
  const cx=2040-c;g.drawImage(I.fora_fundo,cx-50+CORTE.fora_fundo[0],CORTE.fora_fundo[1]);
  const costas=OP.oito&&her.vis>2&&VIRA[her.a];
  const F=[...OBJ.map(o=>[o.z,o,0]),...BALAS.filter((o,i)=>!her.pegas.includes(i)).map(o=>[o.z,o,2]),...ini.map(z=>[z.z-(z.vivo?0:6),z,1]),[her.z,her,1]].sort((a,b)=>a[0]-b[0]);
  for(const [,o,t] of F){if(t===2){const X=o.x-11-c,Y=CH0+Z0+o.z;g.fillStyle='rgba(35,28,34,.35)';g.fillRect(X+3,Y-1,17,2);g.drawImage(I.bala,X,Y-17);const b=(T*.9+o.x)%2.2;if(b<.36){const q=b<.12||b>.24?2:4;g.fillStyle='#fff3cf';g.fillRect(X+15,Y-13-q,1,q*2+1);g.fillRect(X+15-q,Y-13,q*2+1,1)}}else if(t){{if(o===her&&costas){raio(c);brilho(c)}boneco(o,c)}}else{const X=o.x-o.ox-c;if(X<VW&&X>-110){g.fillStyle='rgba(35,28,34,.35)';if(o.hw)g.fillRect(o.x-o.hw-c,CH0+Z0+o.z-1,o.hw*2,3);g.drawImage(I[o.n],X,CH0+Z0+o.z-o.oy)}}}
  efeitos(c,costas);
  // luz quente da janela da cabana
  if(cx<VW){g.globalCompositeOperation='lighter';const v=.05+.008*Math.sin(T*9)+.006*Math.sin(T*23);for(const r of [64,44,26]){g.fillStyle=`rgba(255,150,50,${v})`;for(let y=-r;y<r;y+=3){const w=Math.round(Math.sqrt(r*r-y*y)/3)*3;g.fillRect(cx+262-w,176+y,w*2,3)}}g.globalCompositeOperation='source-over'}
  g.fillStyle='#1f1b1e';g.fillRect(0,350,VW,24);lamina(I.frente,(c*1.22)%I.frente.width,VH-50);g.restore();
  lentidao();
  if(portaA>0){g.fillStyle=`rgba(20,16,20,${cl((portaA-.75)/.45,0,1)})`;g.fillRect(0,0,VW,VH)}}
// a tela toda é jogo, sem corte e sem faixa: quanto mais comprida, mais cenário a câmera mostra
function cabe(){const w=innerWidth,h=innerHeight,q=cl(Math.round(VH*w/h/2)*2,480,860);if(q!==VW||cv.width!==q){const m=cam+VW/2;VW=q;cv.width=q;cam=cl(m-q/2,0,LW-q);g.imageSmoothingEnabled=false}const e=Math.min(w/VW,h/VH);$('palco').style.width=Math.ceil(VW*e)+'px';$('palco').style.height=Math.ceil(VH*e)+'px'}
addEventListener('resize',cabe);cabe();
let ult=0,acu=0;function laco(t){const d=Math.min(.1,(t-ult)/1000);ult=t;acu+=d;while(acu>=1/60){passo(1/60);acu-=1/60}desenha();requestAnimationFrame(laco)}
Promise.all(Object.entries(ARQ).map(([n,u])=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>{I[n]=i;ok()};i.onerror=no;i.src=u}))).then(()=>{fazNevoa();novo(70);ini.length=1;pronto=1;$('jogar').disabled=false;$('jogar').textContent='Começar pela estrada';$('jogar2').hidden=false;requestAnimationFrame(t=>{ult=t;laco(t)})}).catch(()=>{$('texto').textContent='Não consegui carregar as imagens. Recarregue a página.'});
opcoes();window.__jogo={entraCasa,fecha,ESC,PTS,ANDAR,pX,mX,mD,zD,livre,get CA(){return CA},get lendo(){return lendo},toca,PONTOS,bote,get lento(){return lento},get VW(){return VW},cabe,OP,menu,sm,mira(v){mirT=v},MX,cabeca,laser,BALAS,get e(){return{mirT,estado,her,ini,cam,ondaF,ponto,abates,OBJ}},passo,desenha,K,P1,novo,PORTA};
