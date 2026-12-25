import bpy,math,sys,json,hashlib,os
from pathlib import Path
from mathutils import Vector as V, Matrix, Quaternion
from math import sin,cos,pi,radians,sqrt
import numpy as np
D=Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(Path(os.environ.get('RABBIT_BASE',str(D/'rabbit_base.glb')))))
scene=bpy.context.scene
ob=next(o for o in scene.objects if o.type=='MESH')
bpy.context.view_layer.objects.active=ob
bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.00010);bpy.ops.object.mode_set(mode='OBJECT')
ob.name='Rabbit_Body'
# Preserve facial curvature selectively: subdivide the low-poly lower muzzle and nose bridge,
# project new vertices to the existing 300k reviewed proxy (same original mesh; no new generation).
import bmesh
from mathutils.bvhtree import BVHTree
bpy.ops.import_scene.gltf(filepath=str(Path(os.environ.get('RABBIT_PROXY',str(D.parent.parent/'host-originals/rabbit/preview.glb')))))
hi=next(o for o in scene.objects if o.type=='MESH' and o!=ob)
hi_xyz=[hi.matrix_world@v.co for v in hi.data.vertices]
hi_faces=[tuple(p.vertices) for p in hi.data.polygons]
bvh=BVHTree.FromPolygons(hi_xyz,hi_faces,all_triangles=True)
bm=bmesh.new();bm.from_mesh(ob.data);bm.verts.ensure_lookup_table();bm.edges.ensure_lookup_table()
marked=[e for e in bm.edges if all(.600<v.co.z<.693 and abs(v.co.x)<.066 and v.co.y<-.073 for v in e.verts)]
# Limit selective budget to keep <=25k triangles. Choose central nose/lower-mouth edges first.
marked.sort(key=lambda e:(max(abs(v.co.x) for v in e.verts),max(abs(v.co.z-.646) for v in e.verts)))
marked=marked[:420]
before=set(bm.verts)
bmesh.ops.subdivide_edges(bm,edges=marked,cuts=1,use_grid_fill=True)
created=[v for v in bm.verts if .600<v.co.z<.693 and abs(v.co.x)<.066 and v.co.y<-.073]
for v in created:
 pos,n,idx,dist=bvh.find_nearest(v.co)
 if pos is not None and dist<.009:v.co=pos
bmesh.ops.triangulate(bm,faces=list(bm.faces))
bm.to_mesh(ob.data);bm.free();ob.data.update()
print('FACE_REGION_SUBDIVISION',len(marked),'edges;',len(created),'projected local face vertices;',len(ob.data.polygons),'triangles',flush=True)
hi_mesh=hi.data
bpy.data.objects.remove(hi,do_unlink=True)
if hi_mesh.users==0:bpy.data.meshes.remove(hi_mesh)
bpy.context.view_layer.objects.active=ob;ob.select_set(True)

# Original 1m including ears. Crown under headband reaches z=.815, scale to 1.5m crown.
S=1.5/.815
def sm(a,b,x):
 t=max(0,min(1,(x-a)/(b-a)));return t*t*(3-2*t)
mat=ob.data.materials[0];mat.name='Rabbit white fur, navy vest and paws'
for n in mat.node_tree.nodes:
 if n.type=='NORMAL_MAP':n.inputs['Strength'].default_value=.52
im=next(n.image for n in mat.node_tree.nodes if n.type=='TEX_IMAGE' and 'basecolor' in n.image.name.lower())
pix=np.empty(len(im.pixels),np.float32);im.pixels.foreach_get(pix);pix=pix.reshape(im.size[1],im.size[0],4)
base=mat.copy();base.name='Rabbit_Lenses_Gradient';base.use_nodes=True
p=base.node_tree.nodes.get('Principled BSDF');p.inputs['Roughness'].default_value=.18
# Preserve actual base map, keep baked lens detail, independent material for runtime brightness control.
color_input=p.inputs['Base Color']
if color_input.is_linked:
 node=color_input.links[0].from_socket
 base.node_tree.links.new(node,p.inputs['Emission Color'])
