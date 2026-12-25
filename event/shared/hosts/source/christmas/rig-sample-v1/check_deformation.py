import bpy,json,math
from pathlib import Path
D=Path(__file__).parent
bpy.ops.wm.open_mainfile(filepath=str(D/'Christmas_Jiyoon_Rig_Sample.blend'))
scene=bpy.context.scene;body=next(o for o in scene.objects if o.type=='MESH');rig=next(o for o in scene.objects if o.type=='ARMATURE');base=[v.co.copy() for v in body.data.vertices]
edges=[(e.vertices[0],e.vertices[1],(base[e.vertices[0]]-base[e.vertices[1]]).length)for e in body.data.edges]
rec={}
for clip,frames in [('idle',[0,24,42,72,96]),('joy_big',[0,12,15,24,36,39,50,65,72])]:
 for o in [rig,body.data.shape_keys]:
  for tr in o.animation_data.nla_tracks:tr.mute=tr.name!=clip
 for f in frames:
  scene.frame_set(f);bpy.context.view_layer.update();o=body.evaluated_get(bpy.context.evaluated_depsgraph_get());m=o.to_mesh();vs=[v.co.copy() for v in m.vertices];o.to_mesh_clear()
  maxdiff=0;n=0;bad=[]
  for a,b,l in edges:
   if l<.001:continue
   change=(vs[a]-vs[b]).length-l
   if change>.015 and change/l>.5:
    n+=1;bad.append([round(change*1000,2),[round(x,3) for x in ((base[a]+base[b])/2)]])
   maxdiff=max(maxdiff,change)
  bad.sort(reverse=True)
  rec[f'{clip}@{f}']={'edge_stretch_gt15mm_and50pct':n,'max_stretch_mm':maxdiff*1000,'worst_5':bad[:5]}
(D/'deformation_check.json').write_text(json.dumps(rec,indent=2))
print(json.dumps(rec,indent=2))
