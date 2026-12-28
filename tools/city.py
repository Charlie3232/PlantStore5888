import bpy,random,math,os
from mathutils import Vector
exec(open('scene.py').read().split('# --- market')[0]);random.seed(11)
GEO={}
def add(m,vs,fs,M):
    V,F=GEO.setdefault(m,([],[]));o=len(V);V.extend((M@v)[:] for v in vs);F.extend(tuple(i+o for i in f) for f in fs)
CV=[Vector((x,y,z)) for x in(-.5,.5) for y in(-.5,.5) for z in(-.5,.5)];CF=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
def B(w,h,d,m,x,y,z,bev=0,ry=0,rx=0,rz=0,sc=1):add(m,CV,CF,par@Matrix.Translation(P(x,y,z))@Matrix.Rotation(rx,4,'X')@Matrix.Diagonal((w,d,h,1)))
def Cy(r,h,m,x,y,z,r2=None,n=20,rx=0,rz=0,cap=True):
    r2=r if r2 is None else r2;vs=[Vector((math.cos(a*2*math.pi/n)*q,math.sin(a*2*math.pi/n)*q,k)) for q,k in((r,-h/2),(r2,h/2)) for a in range(n)];fs=[(a,(a+1)%n,n+(a+1)%n,n+a) for a in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))];add(m,vs,fs,par@Matrix.Translation(P(x,y,z))@Matrix.Rotation(rx,4,'X'))
WC=[(.5,.44,.36),(.42,.43,.42),(.55,.5,.42),(.36,.38,.37),(.5,.36,.3),(.58,.56,.52),(.3,.36,.34)]
for i,c in enumerate(WC):FL[f'w{i}']=(c,.85,0)
FL['glass']=((.05,.08,.09),.12,0);FL['gl2']=((.35,.33,.27),.4,0);FL['roofg']=((.1,.3,.2),.6,0);FL['roofr']=((.35,.12,.08),.6,0);FL['leafy']=((.07,.15,.03),.6,0);FL['asph']=((.16,.16,.16),.9,0)
FL['signr']=((.6,.03,.03),.5,0);FL['signy']=((.85,.55,.03),.5,0);FL['signb']=((.03,.16,.5),.5,0)
def bld(cx,cz,w,d,fl,face):
    global par
    par=Matrix.Translation(P(cx,-7,cz))@Matrix.Rotation(face,4,'Z');c=f'w{random.randrange(7)}';H=fl*3.1;B(w,H,d,c,0,H/2,0);n=max(2,int(w/2.6));cw=w/n;zf=d/2
    for f in range(fl):
        y=f*3.1
        B(w+.1,.12,.35,'whitep' if random.random()<.4 else c,0,y+3.05,zf+.1)
        if f==0:continue
        for k in range(n):
            x=-w/2+cw*(k+.5);t=random.random();B(cw*.66,1.45,.06,'glass' if random.random()<.75 else 'gl2',x,y+1.6,zf+.02);B(.05,1.45,.1,'whitep',x,y+1.6,zf+.04)
            if t<.42: # iron window cage
                for q in range(7):B(.025,1.7,.025,'inox',x-cw*.36+q*cw*.12,y+1.6,zf+.55)
                for q in(.75,1.3,1.9,2.45):B(cw*.74,.025,.025,'inox',x,y+q,zf+.55)
                for s in(-1,1):B(.03,1.7,.5,'inox',x+s*cw*.36,y+1.6,zf+.3)
                B(cw*.76,.04,.6,'inox',x,y+.76,zf+.3);B(cw*.8,.04,.75,random.choice(['roofg','inox','signb']),x,y+2.5,zf+.35,rx=.15)
                for q in range(2):B(.25,.35,.22,random.choice(['terra','leafy','whitep']),x-cw*.2+q*.5,y+.96,zf+.36)
            elif t<.75:B(cw*.8,.05,.8,random.choice(['roofg','roofr','inox']),x,y+2.45,zf+.4,rx=.3)
            if random.random()<.45:B(.75,.55,.3,'whitep',x+cw*.2,y+.45,zf+.2);Cy(.2,.02,'grey',x+cw*.2,y+.45,zf+.36,rx=math.pi/2)
    for q in range(random.randrange(1,3)):
        x=random.uniform(-w*.35,w*.35);z=random.uniform(-d*.3,d*.3);B(.9,1,.9,'grey',x,H+.5,z);Cy(.55,1.5,'inox',x,H+1.8,z,n=24);Cy(.55,.25,'inox',x,H+2.67,z,.1,24)
    if random.random()<.6:B(w*.7,.06,d*.7,random.choice(['roofg','roofr','corr' if 0 else 'inox']),0,H+2.6,0,rx=.08);[B(.08,2.6,.08,'grey',a*w*.33,H+1.3,b*d*.33) for a in(-1,1) for b in(-1,1)];B(w*.68,1.5,.05,'whitep',0,H+1.7,-d*.33)
    if random.random()<.55:B(.12,random.uniform(3,6),1.1,random.choice(['signr','signy','signb']),w/2-.4,random.uniform(6,H-3),zf+.8)
