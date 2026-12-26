import bpy,numpy as np,sys,math,os
from hum import *
def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def img(p,noncolor=False):
    i=bpy.data.images.load(os.path.abspath(p),check_existing=True)
    if noncolor:i.colorspace_settings.name='Non-Color'
    return i
OLHO=['brown*']
def mat(tipo,p,cor=None,sujo=0,tx=None,barba=None):
    m=bpy.data.materials.new(p);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Roughness'].default_value=.55 if tipo=='pele' else .8;b.inputs['Specular IOR Level'].default_value=.35 if tipo in('pele','cabelo') else .15
    if tipo=='pele':f=D+'skins/textures/'+p+'.png'
    else:
        d=os.path.dirname(D+p);mm=glob.glob(D+p+'.mhmat')+glob.glob(d+'/**/*.mhmat',recursive=True)+(sorted(glob.glob(D+'eyes/materials/'+OLHO[0]+'.mhmat')) if tipo=='olho' else [])
        for q in open(mm[0]):
            if q.startswith('diffuseTexture'):f=q.split()[1]
        f=[x for x in glob.glob(os.path.dirname(mm[0])+'/**/*.png',recursive=True)+glob.glob(D+'**/*.png',recursive=True) if os.path.basename(x)==os.path.basename(f)][0]
    t=n.new('ShaderNodeTexImage');t.image=img(tx or f);c=t.outputs['Color']
    if cor:
        h=n.new('ShaderNodeHueSaturation');h.inputs['Hue'].default_value=cor[0];h.inputs['Saturation'].default_value=cor[1];h.inputs['Value'].default_value=cor[2];l.new(c,h.inputs['Color']);c=h.outputs[0]
        if len(cor)>3:
            x=n.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;l.new(c,x.inputs[6]);x.inputs[7].default_value=(*cor[3],1);c=x.outputs[2]
    if barba:
        at=n.new('ShaderNodeAttribute');at.attribute_name='barba';x=n.new('ShaderNodeMix');x.data_type='RGBA';gn=n.new('ShaderNodeTexNoise');gn.inputs['Scale'].default_value=520;gn.inputs['Detail'].default_value=3;gt=n.new('ShaderNodeTexCoord');l.new(gt.outputs['Object'],gn.inputs['Vector']);gm=n.new('ShaderNodeMapRange');gm.inputs[1].default_value=.38;gm.inputs[2].default_value=.6;gm.inputs[3].default_value=.45;gm.inputs[4].default_value=1.15;l.new(gn.outputs['Fac'],gm.inputs[0]);gx=n.new('ShaderNodeMath');gx.operation='MULTIPLY';gx.use_clamp=True;l.new(at.outputs['Fac'],gx.inputs[0]);l.new(gm.outputs[0],gx.inputs[1]);l.new(gx.outputs[0],x.inputs[0]);l.new(c,x.inputs[6]);gc=n.new('ShaderNodeValToRGB');gc.color_ramp.elements[0].position=.6;gc.color_ramp.elements[1].position=.7;gc.color_ramp.elements[0].color=(*barba,1);gc.color_ramp.elements[1].color=(.42,.4,.37,1);l.new(gn.outputs['Fac'],gc.inputs[0]);l.new(gc.outputs[0],x.inputs[7]);c=x.outputs[2]
    if sujo:
        no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=(7 if sujo[0]>sujo[1]*2 else 3.2);no.inputs['Detail'].default_value=8;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],no.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.42;r.color_ramp.elements[1].position=.62;l.new(no.outputs['Fac'],r.inputs[0]);x=n.new('ShaderNodeMix');x.data_type='RGBA';l.new(r.outputs[0],x.inputs[0]);l.new(c,x.inputs[6]);x.inputs[7].default_value=(*(sujo if isinstance(sujo,tuple) else (.05,.03,.02)),1);c=x.outputs[2]
    l.new(c,b.inputs['Base Color'])
    if tipo in('cabelo','sobrancelha','cilio','olho') :l.new(t.outputs['Alpha'],b.inputs['Alpha'])
    nm=f.replace('_diffuse','_normal')
    if nm!=f and os.path.exists(nm):
        a=n.new('ShaderNodeTexImage');a.image=img(nm,True);k=n.new('ShaderNodeNormalMap');k.inputs['Strength'].default_value=1.4;l.new(a.outputs[0],k.inputs['Color']);l.new(k.outputs[0],b.inputs['Normal'])
    return m
