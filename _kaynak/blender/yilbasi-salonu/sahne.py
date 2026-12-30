import bpy, numpy as np, math, sys, random
from mathutils import Vector, Matrix, Euler
A=sys.argv[sys.argv.index('--')+1:]; S,CIKTI,GEN,YUK,SPP,KAM=A[0],A[1],int(A[2]),int(A[3]),int(A[4]),A[5]
SITE='/Users/aydemirs/Desktop/BEYZA Aİ/Tankled.github.io/assets/modeller/sahne/'
random.seed(7); R=np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; kol=sc.collection
def dog(h): c=np.array([int(h[i:i+2],16)/255 for i in (1,3,5)]); return (*np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4),1)

# ---------- malzemeler
def mal(ad):
    m=bpy.data.materials.new(ad); m.use_nodes=True; n=m.node_tree.nodes; return m,n,m.node_tree.links,n['Principled BSDF']
def duz(ad,renk,puruz=.5,metal=0,degis=0,kat=0,alt=0,isi=None):
    m,n,l,b=mal(ad); b.inputs['Base Color'].default_value=dog(renk); b.inputs['Roughness'].default_value=puruz; b.inputs['Metallic'].default_value=metal
    if kat: b.inputs['Coat Weight'].default_value=kat; b.inputs['Coat Roughness'].default_value=.06
    if alt: b.inputs['Subsurface Weight'].default_value=alt; b.inputs['Subsurface Radius'].default_value=(.004,.004,.003); 
    if degis:
        o=n.new('ShaderNodeObjectInfo'); h=n.new('ShaderNodeHueSaturation'); mr=n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=1-degis; mr.inputs['To Max'].default_value=1+degis
        l.new(o.outputs['Random'],mr.inputs['Value']); l.new(mr.outputs[0],h.inputs['Value']); h.inputs['Color'].default_value=dog(renk); l.new(h.outputs[0],b.inputs['Base Color'])
    return m
def isikli(ad,renk,guc):
    m=bpy.data.materials.new(ad); m.use_nodes=True; n=m.node_tree.nodes; n.clear(); e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=dog(renk); e.inputs[1].default_value=guc
    o=n.new('ShaderNodeOutputMaterial'); m.node_tree.links.new(e.outputs[0],o.inputs[0]); return m
