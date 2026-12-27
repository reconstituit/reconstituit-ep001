"""python blender/site.py <shot> <part> <of> <out> [w] [spp] [frames a,b,c] : machete 3D realiste ale unității (distanțe reale: 70 / 200 / 30 m)"""
import bpy, sys, math, random, json, os
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
SHOT,PART,OF,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
W=int(sys.argv[5]) if len(sys.argv)>5 else 1600; SPP=int(sys.argv[6]) if len(sys.argv)>6 else 32
LEN={"S1":130,"S2":110,"S3":120,"S4":125,"S5":100,"S6":100}
random.seed(11); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
FOG=(.040,.062,.092); K={"S1":.0011,"S2":.0014,"S3":.0024,"S4":.0010,"S5":.0062,"S6":.009}[SHOT]
def mat(n,col,rough=.8,metal=0,var=.25,sc=6,bump=.3,em=None,es=0,fog=True,snow=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; b=N["Principled BSDF"]; out=[x for x in N if x.type=="OUTPUT_MATERIAL"][0]
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    if em: b.inputs["Emission Color"].default_value=(*em,1); b.inputs["Emission Strength"].default_value=es
    if var:
        g=N.new("ShaderNodeNewGeometry"); t=N.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=sc/10; t.inputs["Detail"].default_value=8; L.new(g.outputs["Position"],t.inputs["Vector"])
        r=N.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.65
        r.color_ramp.elements[0].color=(*[c*(1-var) for c in col],1); r.color_ramp.elements[1].color=(*[c*(1+var) for c in col],1)
        L.new(t.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs["Base Color"])
        if snow:
            t2=N.new("ShaderNodeTexNoise"); t2.inputs["Scale"].default_value=.11; t2.inputs["Detail"].default_value=12; t2.inputs["Roughness"].default_value=.68; L.new(g.outputs["Position"],t2.inputs["Vector"])
            r2=N.new("ShaderNodeValToRGB"); r2.color_ramp.elements[0].position=snow; r2.color_ramp.elements[1].position=snow+.07; L.new(t2.outputs[0],r2.inputs[0])
            mc=N.new("ShaderNodeMix"); mc.data_type="RGBA"; L.new(r2.outputs[0],mc.inputs[0]); L.new(r.outputs[0],mc.inputs[6]); mc.inputs[7].default_value=(.42,.47,.54,1); L.new(mc.outputs[2],b.inputs["Base Color"])
        if bump: q=N.new("ShaderNodeBump"); q.inputs["Strength"].default_value=bump; q.inputs["Distance"].default_value=.1; L.new(t.outputs[0],q.inputs["Height"]); L.new(q.outputs[0],b.inputs["Normal"])
    if fog:
        cd=N.new("ShaderNodeCameraData"); m1=N.new("ShaderNodeMath"); m1.operation="MULTIPLY"; m1.inputs[1].default_value=-K; m2=N.new("ShaderNodeMath"); m2.operation="EXPONENT"; m3=N.new("ShaderNodeMath"); m3.operation="SUBTRACT"; m3.inputs[0].default_value=1
        lp=N.new("ShaderNodeLightPath"); m4=N.new("ShaderNodeMath"); m4.operation="MULTIPLY"; e=N.new("ShaderNodeEmission"); e.inputs[0].default_value=(*FOG,1); mx=N.new("ShaderNodeMixShader")
        L.new(cd.outputs["View Distance"],m1.inputs[0]); L.new(m1.outputs[0],m2.inputs[0]); L.new(m2.outputs[0],m3.inputs[1]); L.new(m3.outputs[0],m4.inputs[0]); L.new(lp.outputs["Is Camera Ray"],m4.inputs[1])
        L.new(m4.outputs[0],mx.inputs[0]); L.new(b.outputs[0],mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0])
    return m