p.inputs['Emission Strength'].default_value=.06
headset=mat.copy();headset.name='Rabbit_Headset_Metal_and_Plastic'
zipmat=mat.copy();zipmat.name='Rabbit_Zipper_Metal'
earmatL=mat.copy();earmatL.name='Rabbit_Ear_Left'
earmatR=mat.copy();earmatR.name='Rabbit_Ear_Right'
for m in (base,headset,zipmat,earmatL,earmatR):ob.data.materials.append(m)
uv=ob.data.uv_layers.active.data
counts=[0]*6
for f in ob.data.polygons:
 x,y,z=f.center;ax=abs(x)
 coords=[uv[i].uv for i in f.loop_indices];u=sum(c.x for c in coords)/len(coords);v=sum(c.y for c in coords)/len(coords)
 rgb=pix[int((v%1)*(im.size[1]-1)),int((u%1)*(im.size[0]-1)),:3]
 mx=float(max(rgb));mn=float(min(rgb))
 # raycast probe confirmed gradient z .690–.746, lenses x +/- .021–.099. Include saturated actual texture.
 lens=(.683<z<.748 and ax<.105 and y<-.077 and mx-mn>.085 and mx>.15)
 # headband, phones and microphone only dark regions on head; don't affect cheek/fur.
 hd=(z>.616 and z<.825 and mx<.32 and ((ax>.108 and z>.648 and z<.766) or z>.765 or (.062<ax<.11 and z<.64 and y<-.08)))
 iszip=(.253<z<.493 and ax<.012 and y<-.105 and mx>.26)
 ix=4 if z>.825 and x>0 else 5 if z>.825 and x<0 else 1 if lens else 2 if hd else 3 if iszip else 0
 f.material_index=ix;counts[ix]+=1
# Separate physically into surfaces without remeshing each UV shell. Shared boundaries receive identical weights.
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.separate(type='MATERIAL');bpy.ops.object.mode_set(mode='OBJECT')
models=[o for o in scene.objects if o.type=='MESH']
names={mat.name:'Rabbit_Body',base.name:'Rabbit_Lenses',headset.name:'Rabbit_Headset',zipmat.name:'Rabbit_Zipper',earmatL.name:'Rabbit_Ear_L',earmatR.name:'Rabbit_Ear_R'}
for o in models:
 m=o.data.materials[0];o.name=names.get(m.name,o.name)
 # material split may retain historic unused material slots; only remove if unused.
 for i in reversed(range(len(o.data.materials))):
  if not any(f.material_index==i for f in o.data.polygons):o.data.materials.pop(index=i)
 for v in o.data.vertices:v.co*=S
 for f in o.data.polygons:f.use_smooth=True
print('MATERIAL_SECTIONS',counts,[(o.name,len(o.data.polygons),[m.name for m in o.data.materials]) for o in models],flush=True)
body=next(o for o in models if o.data.materials[0].name==mat.name)
body.name='Rabbit_Body'
# Skeleton landmarks in normalised 1m raw units. Front Blender -Y -> glTF +Z.
arm=bpy.data.armatures.new('Rabbit Skeleton');rig=bpy.data.objects.new('Rabbit Rig',arm);scene.collection.objects.link(rig)
bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig
bpy.ops.object.mode_set(mode='EDIT')
spec={}
def bone(n,h,t,p=None,deform=True):
 b=arm.edit_bones.new(n);b.head=V(h)*S;b.tail=V(t)*S;b.use_deform=deform
 if p:b.parent=arm.edit_bones[p];b.use_connect=False
 spec[n]={'head_raw':h,'tail_raw':t,'parent':p,'deform':deform}
