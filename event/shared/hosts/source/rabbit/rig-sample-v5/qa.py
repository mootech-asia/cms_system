import bpy,sys,json,math
import numpy as np
from pathlib import Path
D=Path(__file__).parent
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(D/'Rabbit_Rig_Sample.glb'))
scene=bpy.context.scene
rig=next(o for o in scene.objects if o.type=='ARMATURE')
models=[o for o in scene.objects if o.type=='MESH' and any(m.type=='ARMATURE' for m in o.modifiers)]
# GLB re-import verify all joints & tracks. In Blender glTF output world front -Y.
scene.render.fps=24
tracks={tr.name:tr for tr in rig.animation_data.nla_tracks}
print('TRACKS',list(tracks),flush=True)
out={}
for clip,dur in [('idle',4),('joy_big',3)]:
 for ob in [rig]+[o.data.shape_keys for o in models if o.data.shape_keys]:
  if not ob.animation_data:continue
  ob.animation_data.action=None
  for tr in ob.animation_data.nla_tracks:tr.mute=clip not in tr.name
 geo={}
 for o in models:
  vert=np.array([v.co for v in o.data.vertices])
  edges=np.array([e.vertices[:] for e in o.data.edges]);ls=np.linalg.norm(vert[edges[:,0]]-vert[edges[:,1]],axis=-1)
  # floor-patch vertices are low foot mesh only.
  bottom=vert[:,2]<.015
  geo[o.name]=(edges,ls,bottom)
 rows=[]
 for frame in range(round(dur*24)+1):
  scene.frame_set(frame+1);dg=bpy.context.evaluated_depsgraph_get();allcoords=[];foot=[];stretch=[]
  for o in models:
   ee=o.evaluated_get(dg);world=ee.matrix_world
   me=ee.to_mesh();co=np.array([world@v.co for v in me.vertices])
   allcoords.append(co)
   ed,base,bottom=geo[o.name]
   if bottom.any():foot.extend(co[bottom].tolist())
   leng=np.linalg.norm(co[ed[:,0]]-co[ed[:,1]],axis=-1)
   st=leng-base
   stretch.append((o.name,float(np.max(st)),float(np.quantile(st,.995))))
   ee.to_mesh_clear()
  coords=np.concatenate(allcoords);f=np.array(foot)
  rows.append({'frame':frame,'min':coords.min(0).tolist(),'max':coords.max(0).tolist(),'foot_min_z':float(f[:,2].min()),'foot_centroid_left':f[f[:,0]>0].mean(0).tolist(),'foot_centroid_right':f[f[:,0]<0].mean(0).tolist(),'max_edge_extension_m':max(s[1] for s in stretch),'edge_p995_max_m':max(s[2] for s in stretch)})
 out[clip]={'rows':rows,'min_z':min(r['min'][2] for r in rows),'max_foot_min_z':max(r['foot_min_z'] for r in rows),'max_edge_extension_m':max(r['max_edge_extension_m'] for r in rows),'edge_p995_max_m':max(r['edge_p995_max_m'] for r in rows),'bounds_seam_m':max(abs(a-b) for a,b in zip(rows[0]['min']+rows[0]['max'],rows[-1]['min']+rows[-1]['max']))}
 print(clip,{k:v for k,v in out[clip].items() if k!='rows'},flush=True)
(D/'qa_reimport.json').write_text(json.dumps(out,indent=2))
