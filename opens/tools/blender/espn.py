import bpy,sys,math
what=sys.argv[1]
S=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.use_denoising=True
S.view_settings.view_transform='Standard'
S.render.image_settings.file_format='PNG'
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(0,0,0,1);bg.inputs[1].default_value=0
def ball(loc,rot,r,base,zig,rough=.45,zrough=.3,seamc=(.01,.01,.01),bump=.35,spec=.5):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=192,ring_count=96,radius=r,location=loc,rotation=rot);o=bpy.context.object
    bpy.ops.object.shade_smooth()
    m=bpy.data.materials.new('b');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n['Principled BSDF']
    def tex(f):
        t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f);t.image.colorspace_settings.name='Non-Color';return t
    h=tex('/tmp/a/ball_h.png');s=tex('/tmp/a/ball_seam.png');z=tex('/tmp/a/ball_zig.png')
    a=n.new('ShaderNodeMix');a.data_type='RGBA';a.inputs[6].default_value=(*base,1);a.inputs[7].default_value=(*zig,1);l.new(z.outputs[0],a.inputs[0])
    b=n.new('ShaderNodeMix');b.data_type='RGBA';b.inputs[6].default_value=(*seamc,1);l.new(a.outputs[2],b.inputs[7]);l.new(s.outputs[0],b.inputs[0]);l.new(b.outputs[2],p.inputs['Base Color'])
    rr=n.new('ShaderNodeMapRange');rr.inputs[3].default_value=rough;rr.inputs[4].default_value=zrough;l.new(z.outputs[0],rr.inputs[0]);l.new(rr.outputs[0],p.inputs['Roughness'])
    p.inputs['Specular IOR Level'].default_value=spec
    hh=n.new('ShaderNodeMath');hh.operation='MULTIPLY_ADD';hh.inputs[1].default_value=.10;l.new(z.outputs[0],hh.inputs[0]);l.new(h.outputs[0],hh.inputs[2])
    bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=.05*r;l.new(hh.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],p.inputs['Normal'])
    o.data.materials.append(m);return o
def area(loc,to,size,e,col=(1,1,1),sy=None):
    d=bpy.data.lights.new('l','AREA');d.energy=e;d.size=size;d.color=col
    if sy: d.shape='RECTANGLE';d.size_y=sy
    o=bpy.data.objects.new('l',d);S.collection.objects.link(o);o.location=loc
    from mathutils import Vector
    o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def cam(loc,to,lens=85,ortho=None):
    from mathutils import Vector
    c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;o.location=loc
    if ortho: c.type='ORTHO';c.ortho_scale=ortho
    o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def mat(col,rough=.5,spec=.4,em=None):
    m=bpy.data.materials.new('m');m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;p.inputs['Specular IOR Level'].default_value=spec;return m
def out(w,h,f,spp,film):
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.render.film_transparent=film;S.render.filepath=f;bpy.ops.render.render(write_still=True)
R=math.radians
FACE=(R(0),R(0),R(-90))
if what=='white':
    ball((0,0,0),(R(4),R(-3),R(92)),1,(.60,.61,.62),(.33,.34,.36),.42,.35)
    area((-3,-4,4),(0,0,0),2.5,260);area((3.5,-2.5,1),(0,0,0),2,60);area((0,-5,-2),(0,0,0),3,60);bg.inputs[1].default_value=.25;bg.inputs[0].default_value=(1,1,1,1)
    cam((0,-9,0),(0,0,0),ortho=2.02);out(900,900,'/tmp/a/r_white.png',28,True)
if what=='black':
    ball((0,0,0),(R(10),R(-14),R(66)),1,(.012,.012,.013),(.006,.006,.006),.42,.2,bump=.5,spec=.6)
    area((0,1.2,4.2),(0,0,.3),2.2,420);area((-3.4,-1.2,2.6),(0,0,0),1.2,120);area((3.6,-.6,1.6),(0,0,0),1.0,70)
    cam((0,-9,0),(0,0,0),ortho=2.02);out(1000,1000,'/tmp/a/r_black.png',28,True)
if what=='gray':
    # flat lit, for a team's color under it
    ball((0,0,0),(R(8),R(-10),R(72)),1,(.5,.5,.5),(.42,.42,.42),.5,.4,seamc=(.2,.2,.2),bump=.5,spec=.35)
    area((-1.5,-3.5,4),(0,0,0),3,260);area((3.5,-3,-1),(0,0,0),3,60);bg.inputs[1].default_value=.28;bg.inputs[0].default_value=(1,1,1,1)
    cam((0,-9,0),(0,0,0),ortho=2.02);out(800,800,'/tmp/a/r_gray.png',28,True)
