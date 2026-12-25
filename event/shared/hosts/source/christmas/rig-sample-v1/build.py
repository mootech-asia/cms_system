import bpy,math,sys,json,numpy as np, hashlib
from pathlib import Path
from mathutils import Vector,Quaternion,Matrix
from math import sin,cos,pi,sqrt,radians
D=Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(D/'christmas_base.glb'))
scene=bpy.context.scene
body=next(o for o in scene.objects if o.type=='MESH');body.name='Christmas_Jiyoon_Body'
bpy.context.view_layer.objects.active=body;body.select_set(True);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
m=body.data;coords=[v.co for v in m.vertices];z0=min(v.z for v in coords);h=max(v.z for v in coords)-z0
cx=(max(v.x for v in coords)+min(v.x for v in coords))/2
low=[v for v in coords if v.z<z0+.05*h];cy=(min(v.y for v in low)+max(v.y for v in low))/2
for v in m.vertices:v.co=(v.co-Vector((cx,cy,z0)))*1.5/h
m.update()
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.00015);bpy.ops.object.mode_set(mode='OBJECT')
m=body.data
# Local facial topology refinement: subdivide eye and mouth surface edges, never globally upscale.
import bmesh
bm=bmesh.new();bm.from_mesh(m)
def facial(v):
 x,y,z=v.co; a=abs(x);return y<-.035 and ((.018<a<.147 and 1.158<z<1.25) or (a<.062 and 1.083<z<1.150))
es=[e for e in bm.edges if all(facial(v) for v in e.verts)]
bmesh.ops.subdivide_edges(bm,edges=es,cuts=1,use_grid_fill=True,smooth=0.0)
bmesh.ops.triangulate(bm,faces=list(bm.faces))
bm.to_mesh(m);bm.free();m.update()
print('LOCAL FACIAL REFINEMENT',len(es),len(m.polygons),flush=True)
# Recompute smooth normals after welding; imported split normals were discontinuous on cheeks after decimation.
if m.has_custom_normals:bpy.ops.mesh.customdata_custom_splitnormals_clear()
for p0 in m.polygons:p0.use_smooth=True
m.update()
# UV basecolor pixel sample, for gold regions and hair near shoulders only.
base=next(n.image for n in m.materials[0].node_tree.nodes if n.type=='TEX_IMAGE' and 'basecolor' in n.image.name)
iw,ih=base.size
pixels=np.empty(iw*ih*4,dtype=np.float32);base.pixels.foreach_get(pixels);pixels=pixels.reshape(ih,iw,4)
uv=np.zeros((len(m.vertices),2),dtype=np.float32)
for loop in m.loops:uv[loop.vertex_index]=m.uv_layers.active.data[loop.index].uv
colors=pixels[np.clip((uv[:,1]*(ih-1)).astype(int),0,ih-1),np.clip((uv[:,0]*(iw-1)).astype(int),0,iw-1),:3]
# source texture node unchanged; separate selective metal material with restrained metallic response.
original=m.materials[0];original.name='Christmas_Cloth_Skin_Hair_PBR';metal=original.copy();metal.name='Christmas_Gold_HairStar_Buckles_PBR';m.materials.append(metal)
goldpolys=0
for p in m.polygons:
 x,y,z=p.center;col=colors[list(p.vertices)].mean(0);r,g,b=col
 gold=(r>.25 and g>r*.48 and g>1.2*b and r>g*1.10 and g>.10)
 area=(1.25<z<1.40 and x>.105 and y<.08) or (.10<z<.18 and y<.04 and abs(x)>.095) or (.78<z<.93 and abs(x)<.045 and y<-.07)
 if gold and area:p.material_index=1;goldpolys+=1
# measured rest coordinates, inspected front/side + slices.
ad=bpy.data.armatures.new('Christmas_Jiyoon_Skeleton');rig=bpy.data.objects.new('Christmas_Jiyoon_Rig',ad);scene.collection.objects.link(rig)
bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig;bpy.ops.object.mode_set(mode='EDIT')
spec={}
def bone(name,h,t,parent=None,deform=True):
 b=ad.edit_bones.new(name);b.head=h;b.tail=t;b.use_deform=deform
 if parent:b.parent=ad.edit_bones[parent]
 spec[name]={'head':list(h),'tail':list(t),'parent':parent,'deform':deform}
