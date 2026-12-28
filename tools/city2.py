import sys
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['1024','8','tmp/city2s.png']
src=open('city.py').read();exec(src.split('for row,(R0,k)')[0].replace('if random.random()<.55:B(.12','if False:B(.12'))
import numpy as np
from PIL import Image,ImageDraw,ImageFont
G0=-7
for k,v in dict(tile=((.62,.2,.05),.45,0),redc=((.5,.03,.02),.4,0),gold=((.9,.55,.12),.35,.6),jade=((.03,.35,.22),.4,0),brick=((.42,.13,.08),.8,0),stone=((.5,.47,.42),.8,0),fab=((.72,.74,.76),.5,0),fabd=((.32,.36,.4),.5,0),fabg=((.05,.13,.17),.12,0),meat=((.5,.34,.25),.42,0),soup=((.55,.38,.16),.1,0),bowl=((.85,.84,.8),.2,0),blue=((.03,.1,.42),.3,0),noodle=((.9,.86,.72),.7,0),bamb=((.55,.38,.16),.6,0),line=((.75,.75,.72),.7,0),yel=((.8,.5,.03),.4,0),lant=((.75,.03,.02),.5,0),tyre=((.02,.02,.02),.7,0),cy=((.02,.32,.42),.4,0),pink=((.75,.2,.3),.4,0),hill=((.1,.17,.12),1,0),awr=((.55,.04,.03),.7,0),awb=((.05,.15,.4),.7,0),dark=((.03,.03,.035),.8,0),warm=((.9,.62,.3),.6,0),pave=((.36,.34,.32),.9,0)).items():FL[k]=v
def Sp(r,m,x,y,z,sy=1,n=20,lo=0,hi=1):
    vs=[];fs=[];nj=n//2
    for j in range(nj+1):
        t=math.pi*(lo+(hi-lo)*j/nj)
        for i in range(n):a=2*math.pi*i/n;vs.append(Vector((math.sin(t)*math.cos(a)*r,math.sin(t)*math.sin(a)*r,math.cos(t)*r*sy)))
    for j in range(nj):
        for i in range(n):a=j*n+i;b=j*n+(i+1)%n;fs.append((a,a+n,b+n,b))
    add(m,vs,fs,par@Matrix.Translation(P(x,y,z)))