M=dict(ground=mat("ground",(.060,.043,.026),.95,var=.55,sc=2.2,bump=.8,snow=.53),grass=mat("grass",(.062,.054,.030),.95,var=.45,sc=3,bump=.7,snow=.50),bark=mat("bark",(.060,.048,.040),.9,var=.3,sc=20,bump=0),
 conc=mat("conc",(.24,.235,.225),.85,var=.22,sc=9),roof=mat("roof",(.17,.17,.175),.9,var=.3,sc=7),steel=mat("steel",(.16,.18,.20),.45,.6,var=.12,sc=10),road=mat("road",(.050,.049,.047),.38,var=.35,sc=14,bump=.5),
 panel=mat("panel",(.27,.275,.27),.85,var=.25,sc=8),post=mat("post",(.20,.19,.18),.9,var=.2),wire=mat("wire",(.10,.08,.07),.5,.8,var=0),wood=mat("wood",(.12,.085,.055),.85,var=.3,sc=15),snow=mat("snow",(.50,.54,.60),.8,var=.2,sc=6),
 lit=mat("lit",(1,.7,.4),.5,var=0,em=(1,.62,.28),es=7),bulb=mat("bulb",(1,.7,.4),.5,var=0,em=(1,.66,.34),es=60),dead=mat("dead",(.05,.05,.05),.2,var=0),dark=mat("dark",(.01,.012,.016),.08,var=0),red=mat("red",(.45,.02,.02),.5,var=0),white=mat("white",(.6,.6,.6),.5,var=0),
 line=mat("line",(1,.55,.12),.5,var=0,em=(1,.50,.10),es=3.2,fog=False))
def add(n,v,f,m,smooth=False):
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); me.materials.append(M[m]); o=bpy.data.objects.new(n,me); S.collection.objects.link(o)
    if smooth: me.shade_smooth()
    return o