if what=='cloth':
    # the black ball down among strips of black cloth and rubber
    import random;random.seed(4)
    m=mat((.013,.013,.014),.38,.5);m2=mat((.02,.02,.021),.6,.35)
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,6,-1.05));bpy.context.object.data.materials.append(m2)
    for k in range(34):
        y=-3.2+k*.42+random.uniform(-.1,.1);ang=R(random.uniform(6,15))
        # a strip, waved along its length
        n=120;v=[];f=[];wd=random.uniform(.12,.34);am=random.uniform(.03,.14);ph=random.uniform(0,6)
        for i in range(n+1):
            x=-13+26*i/n; q=am*math.sin(x*random.choice([1.3])+ph)+am*.6*math.sin(x*2.9+ph*2)
            for s in (-1,0,1): v.append((x*math.cos(ang),y+x*math.sin(ang)+s*wd/2+q*.8,-1.02+.05*(s==0)+max(0,q)*1.4+.02*k%.09))
        for i in range(n):
            for s in (0,1): a=i*3+s;f.append((a,a+3,a+4,a+1))
        me=bpy.data.meshes.new('s');me.from_pydata(v,[],f);o=bpy.data.objects.new('s',me);S.collection.objects.link(o);me.materials.append(m)
        for p in me.polygons: p.use_smooth=True
    ball((0,0,0),(R(10),R(-14),R(66)),1,(.012,.012,.013),(.006,.006,.006),.4,.18,bump=.5,spec=.6)
    area((-2.5,3,5),(0,.5,0),2.5,650);area((-6,-3,3.5),(-1,0,-.5),1.4,210);area((6,2,3),(1.5,1,-.5),1.6,170)
    cam((0,-10.5,2.6),(0,0,.12),lens=62);out(1600,900,'/tmp/a/r_cloth.png',28,False)
if what=='wall':
    # the wall: black boards stood up, a court's lines raised on it
    import random;random.seed(2)
    x=-9.6
    while x<9.6:
        wd=.42; y=-5.4+random.uniform(-2,0)
        while y<5.6:
            L=random.uniform(2.2,5)
            g=random.uniform(.011,.02)
            bpy.ops.mesh.primitive_cube_add(size=1,location=(x+wd/2,random.uniform(0,.02),y+L/2),rotation=(0,0,R(random.uniform(-.8,.8))));o=bpy.context.object;o.scale=(wd-.022,.3,L-.022);o.data.materials.append(mat((g,g,g*1.02),random.uniform(.28,.5),.5))
            y+=L
        x+=wd
    ln=mat((.035,.035,.036),.3,.6)
    def line(pts,cyc=False,b=.03):
        c=bpy.data.curves.new('l','CURVE');c.dimensions='3D';c.bevel_depth=b;s=c.splines.new('POLY');s.points.add(len(pts)-1);s.use_cyclic_u=cyc
        for i,(a,d) in enumerate(pts): s.points[i].co=(a,-.17,d,1)
        o=bpy.data.objects.new('l',c);S.collection.objects.link(o);c.materials.append(ln)
    line([(1.15*math.cos(t/60*math.tau),1.5*0+1.15*math.sin(t/60*math.tau)-.4) for t in range(60)],True)
    for s in (-1,1):
        line([(s*(8.6-3.2*math.cos(R(t))),-.4+3.2*math.sin(R(t))) for t in range(-90,91,4)])
        line([(s*9.3,-1.3),(s*7.7,-1.3),(s*7.7,.5),(s*9.3,.5)])
    line([(-9.5,4.05),(9.5,4.05)]);line([(-9.5,-4.6),(9.5,-4.6)])
    # what throws the jagged shadows on it
    for cx,cz,sg in ((-7.2,1.8,1),(6.4,-2.2,-1),(-5.2,-3.6,-1),(3.2,3.6,1)):
        for k in range(6):
            bpy.ops.mesh.primitive_cube_add(size=1,location=(cx+k*.42*sg,-2.2,cz+k*.36),rotation=(0,R(38 if k%2 else -52),0));o=bpy.context.object;o.scale=(.22,.02,2.1);o.visible_camera=False;o.visible_glossy=False
    area((-2,-7,7),(0,0,0),1.1,1150);area((7,-5,1.5),(3,0,0),2,120);area((-8,-4,-3),(-3,0,0),2,90)
    cam((0,-20,0),(0,0,0),ortho=17.6);out(1600,900,'/tmp/a/r_wall.png',24,False)
