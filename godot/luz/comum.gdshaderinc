// micropixel ao vivo e facho da lanterna: o mesmo calculo em todas as camadas
uniform sampler2D azul:filter_nearest;
uniform float mp=1.;uniform float tam=1.;uniform float qtd=1.;uniform float shq=0.;uniform float lin=4.;uniform float shg=1.;
uniform vec4 lz=vec4(0.,0.,1.,0.);uniform float lan=1.;
float faixa(float f,float n,float g){float a=f*n,i=floor(a),r=a-i;return(i+(g<.02?step(.5,r):clamp((r-.5)/g+.5,0.,1.)))/n;}
float forca(float f){return qtd<.02?step(.5,f):clamp((f-.5)/qtd+.5,0.,1.);}
float ruidoAzul(vec2 p){ivec2 i=ivec2(mod(floor(p/tam),vec2(64.)));return texelFetch(azul,i,0).r*255.;}
float peso(float f,vec2 p){float o=ruidoAzul(p)<floor(forca(f)*255.+.5)?1.:0.;return shq*faixa(f,lin,shg)+(1.-shq)*o;}
vec2 noFacho(vec2 p){vec2 q=floor(p)-floor(lz.xy+.5);float u=q.x*lz.z,c=cos(lz.w),s=sin(lz.w);return vec2(trunc(u*c+q.y*s),floor(q.y*c-u*s+.5));}
float ce(float r,float L,float R){return r<L?1.:r>R?-1.:sqrt(max(0.,1.-pow((r-L)/(R-L),2.)));}
float facho(vec2 p){vec2 q=noFacho(p);if(lan<.5||q.x<=0.||q.x>=340.||abs(q.y)>139.)return 0.;float r=length(q),a=abs(atan(q.y,q.x+6.)),k=ce(r,150.,300.);
if(r<3.||k<=0.)return 0.;float c=clamp((1.-a/(.36*k))/.42,0.,1.);return c<=0.?0.:peso(c,p);}
float fachoLiso(vec2 p){vec2 q=noFacho(p);if(lan<.5||q.x<0.||q.x>=330.||abs(q.y)>=130.)return 0.;float r=length(q),a=abs(atan(q.y,q.x+6.));float k=min(1.,max(0.,1.55-a/.27))*min(1.,max(0.,1.35-r/255.))*min(1.,r/9.);return floor(k*7.+.5)/7.*.92;}
vec3 tinta(sampler2D a,sampler2D b,sampler2D f,vec2 uv,vec2 p){vec3 A=texture(a,uv).rgb,B=texture(b,uv).rgb;if(all(lessThan(abs(A-B),vec3(.002))))return A;float n=floor(texture(f,uv).r*255./20.+.5)/12.;return mix(B,A,peso(n,p));}
