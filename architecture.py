"""Blender background renderer for dated, agent-authored architectural studies."""
import bpy,sys,json,math
from pathlib import Path
from mathutils import Vector
src,out=sys.argv[-2:]
doc=json.loads(Path(src).read_text(encoding='utf-8-sig'))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='BLENDER_EEVEE_NEXT'
sc.eevee.taa_render_samples=3 if doc['width']<500 else 12
sc.render.resolution_x=doc['width']
sc.render.resolution_y=doc['width']*16//9
sc.render.resolution_percentage=100
sc.render.fps=24
sc.world=bpy.data.worlds.new('Overcast')
sc.world.color=(.42,.54,.65)
sc.view_settings.view_transform='AgX'
sc.render.filepath=str(Path(out).resolve()/'######')
sc.render.image_settings.file_format='PNG'
colors=dict(earth='879963',water='438997',road='c8b28d',stone='c7bba7',timber='764c35',brick='b46043',plaster='ead6ae',gold='f1b83b',glass='51849a',slate='414854',tile='ad5134',ash='4c433b',tree='416837',iron='394550')
mats={}
for k,c in colors.items():
 m=bpy.data.materials.new(k)
 m.diffuse_color=tuple((x/255)**2.2 for x in bytes.fromhex(c))+(1,)
 m.roughness=.27 if k in ('water','glass','gold') else .85
 m.use_nodes=True
 nodes=m.node_tree.nodes;link=m.node_tree.links.new
 shader=nodes.get('Principled BSDF')
 shader.inputs['Base Color'].default_value=m.diffuse_color
 shader.inputs['Metallic'].default_value={'iron':.78,'gold':.93}.get(k,0)
 shader.inputs['Roughness'].default_value={'water':.14,'glass':.16,'gold':.29,'iron':.52}.get(k,.78)
 if k in ('water','glass'):shader.inputs['IOR'].default_value=1.333 if k=='water' else 1.5
 pos=nodes.new('ShaderNodeNewGeometry')
 axes=nodes.new('ShaderNodeVectorMath');axes.operation='MULTIPLY'
 axes.inputs[1].default_value={'timber':(1,1,17),'water':(1,6,1),'slate':(1,1,8)}.get(k,(1,1,1))
 link(pos.outputs['Position'],axes.inputs[0])
 noise=nodes.new('ShaderNodeTexNoise')
 noise.inputs['Scale'].default_value=3.3 if k!='gold' else 38
 noise.inputs['Detail'].default_value=5.
 link(axes.outputs[0],noise.inputs['Vector'])
 ramp=nodes.new('ShaderNodeValToRGB')
 for stop,factor in zip(ramp.color_ramp.elements,[.46,1.17]):
  stop.color=tuple(min(1,x*factor) for x in m.diffuse_color[:3])+(1,)
 link(noise.outputs['Fac'],ramp.inputs[0])
 if k!='glass':link(ramp.outputs['Color'],shader.inputs['Base Color'])
 bump=nodes.new('ShaderNodeBump')
 bump.inputs['Strength'].default_value=.085 if k in ('water','gold','glass') else .36
 bump.inputs['Distance'].default_value=.008 if k in ('gold','glass') else .045
 link(noise.outputs['Fac'],bump.inputs['Height'])
 if k!='glass':link(bump.outputs['Normal'],shader.inputs['Normal'])
 mats[k]=m
def part(x,y,z,w,d,h,mat,at,shape='box'):
 if shape=='box':bpy.ops.mesh.primitive_cube_add(size=1)
 elif shape=='round':bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=.5,depth=1)
 elif shape=='dome':bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=10,radius=.5)
 else:
  mesh=bpy.data.meshes.new('Roof')
  r=.01 if shape=='pyramid' else .31
  mesh.from_pydata([(-.5,-.5,-.5),(.5,-.5,-.5),(.5,.5,-.5),(-.5,.5,-.5),(-r,0,.5),(r,0,.5)],[],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(3,2,1,0)])
  o=bpy.data.objects.new('Roof',mesh);sc.collection.objects.link(o)
 o=bpy.context.object if shape in ('box','round','dome') else o
 o.location=(x,y,z+h/2);o.dimensions=(w,d,h)
 o.data.materials.append(mats[mat]);o.name=mat
 for f,v in [(at-1,True),(at,False),(end,True)]:
  o.hide_render=v;o.keyframe_insert(data_path='hide_render',frame=f)
def build(b):
 x,y,w,d,h=b['rect']
 kind=b['kind'];mat=b['material']
 if kind in ('road','water','tree','rubble'):
  if kind=='tree':
   part(x,y,0,w*.15,d*.15,h*.48,'timber',start,'round')
   part(x,y,h*.29,w,d,h*.76,'tree',start,'dome')
  else:part(x,y,0,w,d,h,mat,start)
  return
 n=b.get('floors',1)
 for j in range(n):
  W=w*b.get('taper',1)**j;D=d*b.get('taper',1)**j
  z=j*h/n;H=h/n
  def tick(f):return start+int((end-start-1)*(.1+.75*(j+f)/n)) if b.get('construct') else start
  part(x,y,z,W,D,H*.09,'stone',tick(0))
  for sx in (-1,1):
   for sy in (-1,1):part(x+sx*W*.445,y+sy*D*.445,z,.063*W,.065*D,.92*H,'timber',tick(.22))
  wall=b.get('upper',mat) if j else mat
  part(x,y,z+.09*H,W*.84,D*.84,H*.82,wall,tick(.49),'round' if kind=='tower' else 'box')
  if kind!='tower':
   for s in (-1,1):
    for a in (-.27,0,.27):
     part(x+a*W,y+s*.425*D,z+.32*H,.15*W,.02*D,H*.35,'iron',tick(.62))
     part(x+s*.425*W,y+a*D,z+.32*H,.02*W,.13*D,H*.35,'iron',tick(.62))
  roof=b.get('roof','flat')
  part(x,y,z+.91*H,W*1.04,D*1.04,.09*H,b.get('cover','slate'),tick(.77))
  if roof!='flat' and (j==n-1 or b.get('tiers')):
   part(x,y,z+H,W*1.14,D*1.14,H*(.49 if j==n-1 else .23),b.get('cover','slate'),tick(.88),roof)
bpy.ops.object.light_add(type='SUN',rotation=(.55,-.65,.3))
bpy.context.object.data.energy=3.4
bpy.ops.object.camera_add()
cam=sc.camera=bpy.context.object
cam.data.sensor_fit='HORIZONTAL';cam.data.lens=36
start=1
for i,s in enumerate(doc['scenes']):
 end=start+s['seconds']*24
 part(0,0,-.3,260,260,.3,'earth',start)
 for b in s['assets']:build(b)
 for f in range(start,end):
  t=(f-start)/(end-start)
  a,e,r=[math.radians(x+(y-x)*t) if j<2 else x+(y-x)*t for j,(x,y) in enumerate(zip(s['from'],s['to']))]
  target=Vector(s.get('focus',[0,0,1]))
  cam.location=target+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*r
  cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
  for k in ('location','rotation_euler'):cam.keyframe_insert(data_path=k,frame=f)
 start=end
sc.frame_end=start-1
bpy.ops.wm.save_as_mainfile(filepath=str(Path(out).resolve()/'model.blend'))
if '--sample-frame' in sys.argv:
 sc.frame_set(int(sys.argv[sys.argv.index('--sample-frame')+1]))
 sc.render.filepath=str(Path(out).resolve()/'preview.png')
 bpy.ops.render.render(write_still=True)
else:bpy.ops.render.render(animation=True)