def box(x,y,z,sx,sy,sz,m,rot=0,n="b"):
    v=[(a*sx/2,b*sy/2,c*sz) for c in(0,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
    o=add(n,v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m); o.location=(x,y,z); o.rotation_euler[2]=rot; return o
# ---- copaci fara frunze
def tree(seed):
    r=random.Random(seed); V=[];F=[]
    def seg(p,q,a,b,k):
        d=(q-p).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); i=len(V)
        for c,rad in((p,a),(q,b)):
            for j in range(k): t=2*math.pi*j/k; V.append(tuple(c+(u*math.cos(t)+w*math.sin(t))*rad))
        for j in range(k): F.append((i+j,i+(j+1)%k,i+k+(j+1)%k,i+k+j))
    def grow(p,d,l,rad,lev):
        n=3 if lev<2 else 2; q=p
        for s in range(n):
            d=(d+Vector((r.gauss(0,.10),r.gauss(0,.10),r.gauss(.03,.06)))*(1+lev*.4)).normalized(); q2=q+d*l/n; seg(q,q2,rad*(1-s/n*.45),rad*(1-(s+1)/n*.45),6 if lev<1 else 4 if lev<2 else 3); 
            if lev<4 and (lev>0 or s>0):
                for _ in range((2 if lev<3 else 2)):
                    ax=d.orthogonal().normalized(); ax.rotate(Matrix.Rotation(r.uniform(0,6.28),3,d)); nd=(d*r.uniform(.5,.9)+ax*r.uniform(.5,.9)+Vector((0,0,.25))).normalized(); grow(q2,nd,l*r.uniform(.45,.62),rad*.45,lev+1)
            q=q2
    grow(Vector((0,0,-.2)),Vector((0,0,1)),r.uniform(9,12),r.uniform(.17,.26),0); return V,F
T=[];EM=[([],[]) for _ in range(6)]
def plant(x,y,s):
    v,f=random.choice(EM); a=random.uniform(0,6.283); i=len(v); h=s/2
    for k in range(4): t=a+k*math.pi/2+math.pi/4; v.append((x+math.cos(t)*h*1.41421,y+math.sin(t)*h*1.41421,0))
    f.append((i,i+1,i+2,i+3))
for i in range(6):
    V,F=tree(100+i); me=bpy.data.meshes.new(f"t{i}"); me.from_pydata(V,[],F); me.materials.append(M["bark"]); T.append(me)
X0,X1,Y0,Y1=-175,78,-160,36
def free(x,y):
    if X0-3<x<X1+4 and Y0-3<y<Y1+3: return False
    if x>X1 and abs(y+20-(x-X1)*.12)<6: return False
    return True
R=560 if SHOT in("S1","S2","S4") else 260
cnt=0
for _ in range(int((2*R)**2/ (34 if R>300 else 26))):
    x,y=random.uniform(-R-50,R-50),random.uniform(-R-40,R-40)
    if not free(x,y) or (SHOT=='S5' and -14<x<48 and 36<y<66): continue
    plant(x,y,random.uniform(.85,1.45)); cnt+=1
for _ in range(26):  # cativa copaci in incinta, departe de depozit
    x,y=random.uniform(X0+8,X1-8),random.uniform(Y0+8,Y1-6)
    if math.hypot(x,y)<34 or (x>5 and y<-24) or abs(y+20)<10 or (-160<x<-60 and -140<y<-100): continue
    plant(x,y,random.uniform(.8,1.2))
for i,(v,f) in enumerate(EM):
    me=bpy.data.meshes.new("em"); me.from_pydata(v,[],f); e=bpy.data.objects.new("em",me); S.collection.objects.link(e); o=bpy.data.objects.new("t",T[i]); S.collection.objects.link(o); o.parent=e
    e.instance_type="FACES"; e.use_instance_faces_scale=True; e.show_instancer_for_render=False
print("copaci",cnt)
add("g",[(-1500,-1500,0),(1500,-1500,0),(1500,1500,0),(-1500,1500,0)],[(0,1,2,3)],"ground")
add("gr",[(X0,Y0,.02),(X1,Y0,.02),(X1,Y1,.02),(X0,Y1,.02)],[(0,1,2,3)],"grass")
def road(P,w,m="road",z=.05):
    v=[];f=[]
    for i,p in enumerate(P):
        a=Vector(P[max(0,i-1)]);b=Vector(P[min(len(P)-1,i+1)]);d=(b-a).normalized();n=Vector((-d.y,d.x))*w/2;v+=[(p[0]+n.x,p[1]+n.y,z),(p[0]-n.x,p[1]-n.y,z)]
        if i: k=2*i; f.append((k-2,k-1,k+1,k))
    add("road",v,f,m)
road([(700,54.6),(X1,-20),(40,-20),(12,-14),(-30,-22),(-90,-60),(-130,-112)],5); road([(12,-14),(8,-9)],9,z=.06)
for _ in range(0):  # pete de zapada
    x,y=random.uniform(X0,X1),random.uniform(Y0,Y1); r=random.uniform(.6,3.2); n=14
    if abs(y+20)<5: continue
    add("sn",[(x+math.cos(t*6.283/n)*r*random.uniform(.6,1.2),y+math.sin(t*6.283/n)*r*.6*random.uniform(.6,1.2),.035+random.random()*.01) for t in range(n)],[tuple(range(n))],"snow")
# ---- depozitul 20x10
box(0,0,0,20,10,4,"conc"); box(0,0,4,21,11,.28,"roof"); box(3,-5.05,.05,4.2,.1,3.1,"steel"); box(1.6,-5.14,3.2,8.4,.12,.16,"steel"); box(5.2,-5.02,.05,.2,.06,3.1,"dark"); box(-6,-5.05,2.6,1.2,.08,.5,"dark"); box(-2.2,-5.05,2.6,1.2,.08,.5,"dark"); box(3,-6.2,0,5,2.4,.07,"road")
for x in(-9.6,-3.2,8.2): box(x,-5.06,0,.35,.14,4,"conc")
def lamp(x,y,on,h=6):
    box(x,y,0,.22,.22,h,"post"); box(x,y-.6,h-.1,.08,1.3,.08,"wire"); 
    bpy.ops.mesh.primitive_cone_add(vertices=20,radius1=.38,radius2=.08,depth=.3,location=(x,y-1.2,h-.1)); bpy.context.object.data.materials.append(M["steel"])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.11,location=(x,y-1.2,h-.3)); bpy.context.object.data.materials.append(M["bulb" if on else "dead"])
    if on: l=bpy.data.lights.new("l","POINT"); l.energy=2600; l.color=(1,.66,.36); l.shadow_soft_size=.2; o=bpy.data.objects.new("l",l); o.location=(x,y-1.2,h-.55); S.collection.objects.link(o)
