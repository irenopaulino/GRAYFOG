shader_type canvas_item;
#include "comum.gdshaderinc"
uniform sampler2D ta:filter_nearest;uniform sampler2D tb:filter_nearest;uniform sampler2D tf:filter_nearest;
uniform sampler2D la:filter_nearest;uniform sampler2D lb:filter_nearest;uniform sampler2D lf:filter_nearest;
uniform sampler2D va:filter_nearest;uniform sampler2D vl:filter_nearest;uniform sampler2D molde:filter_nearest,hint_default_white;
// clara: a mesma pintura vista com luz. As luzes da Godot puxam a cor para ela, ponto a ponto
varying vec3 clara;varying vec2 ponto;
uniform vec2 canto=vec2(0.);uniform float usaMolde=0.;uniform float liso=.8;
void fragment(){vec2 p=floor(UV*vec2(705.,318.));ponto=p;vec3 c;
if(mp>.5){c=tinta(ta,tb,tf,UV,p);clara=tinta(la,lb,lf,UV,p);}else{c=texture(va,UV).rgb;clara=texture(vl,UV).rgb;}
COLOR=vec4(c,usaMolde>.5?step(.5,texture(molde,UV).r):1.);}
void light(){vec3 falta=max(clara-COLOR.rgb,vec3(0.));
if(LIGHT_COLOR.b>.9)LIGHT=vec4(falta*(mp>.5?facho(ponto):fachoLiso(ponto)*liso),1.);
else{float r=clamp(1.15-length((ponto-LIGHT_POSITION.xy+canto)/vec2(1.,.8))/330.,0.,1.),w=mp>.5?peso(r,ponto):r;LIGHT=vec4((falta+clara*vec3(.55,.36,.16))*w*LIGHT_ENERGY,1.);}}
