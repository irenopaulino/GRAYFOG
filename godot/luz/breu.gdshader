shader_type canvas_item;
#include "comum.gdshaderinc"
uniform float mudou=0.;uniform float susto=0.;uniform float forcaB=1.;uniform vec2 dono=vec2(0.);
void fragment(){vec2 p=floor(UV*vec2(705.,318.));
if(mp>.5){COLOR=vec4(.012,.016,.024,susto*(1.-facho(p)));}
else{vec4 b=texture(TEXTURE,UV);float n=b.a;if(mudou>.5&&n>.002)n=faixa(min(1.,n/.94),lin,shg)*.94;float a=min(1.,n*shq)*forcaB;vec3 c=mix(b.rgb,vec3(.012,.016,.024),susto);a=a+(1.-a)*susto;a*=1.-.96*fachoLiso(p);
float d=length((p-dono+vec2(0.,58.))/vec2(1.,1.25)),h=1.;if(d<62.)h*=.84;if(d<46.)h*=.84;if(d<30.)h*=.86;a*=h;
vec2 q=noFacho(p);float r=length(q),an=abs(atan(q.y,q.x+6.)),m=lan>.5&&q.x>=0.?floor(min(1.,max(0.,1.2-an/.25))*max(0.,1.-r/210.)*5.+.5)/5.*.204:0.;
float o=m+a*(1.-m);COLOR=vec4(o>0.?(vec3(.839,.816,.698)*m+c*a*(1.-m))/o:vec3(0.),o);}}