bone('root',(0,0,0),(0,0,.10),None,False)
bone('hips',(0,.045,.67),(0,.025,.77),'root')
bone('spine',(0,.025,.77),(0,.035,.865),'hips')
bone('chest',(0,.035,.865),(0,.055,.975),'spine')
bone('neck',(0,.055,.975),(0,.06,1.07),'chest')
bone('head',(0,.06,1.07),(0,.07,1.40),'neck')
bone('jaw',(0,.005,1.155),(0,-.11,1.095),'head')
for s,sgn in [('L',1),('R',-1)]:
 bone('clavicle.'+s,(sgn*.045,.02,.95),(sgn*.205,.035,.95),'chest')
 bone('upper_arm.'+s,(sgn*.205,.035,.95),(sgn*.365,.035,.95),'clavicle.'+s)
 bone('forearm.'+s,(sgn*.365,.035,.95),(sgn*.505,.03,.95),'upper_arm.'+s)
 bone('hand.'+s,(sgn*.505,.03,.95),(sgn*.62,.025,.948),'forearm.'+s)
 bone('thigh.'+s,(sgn*.112,.045,.67),(sgn*.11,.035,.32),'hips')
 bone('shin.'+s,(sgn*.11,.035,.32),(sgn*.125,.065,.115),'thigh.'+s)
 bone('foot.'+s,(sgn*.125,.065,.115),(sgn*.125,-.072,.042),'shin.'+s)
 bone('hair.'+s+'.01',(sgn*.185,.16,1.18),(sgn*.20,.20,.95),'head')
 bone('hair.'+s+'.02',(sgn*.20,.20,.95),(sgn*.205,.19,.76),'hair.'+s+'.01')
 bone('cape.'+s,(sgn*.085,.015,.97),(sgn*.245,.035,.855),'chest')
bone('hair.back.01',(0,.225,1.22),(0,.27,1.0),'head')
bone('hair.back.02',(0,.27,1.0),(0,.25,.75),'hair.back.01')
for s,(x,y) in dict(front=(0,-.12),back=(0,.12),left=(.12,0),right=(-.12,0)).items():
 bone('skirt.'+s,(x*.52,.045+y*.52,.70),(x*2.0,.045+y*2.0,.49),'hips')
bpy.ops.object.mode_set(mode='OBJECT')
for b in rig.pose.bones:b.rotation_mode='QUATERNION'
rig.show_in_front=True
def ss(a,b,v):
 t=max(0,min(1,(v-a)/(b-a)));return t*t*(3-2*t)
def mix(w,n,val):
 if val>1e-6:w[n]=w.get(n,0)+val
def linear(v,ce):
 if v<=ce[0][0]:return {ce[0][1]:1}
 if v>=ce[-1][0]:return {ce[-1][1]:1}
 for (a,na),(b,nb) in zip(ce,ce[1:]):
  if a<=v<=b:
   t=ss(a,b,v);return {na:1-t,nb:t}