par=Matrix()
for row,(R0,k) in enumerate(((19,13),(33,17),(52,20),(78,24))):
    for i in range(k):
        a=-1.95+3.9*(i+.5)/k+random.uniform(-.03,.03);r=R0+random.uniform(0,4);w=random.uniform(6.5,10)*(1+row*.15);fl=random.choice([3,4,4,5])+row+(random.random()<.2)*(2+row*2)
        bld(math.sin(a)*r,-11-math.cos(a)*r,w,8,min(fl,4 if row==0 else 14),-a)
par=Matrix();B(300,.1,300,'asph',0,-7.05,-11)
import numpy as np
rg=np.random.default_rng(2);VV=[];nq=0
for i in range(46):
    a=random.uniform(-2,2);r=random.uniform(12,17);c=np.array(P(math.sin(a)*r,random.uniform(-7,-4.3),-11-math.cos(a)*r))
    for b in range(9):
        bc=c+rg.normal(size=3)*[1.1,1.1,.8];R=rg.uniform(.8,1.3);n=420;d=rg.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];p=bc+d*R*rg.uniform(.75,1.05,(n,1));u=rg.normal(size=(n,3));u/=np.linalg.norm(u,axis=1)[:,None];w=np.cross(u,d+rg.normal(size=(n,3))*.5);w/=np.linalg.norm(w,axis=1)[:,None]+1e-6
        VV.append(np.stack([p-u*.13,p+w*.06,p+u*.13,p-w*.06],1).reshape(-1,3));nq+=n
me=bpy.data.meshes.new('lv');me.from_pydata(np.concatenate(VV).tolist(),[],[(k*4,k*4+1,k*4+2,k*4+3) for k in range(nq)]);me.materials.append(mat('leafy'));SC.collection.objects.link(bpy.data.objects.new('lv',me))
for k in range(7):
    m=mat(f'w{k}');nt=m.node_tree;b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED');mp=nt.nodes.new('ShaderNodeMapping');g=nt.nodes.new('ShaderNodeNewGeometry');mp.inputs['Scale'].default_value=(.8,.8,.12);nt.links.new(g.outputs['Position'],mp.inputs[0]);n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.6;n.inputs['Detail'].default_value=8;nt.links.new(mp.outputs[0],n.inputs['Vector']);r=nt.nodes.new('ShaderNodeValToRGB');c=WC[k];r.color_ramp.elements[0].position=.36;r.color_ramp.elements[0].color=(c[0]*.42,c[1]*.42,c[2]*.4,1);r.color_ramp.elements[1].position=.62;r.color_ramp.elements[1].color=(*c,1);nt.links.new(n.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color'])
for m,(V,F) in GEO.items():
    me=bpy.data.meshes.new(m);me.from_pydata(V,[],F);me.materials.append(mat(m if m!='corr' else 'grey'));SC.collection.objects.link(bpy.data.objects.new(m,me))
print('GEO',sum(len(v[1]) for v in GEO.values()),flush=True)
wo=bpy.data.worlds.new('w');SC.world=wo;wo.use_nodes=True;nt=wo.node_tree;bg=next(n for n in nt.nodes if n.type=='BACKGROUND');sk=nt.nodes.new('ShaderNodeTexSky');print([i.identifier for i in sk.bl_rna.properties['sky_type'].enum_items]);
try:sk.sky_type='MULTIPLE_SCATTERING'
except Exception:pass
sk.sun_disc=False;sk.sun_elevation=.75;sk.sun_rotation=2.2;nt.links.new(sk.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.11
sl=bpy.data.lights.new('s','SUN');sl.energy=4.6;sl.angle=.01;sl.color=(1,.9,.76);so=bpy.data.objects.new('s',sl);so.rotation_euler=P(.55,-.6,-.6).to_track_quat('-Z','Y').to_euler();SC.collection.objects.link(so)
mi=wo.mist_settings
c=bpy.data.cameras.new('c');c.type='PANO';c.panorama_type='EQUIRECTANGULAR';c.latitude_min=math.radians(-24);c.latitude_max=math.radians(48);c.longitude_min=math.radians(-120);c.longitude_max=math.radians(120)
o=bpy.data.objects.new('c',c);o.location=P(0,1.5,-11);o.rotation_euler=(math.pi/2,0,0);SC.collection.objects.link(o);SC.camera=o
SC.render.engine='CYCLES';SC.render.resolution_x=3072;SC.render.resolution_y=922;SC.cycles.samples=20;SC.cycles.max_bounces=3;SC.cycles.use_denoising=True;SC.view_settings.view_transform='AgX';SC.render.filepath=os.path.abspath('tmp/city.png');bpy.ops.render.render(write_still=True);print('CITY')