bone('root',(0,0,0),(0,0,.08),None,False)
bone('hips',(0,.012,.202),(0,.012,.29),'root')
bone('spine',(0,.012,.29),(0,.007,.425),'hips')
bone('chest',(0,.007,.425),(0,.006,.565),'spine')
bone('head',(0,.006,.565),(0,.015,.805),'chest')
bone('jaw',(0,-.07,.640),(0,-.147,.616),'head')
bone('tail',(0,.106,.211),(0,.178,.220),'hips')
for sd,s in [('L',1),('R',-1)]:
 bone('upper_arm.'+sd,(s*.146,.004,.516),(s*.268,-.001,.512),'chest')
 bone('forearm.'+sd,(s*.268,-.001,.512),(s*.349,-.004,.505),'upper_arm.'+sd)
 bone('paw.'+sd,(s*.349,-.004,.505),(s*.416,-.006,.501),'forearm.'+sd)
 bone('thigh.'+sd,(s*.112,.012,.202),(s*.112,-.021,.116),'hips')
 bone('shin.'+sd,(s*.112,-.021,.116),(s*.112,.005,.052),'thigh.'+sd)
 bone('foot.'+sd,(s*.112,.005,.052),(s*.112,-.105,.026),'shin.'+sd)
 bone('ear_base.'+sd,(s*.061,.032,.801),(s*.101,.06,.899),'head')
 bone('ear_tip.'+sd,(s*.101,.06,.899),(s*.112,.083,.989),'ear_base.'+sd)
bpy.ops.object.mode_set(mode='OBJECT');rig.show_in_front=True
for pb in rig.pose.bones:pb.rotation_mode='QUATERNION'
def linear(v,points):
 if v<=points[0][0]:return {points[0][1]:1}
 if v>=points[-1][0]:return {points[-1][1]:1}
 for (a,n),(b,m) in zip(points,points[1:]):
  if a<=v<=b:
   t=sm(a,b,v);return {n:1-t,m:t}
def plus(w,k,a):
 if a>0:w[k]=w.get(k,0)+a
maxinf=0;weights_err=0
for o in models:
 groups={b.name:o.vertex_groups.new(name=b.name) for b in arm.bones if b.use_deform}
 fixed_head=o.data.materials[0].name in [base.name,headset.name]
 for v in o.data.vertices:
  x,y,z=v.co/S;ax=abs(x);sd='L' if x>0 else 'R';w={}
  h=sm(.545,.599,z)*(1-sm(.145,.235,ax))*(1-sm(.09,.15,y)*(1-sm(.61,.66,z)))
  if o.data.materials[0].name==base.name:h=1
  e=sm(.812,.850,z)*h*sm(.018,.035,ax)*sm(-.015,.020,y)
  tip=sm(.872,.927,z)
  plus(w,'ear_base.'+sd,e*(1-tip));plus(w,'ear_tip.'+sd,e*tip)
  # Lower-jaw bone handles broad anatomical movement; exact lips and tongue morph separately.
  jaw=0 if fixed_head else sm(.585,.612,z)*(1-sm(.628,.653,z))*(1-sm(.042,.080,ax))*sm(.068,.13,-y)*(h-e)*.38
  plus(w,'jaw',jaw);plus(w,'head',h-e-jaw)
  rem=1-h
  a=max(sm(.14,.235,ax)*sm(.405,.457,z)*(1-sm(.556,.593,z)),sm(.19,.235,ax)*sm(.40,.438,z))*rem if z<.593 else 0
  for n,t in linear(ax,[(.225,'upper_arm.'+sd),(.307,'forearm.'+sd),(.386,'paw.'+sd)]).items():plus(w,n,t*a)
  rem-=a
  tail=sm(.117,.155,y)*(1-sm(.039,.083,ax))*sm(.162,.193,z)*(1-sm(.247,.29,z))*rem
  plus(w,'tail',tail);rem-=tail
  leg=(1-sm(.167,.245,z))*max(1-sm(.12,.16,z),sm(.012,.054,ax))*rem
  for n,t in linear(z,[(.050,'foot.'+sd),(.105,'shin.'+sd),(.178,'thigh.'+sd)]).items():plus(w,n,t*leg)
  rem-=leg
  for n,t in linear(z,[(.257,'hips'),(.37,'spine'),(.505,'chest')]).items():plus(w,n,t*rem)
  rank=sorted(w.items(),key=lambda q:-q[1])[:4];total=sum(t for k,t in rank)
  maxinf=max(maxinf,len(rank));weights_err=max(weights_err,abs(sum(t/total for k,t in rank)-1))
  for n,t in rank:groups[n].add([v.index],t/total,'REPLACE')
 o.parent=rig;mod=o.modifiers.new('Rabbit Skin','ARMATURE');mod.object=rig;mod.use_deform_preserve_volume=False
