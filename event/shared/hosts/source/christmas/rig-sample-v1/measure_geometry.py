import bpy,sys,json
from mathutils import Vector
from pathlib import Path
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=str(Path(__file__).parent/'christmas_base.glb'))
b=next(o for o in bpy.context.scene.objects if o.type=='MESH'); bpy.context.view_layer.objects.active=b;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
m=b.data
print('BOUNDS',list(zip(*[(min(v.co[i] for v in m.vertices),max(v.co[i] for v in m.vertices)) for i in range(3)])))
print('MAT',[(n.name,n.type, n.image.name if n.type=='TEX_IMAGE' and n.image else '')for n in m.materials[0].node_tree.nodes])
# normalize center x, toes centered? original yaw +z gltf=-y Blender; center feet by near floor median
coords=[v.co for v in m.vertices]; z0=min(v.z for v in coords); h=max(v.z for v in coords)-z0
cx=(max(v.x for v in coords)+min(v.x for v in coords))/2
# body center front-back inferred ankle joint positions; maintain x,y already centered except floor y
low=[v for v in coords if v.z<z0+.05*h]
cy=(min(v.y for v in low)+max(v.y for v in low))/2
for v in m.vertices:v.co=(v.co-Vector((cx,cy,z0)))*1.5/h
m.update()
for z in [0.03,.08,.14,.20,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8,.85,.9,.95,1,1.05,1.09,1.12,1.15,1.18,1.21,1.24,1.28,1.33,1.4,1.45]:
 points=[v.co for v in m.vertices if abs(v.co.z-z)<.015]
 if points:print('SLICE',z, 'x',min(p.x for p in points),max(p.x for p in points),'y',min(p.y for p in points),max(p.y for p in points))
for z in [1.05,1.08,1.10,1.12,1.14,1.16,1.18,1.20,1.22,1.24,1.26,1.28,1.32]:
 line=[]
 for x in [0,.025,.05,.075,.1,.125,.15,.175,.2]:
  result,loc,n,idx=b.ray_cast(Vector((x,-2,z)),Vector((0,1,0)))
  line.append(round(loc.y,4) if result else None)
 print('RAY',z,line)
