shader_type canvas_item;
uniform int porta=0;uniform mat4 M=mat4(1.);uniform vec2 pos=vec2(0.);uniform vec2 ex=vec2(1.,0.);uniform vec2 ey=vec2(0.,1.);
varying float parte;varying vec2 mundo;varying float y;
void vertex(){parte=COLOR.r;y=VERTEX.y;mundo=pos+ex*VERTEX.x+ey*VERTEX.y;}
float batente(float v){if(v<75.)return 636.;if(v<131.)return mix(636.,656.,(v-75.)/56.);if(v<265.)return 656.;return mix(656.,648.,(v-265.)/53.);}
void fragment(){int m=int(floor(texture(TEXTURE,UV).r*255.+.5)/16.+.5);if(m==0||y>1.)discard;if(parte>.25){bool p=m==5||m==6||m==10||m==12;if(parte>.75?p:!p)discard;}
if(porta==1&&mundo.x>batente(mundo.y))discard;if(porta==-1&&mundo.x<705.-batente(mundo.y))discard;
COLOR=vec4(.039,.043,.047,.478);}
