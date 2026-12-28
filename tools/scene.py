import bpy,bmesh,math,random,sys,os,numpy as np
from mathutils import Vector,Matrix,Euler
bpy.ops.wm.read_factory_settings(use_empty=True);random.seed(5);SC=bpy.context.scene
TEX={'concrete':3,'plaster':2.6,'green':2.4,'oldwall':3,'quarry':1.2,'mosaic':1.1,'white':.75,'fabric':.5,'corr':1.6,'floorwood':1.9,'crate':.9}
FL={'steel':((.09,.17,.145),.45,.5),'black':((.018,.02,.02),.35,0),'whitep':((.82,.82,.78),.35,0),'red':((.52,.02,.03),.38,0),'blue':((.02,.12,.4),.38,0),'inox':((.6,.61,.62),.28,1),'darkwall':((.12,.105,.1),.85,0),'cream':((.62,.55,.42),.6,0),'yellow':((.8,.42,.03),.45,0),'greenp':((.05,.24,.11),.4,0),'tin':((.2,.33,.25),.4,.4),'rug':((.55,.42,.27),.97,0),'cardboard':((.42,.27,.14),.9,0),'grey':((.3,.31,.31),.6,0),'terra':((.4,.13,.06),.85,0),'emit':((1,1,1),1,0)}
mats={}
def mat(n):
    if n in mats:return mats[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED')
    if n in TEX:
        t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath(f'mt/{n}.png'));nt.links.new(t.outputs[0],b.inputs['Base Color']);u=nt.nodes.new('ShaderNodeUVMap');u.uv_map='UVMap';nt.links.new(u.outputs[0],t.inputs[0]);b.inputs['Roughness'].default_value=.7
    else:
        c,r,me=FL[n];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=me
        if n=='emit':b.inputs['Emission Color'].default_value=(.95,1,.97,1);b.inputs['Emission Strength'].default_value=14
    mats[n]=m;return m
OB=[]
def fin(o,m,bev=0,smooth=False,sc=1):
    if bev:
        md=o.modifiers.new('b','BEVEL');md.width=bev;md.segments=2;md.limit_method='ANGLE'
        dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me
    me=o.data;me.transform(o.matrix_world);o.matrix_world=Matrix();me.materials.clear();me.materials.append(mat(m))
    uv=me.uv_layers.get('UVMap') or me.uv_layers.new(name='UVMap');k=1/(TEX.get(m,1)*sc)
    for p in me.polygons:
        n=p.normal;a=max(range(3),key=lambda i:abs(n[i]));p.use_smooth=smooth or bool(bev)
        for li in p.loop_indices:
            c=me.vertices[me.loops[li].vertex_index].co;uv.data[li].uv=((c.y,c.z) if a==0 else (c.x,c.z) if a==1 else (c.x,c.y));uv.data[li].uv*=k
    if bev:
        bm=bmesh.new();bm.from_mesh(me);bm.to_mesh(me);bm.free();o.modifiers.new('w','WEIGHTED_NORMAL').keep_sharp=True;dg=bpy.context.evaluated_depsgraph_get();me2=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me2
    OB.append(o);return o
P=lambda x,y,z:Vector((x,-z,y))
par=Matrix()
def new(bm):
    me=bpy.data.meshes.new('m');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('o',me);SC.collection.objects.link(o);return o
def B(w,h,d,m,x,y,z,bev=0,ry=0,rx=0,rz=0,sc=1):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);o=new(bm);o.matrix_world=par@Matrix.Translation(P(x,y,z))@Matrix.Rotation(ry,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(-rz,4,'Y')@Matrix.Diagonal((w,d,h,1));bpy.context.view_layer.update()
    o.data.transform(o.matrix_world);o.matrix_world=Matrix();return fin(o,m,bev,sc=sc)
def Cy(r,h,m,x,y,z,r2=None,n=20,rx=0,rz=0,cap=True):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=cap,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h);o=new(bm);o.matrix_world=par@Matrix.Translation(P(x,y,z))@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(-rz,4,'Y');bpy.context.view_layer.update();o.data.transform(o.matrix_world);o.matrix_world=Matrix();o=fin(o,m,0,False)
    for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
    return o
