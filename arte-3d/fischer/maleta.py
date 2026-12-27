import sys;AR=sys.argv[1:];sys.argv=['x']
import bpy,math,numpy as np,bmesh
from ren import limpa,mundo,rende
import arma9,escopeta;from faca import _mat
def cx(x0,x1,y0,y1,z0,z1,m,bis=.0,seg=4):
    me=bpy.data.meshes.new('c');V=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)];me.from_pydata((np.array(V)*.1).tolist(),[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();ob=bpy.data.objects.new('c',me);bpy.context.collection.objects.link(ob)
    if m:me.materials.append(m)
    if bis:q=ob.modifiers.new('b','BEVEL');q.width=bis*.1;q.segments=seg;me.polygons.foreach_set('use_smooth',[True]*6);ob.modifiers.new('n','WEIGHTED_NORMAL')
    return ob
def cena(tem):
    limpa();couro=_mat('couro',(.085,.040,.020),0,.5,.25);vel=_mat('vel',(.115,.016,.018),0,.95,.2);lat=_mat('lat',(.55,.38,.14),.9,.35);T=lambda P:np.array(P)*.1;Z=np.eye(3)
    cor_=cx(-6.0,6.0,-3.05,2.95,-1.4,.10,couro,.35);ab=cx(-5.72,5.72,-2.77,2.67,-1.1,1,None);ab.hide_render=True;q=cor_.modifiers.new('r','BOOLEAN');q.object=ab;q.operation='DIFFERENCE'
    tampa=cx(-6.0,6.0,3.1,4.9,-1.2,.5,couro,.3);cx(-5.6,5.6,3.3,4.7,.45,.56,vel,.1)
    fu=cx(-5.7,5.7,-2.75,2.65,-1.0,.16,vel,.12)
    for a in((-5.2,5.2,.72,2.40),(-5.2,-2.0,-2.35,.30),(-1.55,1.75,-1.05,.25),(-1.55,1.75,-2.35,-1.35),(2.2,5.2,-2.35,.30)):
        b=cx(*a,-.55,1,None,.16);b.hide_render=True;q=fu.modifiers.new('r','BOOLEAN');q.object=b;q.operation='DIFFERENCE'
        f=cx(a[0],a[1],a[2],a[3],-.6,-.54,_mat('fundo',(.055,.008,.010),0,.95))
    for x in(-3.6,3.6):cx(x-.45,x+.45,2.72,3.32,.1,.24,lat,.05);cx(x-.3,x+.3,-3.22,-2.92,-.3,.2,lat,.05)
    if tem:escopeta.escopeta(T,np.array([-1.75,1.32,-.33]),*Z,.65)
    arma9.pistola9(T,np.array([-4.05,-1.0,-.38]),Z[0]*1.12,Z[1]*1.12,Z[2])
    m=_mat('lan',(.10,.105,.11),.6,.4);v=_mat('vidro',(.85,.83,.68),0,.3)
    def tubo(us,rs,mt,y,z,K=18):
        P=[(u,y+r*math.cos(2*math.pi*k/K),z+r*math.sin(2*math.pi*k/K)) for u,r in zip(us,rs) for k in range(K)];n=len(us);me=bpy.data.meshes.new('l');me.from_pydata(T(P).tolist(),[],[(a*K+k,a*K+(k+1)%K,(a+1)*K+(k+1)%K,(a+1)*K+k) for a in range(n-1) for k in range(K)]+[tuple(range(K)),tuple(range((n-1)*K,n*K))]);ob=bpy.data.objects.new('l',me);bpy.context.collection.objects.link(ob);me.materials.append(mt);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));ob.modifiers.new('n','EDGE_SPLIT')
    tubo((-1.3,.5,.85,1.4),(.24,.24,.40,.40),m,-.4,-.18);tubo((1.4,1.46),(.36,.34),v,-.4,-.18)
    # balas de pistola em pe na caixa e cartuchos deitados
    ouro=_mat('ouro',(.72,.45,.14),.85,.3);ver=_mat('ver',(.42,.030,.025),0,.45)
    for i in range(8):tubo((-1.25+i*.37,-1.0+i*.37),(.0,.0),ouro,-1.85,-.3);cxx=-1.32+i*.38;tubo((cxx-.13,cxx+.13),(.13,.13),ouro,-1.6,-.42);tubo((cxx-.13,cxx+.13),(.13,.13),ouro,-2.08,-.42)
    if tem:
        for i in range(5):
            y=-2.05+i*.50;tubo((2.55,2.95),(.215,.215),ouro,y,-.33);tubo((2.95,4.75),(.205,.205),ver,y,-.33)
    mundo((.40,.52,.62),.35);l=bpy.data.lights.new('l','AREA');l.energy=17;l.color=(1,.78,.50);l.size=.35;o=bpy.data.objects.new('l',l);o.location=(-.55,.75,.95);import mathutils;o.rotation_euler=(mathutils.Vector((.1,0,0))-o.location).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o)
    s=bpy.context.scene;c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=1.28;o=bpy.data.objects.new('c',c);o.location=(0,.09,3);bpy.context.collection.objects.link(o);s.camera=o;s.render.engine='CYCLES';s.cycles.samples=48;s.cycles.use_denoising=False;s.render.resolution_x=1024;s.render.resolution_y=704;s.render.film_transparent=True;s.view_settings.view_transform='Standard';s.render.threads_mode='FIXED';s.render.threads=1
    rende(f'an/mala{tem}.png')
cena(int(AR[0]))
