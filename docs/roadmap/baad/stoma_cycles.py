import bpy, math, random, sys
from mathutils import Vector, noise
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]; views=sys.argv[5].split(',')
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; random.seed(4)
def mesh(name,V,F,mat,smooth=True):
    m=bpy.data.meshes.new(name); m.from_pydata(V,[],F); m.update(); o=bpy.data.objects.new(name,m); sc.collection.objects.link(o); m.materials.append(mat)
    for p in m.polygons: p.use_smooth=smooth
    return o
def leaf(name,a,b,coat=.55,rough=.34,scale=6,bump=.25,sss=.18):
    m=bpy.data.materials.new(name); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; p=N['Principled BSDF']
    t=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=8
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*a,1); r.color_ramp.elements[1].color=(*b,1); r.color_ramp.elements[0].position=.34; r.color_ramp.elements[1].position=.68
    L.new(t.outputs['Object'],n.inputs['Vector']); L.new(n.outputs['Fac'],r.inputs['Fac']); L.new(r.outputs['Color'],p.inputs['Base Color'])
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=scale*9; n2.inputs['Detail'].default_value=6; L.new(t.outputs['Object'],n2.inputs['Vector'])
    bm=N.new('ShaderNodeBump'); bm.inputs['Strength'].default_value=bump; bm.inputs['Distance'].default_value=.03; L.new(n2.outputs['Fac'],bm.inputs['Height']); L.new(bm.outputs['Normal'],p.inputs['Normal'])
    p.inputs['Roughness'].default_value=rough; p.inputs['Coat Weight'].default_value=coat; p.inputs['Coat Roughness'].default_value=.07
    p.inputs['Subsurface Weight'].default_value=sss; p.inputs['Subsurface Radius'].default_value=(.15,.35,.06); p.inputs['Subsurface Scale'].default_value=.35
    return m
skin=leaf('skin',(.012,.075,.008),(.055,.20,.022)); guard=leaf('guard',(.022,.13,.012),(.10,.32,.038),coat=.8,rough=.26,scale=4,bump=.16,sss=.3)
# the skin: puzzle-like cells raised by a Voronoi distance, falling in to the pore
n=360; R=7.0; seeds=[(random.uniform(-R,R),random.uniform(-R,R)) for _ in range(64)]; seeds=[s for s in seeds if (s[0]/1.5)**2+(s[1]/2.2)**2>1.25]
from mathutils import kdtree
kd=kdtree.KDTree(len(seeds)); [kd.insert((x,y,0),i) for i,(x,y) in enumerate(seeds)]; kd.balance()
V=[];F=[]
for j in range(n+1):
    for i in range(n+1):
        x,y=-R+2*R*i/n,-R+2*R*j/n; wx=x+.34*noise.noise((x*1.1,y*1.1,2)); wy=y+.34*noise.noise((x*1.1,y*1.1,7))
        f=kd.find_n((wx,wy,0),2); e=(f[1][2]-f[0][2]); z=.34*(1-math.exp(-2.6*e))+.05*noise.noise((x*3,y*3,0))+.10*noise.noise((x*.5,y*.5,5))
        q=(x/1.35)**2+(y/2.05)**2; k=max(0,1-q/1.5); z=z*(1-min(1,k*1.7))-.55*min(1,k*1.5)
        c=math.exp(-((x/.30)**2+(y/1.0)**2)); z-=3.2*c; V.append((x,y,z))
for j in range(n):
    for i in range(n):
        a=j*(n+1)+i; F.append((a,a+1,a+n+2,a+n+1))
mesh('skin',V,F,skin)
def bean(side,open_=.30):
    V=[];F=[];nu,nv=72,40
    for u in range(nu+1):
        t=-1+2*u/nu; x=side*(.20+.50*(1-t*t)); y=1.80*t; r=.47*max(0.0,1-abs(t)**10)**.5*(1-.10*t*t)
        for v in range(nv):
            a=2*math.pi*v/nv; w=.018*noise.noise((x*4+math.cos(a),y*4,math.sin(a)*2)); V.append((x+(r+w)*.92*math.cos(a),y,.08+(r+w)*1.05*math.sin(a)))
    for u in range(nu):
        for v in range(nv): F.append((u*nv+v,u*nv+(v+1)%nv,(u+1)*nv+(v+1)%nv,(u+1)*nv+v))
    return mesh(f'guard{side}',V,F,guard)