def tube(pts,r,m,n=8):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=2;s=cu.splines.new('POLY');s.points.add(len(pts)-1)
    for q,p in zip(s.points,pts):q.co=(*(par@P(*p)),1)
    o=bpy.data.objects.new('c',cu);SC.collection.objects.link(o);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);o=bpy.data.objects.new('t',me);SC.collection.objects.link(o);return fin(o,m,0,True)
def G(w,d,m,x,y,z,seg=1,sc=1):return B(w,.02,d,m,x,y-.01,z,sc=sc)
# --- market
G(12,11,'concrete',0,0,6.5)
for s in(-1,1):
    B(.1,1.3,11,'green',s*6.05,.65,6.5);B(.1,3.5,11,'oldwall',s*6.05,3.05,6.5);B(.04,.05,11,'steel',s*5.98,1.32,6.5)
B(12,1.3,.1,'green',0,.65,12.05);B(12,3.5,.1,'oldwall',0,3.05,12.05)
for s in(-1,1):
    B(4.5,1.3,.2,'green',s*3.75,.65,1);B(4.5,3.5,.2,'oldwall',s*3.75,3.05,1);B(.1,2.6,.28,'black',s*1.5,1.3,1,.008)
B(3,2.15,.2,'oldwall',0,3.7,1);B(3.1,.1,.28,'black',0,2.6,1,.008)
# roof with skylight opening x±2.5 z 3.6..7.6
B(12,.05,2.6,'corr',0,4.72,2.3);B(12,.05,4.4,'corr',0,4.72,9.8);B(3.5,.05,4,'corr',-4.25,4.72,5.6);B(3.5,.05,4,'corr',4.25,4.72,5.6)
for x in(-1.25,0,1.25):B(.05,.06,4,'steel',x,4.72,5.6)
for z in(1.4,4,6.6,9.2,11.6):
    B(12,.12,.1,'steel',0,4.0,z);B(12,.1,.1,'steel',0,4.62,z)
    for i in range(8):
        x=-5.2+i*1.5;tube([(x,4.05,z),(x+.75,4.6,z),(x+1.5,4.05,z)],.022,'steel')
for x in(-5.9,5.9):
    for z in(4,6.6,9.2):B(.14,4,.14,'steel',x,2,z)
for x in(-2.6,2.6):
    for z in(3.4,7.2,10.2):
        B(.16,.06,1.75,'whitep',x,3.62,z,.008)
        for d in(-.045,.045):Cy(.015,1.6,'emit',x+d,3.57,z,rx=math.pi/2)
        for q in(-.6,.6):tube([(x,3.65,z+q),(x,4,z+q)],.006,'black')
# pipes and conduit
tube([(-5.93,1.5,1.2),(-5.93,1.5,11.8)],.018,'whitep');tube([(5.93,2.9,1.2),(5.93,2.9,11.8)],.03,'grey');tube([(-4.6,4.3,1.13),(-4.6,1.4,1.13)],.014,'whitep');B(.09,.13,.05,'whitep',-4.6,1.35,1.13,.006)
# stalls
for s,z in((-1,4.1),(-1,9.1),(1,9.1)):
    for r in range(3):
        x=s*(4.15+r*.62);y=.42+r*.38;B(.62,.035,4.2,'crate',x,y,z,.004)
        B(.025,.05,4.2,'steel',x-s*.31,y-.03,z)
        for q in(-2,-.7,.7,2):B(.035,y,.035,'steel',x-s*.28,y/2,z+q)
    for q in range(5):
        cx=s*3.95+s*random.uniform(.05,.12);cz=z-1.7+q*.8;c=random.choice(['red','blue','greenp','black']);Cy(.13,.22,c,s*4.12,.11,cz,.17,cap=True)
    for i in range(6):Cy(.09-.0*i,.012,'black',s*5.3,1.23+i*.018,z+1.9,.1)
# aunt's table
par=Matrix.Translation(P(3.45,0,4.7))@Matrix.Rotation(-.5,4,'Z')
B(1.3,.04,.62,'crate',0,.78,0,.006)
for x in(-.58,.58):
    for z in(-.24,.24):tube([(x,0,z),(x,.77,z)],.018,'inox')