# Mouth from measured original micro-open mask. Geometry only (no overlay, no recolouring).
def mouthseam(ax):
 pts=[(0,.641),(.020,.642),(.032,.646),(.045,.652),(.061,.663),(.12,.67)]
 for (a,x),(b,y) in zip(pts,pts[1:]):
  if a<=ax<=b:return x+(y-x)*(ax-a)/(b-a)
 return pts[-1][1]
body.shape_key_add(name='Basis')
morph={n:body.shape_key_add(name=n,from_mix=False) for n in ['mouthOpen','smile','surprise','sad']}
changed=0;mx=0
closed_delta={};original_coords={}
for v in body.data.vertices:
 x,y,z=v.co/S;ax=abs(x);seam=mouthseam(ax)
 # Original lower lip and tongue at raw z~.62-.64, upper lip / nose retained.
 front=sm(.075,.139,-y);wide=1-sm(.036,.061,ax)
 lower=sm(.587,.616,z)*(1-sm(seam-.020,seam+.003,z))*wide*front
 tongue=(1-sm(.022,.042,ax))*sm(.613,.627,z)*(1-sm(.639,.645,z))*sm(.092,.13,-y)
 corner=sm(.018,.036,ax)*(1-sm(.044,.065,ax))*sm(.61,.631,z)*(1-sm(.649,.666,z))*front
 orig=v.co.copy()
 close=V((0,.012*lower+.025*tongue,.026*lower+.008*tongue))*S
 q=orig+close;v.co=q;body.data.shape_keys.key_blocks['Basis'].data[v.index].co=q
 morph['mouthOpen'].data[v.index].co=orig+V((0,-.004*lower,-.020*lower))*S
 morph['smile'].data[v.index].co=q+V((math.copysign(.008,x)*corner,-.003*corner,.015*corner))*S
 morph['surprise'].data[v.index].co=q+V((-x*.25*lower,0,-.026*lower))*S
 morph['sad'].data[v.index].co=q+V((-math.copysign(.005,x)*corner,.004*corner,-.014*corner))*S
 if close.length>1e-6:changed+=1;mx=max(mx,close.length)
 closed_delta[v.index]=close.copy();original_coords[v.index]=orig.copy()
# Smooth just the mouth morph field, with a small feathered support, preserving the nose and top lip.
adj={v.index:[] for v in body.data.vertices}
for e in body.data.edges:
 a,b=e.vertices;adj[a].append(b);adj[b].append(a)
cur=closed_delta.copy()
for _ in range(2):
 new=cur.copy()
 for idx,v in cur.items():
  x,y,z=original_coords[idx]/S
  if z>.646 or abs(x)>.065 or y>-.074 or z<.595 or not adj[idx]:continue
  mean=sum((cur[j] for j in adj[idx]),V((0,0,0)))/len(adj[idx])
  new[idx]=v*.60+mean*.40
 cur=new
