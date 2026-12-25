import bpy,math,sys,json
from pathlib import Path
from mathutils import Vector
from math import sin,cos,pi
D=Path(__file__).parent;slug=sys.argv[-1];O=D/slug
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(O/'preview.glb'))
models=[o for o in bpy.context.scene.objects if o.type=='MESH']
coords=[o.matrix_world@Vector(c) for o in models for c in o.bound_box]
mins=[min(p[i] for p in coords) for i in range(3)];maxs=[max(p[i] for p in coords) for i in range(3)]
print('BOUNDS',mins,maxs,flush=True)
# Move/scale only review camera aim and floor; source and preview geometry untouched.
cx=(mins[0]+maxs[0])/2;cy=(mins[1]+maxs[1])/2;z0=mins[2];height=maxs[2]-z0
center=(cx,cy,z0+.52*height)
scene=bpy.context.scene;scene.world=bpy.data.worlds.new('Review World');scene.world.use_nodes=True
n=scene.world.node_tree.nodes['Background'];n.inputs['Color'].default_value=(.18,.23,.31,1);n.inputs['Strength'].default_value=.42
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=16;scene.cycles.use_denoising=False
scene.cycles.max_bounces=5;scene.render.threads_mode='FIXED';scene.render.threads=6
scene.render.resolution_x=480;scene.render.resolution_y=540;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.view_settings.view_transform='AgX'
def look(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def area(name,pos,power,col,size):
 bpy.ops.object.light_add(type='AREA',location=(cx+pos[0]*height,cy+pos[1]*height,z0+pos[2]*height));o=bpy.context.object;o.name=name;o.data.energy=power*height**2;o.data.color=col;o.data.shape='DISK';o.data.size=size*height;look(o,center)
area('Soft key',(-2.1,-2.5,2.5),230,(1,.91,.84),2.3)
area('Soft fill',(2.1,-1.7,1.4),155,(.84,.91,1),2)
area('Rim',(0.5,2.1,2.5),230,(.72,.86,1),2.0)
bpy.ops.mesh.primitive_plane_add(size=100*height,location=(cx,cy,z0-.003*height));floor=bpy.context.object
m=bpy.data.materials.new('Neutral slate');m.use_nodes=True;bs=m.node_tree.nodes['Principled BSDF'];bs.inputs['Base Color'].default_value=(.065,.08,.11,1);bs.inputs['Roughness'].default_value=.72;floor.data.materials.append(m)
bpy.ops.object.camera_add();camera=bpy.context.object;scene.camera=camera;camera.data.type='ORTHO'
# width & height in framing at all angles.
camera.data.ortho_scale=1.30*height
tri=sum(len(ob.data.polygons) for ob in models)
data={'slug':slug,'preview_polygons':tri,'bounds_blender':{'min':mins,'max':maxs},'source_materials':[m.name for ob in models for m in ob.data.materials],'preview_only':True,'frames':48,'angles_deg':[i*360/48 for i in range(48)],'fps':12,'source_geometry_unchanged':True}
(O/'review.json').write_text(json.dumps(data,indent=2))
(O/'frames').mkdir(exist_ok=True)
for i in range(48):
 a=2*pi*i/48
 camera.location=(cx+2.8*height*sin(a),cy-2.8*height*cos(a),z0+.70*height);look(camera,center)
 scene.render.filepath=str(O/'frames'/f'{i:03}.png')
 bpy.ops.render.render(write_still=True)
print('DONE',slug,flush=True)