def mask(v,c,r):return 1-ss(.40*r,r,abs(v-c))
vg={b.name:body.vertex_groups.new(name=b.name) for b in ad.bones if b.use_deform}
for v in m.vertices:
 x,y,z=v.co;ax=abs(x);side='L' if x>=0 else 'R';w={};r,g,b=colors[v.index]
 rem=1.
 # rear and lateral hair mass: lower curls are independent of clothing deformation.
 haircolor=ss(.02,.12,r-g)*ss(.008,.055,g-b)*(1-ss(.32,.58,r))
 hairgeo= max(ss(.12,.23,y), ss(.148,.215,ax)*ss(.005,.09,y))
 hw=hairgeo*(1-ss(.245,.325,ax))*ss(.68,.76,z)*(1-ss(1.18,1.32,z))*max(haircolor,ss(.165,.245,y))*ss(.035,.095,y)
 hback=(1-ss(.08,.18,ax))*ss(.15,.24,y)
 for chain,val in [('back',hw*hback),(side,hw*(1-hback))]:
  t=ss(.90,1.15,z);mix(w,'hair.'+chain+'.01',val*t);mix(w,'hair.'+chain+'.02',val*(1-t))
 rem-=hw
 # head: neck band differentiated from fur collar
 head=ss(1.025,1.086,z)*rem
 jaw=(1-ss(1.108,1.151,z))*ss(.055,.12,-y)*(1-ss(.05,.10,ax))*ss(1.055,1.078,z)*head*.85
 mix(w,'head',head-jaw);mix(w,'jaw',jaw);rem-=head
 # arm regions, shoulders on cardigan beyond fur collar, taper to T-pose
 ar=ss(.175,.345,ax)*ss(.80,.89,z)*(1-ss(1.00,1.055,z))*(1-ss(.105,.17,y))*rem
 for n,t in linear(ax,[(.205,'clavicle.'+side),(.271,'upper_arm.'+side),(.405,'forearm.'+side),(.55,'hand.'+side)]).items():mix(w,n,ar*t)
 rem-=ar
 cape=ss(.08,.16,ax)*ss(.83,.90,z)*(1-ss(.96,1.035,z))*(1-ss(.045,.17,y))*(1-ss(.29,.38,ax))*rem
 mix(w,'cape.'+side,cape);rem-=cape
 # independent skirt coverage, cardinal smooth angles. All shell below waist and wide hem
 skirt=ss(.425,.475,z)*(1-ss(.67,.745,z))*rem
 # topmost legs behind skirt separated below .45; inboard points near thigh should stay leg
 if z<.50 and ax<.19 and abs(y-.045)<.11:skirt*=ss(.45,.50,z)
 az=math.atan2(y-.045,x);card=[('left',0),('back',pi/2),('right',pi),('front',-pi/2)]
 co=[max(0,cos(az-a))**2 for _,a in card];norm=sum(co)
 for (name,_),val in zip(card,co):mix(w,'skirt.'+name,skirt*val/norm)
 rem-=skirt
 leg=(1-ss(.43,.58,z))*rem
 for n,t in linear(z,[(.105,'foot.'+side),(.235,'shin.'+side),(.435,'thigh.'+side)]).items():mix(w,n,t*leg)
 rem-=leg
 for n,t in linear(z,[(.69,'hips'),(.80,'spine'),(.94,'chest'),(1.02,'neck')]).items():mix(w,n,t*rem)
 pairs=sorted(w.items(),key=lambda k:-k[1])[:4];tot=sum(t for n,t in pairs)
 for n,t in pairs:vg[n].add([v.index],t/tot,'REPLACE')
body.parent=rig;mo=body.modifiers.new('Christmas skin','ARMATURE');mo.object=rig;mo.use_deform_preserve_volume=False
# Actual face vertices: open mouth already modeled (dark recessed interior), create closed base by lower lip raising
body.shape_key_add(name='Basis')
# mask mouth at 1.12, front on skin, avoid nose/cheek. Only modify lower lip and interior.
raw=[v.co.copy() for v in m.vertices]
mouthw=[]
for p in raw:
 x,y,z=p; front=ss(.055,.102,-y);lo=(1-ss(1.116,1.137,z))*ss(1.087,1.108,z)
 mouth=mask(x,0,.058)*front*lo;mouthw.append(mouth)
# Basis closure, all expression variants start from closed pose, retain UV and cavity.
basis=body.data.shape_keys.key_blocks['Basis']
for i,p in enumerate(raw):
 w=mouthw[i];q=p.copy();q.z+=.014*w;q.y+=.002*w;basis.data[i].co=q
# stretch native eye surfaces, feather 3d eye region; upper cheeks & eyebrow protected.
for name in ['blink','smile','mouthOpen','surprise','sad']:
 k=body.shape_key_add(name=name,from_mix=False)
 for i,p in enumerate(raw):
  x,y,z=p; ax=abs(x);q=basis.data[i].co.copy();front=ss(.055,.095,-y)
  eye=(1-ss(.047,.069,abs(ax-.078)))*(1-ss(.031,.048,abs(z-1.21)))*ss(.030,.055,-y)
  brow=mask(ax,.075,.075)*mask(z,1.258,.038)*front
  corner=mask(ax,.035,.034)*mask(z,1.121,.045)*front
  mouth=mouthw[i]
  if name=='blink':q.z-=.985*(z-1.207)*eye
  if name=='smile':q.z+=.013*corner;q.x+=math.copysign(.008,x)*corner
  if name=='mouthOpen':q.z-=.034*mouth;q.y-=.004*mouth
  if name=='surprise':q.z+=.018*brow+(z-1.21)*.18*eye;q.z-=.024*mouth;q.x*=1-.2*mouth
  if name=='sad':q.z-=.010*corner;q.z+=.015*brow*(1-ss(.06,.11,ax))
  k.data[i].co=q