lamp(-22,-14,False); lamp(66,-14,True); lamp(-120,-100,True); lamp(-60,-118,True)
# ---- pavilioane, postul 1, poarta
def house(x,y,sx,sy,h,rot,lit):
    e=bpy.data.objects.new("e",None); S.collection.objects.link(e); e.location=(x,y,0); e.rotation_euler[2]=rot; L=[box(0,0,0,sx,sy,h,"conc")]
    a,b=sx/2+.5,sy/2+.6; L.append(add("rf",[(-a,-b,h),(a,-b,h),(a,b,h),(-a,b,h),(-a,0,h+sy*.32),(a,0,h+sy*.32)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],"roof"))
    n=int(sx/3.2)
    for i in range(n):
        for s in(-1,1): L.append(box(-sx/2+1.6+i*3.2,s*(sy/2+.03),1.1,1.2,.08,1.3,"lit" if random.random()<lit else "dark"))
    for o in L: o.parent=e
house(-108,-128,34,11,3.4,.05,.22); house(-62,-138,24,10,3.2,-.04,.15); house(-145,-85,18,9,3.2,1.5,.1); house(52,-36,10,7,3,.0,.5)
SX,SY=-152,-130  # santinela 1: 200 m
box(SX,SY,0,1.6,1.6,.25,"wood"); 
for a in(-1,1): box(SX+a*.75,SY,.25,.08,1.6,2.2,"wood")
box(SX,SY+.75,.25,1.6,.08,2.2,"wood"); box(SX,SY,2.45,2.1,2.1,.12,"roof"); lamp(SX+4,SY+2,True,5)
GX,GY=X1-7.5,-20
for s in(-1,1): box(X1,-20+s*3.4,0,.5,.5,2.6,"conc")
for i in range(8): box(X1+6,-23+i*.86,1.02,.09,.86,.12,"red" if i%2 else "white")
box(X1+6,-24,0,.3,.3,1.15,"white"); 
for s in(-1,1): 
    for i in range(12): box(X1,-20+s*(.25+i*.26),.15,.05,.05,2,"steel")
    box(X1,-20+s*1.6,2.1,.06,3.1,.07,"steel"); box(X1,-20+s*1.6,.2,.06,3.1,.07,"steel")
# ---- gardul din placi + sarma
def fence(a,b,gap=None):
    a,b=Vector(a),Vector(b); L=(b-a).length; n=int(L/2.5); d=(b-a)/n; ang=math.atan2(d.y,d.x); detail=SHOT in("S5","S6")
    for i in range(n):
        p=a+d*(i+.5); 
        if gap and (p-Vector(gap)).length<1.3:
            box(p.x-.95,p.y,0,.6,.05,2,"panel",ang); box(p.x+.95,p.y,0,.6,.05,2,"panel",ang); box(p.x,p.y,1.35,1.3,.05,.65,"panel",ang)
        else: box(p.x,p.y,0,2.42,.05,2,"panel",ang)
        q=a+d*i; box(q.x,q.y,0,.14,.14,2.65,"post",ang)
    for h in(2.2,2.38,2.56): 
        o=box((a.x+b.x)/2,(a.y+b.y)/2,h,L,.02,.02,"wire",ang)
fence((X0,Y1),(X1,Y1),(4,Y1)); fence((X0,Y0),(X1,Y0)); fence((X0,Y0),(X0,Y1)); fence((X1,Y0),(X1,-24)); fence((X1,-16.4),(X1,Y1))
# ---- liniile de distanta (cresc)
def dist(a,b,t0,t1):
    a,b=Vector(a),Vector(b); L=(b-a).length; ang=math.atan2(b.y-a.y,b.x-a.x); w={"S3":.35,"S4":.9,"S5":.16}.get(SHOT,.3)
    o=add("ln",[(0,-w/2,0),(1,-w/2,0),(1,w/2,0),(0,w/2,0),(0,-w/2,.05),(1,-w/2,.05),(1,w/2,.05),(0,w/2,.05)],[(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5)],"line"); o.location=(a.x,a.y,.14); o.rotation_euler[2]=ang
    o.scale=(.01,1,1); o.keyframe_insert("scale",frame=t0); o.scale=(L,1,1); o.keyframe_insert("scale",frame=t1); return a,b