tube([(-.58,.2,-.24),(.58,.2,-.24)],.012,'inox');B(.34,.1,.24,'tin',-.35,.85,0,.01);B(.35,.03,.25,'tin',-.35,.915,0,.008);tube([(-.42,.93,0),(-.42,.96,0),(-.28,.96,0),(-.28,.93,0)],.006,'inox')
Cy(.045,.15,'cream',.1,.875,.1,.052);Cy(.052,.012,'whitep',.1,.955,.1);tube([(.1,.95,.1),(.115,1.05,.1)],.005,'red');Cy(.05,.19,'red',.42,.895,-.12,.045);Cy(.03,.05,'whitep',.42,1.01,-.12);B(.2,.012,.28,'whitep',.0,.807,-.1,0,.2);B(.09,.02,.17,'black',.22,.81,.12,.006,.3)
par=Matrix()
# stools
for x,z,c in((3.3,5.9,'red'),(-3.35,6.6,'blue')):
    Cy(.165,.03,c,x,.45,z,.15,28);Cy(.15,.05,c,x,.415,z,.155,28,cap=False)
    for i in range(4):
        a=i*math.pi/2+.785;B(.055,.44,.02,c,x+math.cos(a)*.145,.215,z+math.sin(a)*.145,.004,-a+math.pi/2)
# soil bags, crates, fan, bucket, hose
for i,(x,y,z,r) in enumerate(((-5.3,.1,11.1,.1),(-5.25,.27,11.15,-.12),(-5.35,.44,11.1,.05),(-4.5,.1,11.2,.3))):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=5,use_grid_fill=True)
    for v in bm.verts:
        e=max(abs(v.co.x),abs(v.co.y))*2;v.co.z*=1-.75*e**4;v.co.z+=.05*math.sin(v.co.x*14+i)*math.cos(v.co.y*9)*(v.co.z>0)
    o=new(bm);o.matrix_world=Matrix.Translation(P(x,y,z))@Matrix.Rotation(r,4,'Z')@Matrix.Diagonal((.75,.45,.2,1));bpy.context.view_layer.update();o.data.transform(o.matrix_world);o.matrix_world=Matrix();o=fin(o,['whitep','greenp','whitep','greenp'][i]);[setattr(p,'use_smooth',True) for p in o.data.polygons]
for i in range(3):
    y=.14+i*.29
    for q in(-1,1):B(.52,.26,.02,'red' if i%2 else 'blue',4.9,y,10.9+q*.18,.004) if False else None