# Pose utilities: local rotation axes from measured rest, absolute desired bone directions.
B=rig.pose.bones;Q=Quaternion;V=Vector
def rot(n,x=0,y=0,z=0):
 pb=B[n];base=pb.bone.matrix_local.to_quaternion()
 q=Q((0,0,1),radians(z))@Q((0,1,0),radians(y))@Q((1,0,0),radians(x))
 pb.rotation_quaternion=base.inverted()@q@base
def orient(n,d,qextra=None):
 pb=B[n];rest=pb.bone.matrix_local.to_quaternion();rd=rest@V((0,1,0))
 world=rd.rotation_difference(V(d).normalized())@rest
 if qextra:world=qextra@world
 pr=pb.parent.bone.matrix_local.to_quaternion() if pb.parent else Q()
 pp=pb.parent.matrix.to_quaternion() if pb.parent else Q()
 pb.rotation_quaternion=(pr.inverted()@rest).inverted()@pp.inverted()@world
 bpy.context.view_layer.update()
def reset():
 for pb in B:
  pb.rotation_quaternion=Q();pb.location=(0,0,0);pb.scale=(1,1,1)
def location(n,v):
 pb=B[n];pb.location=pb.bone.matrix_local.to_3x3().inverted()@V(v)
def solve_leg(side,target,foot_pitch=0):
 th=B['thigh.'+side];sh=B['shin.'+side];foot=B['foot.'+side]
 bpy.context.view_layer.update();hip=th.head.copy();target=V(target);delta=target-hip
 l1=th.bone.length;l2=sh.bone.length;d=min(delta.length,l1+l2-.0004);d=max(d,abs(l1-l2)+.0004)
 u=delta.normalized();p=V((0,-1,0));p=(p-u*p.dot(u)).normalized();a=(l1*l1-l2*l2+d*d)/(2*d);b=sqrt(max(0,l1*l1-a*a))
 knee=hip+a*u+b*p;orient(th.name,knee-hip);orient(sh.name,(hip+d*u)-knee)
 rest=foot.bone.matrix_local.to_quaternion()
 pitch=Q((1,0,0),radians(foot_pitch))
 orient(foot.name,pitch@(rest@V((0,1,0))))
def amp(a,b,t):return a+(b-a)*t
def interp(keys,t):
 if t<=keys[0][0]:return np.array(keys[0][1],float)
 if t>=keys[-1][0]:return np.array(keys[-1][1],float)
 for (a,u),(b,v) in zip(keys,keys[1:]):
  if a<=t<=b:
   f=ss(a,b,t);return np.array(u)*(1-f)+np.array(v)*f
# key state: pelvis drop, jump, hip side shift, chest X pitch, torso twist z,
# arm elevations degrees from horizontal, forward elbow bend, hand flair, head pitch & tilt, facial openness.
# 4s idle graceful stage stance, weight shifts, subtle heel grounding.
idlekeys=[(0,[.022,0,0,0,0,-55,-56,22,10,0,0,.06]),
 (1.0,[.030,0,-.024,2,-4,-51,-62,26,11,-3,3,.13]),
 (2.0,[.018,0,.012,-2,3,-58,-50,19,7,2,-2,.06]),
 (3.0,[.030,0,.024,1,5,-58,-50,18,10,0,-4,.12]),
 (4.0,[.022,0,0,0,0,-55,-56,22,10,0,0,.06])]
# Big joy: anticipation, force in 3 frames, float apex (0.31m), 3-frame held high hands, landing squash, happy settle.
joykeys=[(0,idlekeys[0][1]),
 (.33,[.105,0,.012,17,-10,-68,-70,36,14,-7,-5,.18]),
 (.50,[.145,0,-.014,22,-15,-75,-70,40,18,-12,-6,.28]),
 (.625,[.005,.065,0,-12,15,32,39,30,18,1,4,.74]),
 (.875,[0,.30,.012,-14,19,62,54,26,12,-11,8,1]),
 (1.00,[0,.31,.014,-12,18,60,54,27,14,-14,7,1]),
 (1.125,[0,.28,.018,-8,13,61,49,25,12,-10,5,1]),
 (1.375,[.02,.08,.015,7,-6,24,30,34,13,3,-4,.8]),
 (1.50,[.12,0,0,19,-12,-32,-26,43,15,9,-6,.73]),
 (1.625,[.14,0,-.02,17,-7,-38,-36,35,13,12,-5,.61]),
 (1.85,[.035,0,-.025,-12,12,46,49,22,9,-6,3,.88]),
 (2.08,[.022,0,.015,-4,7,41,36,18,10,-4,6,.76]),
 (2.35,[.037,0,.025,4,-5,-18,-28,25,15,2,-4,.46]),
 (2.72,[.022,0,0,0,0,-55,-56,22,10,0,0,.10]),
 (3,idlekeys[0][1])]