if what=='chrome':
    ball((0,0,0),(R(10),R(-14),R(66)),1,(.75,.75,.76),(.6,.6,.6),.22,.3,bump=.35)
    for m in bpy.data.materials:
        if m.use_nodes: m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
    area((-2.5,-3,4),(0,0,0),2,260);area((4,-1.5,-1.4),(0,0,0),1.6,200,(1,.12,.16));area((-4,-1,-1.6),(0,0,0),1,90,(1,.1,.14));area((0,-6,1),(0,0,0),1,80)
    cam((0,-9,0),(0,0,0),ortho=2.02);out(520,520,'/tmp/a/r_chrome.png',28,True)
if what=='room':
    # two walls and a floor, a color each (their light alone, see the shade in
    # espn_nba_art.py), a black column between them
    def wall(sx):
        import bmesh
        v=[(sx*9.5,-6.5,0),(sx*2.3,4.2,0),(sx*2.3,4.2,7.5),(sx*9.5,-6.5,7.5)]
        me=bpy.data.meshes.new('w');me.from_pydata(v,[],[(0,1,2,3)]);uv=me.uv_layers.new();
        for i,c in enumerate([(0,0),(13,0),(13,7.5),(0,7.5)]): uv.data[i].uv=c
        o=bpy.data.objects.new('w',me);S.collection.objects.link(o)
        m=mat((.6,.6,.6),.45,.4);n=m.node_tree.nodes;l=m.node_tree.links;p=n['Principled BSDF'];p.inputs['Emission Color'].default_value=(1,1,1,1);p.inputs['Emission Strength'].default_value=.05
        b=n.new('ShaderNodeTexBrick');b.offset=0;b.inputs['Scale'].default_value=1;b.inputs['Mortar Size'].default_value=.013;b.inputs['Brick Width'].default_value=.115;b.inputs['Row Height'].default_value=.115;b.inputs['Color1'].default_value=(1,1,1,1);b.inputs['Color2'].default_value=(.9,.9,.9,1);b.inputs['Mortar'].default_value=(0,0,0,1)
        t=n.new('ShaderNodeUVMap');l.new(t.outputs[0],b.inputs['Vector']);bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.5;bu.inputs['Distance'].default_value=.03;l.new(b.outputs['Color'],bu.inputs['Height']);l.new(bu.outputs[0],p.inputs['Normal'])
        mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.42,.42,.42,1);mx.inputs[7].default_value=(.6,.6,.6,1);l.new(b.outputs['Color'],mx.inputs[0]);l.new(mx.outputs[2],p.inputs['Base Color']);me.materials.append(m)
        # seams of light up it, and along its foot
        em=bpy.data.materials.new('e');em.use_nodes=True;q=em.node_tree.nodes['Principled BSDF'];q.inputs['Emission Color'].default_value=(1,1,1,1);q.inputs['Emission Strength'].default_value=1.5
        for f in (.2,.42,.64,.86):
            x=sx*(9.5-7.2*f);y=-6.5+10.7*f;bpy.ops.mesh.primitive_cube_add(size=1,location=(x-sx*.03,y-.03,3.75));c=bpy.context.object;c.scale=(.018,.018,7.5);c.data.materials.append(em)
        bpy.ops.mesh.primitive_plane_add(size=1,location=(sx*7.5,0,.001));f=bpy.context.object;f.scale=(15,22,1);f.data.materials.append(mat((.5,.5,.5),.16,.6))
    wall(-1);wall(1)
    bpy.ops.mesh.primitive_cylinder_add(radius=2.75,depth=9,vertices=128,location=(0,4.6,4.5));c=bpy.context.object;bpy.ops.object.shade_smooth();c.data.materials.append(mat((.008,.008,.008),.3,.5))
    bpy.ops.mesh.primitive_torus_add(major_radius=1.9,minor_radius=.018,major_segments=120,location=(0,.6,.02));bpy.context.object.data.materials.append(mat((.9,.9,.9),.2,1))
    for sx in (-1,1):
        area((sx*2.2,-3.5,6.6),(sx*6.6,-.6,2.6),1.2,150);area((sx*1.2,-6,1.0),(sx*7,0,2),1.4,14)
    cam((0,-9.6,1.75),(0,2,2.45),lens=25);out(1280,720,'/tmp/a/r_room.png',22,False)