for idx,d in cur.items():
 old=closed_delta[idx];change=d-old
 if change.length<1e-7:continue
 body.data.vertices[idx].co+=change
 body.data.shape_keys.key_blocks['Basis'].data[idx].co+=change
 for key in ('smile','surprise','sad'):morph[key].data[idx].co+=change
print('MOUTH',changed,mx,flush=True)
# Rig pose from calibrated bone targets in raw coordinates. Parent-driven shoulders and pelvis, planted IK feet.
rest={b.name:(b.matrix_local.to_quaternion(),(b.tail_local-b.head_local).normalized()) for b in arm.bones}
def put(n,h,t,twist=None):
 pb=rig.pose.bones[n];rq,rd=rest[n];d=(V(t)-V(h)).normalized();q=rd.rotation_difference(d)@rq
 if twist:q=twist@q
 m=q.to_matrix().to_4x4();m.translation=V(h)*S;pb.matrix=m;bpy.context.view_layer.update()
def lerp(keys,t):
 if t<=keys[0][0]:return keys[0][1]
 if t>=keys[-1][0]:return keys[-1][1]
 for (a,x),(b,y) in zip(keys,keys[1:]):
  if a<=t<=b:
   k=sm(a,b,t);return x+(y-x)*k
def Q(axis,deg):return Quaternion(axis,radians(deg))
def solve(h,a,l1,l2):
 d=a-h;n=d.normalized();dd=min(d.length,l1+l2-.00002)
 along=(l1*l1-l2*l2+dd*dd)/(2*dd)
 p=V((0,-1,0))-n*n.dot(V((0,-1,0)));p.normalize()
 return h+n*along+p*sqrt(max(0,l1*l1-along*along))