Cy(.17,.03,'whitep',-3.7,.02,1.65,n=28);tube([(-3.7,.03,1.65),(-3.7,1.05,1.65)],.016,'inox');Cy(.07,.14,'whitep',-3.7,1.15,1.6,rx=math.pi/2)
for r in(.2,.14,.08):tube([(-3.7+math.cos(a*math.pi/12)*r,1.15+math.sin(a*math.pi/12)*r,1.74+.03*(r<.15)) for a in range(25)],.004,'inox')
for a in range(12):tube([(-3.7,1.15,1.78),(-3.7+math.cos(a*math.pi/6)*.2,1.15+math.sin(a*math.pi/6)*.2,1.74)],.002,'inox')
for a in range(3):B(.16,.07,.004,'greenp',-3.7+math.cos(a*2.094)*.09,1.15+math.sin(a*2.094)*.09,1.735,rz=a*2.094,rx=.3)
tube([(5.7+.12*math.cos(t*.5),.9+.16*math.sin(t*.5),6.9+t*.0008) for t in range(80)],.012,'greenp');Cy(.15,.27,'blue',4.9,.135,6.75,.19,28,cap=False)
# --- indoor
G(10,8,'floorwood',0,0,-3)
for s in(-1,1):B(.12,3.1,8,'plaster',s*5.05,1.55,-3);B(.015,.09,8,'whitep',s*4.985,.045,-3)
B(10.3,.12,11.1,'plaster',0,3.16,-4.55)
B(3.8,3.1,.12,'plaster',3.1,1.55,-7);B(3.7,3.1,.12,'darkwall',3.15,1.55,-3.2);B(3.5,3.1,.02,'darkwall',3.23,1.55,.88);B(.02,3.1,4,'darkwall',4.98,1.55,-1.15);B(3.4,3.1,.02,'plaster',-3.28,1.55,.885);B(2.4,.6,.12,'plaster',0,2.8,-7)
B(3.8,.3,.14,'plaster',-3.1,.15,-7);B(3.8,.35,.12,'plaster',-3.1,2.93,-7);B(3.8,.03,.22,'whitep',-3.1,.31,-6.95,.006)
for x in(-4.95,-3.1,-1.2):B(.06,2.5,.09,'black',x,1.55,-7,.006)
for y in(.34,2.73):B(3.8,.06,.09,'black',-3.1,y,-7,.006)
for x in(-1.18,1.18):B(.07,2.5,.13,'black',x,1.25,-7,.006)
B(2.4,.07,.13,'black',0,2.49,-7,.006);B(2.4,.012,.16,'inox',0,.006,-7)
tube([(-4.95,2.86,-6.82),(-1.2,2.86,-6.82)],.014,'inox')
# sofa
B(.86,.2,2.2,'fabric',-4.52,.22,-1.2,.03);B(.24,.72,2.2,'fabric',-4.86,.5,-1.2,.06)
for z in(-1.72,-.68):B(.68,.18,1.0,'fabric',-4.42,.41,z,.055);B(.2,.42,.98,'fabric',-4.68,.68,z,.08,rz=.18)
for s in(-1,1):B(.86,.52,.2,'fabric',-4.52,.36,-1.2+s*1.12,.06)
for x in(-4.85,-4.18):
    for z in(-2.2,-.2):Cy(.016,.13,'black',x,.06,z,.024)
