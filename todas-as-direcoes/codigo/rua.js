// A rua usa a mesma escala de sprites da estrada e um piso de 53 pixels.
ARQ.rua='imagens/grayfog.png';
const rua=document.createElement('canvas');
rua.width=1086;rua.height=362;
function preparaRua(){
  const ctx=rua.getContext('2d');
  ctx.imageSmoothingQuality='high';
  ctx.drawImage(I.rua,0,0,rua.width,rua.height)
}
$('cidade').onclick=()=>{
  if(!pronto||estado==='joga')return;
  som();inicia();mudar('rua',356);her.g=90;investigar(0)
};
function desenhaRua(capa=false){
  const x=Math.round(cl(VW/2-(capa?775:her.x),VW-rua.width,0));
  const y=VH-rua.height;
  g.drawImage(rua,x,y);
  if(!capa){
    for(const p of locais.rua)brilho(x+p[0],y+p[1],p===foco);
    const X=x+Math.round(her.x),Y=y+Math.round(her.z)+145;
    const [a,f]=pose(her),[k,m]=quadro('heroi',a,f,her.g);
    // Reflexo curto, interrompido pelas irregularidades do asfalto.
    g.save();
    g.beginPath();
    for(let i=1;i<36;i+=3)g.rect(X-18,Y+i,36,i%2?1:2);
    g.clip();g.translate(X,Y);g.scale(1,-1);g.globalAlpha=.36;
    cola('heroi',k,m,0,0,ZO,0);g.restore();
    g.fillStyle='#10141bd9';g.fillRect(X-10,Y-1,21,3);
    cola('heroi',k,m,X,Y,ZO,0)
  }
  // A chuva é independente do deslocamento da imagem e dos reflexos.
  g.fillStyle='#bfd5dc50';
  for(let i=0;i<VW*VH/1050;i++){
    const tempo=T*(87+i%7*9);
    const a=Math.floor((i*73+VW-(tempo*.1)%VW)%VW);
    const b=Math.floor((i*113+tempo)%VH);
    g.fillRect(a,b,1,2+i%4)
  }
}