L1=(V(spec['thigh.L']['tail_raw'])-V(spec['thigh.L']['head_raw'])).length
L2=(V(spec['shin.L']['tail_raw'])-V(spec['shin.L']['head_raw'])).length
A1=(V(spec['upper_arm.L']['tail_raw'])-V(spec['upper_arm.L']['head_raw'])).length
A2=(V(spec['forearm.L']['tail_raw'])-V(spec['forearm.L']['head_raw'])).length
A3=(V(spec['paw.L']['tail_raw'])-V(spec['paw.L']['head_raw'])).length
def j(t,keys):return lerp(keys,t)
def pose(t,clip):
 # Common neutral bases. Pose offsets start/end exactly zero. Hips lower from bind slightly to avoid IK reach limit.
 sway=0;hz=-.009;hy=.014;hop=0;hiproll=0;spitch=0;chpitch=0;chyaw=0;hrad=0;headpitch=0;headroll=0
 al=-42;bl=-60;ar=-42;br=-60;fy=8;mouth=.18;smile=.18;surp=0;sad=0;earL=earR=tipL=tipR=0;tail=0;tuck=0
 if clip=='idle':
  u=t/4
  sway=.016*sin(2*pi*u);hz+=.004*sin(4*pi*u);hy+=.004*sin(2*pi*u)
  hiproll=3*sin(2*pi*u);spitch=4*sin(2*pi*u);chpitch=-3*sin(2*pi*u)
  chyaw=3*sin(2*pi*u);headroll=4*sin(2*pi*u-.15)*sin(pi*u)**2;headpitch=3*sin(4*pi*u)
  al+=4*sin(2*pi*u);ar-=4*sin(2*pi*u);bl+=5*sin(2*pi*u);br-=5*sin(2*pi*u)
  earL=7*sin(2*pi*u-.3)*sin(pi*u)**2;earR=-4*sin(2*pi*u-.2)*sin(pi*u)**2
  tipL=6*sin(4*pi*u-.4)*sin(pi*u)**2;tipR=-4*sin(4*pi*u-.4)*sin(pi*u)**2
  tail=8*sin(4*pi*u);mouth+=.36*max(0,1-abs(t-1.26)/.42)+.22*max(0,1-abs(t-2.78)/.3)
 else:
  # Wind-up, rapid force, 25cm+ jump, landing compression, second asym bounce and celebration, return.
  hz+=j(t,[(0,0),(.30,-.006),(.48,-.052),(.58,-.053),(.66,0),(1.28,0),(1.40,-.047),(1.55,-.036),(1.75,0),(2.02,-.012),(2.30,0),(3,0)])
  hy+=j(t,[(0,0),(.46,.034),(.58,.035),(.67,0),(1.25,0),(1.42,.03),(1.72,0),(3,0)])
  if .66<t<1.28:hop=.156*(1-((t-.97)/.31)**2)  # 28.7 cm normalized model
  elif 1.73<t<2.02:hop=.036*(1-((t-1.875)/.145)**2)
  tuck=j(t,[(0,0),(.66,0),(.9,.035),(1.04,.042),(1.27,0),(3,0)])
  sway=j(t,[(0,0),(.45,-.022),(.66,0),(.98,.013),(1.28,0),(1.46,.018),(1.85,-.010),(2.1,.012),(3,0)])
  hiproll=j(t,[(0,0),(.47,-10),(.57,-10),(.68,6),(1.02,9),(1.30,0),(1.45,8),(1.82,-6),(2.04,4),(3,0)])
  spitch=j(t,[(0,0),(.42,17),(.55,24),(.62,20),(.69,-14),(.97,-10),(1.2,0),(1.4,21),(1.57,18),(1.77,-9),(2.1,-4),(3,0)])
  chpitch=j(t,[(0,0),(.46,25),(.59,21),(.67,-25),(.97,-20),(1.22,-4),(1.40,25),(1.60,14),(1.79,-13),(2.13,0),(3,0)])
  chyaw=j(t,[(0,0),(.48,-15),(.61,-13),(.70,10),(1.0,14),(1.35,0),(1.52,12),(1.85,-10),(2.1,9),(3,0)])
  headpitch=j(t,[(0,0),(.50,13),(.64,18),(.76,-17),(1.03,-20),(1.24,-10),(1.47,16),(1.59,20),(1.83,-12),(2.1,-3),(3,0)])
  headroll=j(t,[(0,0),(.5,8),(.74,-8),(1.06,-12),(1.38,0),(1.59,10),(1.89,-10),(2.17,5),(3,0)])
  al=j(t,[(0,-42),(.40,-55),(.58,-61),(.68,50),(.93,64),(1.20,54),(1.40,27),(1.62,46),(1.85,58),(2.16,35),(2.42,-5),(3,-42)])
  ar=j(t,[(0,-42),(.40,-50),(.58,-57),(.68,40),(.96,58),(1.24,51),(1.44,15),(1.64,40),(1.85,52),(2.15,45),(2.4,-3),(3,-42)])
  bl=j(t,[(0,-60),(.45,-40),(.58,-42),(.68,69),(.96,76),(1.24,63),(1.40,20),(1.65,67),(1.85,75),(2.16,51),(2.42,-8),(3,-60)])
  br=j(t,[(0,-60),(.45,-43),(.58,-46),(.68,62),(.96,69),(1.24,57),(1.40,10),(1.65,58),(1.85,69),(2.16,62),(2.42,-7),(3,-60)])
  fy=j(t,[(0,8),(.52,23),(.68,3),(.97,8),(1.42,21),(1.74,8),(3,8)])
  earL=j(t,[(0,0),(.58,-13),(.70,-28),(.87,-33),(1.03,10),(1.22,26),(1.46,-30),(1.63,-22),(1.9,27),(2.2,-12),(2.55,5),(3,0)])
  earR=j(t,[(0,0),(.56,-10),(.70,-25),(.88,-31),(1.08,13),(1.25,22),(1.48,-27),(1.65,-18),(1.94,24),(2.25,-11),(3,0)])
  tipL=j(t,[(0,0),(.65,-5),(.81,-18),(1.05,-8),(1.19,28),(1.39,7),(1.56,-25),(1.78,0),(1.98,26),(2.22,-12),(3,0)])
  tipR=j(t,[(0,0),(.66,-8),(.85,-16),(1.07,-7),(1.23,25),(1.41,5),(1.59,-22),(1.81,0),(1.99,24),(2.25,-10),(3,0)])
  tail=j(t,[(0,0),(.60,-25),(.83,26),(1.05,-18),(1.3,22),(1.52,-34),(1.76,26),(2.0,-24),(2.2,15),(3,0)])
  mouth=j(t,[(0,.18),(.38,.06),(.58,.1),(.72,.92),(.95,1),(1.20,.65),(1.40,.22),(1.63,.9),(1.94,.88),(2.14,.3),(2.4,.68),(3,.18)])
  smile=j(t,[(0,.18),(.55,.08),(.76,.8),(1.0,.95),(1.38,.5),(1.8,.85),(2.3,.6),(3,.18)])
  surp=j(t,[(0,0),(.62,0),(.73,.45),(1.1,.3),(1.42,0),(3,0)])
 for pb in rig.pose.bones:pb.matrix_basis=Matrix.Identity(4)
 bpy.context.view_layer.update()
 hp=V((sway,.012+hy-.014,.202+hz+hop))
 qhip=Q((0,1,0),hiproll)@Q((0,0,1),-chyaw*.55)
 htop=hp+qhip@V((0,0,.088))
 qs=Q((0,1,0),hiproll*.35)@Q((1,0,0),spitch)@Q((0,0,1),-chyaw*.3)
 cbase=htop+qs@V((0,-.005,.135))
 qc=Q((0,0,1),chyaw)@Q((1,0,0),chpitch)@Q((0,1,0),-hiproll*.4)
 neck=cbase+qc@V((0,-.001,.140))
 qh=Q((0,0,1),chyaw*.65)@Q((0,1,0),headroll)@Q((1,0,0),headpitch)
 put('hips',hp,htop,Q((0,0,1),-chyaw*.55));put('spine',htop,cbase,Q((0,0,1),-chyaw*.3))
 put('chest',cbase,neck,Q((0,0,1),chyaw));put('head',neck,neck+qh@V((0,.009,.24)),Q((0,0,1),chyaw*.65))
 # Ear axes are local X pitches; asymmetric trailing motions.
 rig.pose.bones['ear_base.L'].rotation_quaternion=Q((1,0,0),earL)
 rig.pose.bones['ear_base.R'].rotation_quaternion=Q((1,0,0),earR)
 rig.pose.bones['ear_tip.L'].rotation_quaternion=Q((1,0,0),tipL)
 rig.pose.bones['ear_tip.R'].rotation_quaternion=Q((1,0,0),tipR)
 rig.pose.bones['tail'].rotation_quaternion=Q((1,0,0),tail)
 rig.pose.bones['jaw'].rotation_quaternion=Q((1,0,0),-3*mouth)
 bpy.context.view_layer.update()
 for sd,s,a,b in [('L',1,al,bl),('R',-1,ar,br)]:
  sh=cbase+qc@V((s*.146,-.003,.091))
  def direction(deg,forward):
   a=radians(deg);f=radians(forward)
   return qc@V((s*cos(a)*cos(f),-cos(a)*sin(f),sin(a)))
  d1=direction(a,fy);d2=direction(b,fy+4)
  el=sh+d1*A1;wr=el+d2*A2;pa=wr+(d2+V((s*.03,-.025,0))).normalized()*A3
  put('upper_arm.'+sd,sh,el);put('forearm.'+sd,el,wr);put('paw.'+sd,wr,pa)
  leg_h=hp+qhip@V((s*.112,0,0))
  # Stable contact points: on ground exact same target except intentionally bent ankles on jump.
  ankle=V((s*.112,.005+(tuck*.45 if hop else 0),.052+hop+(tuck*(1 if sd=='L' else .68) if hop else 0)))
  kn=solve(leg_h,ankle,L1,L2)
  put('thigh.'+sd,leg_h,kn);put('shin.'+sd,kn,ankle)
  ft=V((0,-.110,-.026));ft=Q((1,0,0),-25*tuck/.042)@ft if hop else ft
  put('foot.'+sd,ankle,ankle+ft)
 for name,value in [('mouthOpen',mouth),('smile',smile),('surprise',surp),('sad',sad)]:morph[name].value=max(0,min(1,value))
 bpy.context.view_layer.update()
 # All samples measurable after pose.
 return {'hop_m':hop*S,'spine_angle_deg':spitch,'chest_angle_deg':chpitch,'head_pitch_deg':headpitch,'ears_deg':[earL,earR,tipL,tipR],'hip_z_world':hp.z*S}