def configure(keys,t,clip):
 reset();drop,jump,shift,pitch,twist,ea,eb,el,flair,hp,ht,mouth=interp(keys,t)
 # root translation only airborne; hip settles (hips y travels back during crouch).
 location('root',(0,0,jump));location('hips',(shift,.40*drop,-drop));rot('hips',x=-pitch*.28,z=-twist*.45);rot('spine',x=pitch*.52,z=twist*.72);rot('chest',x=pitch*.48,z=twist*.55)
 old=max(0,t-2/24);oldstate=interp(keys,0 if t>=keys[-1][0]-.00001 else old);rot('neck',x=-oldstate[3]*.15);rot('head',x=oldstate[9],y=oldstate[10],z=-oldstate[4]*.35)
 rot('jaw',x=mouth*3.2)
 bpy.context.view_layer.update()
 for side,s,ang in [('L',1,ea),('R',-1,eb)]:
  # Arms independent rest-space directions rotated by chest yaw/pitch; elbow bends forward.
  def direction(angle,forward):
   a=radians(angle);v=V((s*cos(a)*cos(radians(forward)),-sin(radians(forward)),sin(a)*cos(radians(forward))))
   return Q((0,0,1),radians(twist*.40))@v
  u=direction(ang,9+el*.15);fore=direction(ang+ (10 if ang>0 else +3),el)
  orient('upper_arm.'+side,u);orient('forearm.'+side,fore);orient('hand.'+side,direction(ang+(13 if ang>0 else 0),el+flair))
  # ankle target planted, flight tucks legs asymmetrically (actual change; feet remain level when grounded)
  ft=jump*.28*(1 if side=='L' else .65);target=(s*(.125+.025*jump),.065+ft*.45,.115+jump+ft)
  solve_leg(side,target,foot_pitch=(-11*jump/.31 if jump>.01 else 0))
  rot('cape.'+side,x=-oldstate[3]*.35,y=-s*(max(0,ang+20)*.36),z=-s*oldstate[4]*.15)
  lagpitch=oldstate[3]
  rot('hair.'+side+'.01',x=-lagpitch*.42,y=s*(4*sin(t*2*pi/4)*((sin(pi*t/3)**2) if clip=='joy_big' else 1)+jump*22),z=-oldstate[4]*.25)
  rot('hair.'+side+'.02',x=lagpitch*.42+10*jump/.31,y=s*jump*28,z=-oldstate[4]*.30)
 rot('hair.back.01',x=-oldstate[3]*.48+4*jump/.31,z=-oldstate[4]*.25)
 rot('hair.back.02',x=oldstate[3]*.35+14*jump/.31,z=-oldstate[4]*.30)
 rot('skirt.front',x=-max(0,drop-.02)*70+jump*22)
 rot('skirt.back',x=max(0,drop-.02)*48-jump*19)
 rot('skirt.left',y=-jump*21-oldstate[2]*65);rot('skirt.right',y=jump*17-oldstate[2]*65)
 # no jump through floor: fixed ankles + sample deformed mesh ground minimum; correction when tiny.
 bpy.context.view_layer.update()
 face=body.data.shape_keys.key_blocks
 face['blink'].value=0
 if clip=='idle':face['blink'].value=max(0,1-abs(t-1.75)/.105)
 elif clip=='joy_big':face['blink'].value=max(0,1-abs(t-1.57)/.10)
 face['mouthOpen'].value=mouth;face['smile'].value=.24+.70*mouth;face['surprise'].value=.18*mouth;face['sad'].value=0
 bpy.context.view_layer.update()
 # enforce seam and actual ground contact at grounded poses by measured mesh min; no foot slide along x/y
 if jump<.0001:
  ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh();lowest=min(v.co.z for v in me.vertices);ev.to_mesh_clear()
  if abs(lowest)>.001:location('root',(0,0,-lowest))
 bpy.context.view_layer.update()
 return dict(drop=float(drop),jump=float(jump),twist=float(twist),mouth=float(mouth))