def por(o,x=0,y=0,giro=0,esc=.1):
    OLHO[0]=o.get('olhos','brown*')
    ms=pessoa(o);mn=min(m[2][:,1].min() for m in ms if m[0] in('sapato','pele','roupa'))
    if o.get('chao') is not None:mn=o['chao']
    a=math.radians(giro);obs=[]
    for tipo,p,V,F,UV in ms:
        if tipo=='bigode':
            Q=np.stack([V[:,0],-V[:,2],V[:,1]-mn],1)*esc@np.array([[math.cos(a),math.sin(a),0],[-math.sin(a),math.cos(a),0],[0,0,1]])+[x,y,0];me=bpy.data.meshes.new('b');me.from_pydata(Q.tolist(),[],F.tolist());ob=bpy.data.objects.new('b',me);bpy.context.collection.objects.link(ob);k=bpy.data.materials.new('b');k.use_nodes=True;k.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*o['bigode'],1);k.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.8;me.materials.append(k);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));continue
        if tipo=='costas':continue
        if tipo=='costas_':machado((np.zeros(3),np.block([[V[1][:3,:3],V[0][:,None]],[np.zeros((1,3)),np.ones((1,1))]])),mn,esc,a,x,y,(.22,1,-.06));continue
        if tipo=='pistola':
            import arma9;arma9.pistola9(lambda P:np.stack([P[:,0],-P[:,2],P[:,1]-mn],1)*esc@np.array([[math.cos(a),math.sin(a),0],[-math.sin(a),math.cos(a),0],[0,0,1]])+[x,y,0],*V);continue
        if tipo=='arma':machado(V,mn,esc,a,x,y,V[3] if len(V)>3 else o['arma']);continue
        Q=np.stack([V[:,0],-V[:,2],V[:,1]-mn],1)*esc;Q=Q@np.array([[math.cos(a),math.sin(a),0],[-math.sin(a),math.cos(a),0],[0,0,1]])+[x,y,0]
        me=bpy.data.meshes.new(p);fs=[list(dict.fromkeys(f)) for f in F.tolist()];me.from_pydata(Q.tolist(),[],fs);uv=me.uv_layers.new();li=[]
        for f,u in zip(F.tolist(),UV):
            s=set()
            for v,w in zip(f,u):
                if v not in s:s.add(v);li.append(w)
        uv.data.foreach_set('uv',np.array(li,np.float32).ravel());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.update()
        ob=bpy.data.objects.new(p,me);bpy.context.collection.objects.link(ob);me.materials.append(mat(tipo,p,o.get('cor',{}).get(tipo),o.get('sujo',{}).get(tipo,0),o.get('tex',{}).get(tipo),o.get('corb',(.045,.03,.022)) if tipo=='pele' and o.get('barba') else None));obs.append(ob)
        if tipo in('roupa','sapato') and o.get('longe'):
            import hum;at=me.attributes.new('longe','FLOAT','POINT');at.data.foreach_set('value',hum.LONGE[p].astype(np.float32));mt=me.materials[0];n=mt.node_tree.nodes;l=mt.node_tree.links;bs=n['Principled BSDF'].inputs['Base Color'];de=bs.links[0].from_socket;A=n.new('ShaderNodeAttribute');A.attribute_name='longe';xm=n.new('ShaderNodeMix');xm.data_type='RGBA';xm.blend_type='MULTIPLY';l.new(A.outputs['Fac'],xm.inputs[0]);l.new(de,xm.inputs[6]);xm.inputs[7].default_value=(o['longe'],o['longe'],o['longe']*1.1,1);l.new(xm.outputs[2],bs)
        if tipo=='cabelo' and o.get('gris'):
            yt=V[:,1].max();t=np.clip((yt-.75-V[:,1])/.75,0,1);t=t*t*(3-2*t);at=me.attributes.new('gris','FLOAT','POINT');at.data.foreach_set('value',(.08+.92*t).astype(np.float32)*o['gris']);mt=me.materials[0];n=mt.node_tree.nodes;l=mt.node_tree.links;bs=n['Principled BSDF'].inputs['Base Color'];de=bs.links[0].from_socket
            A=n.new('ShaderNodeAttribute');A.attribute_name='gris';no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=38;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],no.inputs['Vector']);mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=.35;mr.inputs[2].default_value=.62;mr.inputs[3].default_value=.45;l.new(no.outputs['Fac'],mr.inputs[0]);mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';l.new(A.outputs['Fac'],mu.inputs[0]);l.new(mr.outputs[0],mu.inputs[1])
            bw=n.new('ShaderNodeRGBToBW');l.new(de,bw.inputs[0]);cz=n.new('ShaderNodeMath');cz.operation='MULTIPLY_ADD';cz.inputs[1].default_value=8.;cz.inputs[2].default_value=.3;l.new(bw.outputs[0],cz.inputs[0]);xm=n.new('ShaderNodeMix');xm.data_type='RGBA';l.new(mu.outputs[0],xm.inputs[0]);l.new(de,xm.inputs[6]);l.new(cz.outputs[0],xm.inputs[7]);l.new(xm.outputs[2],bs)
        if tipo=='pele' and o.get('barba'):
            B=molde(o['corpo']);j=rig()[2];b_=rig()[1];lb=B[j[b_['oris05']['head']]].mean(0);nz=B[j[b_['levator03.L']['tail']]].mean(0);x_,y_,z_=B.T;rz=o.get('rala');g=((y_<nz[1]+.12-.0*z_)|((np.abs(x_)>.55)&(y_<nz[1]+.55)))&(y_>lb[1]-.75)&(z_>.45)&~((np.abs(y_-lb[1]-.06)<.09)&(np.abs(x_)<.28));g=g*o['barba']
            g=(g*np.clip((nz[1]+.17*np.clip((.5-np.abs(x_))/.2,0,1)-.02+1.1*np.clip(np.abs(x_)-.42,0,.6)-y_)/.22,0,1)*np.clip((y_-lb[1]+.72)/.2,0,1)*np.clip((z_-lb[2]+1.62)/.22,0,1)*np.clip((np.hypot(x_/.34,(y_-lb[1]+.09)/.115)-.85)/.25,0,1)) if rz else g;at=me.attributes.new('barba','FLOAT','POINT');at.data.foreach_set('value',np.asarray(g,np.float32))
        if tipo in('pele','roupa'):
            s=ob.modifiers.new('s','SUBSURF');s.levels=s.render_levels=1
    return obs