def foto(ad,dosya,puruz=.42,parlak=1.0,emis=0):
    m,n,l,b=mal(ad); t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{S}/doku/{dosya}.png'); t.extension='MIRROR'
    if emis:
        n.remove(b); e=n.new('ShaderNodeEmission'); e.inputs[1].default_value=emis; l.new(t.outputs[0],e.inputs[0]); l.new(e.outputs[0],n['Material Output'].inputs[0]); return m
    h=n.new('ShaderNodeHueSaturation'); h.inputs['Value'].default_value=parlak; l.new(t.outputs[0],h.inputs['Color']); l.new(h.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=puruz
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; bp.inputs['Distance'].default_value=.001; l.new(t.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal']); return m
def cam(ad,renk='#f4fbf7',ior=1.45,guc=1.0):
    m=bpy.data.materials.new(ad); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); o=n.new('ShaderNodeOutputMaterial')
    t=n.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=dog(renk); g=n.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=0
    f=n.new('ShaderNodeFresnel'); f.inputs[0].default_value=ior; k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=guc; l.new(f.outputs[0],k.inputs[0])
    lp=n.new('ShaderNodeLightPath'); c=n.new('ShaderNodeMath'); c.operation='MULTIPLY'; l.new(k.outputs[0],c.inputs[0]); l.new(lp.outputs['Is Camera Ray'],c.inputs[1])
    x=n.new('ShaderNodeMixShader'); l.new(c.outputs[0],x.inputs[0]); l.new(t.outputs[0],x.inputs[1]); l.new(g.outputs[0],x.inputs[2]); l.new(x.outputs[0],o.inputs[0]); return m
def ceviz(ad,renkler,olc=(1.2,16,16),puruz=.38):
    m,n,l,b=mal(ad); tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=olc; l.new(tc.outputs['Object'],mp.inputs[0])
    a=n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=2.2; a.inputs['Detail'].default_value=9; a.inputs['Roughness'].default_value=.62; a.inputs['Distortion'].default_value=.7; l.new(mp.outputs[0],a.inputs[0])
    r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position,e[1].position=.3,.72; e[0].color,e[1].color=dog(renkler[0]),dog(renkler[2]); q=e.new(.5); q.color=dog(renkler[1]); l.new(a.outputs[0],r.inputs[0])
    mp2=n.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(olc[0]*5,olc[1]*18,olc[2]*18); l.new(tc.outputs['Object'],mp2.inputs[0]); a2=n.new('ShaderNodeTexNoise'); a2.inputs['Scale'].default_value=2; a2.inputs['Detail'].default_value=5; l.new(mp2.outputs[0],a2.inputs[0])
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.55; l.new(r.outputs[0],mx.inputs[6]); r2=n.new('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position=.35; r2.color_ramp.elements[0].color=(.35,.3,.27,1); r2.color_ramp.elements[1].position=.55; l.new(a2.outputs[0],r2.inputs[0]); l.new(r2.outputs[0],mx.inputs[7])
    l.new(mx.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=puruz; bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.08; l.new(a2.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal']); return m

# ---------- geometri
def ag(ad,nk,yuz,m,uv=None,puruzsuz=False,ust=None):
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(p) for p in nk],[],[tuple(int(i) for i in f) for f in yuz])
    if uv is not None:
        u=me.uv_layers.new(); 
        for lp in me.loops: u.data[lp.index].uv=uv[lp.vertex_index]
    if puruzsuz: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if m: me.materials.append(m)
    o=bpy.data.objects.new(ad,me); kol.objects.link(o); o.parent=ust; return o
def dort(ad,p,m,ust=None,uv=((0,0),(1,0),(1,1),(0,1))): return ag(ad,p,[(0,1,2,3)],m,uv,ust=ust)
def kutu(ad,a,b,m,ust=None,pah=0):
    x0,y0,z0=a;x1,y1,z1=b
    o=ag(ad,[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,ust=ust)
    if pah: d=o.modifiers.new('p','BEVEL'); d.width=pah; d.segments=3; o.data.polygons.foreach_set('use_smooth',[True]*6); w=o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
def kure(ad,yer,r,m,ust=None,n=32):
    u=np.linspace(0,2*np.pi,n,endpoint=False); v=np.linspace(0,np.pi,n//2+1); nk=[(r*math.sin(b)*math.cos(a),r*math.sin(b)*math.sin(a),r*math.cos(b)) for b in v for a in u]
    f=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(n//2) for j in range(n)]; o=ag(ad,nk,f,m,puruzsuz=True,ust=ust); o.location=yer; return o
def kopya(o,yer,don=(0,0,0),olc=1,ust=None):
    k=bpy.data.objects.new(o.name+'k',o.data); kol.objects.link(k); k.location=yer; k.rotation_euler=don if isinstance(don,(Euler,tuple)) else don.to_euler(); k.scale=(olc,)*3 if np.isscalar(olc) else olc; k.parent=ust; return k
def boru(ad,noktalar,r,m,ust=None):
    c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=3; s=c.splines.new('POLY'); s.points.add(len(noktalar)-1)
    for p,q in zip(s.points,noktalar): p.co=(*q,1)
    if m: c.materials.append(m)
    o=bpy.data.objects.new(ad,c); kol.objects.link(o); o.parent=ust; return o
GIZLI=bpy.data.collections.new('kalip')
def kalip(o): kol.objects.unlink(o); GIZLI.objects.link(o); return o

# ---------- urun (cm -> m)
c=.01; urun=bpy.data.objects.new('urun',None); kol.objects.link(urun); urun.location=(.13,.185,.75); urun.rotation_euler=(0,0,math.radians(27))
W=7.0; TB=1.6; TT=21.2; LA,LU=26.5,28.3; KT=30.0; ON=-7.2; ARK=7.2; KA=9.1
def u(*p): return [tuple(c*q for q in r) for r in p]
siyah=duz('siyah','#0d0d0e',.42); beyaz=duz('beyaz','#efeee9',.4)
kolm=foto('kolon','kolon',.4)
# kolon: doku z 3.0 (alt) - 24.2 (ust)
v0,v1=(TB-3.0)/21.2,(LU-3.0)/21.2
dort('kolon',u((-W,ARK,TB),(W,ARK,TB),(W,ARK,LU),(-W,ARK,LU)),kolm,urun,((0,v0),(1,v0),(1,v1),(0,v1)))
yanm=foto('kolonyan','kolon_yan',.45)
dort('kolony',u((-W,KA,TB),(-W,ARK,TB),(-W,ARK,LU),(-W,KA,LU)),yanm,urun); dort('kolonr',u((W,ARK,TB),(W,KA,TB),(W,KA,LU),(W,ARK,LU)),yanm,urun); dort('kolona',u((W,KA,TB),(-W,KA,TB),(-W,KA,LU),(W,KA,LU)),kolm,urun)
kw=7.35
def plaka(ad,z0,z1,on,yan,yuz_,w):
    dort(ad+'on',u((-w,ON-.15,z0),(w,ON-.15,z0),(w,ON-.15,z1),(-w,ON-.15,z1)),on,urun)
    dort(ad+'sol',u((-w,KA,z0),(-w,ON-.15,z0),(-w,ON-.15,z1),(-w,KA,z1)),yan,urun); dort(ad+'sag',u((w,ON-.15,z0),(w,KA,z0),(w,KA,z1),(w,ON-.15,z1)),yan,urun)
    dort(ad+'ust',u((-w,ON-.15,z1),(w,ON-.15,z1),(w,KA,z1),(-w,KA,z1)),yuz_,urun,((0,.2),(1,.2),(1,.75),(0,.75))); dort(ad+'alt',u((-w,KA,z0),(w,KA,z0),(w,ON-.15,z0),(-w,ON-.15,z0)),yuz_,urun)
plaka('kapak',LU,KT,foto('kapakon','kapak_on',.4),foto('kapakyan','kapak_yan',.45),kolm,kw)
plaka('taban',0,TB,foto('tabanon','taban_on',.45),foto('tabanyan','taban_yan',.45),kolm,7.05)
# LED difuzoru: yanlar hafif, alt guclu
led=isikli('led','#ffe6c4',3.6); ledalt=isikli('ledalt','#fff0d8',11)
lw=6.95
dort('l1',u((-lw,ON+.15,LA),(lw,ON+.15,LA),(lw,ON+.15,LU),(-lw,ON+.15,LU)),led,urun); dort('l2',u((-lw,ARK-.3,LA),(-lw,ON+.15,LA),(-lw,ON+.15,LU),(-lw,ARK-.3,LU)),led,urun)
dort('l3',u((lw,ON+.15,LA),(lw,ARK-.3,LA),(lw,ARK-.3,LU),(lw,ON+.15,LU)),led,urun); dort('l4',u((-lw,ARK-.3,LA),(lw,ARK-.3,LA),(lw,ON+.15,LA),(-lw,ON+.15,LA)),ledalt,urun)
d=ag('dugme',[(0,.62*math.cos(a),.62*math.sin(a)) for a in np.linspace(0,2*np.pi,32,endpoint=False)]+[(-.18,.55*math.cos(a),.55*math.sin(a)) for a in np.linspace(0,2*np.pi,32,endpoint=False)],[(i,(i+1)%32,32+(i+1)%32,32+i) for i in range(32)]+[tuple(range(32,64))],beyaz,ust=urun); d.location=(-lw*c-.0002,5.6*c,27.4*c); d.scale=(c,c,c)
# hazne
T=6.95; y0,y1=ON+.1,ARK-.15; g=cam('cam',guc=.85); ge=cam('camust',guc=.6); gy=cam('camyan',guc=.08)
for ad,p in (('c1',((-T,y0,TB),(T,y0,TB),(T,y0,TT),(-T,y0,TT))),('c2',((T,y0,TB),(T,y1,TB),(T,y1,TT),(T,y0,TT))),('c4',((-T,y1,TB),(-T,y0,TB),(-T,y0,TT),(-T,y1,TT)))): dort(ad,u(*p),g if ad=='c1' else gy,urun)
dort('kapakcam',u((-T,y0,TT-.35),(T,y0,TT-.35),(T,y1,TT-.35),(-T,y1,TT-.35)),ge,urun)
kose=duz('kose','#a9cdbf',.12,alt=0); kose.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.62
for x,y in ((-T,y0),(T,y0),(T,y1),(-T,y1)): kutu('k',(c*(x-(.32 if x>0 else 0)),c*(y-(.32 if y>0 else 0)),c*(TB+.8)),(c*(x+(.32 if x<0 else 0)),c*(y+(.32 if y<0 else 0)),c*(TT-.8)),kose,urun)
def cerceve(z0,z1,k=.32,tas=.14):
    X=T+tas;Y0=y0-tas;Y1=y1+.1
    for a,b in (((-X,Y0,z0),(X,Y0+k,z1)),((-X,Y1-k,z0),(X,Y1,z1)),((-X,Y0,z0),(-X+k,Y1,z1)),((X-k,Y0,z0),(X,Y1,z1))): kutu('cer',[c*q for q in a],[c*q for q in b],siyah,urun)
cerceve(TB,TB+1.0); cerceve(TT-1.0,TT)
SU=TT-2.6; su=cam('su','#eefaf6',1.33,1.0); dort('su',u((-T,y0,SU),(T,y0,SU),(T,y1,SU),(-T,y1,SU)),su,urun)
# kum
def gur(x,y,t): return math.sin(x*1.1+t)*math.cos(y*.9+t*1.7)*.35+math.sin(x*2.7+y*2.1+t)*.12
n=60; gx=np.linspace(-T+.05,T-.05,n); gy=np.linspace(y0+.05,y1-.05,n)
def zem(x,y): return 3.3+(y-y0)/(y1-y0)*1.7+gur(x,y,1.3)+.35*math.exp(-((x+3)**2+(y-2)**2)/9)
nk=[(x*c,y*c,(zem(x,y)+R.normal(0,.03))*c) for y in gy for x in gx]; yz=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(n-1) for j in range(n-1)]
kn=[i for i in range(n)]+[i*n+n-1 for i in range(1,n)]+[(n-1)*n+j for j in range(n-2,-1,-1)]+[i*n for i in range(n-2,0,-1)]; tb=len(nk)
nk+=[(nk[i][0],nk[i][1],(TB+.1)*c) for i in kn]; yz+=[(kn[(i+1)%len(kn)],kn[i],tb+i,tb+(i+1)%len(kn)) for i in range(len(kn))]
km,kn_,kl,kb=mal('kum'); vo=kn_.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=620; tc=kn_.new('ShaderNodeTexCoord'); kl.new(tc.outputs['Object'],vo.inputs[0]); cr=kn_.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].color=dog('#8d7350'); e[1].color=dog('#e2cfa8'); kl.new(vo.outputs['Color'],cr.inputs[0]); kl.new(cr.outputs[0],kb.inputs['Base Color']); kb.inputs['Roughness'].default_value=.9
bp=kn_.new('ShaderNodeBump'); bp.inputs['Distance'].default_value=.0008; kl.new(vo.outputs['Distance'],bp.inputs['Height']); kl.new(bp.outputs[0],kb.inputs['Normal']); ag('kum',nk,yz,km,ust=urun)
# hazir modeller
def al(dosya,boy,yer,don):
    once=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=SITE+dosya+'.glb'); yeni=[o for o in bpy.data.objects if o not in once]
    bpy.context.view_layer.update(); k=[o.matrix_world@Vector(v) for o in yeni if o.type=='MESH' for v in o.bound_box]; mn=Vector([min(p[i] for p in k) for i in range(3)]); mx=Vector([max(p[i] for p in k) for i in range(3)])
    e=bpy.data.objects.new(dosya,None); kol.objects.link(e)
    for o in yeni:
        if o.parent is None: o.parent=e; o.matrix_parent_inverse=Matrix.Translation(-(mn+mx)/2)
    e.scale=(boy*c/max(mx-mn),)*3; e.location=[q*c for q in yer]; e.rotation_euler=[math.radians(q) for q in don]; e.parent=urun; return e
al('odun-manzanita',11.5,(-.6,.5,7.6),(0,0,25)); al('tas-seiryu',5.2,(2.9,1.0,5.0),(0,0,60)); al('tas-seiryu',3.0,(-3.9,-2.6,4.4),(0,20,200)); al('balik-beta',6.6,(1.9,-3.2,12.6),(0,-4,196))
# bitkiler
def yaprak(boy,en,kiv,seg=9,sap=0,dalga=0):
    P=[];x=0;z=0;a=math.radians(78);
    for i in range(seg+1):
        t=i/seg; P.append((x,z,a)); a-=kiv/seg; x+=boy/seg*math.cos(a); z+=boy/seg*math.sin(a)
    nk=[];f=[]
    for i,(x,z,a) in enumerate(P):
        t=i/seg; w=en/2*max(.0,math.sin(math.pi*min(1,max(0,(t-sap)/(1-sap))))**.75) if t>sap else 0; w=max(w,en*.035); d=dalga*math.sin(t*19)
        nk+=[(x-math.sin(a)*w*.22,-w,z+math.cos(a)*w*.22+d),(x,0,z),(x-math.sin(a)*w*.22,w,z+math.cos(a)*w*.22-d)]
        if i: k=3*i; f+=[(k-3,k-2,k+1,k),(k-2,k-1,k+2,k+1)]
    return nk,f
# bitki camdan disari tasmasin: tasan yaprak once kendi kokunde doner, sigmazsa kisalir
SINIR=((-T+.45,T-.45),(y0+.45,y1-.35),(TB,SU-.25)); TASAN=[0]
def icinde(p,M): return all(a*c<=v[i]<=b*c for q in p for v in (M@Vector(q),) for i,(a,b) in enumerate(SINIR))
def sigdir(p,M):
    if icinde(p,M): return M
    TASAN[0]+=1; k=M.translation.copy(); G=Matrix.Translation(k); Gi=Matrix.Translation(-k)
    for o in (1,.9,.8,.7,.6,.5,.4,.3):
        for a in range(0,181,10):
            for i in (1,-1):
                N=G@Matrix.Rotation(math.radians(a*i),4,'Z')@Matrix.Scale(o,4)@Gi@M
                if icinde(p,N): return N
    raise SystemExit('yaprak sigmadi %s'%(k/c))
def birlesik(ad,parcalar,m):
    nk=[];f=[]
    for (p,q),M in parcalar:
        M=sigdir(p,M)
        b=len(nk); nk+=[tuple(M@Vector(v)) for v in p]; f+=[tuple(i+b for i in g) for g in q]
    return ag(ad,nk,f,m,puruzsuz=True,ust=urun)
def ycm(ad,r1,degis=.25,saydam=.25):
    m=duz(ad,r1,.38,degis=0); n_=m.node_tree.nodes; l=m.node_tree.links; b=n_['Principled BSDF']; t=n_.new('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=dog(r1); x=n_.new('ShaderNodeMixShader'); x.inputs[0].default_value=saydam
    tc=n_.new('ShaderNodeTexCoord'); no=n_.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=60; l.new(tc.outputs['Object'],no.inputs[0]); h=n_.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value=dog(r1); mr=n_.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.3; mr.inputs['From Max'].default_value=.7; mr.inputs['To Min'].default_value=1-degis; mr.inputs['To Max'].default_value=1+degis; l.new(no.outputs[0],mr.inputs[0]); l.new(mr.outputs[0],h.inputs['Value']); l.new(h.outputs[0],b.inputs['Base Color']); l.new(h.outputs[0],t.inputs[0])
    l.new(b.outputs[0],x.inputs[1]); l.new(t.outputs[0],x.inputs[2]); l.new(x.outputs[0],n_['Material Output'].inputs[0]); return m
koyu,orta,acik=ycm('anubias','#2f6a26'),ycm('fern','#4c8a2c'),ycm('sap','#79b13a',.3,.35)
def M(x,y,z,don,eg=0,o=1): return Matrix.Translation((x*c,y*c,z*c))@Matrix.Rotation(don,4,'Z')@Matrix.Rotation(eg,4,'Y')@Matrix.Scale(o*c,4)
def demet(ad,x,y,z,adet,boy,en,kiv,m,sap,eg=(.1,.7)):
    birlesik(ad,[(yaprak(random.uniform(*boy),en*random.uniform(.8,1.2),random.uniform(*kiv),sap=sap,dalga=.02),M(x+random.uniform(-.25,.25),y+random.uniform(-.25,.25),z,i*2.4+random.uniform(-.3,.3),random.uniform(*eg))) for i in range(adet)],m)
demet('anubias1',-1.2,-.6,6.0,10,(2.6,4.0),1.75,(.5,1.3),koyu,.38); demet('anubias2',2.3,2.2,7.6,8,(2.4,3.6),1.6,(.5,1.2),koyu,.38); demet('anubias3',-3.6,.4,4.8,8,(2.4,3.4),1.5,(.5,1.2),koyu,.38)
demet('fern',-4.0,3.8,4.8,11,(6,10.5),1.15,(.3,1.1),orta,.12,(0,.45)); demet('fern2',4.4,4.2,4.8,8,(5,8.5),1.1,(.3,1.0),orta,.12,(0,.45))
def sapli(x,y,z,boy):
    p=[]; eg=random.uniform(-.1,.1); yn=random.uniform(0,6)
    for k in range(int(boy/.62)):
        h=k*.62; q=.6+.4*math.sin(min(1,h/boy)*2.4)
        for j in range(6): p.append((yaprak(1.25*q,.26,.7,4),M(x+eg*h*math.cos(yn),y+eg*h*math.sin(yn),z+h,j*math.pi/3+k*.5,.55)))
    return p
P=[]; [P.extend(sapli(x,y,4.9,b)) for x,y,b in ((-5.4,5.2,11.5),(-4.4,5.7,12.6),(-3.2,5.4,10.6),(-5.6,4.0,9.2),(2.8,5.6,10.2),(3.9,5.8,11.6),(5.3,5.3,9.4))]; birlesik('sapli',P,acik)
P=[]
for _ in range(120):
    x,y=random.uniform(-6.2,6.2),random.uniform(y0+.8,1.5)
    if math.hypot(x-1.2,y+3.5)<2.5: continue
    for j in range(5): P.append((yaprak(random.uniform(.5,1.05),.14,.9,3),M(x+random.uniform(-.15,.15),y+random.uniform(-.15,.15),zem(x,y)-.05,random.uniform(0,6.3),random.uniform(0,.6))))
birlesik('cim',P,acik)
# kablo
bpy.context.view_layer.update(); ters=urun.matrix_world.inverted()
for o in bpy.data.objects:   # hazne icindeki her sey camin icinde mi
    kk_=o
    while kk_.parent and kk_.parent is not urun: kk_=kk_.parent
    if o.type=='MESH' and (o.name.split('.')[0] in ('anubias1','anubias2','anubias3','fern','fern2','sapli','cim') or kk_.name.split('.')[0] in ('odun-manzanita','tas-seiryu','balik-beta')):
        v=[ters@o.matrix_world@q.co/c for q in o.data.vertices]; mn=[min(q[i] for q in v) for i in range(3)]; mx=[max(q[i] for q in v) for i in range(3)]
        ok=mn[0]>-T+.35 and mx[0]<T-.35 and mn[1]>y0+.35 and mx[1]<y1-.3 and mx[2]<SU
        print('KONTROL',kk_.name,o.name,'ICERIDE' if ok else 'DISARIDA',[round(q,1) for q in mn+mx])
        if not ok: raise SystemExit('camdan tasan nesne: '+o.name)
print('KONTROL tasan yaprak duzeltildi:',TASAN[0])
boru('kablo',[(.2,.29,.755),(.32,.36,.756),(.45,.40,.757),(.55,.425,.75),(.56,.44,.6),(.56,.45,.2)],.0028,siyah)

# ---------- oda
dv,dn,dl,db=mal('duvar'); no=dn.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=3.2; no.inputs['Detail'].default_value=8; cr=dn.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position,e[1].position=.3,.75; e[0].color,e[1].color=dog('#8d9683'),dog('#a3ab97'); dl.new(no.outputs[0],cr.inputs[0]); dl.new(cr.outputs[0],db.inputs['Base Color']); db.inputs['Roughness'].default_value=.88
n2=dn.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=55; bp=dn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.06; dl.new(n2.outputs[0],bp.inputs['Height']); dl.new(bp.outputs[0],db.inputs['Normal'])
DY=.15 # duvar konsoldan ayrik: fon perde araya duser
dort('duvar',[(-3,.52+DY,0),(3,.52+DY,0),(3,.52+DY,2.7),(-3,.52+DY,2.7)],dv); dort('yer',[(-3,-3,0),(3,-3,0),(3,.52+DY,0),(-3,.52+DY,0)],ceviz('yer',('#5a3f2a','#7a5839','#94704b'),(1,7,7),.45))
kutu('supurgelik',(-3,.5+DY,0),(3,.52+DY,.1),beyaz)
cv=ceviz('ceviz',('#4d3526','#6f4f39','#8f6c50')); X0,X1=-.52,1.5
kutu('tabla',(X0,-.01,.715),(X1,.45,.75),cv,pah=.004); kutu('govde',(X0+.02,.02,.16),(X1-.02,.45,.715),cv)
cita=ceviz('cita',('#4d3526','#6f4f39','#876449'),(16,16,1.2)); N=88
for i in range(N):
    x=X0+.03+(X1-X0-.06)*(i+.5)/N; w=(X1-X0-.06)/N*.47
    ag('ct',[(x+w*math.cos(a),.02-w*1.1*math.sin(a),z) for z in (.18,.705) for a in np.linspace(0,math.pi,9)],[(j+1,j,j+9,j+10) for j in range(8)],cita,puruzsuz=True)
for x in (X0+.1,X1-.1): kutu('ayak',(x-.02,.06,0),(x+.02,.1,.16),siyah)
# pencere
px0,px1,pz0,pz1=.56,1.36,.93,2.2
dort('manzara',[(px0,.512+DY,pz0),(px1,.512+DY,pz0),(px1,.512+DY,pz1),(px0,.512+DY,pz1)],foto('pencere','pencere',emis=.5)); pb=duz('dograma','#e9e6dd',.35)
for a,b in (((px0-.05,.46,pz0-.05),(px0+.01,.53,pz1)),((px1-.01,.46,pz0-.05),(px1+.05,.53,pz1)),((px0,.46,pz0-.05),(px1,.53,pz0+.012)),(((px0+px1)/2-.02,.475,pz0),((px0+px1)/2+.02,.53,pz1)),((px0,.485,1.5),(px1,.53,1.525))): kutu('d',(a[0],a[1]+DY,a[2]),(b[0],b[1]+DY,b[2]),pb,pah=.003)
kutu('denizlik',(px0-.09,.585,pz0-.085),(px1+.09,.53+DY,pz0-.05),pb,pah=.004)
# keten perde
def keten(ad,renk):
    m,n,l,b=mal(ad); uv=n.new('ShaderNodeUVMap'); kat=[]
    for olc in ((1500,38,1),(38,1500,1),(26,7,1)):   # cozgu, atki, genis ton farki (UV metre)
        mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=olc; l.new(uv.outputs[0],mp.inputs[0]); t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=1; t.inputs['Detail'].default_value=2; l.new(mp.outputs[0],t.inputs[0]); kat.append(t.outputs[0])
    def mat(i,a,q): k=n.new('ShaderNodeMath'); k.operation=i; [l.new(z,k.inputs[y]) if not isinstance(z,(int,float)) else setattr(k.inputs[y],'default_value',z) for y,z in enumerate((a,q))]; return k.outputs[0]
    ip=mat('ADD',kat[0],kat[1]); ton=mat('ADD',mat('MULTIPLY',mat('SUBTRACT',ip,1.0),.55),mat('MULTIPLY',mat('SUBTRACT',kat[2],.5),.22)); h=n.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value=dog(renk); l.new(mat('ADD',ton,1.0),h.inputs['Value'])
    l.new(h.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=.12; b.inputs['Sheen Weight'].default_value=.25; b.inputs['Sheen Roughness'].default_value=.6
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.0006; l.new(ip,bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    t=n.new('ShaderNodeBsdfTranslucent'); l.new(h.outputs[0],t.inputs[0]); l.new(bp.outputs[0],t.inputs['Normal']); x=n.new('ShaderNodeMixShader'); l.new(b.outputs[0],x.inputs[1]); l.new(t.outputs[0],x.inputs[2]); l.new(x.outputs[0],n['Material Output'].inputs[0])
    sp=n.new('ShaderNodeSeparateXYZ'); l.new(uv.outputs[0],sp.inputs[0]); x.inputs[0].default_value=.38   # kenar dikisi cift kat: daha az isik gecirir
    l.new(mat('ADD',.12,mat('MULTIPLY',mat('MULTIPLY',mat('GREATER_THAN',sp.outputs[0],.022),mat('LESS_THAN',sp.outputs[0],WF-.022)),.26)),x.inputs[0]); return m
z_=np.load(S+'/perde.npz'); PP=z_['P']; WF=float(z_['WF']); nv,nu_=PP.shape[:2]
pd=ag('perde',PP.reshape(-1,3).tolist(),[(i*nu_+j,(i+1)*nu_+j,(i+1)*nu_+j+1,i*nu_+j+1) for i in range(nv-1) for j in range(nu_-1)],keten('keten','#e6dccb'),[(j/(nu_-1)*WF,-i/(nv-1)*float(z_['H'])) for i in range(nv) for j in range(nu_)],True)
sb=pd.modifiers.new('s','SUBSURF'); sb.levels=sb.render_levels=1; kl_=pd.modifiers.new('k','SOLIDIFY'); kl_.thickness=.0009

# ---------- cam dali
igne=duz('igne','#3a6b3f',.5,degis=.35); dalm=duz('dalm','#5b4330',.85)
def igneler(nk,f,a,b,boy,sik=.0013,don0=0):
    a,b=Vector(a),Vector(b); y=(b-a); L=y.length; y.normalize(); yan=y.cross(Vector((0,0,1))); yan.normalize(); dk=yan.cross(y); n=int(L/sik)
    for i in range(n):
        t=i/n; p=a+y*(t*L); q=i*2.39996+don0; r=yan*math.cos(q)+dk*(math.sin(q)*.75); e=.72+random.uniform(-.12,.12); d=(y*math.cos(e)+r*math.sin(e)); d.z+=.05; d.normalize(); bb=boy*random.uniform(.75,1.1)*(1 if t<.85 else 1.1-.6*(t-.85)/.15); w=y.cross(r); w.normalize(); w*=.00075; m=p+d*bb*.45; k=len(nk)
        nk+=[p,m+w,p+d*bb,m-w]; f.append((k,k+1,k+2,k+3))
def dal(ad,L,tohum):
    random.seed(tohum); nk=[];f=[]; eg=[]
    ana=[Vector((L*t,L*.05*math.sin(t*3+tohum),-L*.10*t*t)) for t in np.linspace(0,1,9)]
    for a,b in zip(ana,ana[1:]): igneler(nk,f,a,b,.0155)
    n=int(L/.019)
    for i in range(1,n):
        t=i/n; k=min(7,int(t*8)); p=ana[k].lerp(ana[k+1],t*8-k); yn=1 if i%2 else -1; b=(L*.42*(1-t)**.8+.018)*random.uniform(.8,1.1); a=.85+random.uniform(-.12,.12)
        q=p+Vector((b*math.cos(a),yn*b*math.sin(a),random.uniform(-.12,.10)*b)); igneler(nk,f,p,q,.0145,don0=i); eg.append((p,q))
        if b>.06:
            for s in (.4,.68):
                for y2 in (1,-1): p2=p.lerp(q,s); a2=a*yn+y2*.75; q2=p2+Vector((math.cos(a2),math.sin(a2),random.uniform(-.1,.1)))*b*.38*(1.3-s); igneler(nk,f,p2,q2,.013,don0=i)
    kk=len(nk); mats=len(f)
    for p,q in [(ana[i],ana[i+1]) for i in range(8)]+eg:   # ince dal govdesi
        r=.0016 if (p in ana) else .0009; y=(q-p).normalized(); s=y.cross(Vector((0,0,1))).normalized()*r; d=s.cross(y).normalized()*r; k=len(nk); nk+=[p+s,p+d,p-s,p-d,q+s*.6,q+d*.6,q-s*.6,q-d*.6]; f+=[(k+i,k+(i+1)%4,k+4+(i+1)%4,k+4+i) for i in range(4)]
    o=ag(ad,nk,f,igne); o.data.materials.append(dalm); o.data.polygons.foreach_set('material_index',[0]*mats+[1]*(len(f)-mats)); return kalip(o)
D=[dal(f'dal{i}',.30,i+1) for i in range(5)]; Kd=[dal(f'kdal{i}',.17,i+20) for i in range(4)]
random.seed(11)
def yerles(o,p,yon,egim,yuv,olc): return kopya(o,p,(Matrix.Rotation(yon,3,'Z')@Matrix.Rotation(-egim,3,'Y')@Matrix.Rotation(yuv,3,'X')),olc)
AX,AY=-.86,.06; AH=2.15; boru('govde',[(AX,AY,0),(AX,AY,2.05)],.022,dalm)
def ar(z): return .60*max(0,1-z/AH)**.85
z=.22
while z<2.08:
    r=ar(z); n=int(2*math.pi*r/.115)+5; f0=random.uniform(0,6)
    for i in range(n):
        yn=f0+i*2*math.pi/n+random.uniform(-.1,.1); rr=r*random.uniform(.86,1.08); eg=.62*(z/AH)**1.5-.12+random.uniform(-.1,.1)
        for k,ic in enumerate((rr-.27,rr-.46)):
            if k and ic<0: break
            ic=max(0,ic); yerles(random.choice(D),(AX+ic*math.cos(yn),AY+ic*math.sin(yn),z+ic*math.sin(eg)*.6),yn,eg,random.uniform(-.3,.3),min(1.05,(rr-ic)/.29)*random.uniform(.92,1.06))
    z+=.062+.02*(1-z/AH)
top_=[duz('bordo','#6d0f1c',.16,.35,kat=1),duz('altin','#c79a4b',.24,1),duz('krem','#e9dcc4',.42,.05,kat=.35),duz('bordomat','#7c1a26',.5,.25)]; alt_=duz('kapsul','#caa25a',.3,1)
def sus(p,r,m,ip=True):
    kure('sus',p,r,m); o=ag('kaps',[(r*.2*math.cos(a),r*.2*math.sin(a),z) for z in (r*.95,r*1.2) for a in np.linspace(0,2*np.pi,20,endpoint=False)],[(i,(i+1)%20,20+(i+1)%20,20+i) for i in range(20)]+[tuple(range(20,40))],alt_); o.location=p
    if ip: boru('ip',[(p[0],p[1],p[2]+r*1.2),(p[0],p[1],p[2]+r*1.2+.035)],.0005,alt_)
j=0; yerler=[]
while j<46:
    z=random.uniform(.35,1.95); yn=random.uniform(-2.9,.5); r=ar(z)*random.uniform(.9,1.02); p=Vector((AX+r*math.cos(yn),AY+r*math.sin(yn),z-.035))
    if all((p-q).length>.12 for q in yerler): yerler.append(p); sus(p,random.choice((.031,.027,.023)),top_[j%4]); j+=1
amp=isikli('ampul','#ff9a3c',11); kk=kalip(kure('ampul',(0,0,0),0.0040,amp,n=10))
for i in range(420):
    z=.25+1.8*(i/420)**1.1; yn=i*.71+random.uniform(-.12,.12); r=ar(z)*random.uniform(.72,1.0); kopya(kk,(AX+r*math.cos(yn),AY+r*math.sin(yn),z+random.uniform(-.02,.02)))

# ---------- konsol ustu
# yesillik seridi: konsolun arkasi
random.seed(5); SERIT=[]
for x,yb in [(q,.34) for q in np.linspace(-.46,-.06,8)]+[(q,.375) for q in np.linspace(.36,1.1,9)]:
    for s in (0,1,0,1): SERIT.append(yerles(random.choice(Kd if random.random()<.45 else D),(x+random.uniform(-.02,.02),yb+random.uniform(-.03,.03),.768+random.uniform(0,.02)),(math.pi if s else 0)+random.uniform(-.55,.55),random.uniform(.0,.28),random.uniform(-.4,.4),random.uniform(.66,.95)))
for i in range(9): yerles(random.choice(Kd),(-.46+.05*i,.27,.764),random.uniform(-2.3,-.8),random.uniform(.0,.12),0,random.uniform(.6,.8))
tel=[]
for i,x in enumerate(np.linspace(-.48,-.03,34)): tel.append((x,.32+.035*math.sin(i*.8),.795+.018*math.sin(i*1.31)))
boru('tel',tel,.0006,alt_); [kopya(kk,(p[0],p[1],p[2]+.003),olc=1.0) for p in tel[::2]]
tel=[(x,.36+.03*math.sin(i*.8),.80+.018*math.sin(i*1.31)) for i,x in enumerate(np.linspace(.36,1.1,46))]; boru('tel2',tel,.0006,alt_); [kopya(kk,(p[0],p[1],p[2]+.003)) for p in tel[::2]]
sus((-.265,.15,.781),.031,top_[0],False); sus((-.325,.205,.777),.027,top_[1],False); sus((-.215,.215,.776),.026,top_[2],False); sus((.44,.10,.775),.025,top_[1],False)
# hediyeler
def hediye(x,y,z,a,b,h,don,kagit,serit,fiyonk=True):
    e=bpy.data.objects.new('hed',None); kol.objects.link(e); e.location=(x,y,z); e.rotation_euler=(0,0,don); kutu('p',(-a/2,-b/2,0),(a/2,b/2,h),kagit,e,.0022); s=.011; q=.0007
    kutu('s1',(-s,-b/2-q,-0),(s,b/2+q,h+q),serit,e); kutu('s2',(-a/2-q,-s,0),(a/2+q,s,h+q),serit,e)
    if not fiyonk: return
    nk=[];f=[]
    for yn,uz in ((.35,.052),(math.pi-.35,.052),(1.25,.04),(math.pi+1.0,.04)):
        k=len(nk)
        for i in range(25):
            t=i/24*2*math.pi; rr=uz*(1-math.cos(t))/2; yk=.017*math.sin(t)*(1+.3*math.cos(t))+.012*(1-math.cos(t))/2; w=.0095*(1-.55*math.exp(-rr/.008))
            for j in (-1,1): nk.append((rr*math.cos(yn)-j*w*math.sin(yn),rr*math.sin(yn)+j*w*math.cos(yn),h+.006+max(yk+.006,0)))
            if i: b_=k+2*i; f.append((b_-2,b_-1,b_+1,b_))
    for yn in (-.7,math.pi+.6):
        k=len(nk)
        for i in range(12):
            t=i/11; rr=.072*t
            for j in (-1,1): nk.append((rr*math.cos(yn)-j*.009*math.sin(yn),rr*math.sin(yn)+j*.009*math.cos(yn),h+.004+.008*abs(math.sin(t*5))*(1-t*.6)))
            if i: b_=k+2*i; f.append((b_-2,b_-1,b_+1,b_))
    o=ag('fiyonk',nk,f,serit,puruzsuz=True,ust=e); d=o.modifiers.new('k','SOLIDIFY'); d.thickness=.0006; kure('dugum',(0,0,h+.009),.008,serit,e,16)
kraft=duz('kraft','#b59a78',.85); yesil=duz('yesilk','#2f4a36',.6); krem=duz('kremk','#e8dcc6',.7); kad=duz('kadife','#6d1420',.38); alts=duz('altinserit','#c39a55',.34,.7)
hediye(.62,.20,.75,.27,.19,.105,-.18,kraft,kad); hediye(.60,.195,.856,.0001,.0001,.0001,0,kraft,kad,False)
hediye(.90,.13,.75,.17,.15,.13,.25,yesil,alts); hediye(.47,.0+.075,.75,.105,.085,.055,.5,krem,kad)
hediye(-.62,-.30,0,.34,.26,.42,.3,yesil,alts)
# duvar celengi
CX,CZ=-.24,1.42; random.seed(3)
for i in range(46):
    a=i/46*2*math.pi; r=.125+random.uniform(-.014,.014); o=random.choice(Kd); k=kopya(o,(CX+r*math.cos(a),.50+DY-random.uniform(0,.02),CZ+r*math.sin(a)),olc=random.uniform(.5,.68))
    t=Vector((-math.sin(a),-random.uniform(.05,.35),math.cos(a)))+Vector((math.cos(a),0,math.sin(a)))*random.uniform(-.35,.55); k.rotation_euler=t.to_track_quat('X','Y').to_euler()
for i in range(7): a=-math.pi/2+(i-3)*.27; sus((CX+.125*math.cos(a),.455+DY,CZ+.125*math.sin(a)),(.014,.017,.021,.024,.019,.016,.013)[i],top_[(0,1,2,0,1,2,3)[i]],False)
for i in range(20): a=i/20*2*math.pi; kopya(kk,(CX+.135*math.cos(a),.462+DY,CZ+.135*math.sin(a)),olc=.8)
# kagit yildiz
def yildiz(x,y,z,r,m):
    nk=[(0,-r*.2,0),(0,r*.2,0)]+[(q*math.sin(a),0,q*math.cos(a)) for i in range(16) for q,a in (((r if i%4==0 else r*.72) if i%2==0 else r*.33,i*math.pi/8),)]; f=[(0,2+(i+1)%16,2+i) for i in range(16)]+[(1,2+i,2+(i+1)%16) for i in range(16)]
    o=ag('yildiz',nk,f,m); o.location=(x,y,z); boru('ip',[(x,y,z+r),(x,y,2.3)],.0006,alt_)
ky=duz('kagit','#e6bd77',.75); b=ky.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=dog('#ffb45e'); b.inputs['Emission Strength'].default_value=1.5
yildiz(.80,.41,1.45,.115,ky); yildiz(1.05,.43,1.30,.075,ky)

# ---------- isik
def alan(ad,yer,hedef,boy,guc,renk):
    l=bpy.data.lights.new(ad,'AREA'); l.size=boy; l.energy=guc; l.color=dog(renk)[:3]; o=bpy.data.objects.new(ad,l); kol.objects.link(o); o.location=yer; o.rotation_euler=(Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler(); o.visible_glossy=False; return o
alan('ana',(-1.5,-1.9,2.35),(0,.2,.85),1.3,26,'#ffdfba'); alan('dolgu',(1.7,-2.0,2.0),(.2,.3,.9),1.8,7,'#ffe9d2'); alan('pencere',(.96,.36,1.5),(.3,-1.0,.7),.75,6,'#7fa6ff')
w=bpy.data.worlds.new('d'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=dog('#c4c0b8'); w.node_tree.nodes['Background'].inputs[1].default_value=.17

# ---------- kamera
cm=bpy.data.cameras.new('k'); co=bpy.data.objects.new('k',cm); kol.objects.link(co); sc.camera=co
if KAM=='genis': co.location=(-.14,-1.0,1.10); h=(-.005,.25,.965); cm.lens=22.5
elif KAM=='perde': co.location=(.30,-.55,1.10); h=(.47,.5,1.02); cm.lens=60
elif KAM=='yakin': co.location=(-.05,-.55,.98); h=(.13,.18,.90); cm.lens=42
else: co.location=(-.06,-1.0,1.08); h=(.055,.25,.955); cm.lens=39; cm.sensor_fit='VERTICAL'; cm.sensor_height=36
bpy.context.view_layer.update(); sil=[]   # iki kameradan da: hazne acisina giren sag serit dallari
for K in ((-.14,-1.0,1.10),(-.06,-1.0,1.08)):
    aci=lambda p: math.atan2(p[0]-K[0],p[1]-K[1])
    hz=[aci(urun.matrix_world@Vector((x*c,y*c,0))) for x in (-T-.2,T+.2) for y in (y0-.2,y1+.2)]; a1=max(hz)+.012
    for o in SERIT:
        if o.location.x>.2 and o not in sil and min(aci(o.matrix_world@v.co) for v in list(o.data.vertices)[::7])<a1: sil.append(o)
print('KONTROL camdan gorunen dal silindi:',len(sil),'/',len(SERIT)); [bpy.data.objects.remove(o) for o in sil]
co.rotation_euler=(Vector(h)-co.location).to_track_quat('-Z','Y').to_euler(); cm.dof.use_dof=True; cm.dof.focus_object=urun; cm.dof.aperture_fstop=3.2 if KAM!='yakin' else 8
# ---------- cizim
sc.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(d,'use',d.type=='METAL') for d in pr.devices]
cy=sc.cycles; cy.device='GPU'; cy.samples=SPP; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.012; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=10; cy.transparent_max_bounces=24; cy.sample_clamp_indirect=6; cy.caustics_reflective=cy.caustics_refractive=False
sc.render.resolution_x,sc.render.resolution_y=GEN,YUK; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.78
sc.render.image_settings.file_format='PNG'; sc.render.filepath=CIKTI; print('NESNE',len(bpy.data.objects)); bpy.ops.render.render(write_still=True); print('BITTI')