scene.render.fps=24
report={}
for clip,dur in [('idle',4),('joy_big',3)]:
 rig.animation_data_create();rig.animation_data.action=None
 sk=body.data.shape_keys;sk.animation_data_create();sk.animation_data.action=None
 ac=bpy.data.actions.new(clip);rig.animation_data.action=ac
 face=bpy.data.actions.new(clip+'_face');sk.animation_data.action=face
 values=[]
 for i in range(24*dur+1):
  t=i/24 if i<24*dur else 0
  values.append(pose(t,clip))
  for pb in rig.pose.bones:
   for path in ['location','rotation_quaternion','scale']:pb.keyframe_insert(path,frame=i,group=pb.name)
  for key in morph.values():key.keyframe_insert('value',frame=i,group=key.name)
 for obj,act in [(rig,ac),(sk,face)]:
  for fc in act.fcurves:
   for kp in fc.keyframe_points:kp.interpolation='LINEAR'
  ad=obj.animation_data;ad.action=None;tr=ad.nla_tracks.new();tr.name=clip;tr.strips.new(clip,0,act);tr.mute=True
 report[clip]={'duration_s':dur,'keyframes':24*dur+1,'samples':values}
# Save exported clean scene. Set NLA tracks enabled for exporter.
for o in [rig,body.data.shape_keys]:
 for tr in o.animation_data.nla_tracks:tr.mute=False