def pistola(g,mn,esc,a,x,y,el):
    """pistola: eixo do cano no mundo, el graus acima da horizontal"""
    e=math.radians(el);f=np.array([0,math.sin(e),math.cos(e)]);u=np.array([0,math.cos(e),-math.sin(e)]);s=np.array([1.,0,0])
    def T(P):
        P=np.array(P);P=g+(P-g)*1.2;Q=np.stack([P[:,0],-P[:,2],P[:,1]-mn],1)*esc;return Q@np.array([[math.cos(a),math.sin(a),0],[-math.sin(a),math.cos(a),0],[0,0,1]])+[x,y,0]
    def bl(f0,f1,u0,u1,w,c,m,inc=0):
        P=[g+f*(ff+(inc if uu==u0 else 0))+u*uu+s*i*w for ff in(f0,f1) for i in(-1,1) for uu in(u0,u1)];me=bpy.data.meshes.new('p');me.from_pydata(T(P).tolist(),[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);ob=bpy.data.objects.new('p',me);bpy.context.collection.objects.link(ob);k=bpy.data.materials.new('p');k.use_nodes=True;b=k.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Metallic'].default_value=m;b.inputs['Roughness'].default_value=.4;me.materials.append(k)
    bl(-.55,1.95,.42,.86,.17,(.20,.21,.23),.5);bl(-.4,1.6,.2,.44,.14,(.05,.05,.055),.2);bl(-.45,.15,-.85,.3,.15,(.07,.045,.03),0,-.22);bl(.35,.8,-.08,.02,.06,(.05,.05,.055),0);bl(1.75,1.88,.86,1.0,.05,(.05,.05,.05),0);bl(-.5,-.38,.86,1.0,.1,(.05,.05,.05),0)
def luz(tipo,rot,e,cor,ang=.05):
    l=bpy.data.lights.new('l','SUN');l.energy=e;l.color=cor;l.angle=ang;o=bpy.data.objects.new('l',l);o.rotation_euler=[math.radians(v) for v in rot];bpy.context.collection.objects.link(o)
def cam(w,h,cx,cz,larg,res,samples=48,transp=True,elev=2):
    s=bpy.context.scene;c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(larg,larg*h/w);o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);e=math.radians(elev);o.location=(cx,-30*math.cos(e),cz+30*math.sin(e));o.rotation_euler=(math.radians(90)-e,0,0);s.camera=o
    s.render.engine='CYCLES';s.cycles.samples=samples;s.cycles.use_denoising=False;s.cycles.device='CPU';s.render.resolution_x=w*res;s.render.resolution_y=h*res;s.render.film_transparent=transp;s.view_settings.view_transform='Standard'
