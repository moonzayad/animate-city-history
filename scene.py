"""Blender 4.3+ illustrative blockout. Never run on top of an open scene."""
import bpy, sys, json, math
from pathlib import Path
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:]
source,index,folder=args
doc=json.loads(Path(source).read_text(encoding='utf-8-sig'))
shot=doc['shots'][int(index)]
out=Path(folder)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.world=bpy.data.worlds.new('Sky')
sc.world.color=(.25,.32,.41)
sc.render.engine='BLENDER_EEVEE_NEXT'
sc.render.resolution_x,sc.render.resolution_y=doc.get('resolution',[1280,720])
sc.render.resolution_percentage=100
sc.render.fps=doc['fps']
sc.frame_end=int(shot['seconds']*doc['fps'])
sc.render.image_settings.file_format='PNG'
sc.render.filepath=str(out.resolve()/'######')
sc.render.use_overwrite=False
sc.eevee.taa_render_samples=doc.get('preview_samples',16)

def material(name,color,rough,metal=0):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    tree=m.node_tree
    bs=tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(*color,1)
    bs.inputs['Roughness'].default_value=rough
    bs.inputs['Metallic'].default_value=metal
    noise=tree.nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value=28
    bump=tree.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value=.17
    tree.links.new(noise.outputs['Fac'],bump.inputs['Height'])
    tree.links.new(bump.outputs['Normal'],bs.inputs['Normal'])
    if name=='glass':bs.inputs['Transmission Weight'].default_value=.42
    return m
mats={k:material(k,*v) for k,v in {
'stone':((.44,.38,.27),.85),'brick':((.42,.13,.07),.8),'wood':((.24,.105,.04),.68),
'glass':((.18,.41,.54),.12),'steel':((.35,.38,.4),.32,.85),'road':((.18,.17,.16),.91)}.items()}
def cube(name,loc,dims,mat):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
    obj=bpy.context.object
    obj.name=name
    obj.dimensions=dims
    obj.data.materials.append(mats[mat])
    return obj
def footprint(f):
    pts=f['points']
    if pts[0]==pts[-1]:pts=pts[:-1]
    if sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(pts,pts[1:]+pts[:1]))<0:pts=pts[::-1]
    mesh=bpy.data.meshes.new(f['label'])
    mesh.from_pydata([(x,y,0) for x,y in pts],[],[list(range(len(pts)))])
    obj=bpy.data.objects.new(f['label'],mesh)
    sc.collection.objects.link(obj)
    mat=mats.get(f.get('material'),mats['stone'])
    mesh.materials.append(mat)
    mod=obj.modifiers.new('Extrude footprint','NODES')
    group=bpy.data.node_groups.new('Building mass','GeometryNodeTree')
    mod.node_group=group
    for io in ['INPUT','OUTPUT']:group.interface.new_socket(name='Geometry',in_out=io,socket_type='NodeSocketGeometry')
    src=group.nodes.new('NodeGroupInput')
    dst=group.nodes.new('NodeGroupOutput')
    ext=group.nodes.new('GeometryNodeExtrudeMesh')
    ext.mode='FACES'
    ext.inputs['Offset Scale'].default_value=float(f.get('height',4))
    group.links.new(src.outputs['Geometry'],ext.inputs['Mesh'])
    group.links.new(ext.outputs['Mesh'],dst.inputs['Geometry'])

points=[]
for f in shot['features']:
    pts=f['points']
    points.extend(pts)
    if f['kind']=='building':footprint(f)
    elif f['kind'] in ('water','road'):
        wet=f['kind']=='water'
        if wet and 'river' not in mats:mats['river']=material('river',(.07,.26,.33),.31)
        for a,b in zip(pts,pts[1:]):
            x,y=Vector(a),Vector(b)
            delta=y-x
            obj=cube(f['label'],(*((x+y)*.5),.011 if wet else .04),(delta.length+.04,f.get('width',3),.02),'river' if wet else 'road')
            obj.rotation_euler.z=math.atan2(delta.y,delta.x)
    else:raise ValueError('Need a reviewed asset adapter for '+f['kind'])
center=Vector(tuple((min(axis)+max(axis))/2 for axis in zip(*points))+(0,))
radius=max(12,max((Vector((*pt,0))-center).length for pt in points))
if 'view' in shot:
    center=Vector((*shot['view']['center'],0))
    radius=shot['view']['radius']
ground=cube('Foundation',center+Vector((0,0,-.11)),(radius*6,radius*6,.22),'stone')
bpy.ops.object.light_add(type='SUN',rotation=(.45,-.55,.15))
bpy.context.object.data.energy=3
bpy.ops.object.camera_add()
cam=sc.camera=bpy.context.object
cam.data.lens=43
cam.data.clip_end=radius*20
if 'view' in shot:
    v=shot['view']
    cam.data.sensor_fit='HORIZONTAL'
    cam.data.lens=35
    track=[]
    for n in range(sc.frame_end):
        u=n/sc.frame_end
        angle,tilt,distance=[math.radians(a+(b-a)*u) if j<2 else a+(b-a)*u for j,(a,b) in enumerate(zip(v['start'],v['end']))]
        offset=Vector((math.sin(angle)*math.cos(tilt),-math.cos(angle)*math.cos(tilt),math.sin(tilt)))*distance
        track.append((n+1,offset))
else:track=[(1,Vector((-.36,-1.8,1.55))),(sc.frame_end,Vector((.26,-1.8,1.55)))]
for frame,offset in track:
    cam.location=center+offset*radius
    cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
    for prop in ('location','rotation_euler'):cam.keyframe_insert(data_path=prop,frame=frame)
sc.render.use_stamp=True
for key in ['date','time','render_time','frame','scene','filename','camera','lens','marker','memory','hostname']:
    setattr(sc.render,'use_stamp_'+key,False)
sc.render.use_stamp_note=True
sc.render.stamp_note_text='ILLUSTRATIVE BLOCKOUT | '+str(shot['year'])+' | '+doc.get('credit','')
sc.render.stamp_font_size=16
if shot.get('sandbox_demo'):
    sys.path.insert(0,str(Path(__file__).parent))
    from motion import add_demo
    add_demo(sc,ground,cube)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'))
bpy.ops.render.render(animation=True)