F={'s':'/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc','m':'/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc','h':'font/nohint.ttf'}
ns=0
def sign(t,w,h,x,y,z,bg,fg,f='s',sub=None,ry=0,vert=False,bor=None,dep=.18,em=.0):
    global ns;ns+=1;S=110;W,H=int(w*S),int(h*S);im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
    if bor:d.rectangle((S*.05,S*.05,W-S*.05,H-S*.05),outline=bor,width=int(S*.06))
    def fit(t,bw,bh):
        s=int(bh)
        while s>8:
            ft=ImageFont.truetype(F[f],s,index=3 if f!='h' else 0);b=d.textbbox((0,0),t,font=ft,stroke_width=s//26 if f=='h' else 0)
            if b[2]-b[0]<=bw and b[3]-b[1]<=bh:return ft,b,s
            s-=2
    if vert:
        c=H*.94/len(t)
        for i,ch in enumerate(t):ft,b,s=fit(ch,W*.8,c*.86);d.text((W/2-(b[0]+b[2])/2,H*.03+c*(i+.5)-(b[1]+b[3])/2),ch,font=ft,fill=fg,stroke_width=s//26 if f=='h' else 0)
    else:
        hh=H*(.60 if sub else .78);ft,b,s=fit(t,W*.9,hh);d.text((W/2-(b[0]+b[2])/2,(H*.38 if sub else H/2)-(b[1]+b[3])/2),t,font=ft,fill=fg,stroke_width=s//26 if f=='h' else 0)
        if sub:
            q=f;ft,b,s=(lambda f2:(ImageFont.truetype(F['s'],int(H*.2),index=3),)*1)(0)+(None,None);b=d.textbbox((0,0),sub,font=ft)
            d.text((W/2-(b[0]+b[2])/2,H*.84-(b[1]+b[3])/2),sub,font=ft,fill=fg)
    a=np.asarray(im).astype(np.float32);rg=np.random.default_rng(ns);yy=np.linspace(0,1,H)[:,None];st=np.interp(np.arange(W),np.linspace(0,W,W//9+2),rg.normal(size=W//9+2));a*=(1-.05*np.clip(st[None]*(.3+yy),0,2)-.05*(1-yy)*0)[...,None];im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));fn=f'tmp/sg/{ns}.png';im.save(fn)
    M=par@Matrix.Translation(P(x,y,z))@Matrix.Rotation(ry,4,'Z');v=[(-w/2,-dep/2,-h/2),(w/2,-dep/2,-h/2),(w/2,-dep/2,h/2),(-w/2,-dep/2,h/2)];b2=[(p[0],dep/2,p[2]) for p in v]
    me=bpy.data.meshes.new('sg');me.from_pydata([(M@Vector(p))[:] for p in v+b2],[],[(0,1,2,3),(5,4,7,6)]);uv=me.uv_layers.new();
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]*2):uv.data[i].uv=c
    m=bpy.data.materials.new('sg');m.use_nodes=True;nt=m.node_tree;bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');ti=nt.nodes.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(os.path.abspath(fn));nt.links.new(ti.outputs[0],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.45
    nt.links.new(ti.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.2+em
    me.materials.append(m);SC.collection.objects.link(bpy.data.objects.new('sg',me))
    add('grey',CV,CF,M@Matrix.Diagonal((w+.08,dep*.9,h+.08,1)))
R=random.Random(5)
Z=-31  # 對面店面
def house(x,w,fl,shop):
    """透天厝＋騎樓店面"""
    global par
    bld(x,Z-5,w,10,fl,0)
    par=Matrix.Translation((x,-Z,G0))
    # 騎樓
    B(w-.3,2.9,.08,'dark',0,1.45,.02);B(w-.5,2.1,.06,'warm',0,1.5,.08)
    for s in(-1,1):B(.55,3.1,.55,'stone',s*(w/2-.28),1.55,2.1)
    B(w,.35,2.7,'stone',0,3.2,1.2);aw=R.choice(['awr','awb','roofg']);B(w-.3,.06,1.5,aw,0,3.05,3.0,rx=.3)
    B(w*.55,.95,.6,'inox',-w*.12,.5,2.3);B(w*.5,.5,.45,'glass',-w*.12,1.2,2.3)
    for q in range(3):Cy(.17,.45,random.choice(['redc','blue','signy']),-w*.35+q*.8,.25,3.1)
    for q in range(3):Sp(.2,'lant',-w*.3+q*w*.3,2.55,2.7,1.15,12)
    if shop:
        t,sub,bg,fg,f,v=shop
        sign(t,w*.94,1.9,0,4.55,2.62,bg,fg,f,sub,bor=fg)
        if v:sign(v,1.0,len(v)*.95,w/2-.15,7.0+len(v)*.12,2.0,fg if fg!='#ffffff' else '#ffffff',bg,'s',None,ry=-.75 if x>0 else .75,vert=True)
    par=Matrix()
Y,RD,WH,GR,BL='#f4c414','#c01818','#ffffff','#0d5a34','#1a3f86'
S=[(-54.5,9,4,('竹塹餅','老店 古早味',Y,RD,'m','竹塹餅')),(-45.4,9,3,('潤餅','現包現吃',WH,RD,'h','潤餅')),(-36.4,8.8,3,('燒麻糬','花生 芝麻',RD,Y,'m','麻糬')),(-27.8,8.4,3,('石家魚丸','魚丸湯 滷肉飯',WH,BL,'m','魚丸湯')),(-19.3,8.6,3,('許二姊鴨肉','鴨肉麵 鴨肉飯',Y,RD,'s','鴨肉')),
 (4.4,8.4,3,('廟口鴨香飯','鴨肉飯 炒鴨血',RD,WH,'s','鴨香飯')),(13,8.6,3,('新竹貢丸','手工現打 彈到隔壁',WH,RD,'m','貢丸')),(21.8,8.8,3,('新竹米粉','風乾日曬',GR,WH,'m','米粉')),(31,9.2,4,('菜包','客家 現蒸',BL,WH,'h','菜包')),(40.4,9,3,('肉圓','脆皮',RD,WH,'m','肉圓')),(49.6,9,4,None)]
for s in S:house(*s)
# --- 都城隍廟
def roof(w,d,y0,z0,h,up):
    nu,nv=150,14
    for sg in(1,-1):
        vs=[];fs=[]
        for j in range(nv+1):
            v=j/nv
            for i in range(nu+1):
                u=-1+2*i/nu;yy=y0+h*(1-v)**1.25+up*abs(u)**3.2*(1-.35*v)+.07*math.cos(u*w/2*2*math.pi/.42);vs.append(P(u*w/2*(1+.03*v),yy,z0+sg*v*d/2))
        for j in range(nv):
            for i in range(nu):a=j*(nu+1)+i;fs.append((a,a+1,a+nu+2,a+nu+1))
        add('tile',vs,fs,par)
    for i in range(60):
        u=-1.04+2.08*(i+.5)/60;y=y0+h+up*abs(u)**3.2*1.25+.28;B(w/60*1.15,.5,.34,'jade' if i%6 else 'gold',u*w/2,y,z0)
        if i%2==0:B(.2,.34+.2*R.random(),.2,R.choice(['gold','cy','pink','redc','bowl']),u*w/2,y+.4,z0)
    for s in(-1,1):   # 燕尾
        for q in range(6):B(.5-.06*q,.16,.18,'redc',s*(w/2+.15+q*.34),y0+h+up*1.35+.45+.02*q*q*2.2,z0,)
        for i in range(26):  # 龍
            t=i/25;Sp(.2*(1-.6*t),R.choice(['jade','jade','gold']),s*(1.2+t*2.6),y0+h+1.05+.35*math.sin(t*9)+.5*(1-t),z0,1,8)
    Sp(.42,'redc',0,y0+h+1.25,z0,1,14);Cy(.05,1,'gold',0,y0+h+2,z0)
par=Matrix.Translation((-7.4,-(Z-3),G0))@Matrix.Scale(.78,4);W=18.5
B(W+1,.8,12,'stone',0,.4,0);[B(8-.5*q,.2,.45,'stone',0,.7-.2*q,6.2+.4*q) for q in range(4)]
B(W-1,5,.4,'redc',0,3.2,1.5)
for x in(-5.4,0,5.4):
    B(2.7,3.5,.1,'dark',x,2.6,1.75);
    for s in(-1,1):B(1.1,3.2,.1,'redc',x+s*1.0,2.5,1.85);[Sp(.09,'gold',x+s*1.0-.3+.3*a,1.6+.5*b,1.92,1,8) for a in range(3) for b in range(5)]
for x in(-8.6,-5.2,-2.4,2.4,5.2,8.6):
    Cy(.34,4.8,'stone',x,3.2,4.9,n=16)
    for i in range(34):t=i/33;Sp(.13,'gold' if i%3 else 'jade',x+math.cos(t*16)*.38,1.2+t*4,4.9+math.sin(t*16)*.38,1,8)
B(W,.7,.5,'jade',0,5.7,4.9);B(W,.35,.55,'gold',0,5.25,4.92);[B(.5,.4,.12,R.choice(['cy','pink','gold','redc','bowl']),-W/2+.4+q*.62,5.75,5.2) for q in range(29)]
sign('都城隍廟',5.6,1.6,0,6.25,5.75,'#5a0d0a','#f2c44a','m',bor='#f2c44a')
roof(W+2.6,8.4,6.6,2.2,2.2,1.5);B(W*.62,1.9,4,'redc',0,9.2,-.6);B(W*.6,.5,4.2,'jade',0,9.9,-.6);roof(W*.7,6,10.3,-.6,1.8,1.3)
for x in(-6.6,-4,4,6.6):Cy(.42,.95,'lant',x,4.35,5.6,n=18);Cy(.2,.1,'gold',x,4.88,5.6);Cy(.2,.1,'gold',x,3.82,5.6)
Cy(.8,.9,'gold',0,1.3,7.6,1.0,24);[Cy(.02,.7,'redc',-.4+.1*q,2,7.6,n=6) for q in range(9)]
par=Matrix()
# 燈籠串
for k in range(5):
    x0=-24+k*12
    for i in range(15):
        t=i/14;x=x0+t*3-1.5;z=-22-t*7.4;y=1.3-1.5*4*t*(1-t)*.6+(-1.2)*t;Sp(.27,'lant' if i%4 else 'signy',x,y-.3,z,1.1,12);Cy(.03,.75,'dark',x,y,z,rx=math.pi/2,n=5)
# 屋頂巨大貢丸
par=Matrix.Translation((13,-(Z-3.0),G0+9.4));B(6,.3,4,'grey',0,.2,0);[B(.15,1.4,.15,'grey',a*2.2,.7,b*1.2) for a in(-1,1) for b in(-1,1)]
Sp(3.1,'bowl',0,4.1,0,.9,36,.5,1);Cy(3.16,.42,'blue',0,3.95,0,3.2,36);Cy(2.95,.05,'soup',0,4.05,0,n=36);Cy(1.4,.5,'bowl',0,1.35,0)
for x,y,z,r in((-1.35,4.6,.7,1.12),(1.2,4.6,.9,1.15),(0,4.6,-1.1,1.15),(.05,6.1,.15,1.18)):Sp(r,'meat',x,y,z,.95,28)
for i in range(26):B(.32,.05,.1,'leafy',R.uniform(-2.4,2.4),4.12,R.uniform(1.4,2.4),rz=0)
# 屋頂曬米粉
par=Matrix.Translation((21.8,-(Z-3.6),G0+9.7));rg=np.random.default_rng(3)
for a in range(3):
    for b in range(5):
        X=-3.6+b*1.8;Yy=.5+a*1.15;Zz=2.6-a*1.7;B(1.7,.05,.06,'bamb',X,Yy-.55,Zz+.32);B(1.7,.05,.06,'bamb',X,Yy+.55,Zz-.32);B(.06,1.5,.06,'bamb',X-.8,Yy,Zz)
        M=par@Matrix.Translation(P(X,Yy,Zz))@Matrix.Rotation(-math.radians(58)+math.pi/2*0,4,'X')@Matrix.Rotation(math.radians(90),4,'X')
        M=par@Matrix.Translation(P(X,Yy,Zz))@Matrix.Rotation(math.radians(58),4,'X')
        vs=[];fs=[]
        for q in range(260):
            t=rg.uniform(0,6.283);r=.72*math.sqrt(rg.uniform(.02,1));t2=t+rg.uniform(.5,1.3);r2=min(.76,r+rg.uniform(-.12,.12));p=np.array([math.cos(t)*r,math.sin(t)*r]);e=np.array([math.cos(t2)*r2,math.sin(t2)*r2]);n=np.array([-(e-p)[1],(e-p)[0]]);n=n/(np.linalg.norm(n)+1e-6)*.014;h=rg.uniform(.03,.12);o=len(vs);vs+=[Vector((*(p-n),h)),Vector((*(p+n),h)),Vector((*(e+n),h)),Vector((*(e-n),h))];fs.append((o,o+1,o+2,o+3))
        add('noodle',vs,fs,M);add('bamb',[Vector((math.cos(i*.2618)*.8,math.sin(i*.2618)*.8,0)) for i in range(24)],[tuple(range(24))],M)
par=Matrix()
sign('日頭 風頭 米粉剛好',7.4,1.1,21.8,G0+14.6,Z-6.8,'#f7f1dc','#8a1a14','h')
# --- 路面
B(400,.1,400,'pave',0,G0-.05,-60);B(400,.06,10,'asph',0,G0+.03,-23.4)
for i in range(-20,21):B(2.4,.02,.14,'yel',i*5,G0+.07,-23.4)
for z in(-18.7,-28.1):B(200,.02,.14,'line',0,G0+.07,z)
for i in range(9):B(3.4,.02,.5,'line',-7.4,G0+.075,-19.3-i*1.02)
def scoot(x,z,c,face):
    global par;par=Matrix.Translation(P(x,G0+.06,z))@Matrix.Rotation(face,4,'Z')
    for s in(-.62,.62):Cy(.24,.1,'tyre',0,.24,s,n=16) if 0 else add('tyre',[Vector((q,math.cos(a*.3927)*.25,math.sin(a*.3927)*.25)) for q in(-.06,.06) for a in range(16)],[tuple(range(16)),tuple(range(16,32))]+[(a,(a+1)%16,16+(a+1)%16,16+a) for a in range(16)],par@Matrix.Translation(P(0,.25,s)))
    B(.3,.5,.75,c,0,.52,-.35);B(.28,.1,.7,'tyre',0,.82,-.35);B(.3,.08,.5,'dark',0,.32,.12);B(.34,.75,.1,c,0,.62,.42,rx=-.25);B(.6,.05,.06,'dark',0,1.02,.36);B(.2,.16,.1,'bowl',0,.92,.46);B(.12,.02,.3,'inox',.3,1.15,.36)
    B(.24,.2,.3,'inox',0,.62,-.8);par=Matrix()
sc=['redc','blue','bowl','cy','yel','dark','jade','pink']
for x in np.arange(-46,46,.82):
    if -16<x<-3 or R.random()<.22:continue
    scoot(x,-27.2+R.uniform(-.1,.1),R.choice(sc),R.uniform(-.12,.12)+.35)
for x in np.arange(-30,30,.85):
    if -13<x<-6 or R.random()<.35:continue
    scoot(x,-19.2+R.uniform(-.1,.1),R.choice(sc),math.pi+R.uniform(-.1,.1)-.3)
for x,z,c,f in((-3,-25.6,'redc',1.57),(9,-25.2,'blue',1.5),(11.5,-24.8,'bowl',1.6),(-20,-21.5,'cy',-1.57),(1.5,-21.4,'jade',-1.6)):
    scoot(x,z,c,f);par=Matrix.Translation(P(x,G0,z))@Matrix.Rotation(f,4,'Z');B(.42,.6,.26,R.choice(['blue','signy','jade','redc','grey']),0,1.18,-.28);Sp(.17,R.choice(['bowl','redc','yel','dark']),0,1.66,-.2,1,14);[B(.1,.1,.5,'whitep',s*.22,1.25,.05) for s in(-1,1)];[B(.14,.14,.45,'dark',s*.13,.86,-.05) for s in(-1,1)];par=Matrix()
def car(x,z,c,f,truck=0):
    global par;par=Matrix.Translation(P(x,G0+.06,z))@Matrix.Rotation(f,4,'Z')
    if truck:B(1.7,.5,4.8,'blue',0,.75,0);B(1.7,1.3,1.4,'blue',0,1.6,1.6);B(1.5,.6,.05,'glass',0,1.85,2.31);B(1.74,.55,.9,'glass',0,1.85,1.65);B(1.7,.5,.06,'blue',.0,1.2,-2.35);[B(.06,.5,3.2,'blue',s*.83,1.2,-.8) for s in(-1,1)];[Sp(.35,R.choice(['leafy','jade','yel']),R.uniform(-.5,.5),1.25,-.2-q*.5,1,10) for q in range(5)]
    else:B(1.75,.62,4.3,c,0,.68,0);B(1.55,.55,2.3,'glass',0,1.2,-.2);B(1.45,.06,2.0,c,0,1.5,-.2);B(1.4,.14,.05,'bowl',0,.75,2.16);B(1.4,.14,.05,'redc',0,.8,-2.16)
    if c=='yel':B(.5,.16,.2,'bowl',0,1.6,-.2)
    for s in(-.8,.8):
        for t in(-1.4,1.4):add('tyre',[Vector((q,math.cos(a*.3927)*.32,math.sin(a*.3927)*.32)) for q in(-.1,.1) for a in range(16)],[tuple(range(16)),tuple(range(16,32))]+[(a,(a+1)%16,16+(a+1)%16,16+a) for a in range(16)],par@Matrix.Translation(P(s,.32,t)))
    par=Matrix()
car(5.5,-21.4,'yel',-1.57);car(-17,-25.4,'bowl',1.57);car(26,-25.4,'x',1.57,1);car(-34,-21.4,'grey',-1.57);car(36,-21.4,'redc',-1.57)
# 電線桿
for x in(-29,0.2,27.5,56):
    Cy(.16,11,'stone',x,G0+5.5,-28.7,.11,14);B(2.2,.1,.1,'grey',x,G0+10.2,-28.7);Cy(.3,.8,'grey',x+.5,G0+8.9,-28.7)
for k in range(3):
    for a,b in((-29,.2),(.2,27.5),(27.5,56)):
        for i in range(24):t=(i+.5)/24;B((b-a)/24*1.02,.03,.03,'dark',a+(b-a)*t,G0+10.3-k*.45-1.1*4*t*(1-t)*.5,-28.9+k*.3)
# --- 後排
random.seed(23)
for z,k,fl in((-52,15,(3,4)),(-72,14,(4,6)),(-98,14,(5,7))):
    for i in range(k):
        x=-95+190*(i+.5)/k+random.uniform(-3,3)
        if z==-72 and 18<x<72:continue
        if z==-98 and 6<x<110:continue
        bld(x,z,random.uniform(8,12),9,random.randint(*fl),random.uniform(-.1,.1))
for i in range(7):bld(-64-i*9-random.random(),-30-i*2.5 if 0 else Z-5,8.6,10,random.randint(3,5),0);bld(64+i*9,Z-5,8.6,10,random.randint(3,5),0)
# 自己這側兩旁的房子
for i in range(6):
    for s in(-1,1):bld(s*(16+i*9.2),-10,8.6,10,2,math.pi)
# --- 竹科廠房
par=Matrix.Translation((58,150,G0+16));B(96,44,36,'fab',0,22,0)
for y in(9,18,27,36):B(96.6,2.2,36.6,'fabd',0,y,0)
B(97,3.2,37,'fabg',0,40.5,0);[B(.5,44,.6,'fabd',-46+q*7.67,22,18.2) for q in range(13)]
B(26,34,40,'fabg',34,17,1);[B(26.4,.4,40.4,'fab',34,q*4+3,1) for q in range(8)]
B(140,16,60,'hill',0,-8,-4)
for q in range(9):Cy(1.1,9,'inox',-8+q*5.6,48.5,-4,n=18)
B(60,3.4,10,'grey',14,45.5,3);[Cy(.5,58,'inox',14,46+q*1.2,9,n=10) if 0 else B(58,.7,.7,'inox',14,45+q*1.1,9.3) for q in range(3)]
sign('台GG 12廠',44,13,-20,31,18.8,'#e9ecee','#b3161b','s','輪班救台灣')
par=Matrix()
# --- 風車
for x,z,h,ph in((-118,-150,62,.3),(-88,-190,64,1.2),(-52,-215,66,.7),(-14,-230,64,1.9)):
    par=Matrix.Translation(P(x,G0,z));Cy(1.7,h,'bowl',0,h/2,0,.9,18);Sp(1.6,'bowl',0,h,1.5,1,14)
    for b in range(3):
        a=ph+b*2.0944;M=par@Matrix.Translation(P(0,h,2.6))@Matrix.Rotation(a,4,'Y');add('bowl',[Vector(v) for v in((-.9,0,1),(.9,0,1),(1.2,0,7),(.2,0,30),(-.2,0,30),(-.8,0,7))],[(0,1,2,3,4,5)],M)
par=Matrix()
# --- 東門城（街尾左邊）
par=Matrix.Translation(P(-60,G0,-20))@Matrix.Rotation(1.15,4,'Z');B(17,5.6,9,'stone',0,2.8,0);B(3.4,3.6,9.3,'dark',0,1.8,0);Cy(1.7,9.3,'dark',0,3.6,0,rx=math.pi/2,n=24);[B(1.1,.8,.5,'stone',-7.8+q*1.95,6,4.3) for q in range(9)]
for x in(-6,-2.2,2.2,6):
    for z in(-2.8,2.8):Cy(.3,4,'redc',x,7.6,z,n=12)
B(10.5,3.2,4,'brick',0,7.4,0);roof(16,9.5,9.6,0,1.9,1.1);B(9,1.6,3.2,'redc',0,12,0);roof(11.5,6.6,12.7,0,1.8,1.1);sign('迎曦門',3.2,1.1,0,9.2,3.4,'#2a2018','#e8c25a','m');par=Matrix()
# --- 遠山
for z,h,sd in((-420,60,1),(-520,95,2)):
    rr=np.random.default_rng(sd);n=200;xs=np.linspace(-900,900,n);pr=sum(rr.uniform(.4,1)/(k**.9)*np.sin(xs/900*3.1416*k*1.3+rr.uniform(0,6)) for k in range(1,14));pr=(pr-pr.min())/(pr.max()-pr.min());hh=G0+18+pr*h
    vs=[P(x,-10,z) for x in xs]+[P(x,y,z) for x,y in zip(xs,hh)];add('hill',vs,[(i,i+1,n+i+1,n+i) for i in range(n-1)],Matrix())
rest=src[src.index('VV=[]'):src.index("me=bpy.data.meshes.new('lv')")]
rg=np.random.default_rng(2);VV=[];nq=0
for x,z,y in [(-19,-28,-3.4),(-1,-28.6,-3.2),(18,-28.4,-3.6),(37.5,-28.4,-3.2),(-37,-28.4,-3.2),(47,-28.4,-3.2)]+[(-26,-17.6,-3.5),(-12,-17.4,-3.8),(12,-17.4,-3.9),(25,-17.4,-3.4)]:
    c=np.array(P(x,y,z));par=Matrix();Cy(.14,y-G0,'bamb',x,(y+G0)/2,z,.09,10)
    for b in range(9):
        bc=c+rg.normal(size=3)*[.7,.7,.5];RR=rg.uniform(.6,1.0);n=600;d=rg.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];p=bc+d*RR*rg.uniform(.75,1.05,(n,1));u=rg.normal(size=(n,3));u/=np.linalg.norm(u,axis=1)[:,None];w=np.cross(u,d+rg.normal(size=(n,3))*.5);w/=np.linalg.norm(w,axis=1)[:,None]+1e-6
        VV.append(np.stack([p-u*.11,p+w*.05,p+u*.11,p-w*.05],1).reshape(-1,3));nq+=n
tail=src[src.index("me=bpy.data.meshes.new('lv')"):]
tail=tail.replace("mi=wo.mist_settings","").replace("math.radians(-24)","math.radians(-62)").replace("math.radians(48)","math.radians(40)").replace("P(0,1.5,-11)","P(0,1.5,-14)").replace("resolution_x=3072","resolution_x=int(A[0])").replace("resolution_y=922","resolution_y=int(int(A[0])*102/240)").replace("samples=20","samples=int(A[1])").replace("'tmp/city.png'","A[2]").replace("sk.sun_rotation=2.2","sk.sun_rotation=2.2").replace("P(.55,-.6,-.6)","P(.42,-.62,-.72)").replace("sl.energy=4.6","sl.energy=4.2").replace("c.panorama_type=","c.clip_end=3000;c.panorama_type=")
exec(tail)
