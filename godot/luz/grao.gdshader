shader_type canvas_item;
uniform float px=1.;uniform float esp=1.;uniform float forte=1.;uniform vec2 salto=vec2(0.);
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void fragment(){vec2 p=floor(FRAGCOORD.xy/px)+floor(salto*256.),c=floor(p/esp);vec2 alvo=esp>1.?floor((c+vec2(h(c+3.),h(c+7.)))*esp):p;
if(any(notEqual(alvo,p)))discard;float r=(h(c+11.)+h(c+17.)+h(c+23.)-1.5)/1.5;float mais=min(2.4,sqrt(esp))*forte;
COLOR=vec4(r>0.?vec3(.84,.84,.8):vec3(0.),min(1.,abs(r)*(r>0.?27.:64.)/255.*mais));}
