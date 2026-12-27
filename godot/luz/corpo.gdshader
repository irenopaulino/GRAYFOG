shader_type canvas_item;
// luz de cada ponto do corpo: material, tom e relevo vem da folha; as fontes de luz vem do comodo
uniform sampler2D relevo:filter_nearest;uniform sampler2D paleta:filter_nearest;
uniform vec3 lim[14];uniform vec4 luz[10];uniform float quente[10];uniform int nl=0;uniform float am=.13;
uniform vec2 pos=vec2(0.);uniform float lado=1.;uniform int porta=0;uniform float fino=0.;uniform float some=0.;
varying float parte;varying vec2 mundo;
void vertex(){parte=COLOR.r;mundo=pos+vec2(VERTEX.x*lado,VERTEX.y);}
float batente(float y){if(y<75.)return 636.;if(y<131.)return mix(636.,656.,(y-75.)/56.);if(y<265.)return 656.;return mix(656.,648.,(y-265.)/53.);}
bool perna(int m){return m==5||m==6||m==10||m==12;}
void fragment(){vec3 t=floor(texture(TEXTURE,UV).rgb*255.+.5);int m=int(t.r/16.+.5);if(m==0||some>.5)discard;
if(parte>.25){bool p=perna(m);if(parte>.75?p:!p)discard;}
if(porta==1&&mundo.x>batente(mundo.y))discard;if(porta==-1&&mundo.x<705.-batente(mundo.y))discard;
vec3 n=(floor(texture(relevo,UV).rgb*255.+.5)-128.)/120.;float F=am+(t.b-100.)/100.,Q=0.;
for(int i=0;i<nl;i++){float k=clamp(dot(n,luz[i].xyz),0.,1.)*luz[i].w;F+=k;Q+=k*quente[i];}
int s=0;int g=int(t.g);if(g>0&&g<9)s=clamp(g+int(clamp(floor((F-.72)*1.6+.5),-1.,1.)),1,4);else if(g>=9)s=1+(F>lim[m].x?1:0)+(F>lim[m].y?1:0)+(F>lim[m].z?1:0);
if(m==14)s=clamp(g+int(clamp(floor((F-.72)*2.2+.5),-2.,1.)),0,14);   // rosto: tons proprios, a luz sobe ou desce na escala
// corpo do Fischer: o volume 3D aparece em 8 tons, com a mesma luz de base da cabeca
else if(fino>.5&&m!=7&&m!=8&&m!=13){float k=(.14+1.*max(0.,dot(normalize(n),vec3(.64,-.43,.64))))*clamp((t.b+18.)/118.,.3,1.08);float e=k*8.2-1.15-(g<9?1.3:0.)+clamp((F-.72)*2.2,-2.,1.2);s=5+clamp(int(floor(e+.5)),0,7);}
COLOR=vec4(texelFetch(paleta,ivec2(s,m*2+(Q>.5?1:0)),0).rgb,1.);}