scene.render.fps=24
# NLA on rig and face keys: baked all 24fps, every frame, durations exact.
tracks=[];metrics={}
for name,keys,sec in [('idle',idlekeys,4),('joy_big',joykeys,3)]:
 rig.animation_data_clear();body.data.shape_keys.animation_data_clear()
 report=[]
 for frame in range(round(sec*24)+1):
  scene.frame_set(frame);state=configure(keys,frame/24,name)
  for pb in B:
   for prop in ('location','rotation_quaternion','scale'):pb.keyframe_insert(prop,frame=frame,group=pb.name)
  for k in body.data.shape_keys.key_blocks:
   if k.name!='Basis':k.keyframe_insert('value',frame=frame)
  ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh();lo=min(v.co.z for v in me.vertices);hi=max(v.co.z for v in me.vertices);ev.to_mesh_clear()
  state.update({'frame':frame,'minZ':lo,'maxZ':hi,'hip':list(B['hips'].head),'head':list(B['head'].tail),'ankleL':list(B['foot.L'].head),'ankleR':list(B['foot.R'].head),'armL':list(B['hand.L'].tail),'armR':list(B['hand.R'].tail),'head_rotation':list(B['head'].rotation_quaternion),'chest_rotation':list(B['chest'].rotation_quaternion),'hair_rotation':list(B['hair.L.02'].rotation_quaternion)})
  report.append(state)
 ra=rig.animation_data.action;fa=body.data.shape_keys.animation_data.action;ra.name=name;fa.name=name+'__Face';ra.use_fake_user=True;fa.use_fake_user=True
 for a in [ra,fa]:
  for fc in a.fcurves:
   for kp in fc.keyframe_points:kp.interpolation='LINEAR'
 tracks.append((name,ra,fa));metrics[name]=report
rig.animation_data_clear();body.data.shape_keys.animation_data_clear()
# use strips frame ranges independently; names shared so glTF combines rig/morph.
for name,ra,fa in tracks:
 for id,a in [(rig,ra),(body.data.shape_keys,fa)]:
  adt=id.animation_data_create();track=adt.nla_tracks.new();track.name=name;strip=track.strips.new(name,0,a);strip.name=name;track.mute=False
scene.frame_start=0;scene.frame_end=96
# save with idle active visible, not simultaneously combined
for id in [rig,body.data.shape_keys]:
 for tr in id.animation_data.nla_tracks:tr.mute=tr.name!='idle'
scene.frame_set(0)
# face materials/pixels still embedded exact. Separate unpacked original 4K copies for editable source.
texdir=D/'textures4k';texdir.mkdir(exist_ok=True)
for img in bpy.data.images:
 if 'Christmas_Jiyoon' in img.name and img.packed_file:
  (texdir/img.name).write_bytes(img.packed_file.data)
# CSV-style JSON includes actual per-frame evaluated bounds.
stats={'bone_count':len(B),'deform_bones':len(vg),'vertex_count':len(m.vertices),'triangles':sum(len(p.vertices)-2 for p in m.polygons),
       'height_m_rest':1.5,'basis_foot_origin':'feet X/Y centered; Z min=0','input_4K_material_preserved':True,'gold_material_faces':goldpolys,
       'max_influences':max(len(v.groups) for v in m.vertices),'weight_error':max(abs(sum(g.weight for g in v.groups)-1) for v in m.vertices),
       'bones':spec,'motion':metrics,'limitations':['Source Tripo fused shell, region weights; not hand-retopologized.','Mouth uses native recessed geometry + true vertex morph and jaw, not separately modeled teeth/tongue.','Blink is feathered real mesh morph; verify visual closure.']}
(D/'rig_metrics.json').write_text(json.dumps(stats,indent=2))
# setup data/viewport and save
bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig
bpy.ops.wm.save_as_mainfile(filepath=str(D/'Christmas_Jiyoon_Rig_Sample.blend'))
# glTF export all NLA tracks with same names
for id in [rig,body.data.shape_keys]:
 for tr in id.animation_data.nla_tracks:tr.mute=False
# export scene but reset pose to neutral before export, animations use tracks
scene.frame_set(0)
bpy.ops.export_scene.gltf(filepath=str(D/'Christmas_Jiyoon_Rig_Sample.glb'),export_format='GLB',export_yup=True,export_animations=True,export_animation_mode='NLA_TRACKS',export_skins=True,export_morph=True,export_morph_normal=True,export_morph_tangent=False)
print('FINISHED',stats['triangles'],stats['deform_bones'],flush=True)