B(.13,.4,.4,'yellow',-4.45,.68,-.42,.055,rz=.35,ry=.1);B(.13,.38,.38,'cream',-4.44,.67,-1.98,.055,rz=.35)
Cy(1.0,.012,'rug',0,.006,-2.9,n=64)
# side table, lamp
Cy(.22,.025,'crate',-4.6,.5,.45,n=32);tube([(-4.6,0,.45),(-4.6,.5,.45)],.015,'black');Cy(.13,.015,'black',-4.6,.01,.45);Cy(.05,.1,'terra',-4.6,.56,.45,.065)
# shoe rack + shoes
for i in range(4):B(.36,.025,2.4,'crate',4.77,.12+i*.36,-1.25,.004)
for z in(-2.43,-.07):B(.36,1.28,.025,'crate',4.77,.64,z,.004)
for i,c in enumerate(['red','whitep','black','yellow','greenp','blue','black','whitep','cream']):
    for k in(0,.105):
        z=-2.2+(i//3)*.75+k+random.uniform(0,.15);y=.135+(i%3)*.36;B(.26,.035,.085,'whitep',4.76,y+.017,z,.014);B(.13,.075,.08,c,4.82,y+.065,z,.028);B(.14,.04,.076,c,4.70,y+.05,z,.018)
# AC
B(.24,.3,1.0,'whitep',4.86,2.55,-5,.045);B(.02,.035,.86,'black',4.735,2.43,-5);B(.1,.012,.86,'whitep',4.70,2.41,-5,.003,rz=.5);tube([(4.96,2.45,-4.45),(4.96,2.45,-3.4),(4.96,3.05,-3.4)],.022,'whitep')
# frames
for z,y,w,h in((-1.7,1.85,.8,.6),(-.7,1.8,.5,.65)):B(.03,h+.06,w+.06,'crate',-4.975,y,z,.004)
B(.012,.12,.08,'whitep',-1.62 if False else 1.72,1.2,.86,.004)
# --- outdoors
G(10,8,'quarry',0,0,-11)
for s in(-1,1):B(.16,1,8,'mosaic',s*5.05,.5,-11);B(.22,.05,8.1,'whitep',s*5.05,1.02,-11,.008);tube([(s*5.05,1.18,-7),(s*5.05,1.18,-15)],.02,'inox')
B(10.2,1,.16,'mosaic',0,.5,-15);B(10.3,.05,.22,'whitep',0,1.02,-15,.008);tube([(-5.05,1.18,-15),(5.05,1.18,-15)],.02,'inox')
for i in range(9):tube([(-5+i*1.25,1.03,-15),(-5+i*1.25,1.18,-15)],.012,'inox')
B(10.4,4,.1,'mosaic',0,5.2,-7.02)
B(3.8,3.1,.04,'mosaic',3.1,1.55,-7.08);B(3.8,.3,.04,'mosaic',-3.1,.15,-7.09)
B(.32,.62,.86,'whitep',4.7,.45,-8.1,.02);Cy(.24,.02,'black',4.535,.47,-8.05,rz=math.pi/2,n=28);[tube([(4.525,.47+math.cos(a*.785)*.23,-8.05+math.sin(a*.785)*.23),(4.525,.47-math.cos(a*.785)*.23,-8.05-math.sin(a*.785)*.23)],.004,'whitep') for a in range(4)]
tube([(-4.9,0,-7.3),(-4.9,3,-7.3)],.04,'whitep');Cy(.05,.004,'inox',-4.5,.004,-7.6)
for x in(-1.45,1.45):
    for z in(-14.5,-10.5):B(.09,2.6,.09,'crate',x,1.3,z,.006)
    B(.07,.13,4.5,'crate',x,2.65,-12.5,.006)
for i in range(13):B(3.3,.04,.15,'crate',0,2.74,-14.6+i*.35,.005)
# occluders for the crates of the three heroes
for x,z in((-1.7,5.6),(0,4.7),(1.7,5.6)):
    for y in range(3):
        for s in(-1,1):B(.56,.09,.02,'crate',x,.055+y*.115,z+s*.27,.004,sc=.8);B(.02,.09,.56,'crate',x+s*.27,.055+y*.115,z,.004,sc=.8)
    B(.56,.02,.56,'crate',x,.33,z,.004,sc=.8)
    for a in(-1,1):
        for b in(-1,1):B(.035,.33,.035,'crate',x+a*.24,.165,z+b*.24)
print('objs',len(OB),'polys',sum(len(o.data.polygons) for o in OB))
# --- join
bpy.ops.object.select_all(action='DESELECT')
for o in OB:o.select_set(True)
bpy.context.view_layer.objects.active=OB[0];bpy.ops.object.join();W=bpy.context.view_layer.objects.active;W.name='world'
lm=W.data.uv_layers.new(name='LM');W.data.uv_layers.active=lm
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=0,area_weight=0,scale_to_bounds=False);bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale()
# give floors and walls more of the map
bpy.ops.uv.pack_islands(rotate=True,rotate_method='CARDINAL',margin=.0011,margin_method='FRACTION',shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT')
# --- light
wo=bpy.data.worlds.new('w');SC.world=wo;wo.use_nodes=True;bg=next(n for n in wo.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.55,.72,1,1);bg.inputs[1].default_value=1.15
sl=bpy.data.lights.new('s','SUN');sl.energy=5.2;sl.angle=.012;sl.color=(1,.9,.74);so=bpy.data.objects.new('s',sl);so.rotation_euler=(P(-3.5,-9,9)).to_track_quat('-Z','Y').to_euler();SC.collection.objects.link(so)
def area(c,e,x,y,z,w,h,d):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);o.location=P(x,y,z);o.rotation_euler=P(*d).to_track_quat('-Z','Y').to_euler();SC.collection.objects.link(o)
area((.97,1,.96),230,0,4.55,5.6,4.8,3.8,(0,-1,0))
for X in(-2.6,2.6):
    for Z in(3.4,7.2,10.2):area((1,1,.95),42,X,3.52,Z,.35,1.7,(0,-1,0))
area((1,.42,.12),150,-7.5,2.8,-13,1.2,1.2,(4,-2.4,.6));area((1,.95,.86),36,0,3.05,-2.6,1.4,1.4,(0,-1,0));area((.9,.95,1),30,-3.1,1.6,-6.7,3.4,2.3,(0,-.1,1))
SC.render.engine='CYCLES';SC.cycles.device='CPU';SC.cycles.max_bounces=5;SC.cycles.diffuse_bounces=4;SC.view_settings.view_transform='AgX'
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('scene.blend'))