A=None
DOOR=(3,-6.4)
if SHOT=="S3": A=dist((3,-9),(X1-1.5,-20),16,70)
if SHOT=="S4": A=dist((-8,-6),(SX+2,SY+2),14,80)
if SHOT=="S5": A=dist((4,Y1-.4),(4,5.4),8,52)
# ---- lumina: amurg / luna
w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes["Background"]; tc=nt.nodes.new("ShaderNodeTexCoord"); sp=nt.nodes.new("ShaderNodeSeparateXYZ"); rp=nt.nodes.new("ShaderNodeValToRGB")
rp.color_ramp.elements[0].position=.0; rp.color_ramp.elements[0].color=(*FOG,1); rp.color_ramp.elements[1].position=.45; rp.color_ramp.elements[1].color=(.012,.020,.040,1)
nt.links.new(tc.outputs["Generated"],sp.inputs[0]); nt.links.new(sp.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.0
su=bpy.data.lights.new("s","SUN"); su.energy=2.1; su.color=(.62,.76,1); su.angle=.03; so=bpy.data.objects.new("s",su); so.rotation_euler=(math.radians(52),0,math.radians(-38)); S.collection.objects.link(so)
# ---- camera
cam=bpy.data.cameras.new("c"); co=bpy.data.objects.new("c",cam); S.collection.objects.link(co); S.camera=co; cam.clip_end=4000
P={"S1":((300,-400,230),(170,-265,150),(-40,-62,0),(-45,-62,0),34),"S2":((120,-250,95),(40,-215,70),(-40,-60,0),(-45,-55,0),32),"S3":((74,-88,40),(66,-80,33),(33,-17,0),(30,-15,0),32),
   "S4":((-10,-262,190),(-35,-240,176),(-76,-62,0),(-78,-62,0),30),"S5":((31,56,15),(25,51,11.5),(3,20,0),(3,18,0),32),"S6":((-31,-27,1.7),(-28.5,-24,1.8),(-14,-6,3.8),(-13,-6,3.7),30)}[SHOT]
cam.lens=P[4]; n=LEN[SHOT]; ANC=[]
def pose(f):
    u=f/(n-1); u=u*u*(3-2*u)*.35+u*.65; p=Vector(P[0]).lerp(Vector(P[1]),u); t=Vector(P[2]).lerp(Vector(P[3]),u); co.location=p; co.rotation_euler=(t-p).to_track_quat("-Z","Y").to_euler(); bpy.context.view_layer.update()
r=S.render; r.engine="CYCLES"; S.cycles.device="CPU"; S.cycles.samples=SPP; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.03; S.cycles.use_denoising=True; S.cycles.max_bounces=4; S.cycles.diffuse_bounces=2; S.cycles.seed=0
r.resolution_x=W; r.resolution_y=W*9//16; r.use_persistent_data=True; S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; S.view_settings.exposure=1.15; r.image_settings.file_format="JPEG"; r.image_settings.quality=95
os.makedirs(OUT,exist_ok=True)
anc=[]
for f in range(n):
    pose(f); pts={}
    if A:
        for k,q in(("a",A[0]),("b",A[1]),("m",(A[0]+A[1])/2)): c=world_to_camera_view(S,co,Vector((q.x,q.y,.3))); pts[k]=[round(c.x*1920,1),round((1-c.y)*1080,1)]
    anc.append(pts)
json.dump(anc,open(f"{OUT}/{SHOT}.json","w"))
FR=[int(x) for x in sys.argv[7].split(",")] if len(sys.argv)>7 else list(range(n))[PART::OF]
import time; print("gata scena",flush=True)
for f in FR:
    t=time.time(); S.frame_set(f); pose(f); r.filepath=os.path.abspath(f"{OUT}/{SHOT}_{f:03d}.jpg"); bpy.ops.render.render(write_still=True); print(f,round(time.time()-t,1),flush=True)