bean(1); bean(-1)
# drops of water: clear, each with the sky in it
wat=bpy.data.materials.new('water'); wat.use_nodes=True; p=wat.node_tree.nodes['Principled BSDF']; p.inputs['Transmission Weight'].default_value=1; p.inputs['Roughness'].default_value=.0; p.inputs['IOR'].default_value=1.333; p.inputs['Base Color'].default_value=(.97,1,1,1)
dg=bpy.context.evaluated_depsgraph_get(); sk=bpy.data.objects['skin']
for x,y,r in [(-2.5,-1.3,.46),(2.3,-1.9,.34),(-1.7,2.5,.3),(2.9,1.2,.52),(-3.6,.9,.27),(1.6,3.1,.24),(-.9,-3.0,.3),(3.9,-.6,.22),(-4.2,-2.4,.36),(.7,-2.5,.15),(-3.3,-.6,.13),(2.0,.1,.12),(-1.9,-2.2,.14)]:
    hit,loc,_,_=sk.ray_cast((x,y,5),(0,0,-1)); bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=28,radius=r,location=(x,y,(loc.z if hit else 0)+r*.42)); o=bpy.context.object; o.scale=(1,1,.74); bpy.ops.object.shade_smooth(); o.data.materials.append(wat)
# vapour: fine droplets that rise out of the pore, and a thin mist
mist=bpy.data.materials.new('mist'); mist.use_nodes=True; N,L=mist.node_tree.nodes,mist.node_tree.links; N.clear(); o_=N.new('ShaderNodeOutputMaterial'); v=N.new('ShaderNodeVolumeScatter'); v.inputs['Color'].default_value=(.95,.98,1,1); t=N.new('ShaderNodeTexCoord'); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.5; no.inputs['Detail'].default_value=4; mp=N.new('ShaderNodeMapRange'); mp.inputs[1].default_value=.46; mp.inputs[2].default_value=.72; mp.inputs[3].default_value=0; mp.inputs[4].default_value=.30; L.new(t.outputs['Object'],no.inputs['Vector']); L.new(no.outputs['Fac'],mp.inputs[0]); L.new(mp.outputs[0],v.inputs['Density']); L.new(v.outputs[0],o_.inputs['Volume'])
bpy.ops.mesh.primitive_cone_add(vertices=40,radius1=.28,radius2=1.15,depth=3.4,location=(0,0,2.1)); bpy.context.object.data.materials.append(mist)
fine=bpy.data.materials.new('fine'); fine.use_nodes=True; p=fine.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(.9,.97,1,1); p.inputs['Roughness'].default_value=.1; p.inputs['Transmission Weight'].default_value=.7; p.inputs['IOR'].default_value=1.33
for k in range(70):
    h=random.random()**.8*3.3; w=.12+.28*h; a=random.uniform(0,6.28); s=w*math.sqrt(random.random()); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=random.uniform(.016,.042),location=(s*math.cos(a)*.7,s*math.sin(a)*1.2,.35+h)); bpy.ops.object.shade_smooth(); bpy.context.object.data.materials.append(fine)
# the sky lights it all, with a low sun
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; N,L=w.node_tree.nodes,w.node_tree.links; s=N.new('ShaderNodeTexSky'); s.sun_elevation=math.radians(32); s.sun_rotation=math.radians(215); s.sun_intensity=.55
L.new(s.outputs[0],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=.12
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.lens=62; cam.dof.use_dof=True; cam.dof.aperture_fstop=1.1
VIEW={'a':((3.0,-7.2,6.9),(0,.15,.25)),'b':((-7.4,-2.6,4.6),(0,.1,.3)),'c':((.2,-2.2,10.5),(0,0,.1))}
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_denoising=True; c.max_bounces=8; c.transmission_bounces=6; c.volume_bounces=1; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
sc.render.resolution_x,sc.render.resolution_y=W,H; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.0
for k in views:
    pos,to=VIEW[k]; co.location=pos; d=Vector(to)-Vector(pos); co.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); cam.dof.focus_distance=d.length-.2; sc.render.filepath=f'{out}-{k}.png'; bpy.ops.render.render(write_still=True)