def mundo(cor,f):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*cor,1);b.inputs[1].default_value=f
def rende(p):
    bpy.context.scene.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)

def machado(gm,mn,esc,a,x,y,eixo):
    """machado: cabo torto e lâmina, preso ao punho"""
    g,M=gm[:2];e=np.array(eixo,float);e/=np.linalg.norm(e);lado_=np.array(gm[2] if len(gm)>2 else [1.,0,0]);up=np.cross(e,lado_);up/=np.linalg.norm(up)
    def T(P):
        P=np.array(P)@M[:3,:3].T+M[:3,3];Q=np.stack([P[:,0],-P[:,2],P[:,1]-mn],1)*esc;return Q@np.array([[math.cos(a),math.sin(a),0],[-math.sin(a),math.cos(a),0],[0,0,1]])+[x,y,0]
    import faca as _f;_f.faca(T,g,e,up,lado_);return
    def bloco(c,m):
        me=bpy.data.meshes.new('m');me.from_pydata(T(c).tolist(),[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);ob=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(ob);k=bpy.data.materials.new('m');k.use_nodes=True;b=k.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*m[0],1);b.inputs['Metallic'].default_value=m[1];b.inputs['Roughness'].default_value=.45;me.materials.append(k)
    s=lado_;cx=lambda p,q,w,h1,h2:[g+e*u+s*i*w+up*j*(h1 if u==p else h2) for u in(p,q) for i in(-1,1) for j in(-1,1)]
    bloco(cx(-.75,5.5,.125,.125,.15),((.30,.17,.08),0));bloco([g+e*u+s*i*(.2 if v<.5 else .05)+up*-v for u,v in((4.72,-.34),(4.6,1.12)) for i in(-1,1) for v in(v,)]+[g+e*u+s*i*(.2 if v<.5 else .05)+up*-v for u,v in((5.3,-.34),(5.62,1.12)) for i in(-1,1)],((.42,.44,.45),.7))