scene.frame_start=0;scene.frame_end=96;scene.frame_set(0)
# Name all split surfaces explicitly.
for o in models:o.name=names.get(o.data.materials[0].name,o.name)
bpy.ops.wm.save_as_mainfile(filepath=str(D/'Rabbit_Rig_Sample.blend'))
bpy.ops.export_scene.gltf(filepath=str(D/'Rabbit_Rig_Sample.glb'),export_format='GLB',export_yup=True,export_animations=True,export_animation_mode='NLA_TRACKS',export_skins=True,export_morph=True,export_morph_normal=True,export_morph_tangent=False)
data={'source_sha256':'a51beaedd6991ab12f05ba188f0a1272cde6f469eaa02c1ac0bc4cad5e68347a','scale':S,'crown_reference_raw_z':.815,'crown_m':1.5,'bound_height_m':S*.99987555,'mesh_parts':[(o.name,len(o.data.polygons),o.data.materials[0].name) for o in models],'tris_blender':sum(len(o.data.polygons) for o in models),'max_influences':maxinf,'weight_error':weights_err,'bones':len(arm.bones),'bone_spec':spec,'mouth_geometry_changed_vertices':changed,'closed_delta_max_m':mx,'clips':report,'limits':['Source is fused sculpt; surface splits are UV-preserving open boundaries not fully detachable manifold accessories','Lens material independent for integration brightness; no KHR_animation_pointer material animation','Representative original source GLB, not compressed runtime','No gameplay modification']}
(D/'rig_manifest.json').write_text(json.dumps(data,indent=2))
print('RIG DONE',data['mesh_parts'],len(arm.bones),maxinf,flush=True)
