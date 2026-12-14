"""Portable Blender 4.5 scene from the same placement buffers as the film."""
import bpy as B, numpy as np
from pathlib import Path
from mathutils import Vector
from math import *
root=Path(__file__).resolve().parent
B.ops.wm.read_factory_settings(use_empty=True)
sc=B.context.scene
D=dict(np.load(root/'scene.npz'))
A=dict(np.load(root/'baked.npz'))
cam=D['cam']
sc.frame_end=len(cam);sc.render.fps=24
sc.render.resolution_x=1080;sc.render.resolution_y=1920
sc.render.engine='BLENDER_EEVEE_NEXT'
sc.world=B.data.worlds.new('Sky');sc.world.color=(.59,.67,.75)
def collection(name):
 c=B.data.collections.new(name);sc.collection.children.link(c);return c
city=collection('London | timeline');cast=collection('River and street life')
def obj(name,m,c):
 o=B.data.objects.new(name,m)
 if c:c.objects.link(o)
 return o
def surface(name,kind):
 m=B.data.materials.new(name);m.use_nodes=True
 t=m.node_tree;bs=t.nodes.get('Principled BSDF')
 if kind=='object':n=t.nodes.new('ShaderNodeObjectInfo')
 else:
  n=t.nodes.new('ShaderNodeAttribute');n.attribute_name='paint';n.attribute_type=kind
 t.links.new(n.outputs['Color'],bs.inputs['Base Color'])
 bs.inputs['Roughness'].default_value=.78
 return m
stone=surface('London | palette','INSTANCER');cloth=surface('Cloth and oak','GEOMETRY');coat=surface('Dye','object')
def attr(m,k,a,ty='FLOAT'):
 f=m.attributes.new(k,ty,'POINT')
 f.data.foreach_set(dict(FLOAT='value',FLOAT_VECTOR='vector',FLOAT_COLOR='color')[ty],np.array(a,dtype='f').ravel())
def tris(k,a):
 m=B.data.meshes.new(k)
 m.from_pydata(a[:,:3].tolist(),[],np.arange(len(a)).reshape(-1,3).tolist())
 m.update();return m
def bend(x):return 2.65*sin(x*.103)+1.14*sin(x*.21)
def cloud(k,vs):
 m=B.data.meshes.new(k)
 points=[];born=[];gone=[];palette=[];angles=[];dims=[];finishes=[]
 for v in vs:
  x,y,z,w,d,h,r,g,b,t,s,end,a,mat,dx,dy=v
  special=t>=199
  clock=cam[:,1]+200 if special else cam[:,0]
  start=np.searchsorted(clock,t+.42*s)+1
  stop=np.searchsorted(clock,end)+1
  if start>=stop:continue
  if mat in (3,11) or (mat==12 and t<40) or (mat==12 and t>=51):continue
  if mat==4 and y<0:z=-.54
  if mat==12:r,g,b=.32,.29,.27
  if mat==4:r,g,b=.46,.44,.31
  if mat==4:d*=5;w*=4
  finishes.append(mat if min(w,d)>.61 and h>.44 else 0.)
  points.append((x,y+(1.626 if special else bend(x)),z))
  born.append(start-.5);gone.append(stop-.5)
  palette.append([r**2,g**2,b**2,1]);angles.append((0,0,a));dims.append((w,d,h))
 if not points:return
 m.from_pydata(points,[],[]);m.update()
 for name,data,kind in [('finish',finishes,'FLOAT'),('born',born,'FLOAT'),('gone',gone,'FLOAT'),('paint',palette,'FLOAT_COLOR'),('turn',angles,'FLOAT_VECTOR'),('dims',dims,'FLOAT_VECTOR')]:attr(m,name,data,kind)
 o=obj(k,m,city)
 proto=tris('Source '+k,D['M'+k]);proto.materials.append(stone)
 src=obj('Source '+k,proto,None)
 mod=o.modifiers.new('Construction chronology','NODES');g=B.data.node_groups.new('Timeline | '+k,'GeometryNodeTree');mod.node_group=g
 for side in ['INPUT','OUTPUT']:g.interface.new_socket(name='Geometry',in_out=side,socket_type='NodeSocketGeometry')
 def node(name,x,y):
  n=g.nodes.new(name);n.location=(x,y);return n
 def field(name,ty,x,y):
  n=node('GeometryNodeInputNamedAttribute',x,y);n.data_type=ty;n.inputs['Name'].default_value=name;return n.outputs['Attribute']
 link=g.links.new
 inst=node('GeometryNodeInstanceOnPoints',480,180)
 link(node('NodeGroupInput',50,400).outputs[0],inst.inputs['Points'])
 link(inst.outputs[0],node('NodeGroupOutput',740,180).inputs[0])
 info=node('GeometryNodeObjectInfo',200,-100);info.inputs[0].default_value=src
 link(info.outputs['Geometry'],inst.inputs['Instance'])
 link(field('turn','FLOAT_VECTOR',200,-370),inst.inputs['Rotation'])
 link(field('dims','FLOAT_VECTOR',200,-550),inst.inputs['Scale'])
 f=node('GeometryNodeInputSceneTime',-680,220).outputs['Frame']
 both=node('ShaderNodeMath',180,180);both.operation='MULTIPLY'
 for j,(key,test) in enumerate([('born','GREATER_THAN'),('gone','LESS_THAN')]):
  cond=node('ShaderNodeMath',-210,200-j*230);cond.operation=test
  link(f,cond.inputs[0]);link(field(key,'FLOAT',-480,120-j*230),cond.inputs[1]);link(cond.outputs[0],both.inputs[j])
 link(both.outputs[0],inst.inputs['Selection'])
def animated(name,seq):
 a=seq[0];m=tris(name,a)
 attr(m,'paint',np.c_[a[:,6:9]**2,np.ones(len(a))],'FLOAT_COLOR')
 m.materials.append(cloth);m.materials.append(coat)
 m.polygons.foreach_set('material_index',np.all(a[::3,6:9]==[1,0,1],axis=1).astype('i'))
 base=obj('Prototype '+name,m,None)
 if len(seq)>1:
  base.shape_key_add(name='Basis');keys=m.shape_keys;keys.use_relative=False
  for i,frame in enumerate(list(seq[1:])+[a]):
   sk=base.shape_key_add(name=str(i+1),from_mix=False)
   sk.data.foreach_set('co',np.ascontiguousarray(frame[:,:3]).ravel())
  if name.startswith("lift"):expr=f"((frame*{name.split(':')[1]}/24+{name.split(':')[2]})%1)*240"
  elif name=='canvas':expr='((frame-1)*.02%1)*480'
  else:
   _,speed,phase=name.split(':');expr=f'((age*{speed}+{phase})%1)*240'
  dr=keys.driver_add('eval_time').driver;dr.type='SCRIPTED'
  if name!='canvas' and not name.startswith('lift'):
   var=dr.variables.new();var.name='age';var.targets[0].id_type='SCENE';var.targets[0].id=sc;var.targets[0].data_path='["age"]'
  dr.expression=expr
 return m
def travel(name,m,v):
 x,y,z,w,d,h,r,g,b,t,s,end,a,mat,dx,dy=v
 first=1+np.searchsorted(cam[:,0],t);last=np.searchsorted(cam[:,0],end)
 if first>last:return
 o=obj(name,m,cast);o.color=(r*r,g*g,b*b,1);o.rotation_euler.z=a
 for fr,flag in [(first-1,True),(first,False),(last+1,True)]:
  o.hide_render=flag;o.keyframe_insert("hide_render",frame=int(fr))
 for fr,size in [(first-1,0),(first,1),(last,1),(last+1,0)]:
  o.scale=(size*w,size*d,size*h);o.keyframe_insert('scale',frame=int(fr))
 for fr in list(range(first,last,12))+[last]:
  yr=cam[fr-1,0];u=(yr-t)*(5.8 if 36.45<t<36.7 else 1.34) if 20<=mat<=40 else yr
  X=x+dx*u
  o.location=(X,y+dy*u+bend(X),z);o.keyframe_insert('location',frame=int(fr))
B.ops.object.camera_add();eye=B.context.object;sc.camera=eye
eye.data.sensor_fit='VERTICAL';eye.data.sensor_height=32
sc['age']=0.;prev=None
for f in list(range(0,len(cam),6))+[len(cam)-1]:
 v=cam[f];sc['age']=float(v[0]);sc.keyframe_insert('["age"]',frame=f+1)
 eye.location=v[2:5];q=(Vector(v[5:8])-eye.location).to_track_quat('-Z','Y')
 if prev:q.make_compatible(prev)
 prev=q;eye.rotation_mode='QUATERNION';eye.rotation_quaternion=q
 eye.data.lens=16/tan(radians(v[8]/2));eye.data.keyframe_insert('lens',frame=f+1)
 for path in ['location','rotation_quaternion']:eye.keyframe_insert(path,frame=f+1)
B.ops.object.light_add(type='SUN',rotation=(.45,-.62,-.6));B.context.object.data.energy=3
for item,vs in D.items():
 if not item.startswith('I'):continue
 k=item[1:]
 if k.startswith('@'):
  name=k[1:];mesh=animated(name,A[name.split(':')[0]])
  for v in vs:travel(name,mesh,v)
 else:
  moving=np.any(vs[:,14:]!=0,axis=1)|(vs[:,13]==43)
  cloud(k,vs[~moving])
  if moving.any():
   mesh=tris(k,D['M'+k]);mesh.materials.append(coat)
   for v in vs[moving]:travel('Transport',mesh,v)
# Continuous river with spectral displacement and keyed freezing.
nx,ny=841,49
pts=[(x,bend(x)-12.32+j*.263,.116) for x in np.linspace(-105,105,nx) for j in range(ny)]
faces=[(i,i+ny,i+ny+1,i+1) for i in range(len(pts)-ny) if i%ny!=ny-1]
water=B.data.meshes.new('Tidal Thames');water.from_pydata(pts,[],faces);water.update()
river=obj('Thames | ocean spectrum',water,city)
m=B.data.materials.new('Thames | tidal water and ice');m.use_nodes=True;water.materials.append(m)
bs=m.node_tree.nodes.get('Principled BSDF')
ocean=river.modifiers.new('Wind waves','OCEAN');ocean.geometry_mode='DISPLACE';ocean.resolution=7;ocean.viewport_resolution=5;ocean.spatial_size=25;ocean.choppiness=.25;ocean.wind_velocity=4
for f in [1,3360]:
 ocean.time=f/24;ocean.keyframe_insert('time',frame=f)
for yr,frozen in [(0,False),(36,False),(36.46,True),(38.4,True),(39,False)]:
 f=int(np.searchsorted(cam[:,0],yr))+1
 ocean.wave_scale=0 if frozen else .057;ocean.keyframe_insert('wave_scale',frame=f)
 for key,value in [('Base Color',(.66,.81,.89,1) if frozen else (.038,.139,.163,1)),('Roughness',.58 if frozen else .26)]:
  sock=bs.inputs[key];sock.default_value=value;sock.keyframe_insert('default_value',frame=f)
# OpenVDB fire volume, one shared cache with event-specific offsets.
gas=collection('Mantaflow | fire events')
m=B.data.materials.new('Soot and flame');m.use_nodes=True
nt=m.node_tree;nt.nodes.clear()
vol=nt.nodes.new('ShaderNodeVolumePrincipled')
nt.links.new(vol.outputs[0],nt.nodes.new('ShaderNodeOutputMaterial').inputs['Volume'])
vol.inputs['Density'].default_value=5.1
vol.inputs['Color'].default_value=(.21,.17,.15,1)
vol.inputs['Emission Color'].default_value=(1,.19,.018,1)
a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='flame'
power=nt.nodes.new('ShaderNodeMath');power.operation='MULTIPLY';power.inputs[1].default_value=5.2
nt.links.new(a.outputs['Fac'],power.inputs[0]);nt.links.new(power.outputs[0],vol.inputs['Emission Strength'])
fire=D['Itree'];fire=fire[fire[:,13]==11]
for left,right,label,radius in [(5,6.5,'Londinium',2),(28,33.4,'Bridge',1.3),(33.4,36,'Great Fire',2.3),(51,54,'Docks',2.2)]:
 used=[]
 for row in sorted([row for row in fire if left<=row[9]<right],key=lambda row:row[9]):
  x,y,z=row[:3]
  if any(hypot(x-X,y-Y)<radius for X,Y in used):continue
  used.append((x,y));first=int(np.searchsorted(cam[:,0],row[9]))+1;last=int(np.searchsorted(cam[:,0],row[11]))
  if first>=last:continue
  volume=B.data.volumes.new(label);volume.filepath=str(root/'gas/data/fluid_data_0001.vdb')
  volume.is_sequence=True;volume.frame_start=first;volume.frame_duration=72;volume.sequence_mode='CLIP';volume.frame_duration=max(1,last-first+1);volume.frame_offset=0;volume.keyframe_insert('frame_offset',frame=first);volume.frame_offset=72-(last-first+1);volume.keyframe_insert('frame_offset',frame=last);volume.animation_data.action.fcurves[0].keyframe_points[0].interpolation='LINEAR';volume.materials.append(m)
  ob=obj(label,volume,gas);s=.82+.24*sin(3*x)**2
  ob.location=(x-2.55*s,y+bend(x)-2.55*s,z-.5*s)
  for fr,size in [(first-1,0),(first,s),(last,s),(last+1,0)]:
   ob.scale=(size,)*3;ob.keyframe_insert('scale',frame=fr)
  for fr,flag in [(first-1,True),(first,False),(last+1,True)]:
   ob.hide_render=flag;ob.keyframe_insert('hide_render',frame=fr)
 print(label,len(used))
for t,label in [(0,'Thames'),(14,'Roman'),(28,'Saxon'),(52,'Merchant'),(64,'Bridge fire'),(76,'Great Fire'),(84,'Brick'),(92,'Frost fair'),(121,'Blitz'),(138,'Modern')]:
 sc.timeline_markers.new(label,frame=t*24+1)
# Custom procedural stone, timber, plaster and brick surfaces
def relief(m):
 tree=m.node_tree;nodes=tree.nodes;link=tree.links.new;bs=nodes.get('Principled BSDF')
 pos=nodes.new('ShaderNodeNewGeometry').outputs['Position']
 noise=nodes.new('ShaderNodeTexNoise');link(pos,noise.inputs['Vector']);noise.inputs['Scale'].default_value=12;noise.inputs['Detail'].default_value=3
 color=bs.inputs['Base Color'].links[0].from_socket
 mix=nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.44
 link(noise.outputs['Fac'],mix.inputs[2]);link(color,mix.inputs[1]);link(mix.outputs[0],bs.inputs['Base Color'])
 bump=nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.31;bump.inputs['Distance'].default_value=.043
 link(noise.outputs['Fac'],bump.inputs['Height']);link(bump.outputs[0],bs.inputs['Normal'])
 link(noise.outputs['Fac'],bs.inputs['Roughness'])
relief(stone);relief(cloth)
# Project world-space storeys on vertical surfaces, keeping the masonry surround.
def cladding(m):
 nt=m.node_tree;new=nt.nodes.new;link=nt.links.new
 bs=nt.nodes.get('Principled BSDF');old=bs.inputs['Base Color'].links[0].from_socket
 typ=new('ShaderNodeAttribute');typ.attribute_type='INSTANCER';typ.attribute_name='finish'
 material=typ.outputs['Fac']
 geo=new('ShaderNodeNewGeometry')
 def split(socket):
  n=new('ShaderNodeSeparateXYZ');link(socket,n.inputs[0]);return n.outputs
 def math(op,*args):
  n=new('ShaderNodeMath');n.operation=op
  for j,x in enumerate(args):
   if isinstance(x,(int,float)):n.inputs[j].default_value=x
   else:link(x,n.inputs[j])
  return n.outputs[0]
 def mult(a,b):return math('MULTIPLY',a,b)
 def plus(a,b):return math('ADD',a,b)
 def paint(a,b,mask):
  n=new('ShaderNodeMixRGB');link(mask,n.inputs[0]);link(a,n.inputs[1])
  if isinstance(b,tuple):n.inputs[2].default_value=(*b,1)
  else:link(b,n.inputs[2])
  return n.outputs[0]
 x,y,z=split(geo.outputs['Position']);nx,ny,nz=split(geo.outputs['Normal'])
 flat=math('LESS_THAN',math('ABSOLUTE',nz),.23)
 front=math('GREATER_THAN',math('ABSOLUTE',ny),.58)
 h=plus(mult(front,x),mult(math('SUBTRACT',1,front),y))
 def tile(q,freq):
  return math('ABSOLUTE',math('SUBTRACT',math('FRACT',mult(q,freq)),.5))
 u=tile(h,1.92);v=tile(z,1.37)
 def rect(a,b):return mult(math('LESS_THAN',u,a),math('LESS_THAN',v,b))
 def typemask(q):return mult(flat,math('COMPARE',material,q,.05))
 brick=typemask(1);glass=typemask(2);ancient=typemask(9)
 jambs=mult(brick,rect(.288,.33));window=mult(brick,rect(.231,.286))
 color=paint(old,(.53,.39,.255),jambs)
 color=paint(color,(.037,.056,.069),window)
 bar=math('MAXIMUM',math('LESS_THAN',u,.015),math('LESS_THAN',v,.014))
 color=paint(color,(.34,.27,.21),mult(window,bar))
 color=paint(color,(.051,.036,.029),mult(ancient,rect(.22,.256)))
 panes=mult(math('LESS_THAN',tile(h,3.7),.46),math('LESS_THAN',tile(z,2.34),.426))
 color=paint(color,(.072,.15,.22),mult(glass,panes))
 link(color,bs.inputs['Base Color'])
cladding(stone)
# Extend the distant bank and add a band of woodland beyond the central settlements.
rng=np.random.default_rng(442)
woods=[]
for j in range(850):
 x=rng.uniform(-73,73);y=rng.uniform(32,78)*(-1 if j%3==0 else 1)
 w=rng.uniform(.76,2.78)
 woods.append([x,y,.02,w,w,w*1.47,.24,rng.uniform(.36,.56),.19,-3,1,3000,0,0,0,0])
cloud('tree',np.array(woods))


# Warm late sun and changing skies
sun=next(o for o in sc.objects if o.type=='LIGHT')
sun.data.angle=.135
for sec,power,tint,sky in [(0,3.2,(1,.84,.64),(.46,.54,.66)),(7,2.6,(1,.76,.51),(.32,.36,.41)),(12,3.8,(1,.9,.77),(.55,.63,.7)),(48,3.6,(1,.82,.62),(.51,.58,.64)),(60,1.4,(1,.62,.32),(.26,.26,.33)),(64,.83,(1,.48,.24),(.12,.12,.19)),(68,1.6,(1,.73,.55),(.28,.32,.38)),(72,.6,(1,.43,.21),(.12,.14,.23)),(78,.42,(1,.48,.29),(.12,.135,.2)),(81,3.4,(1,.85,.7),(.54,.58,.66)),(90,2.2,(.91,.96,1),(.7,.77,.92)),(102,2.2,(.98,.88,.79),(.6,.64,.71)),(117,3,(1,.85,.76),(.5,.6,.7)),(120,.27,(.62,.72,1),(.084,.102,.16)),(124,.47,(.72,.76,1),(.11,.13,.2)),(126,2.5,(1,.92,.8),(.45,.52,.59)),(140,3.6,(1,.87,.69),(.48,.58,.79))]:
 f=1+sec*24;sun.data.energy=power;sun.data.color=tint;sc.world.color=sky
 for ob,key in [(sun.data,'energy'),(sun.data,'color'),(sc.world,'color')]:ob.keyframe_insert(key,frame=f)
# Tilt and drop burnt roof members into rubble at the time the facade is lost
debris=collection('Falling timbers | illustrative')
timber=tris('Charred frame',D['Mbox']);timber.materials.append(coat)
def keypose(ob,fr,loc,angles,dims):
 ob.location=loc;ob.rotation_euler=angles;ob.scale=dims
 for path in ['location','rotation_euler','scale']:ob.keyframe_insert(path,frame=fr)
for v in D['Iroof']:
 x,y,z,w,d,h=v[:6];end=v[11]
 if not (33.7<end<=35.48 and y>0 and x<5 and x>-17 or end==32.8 and -3<y<0 or end==52.48):continue
 frame=int(np.searchsorted(cam[:,0],end))+1
 for j in range(5):
  ob=obj('Beam',timber,debris);ob.color=(.087,.041,.024,1)
  X=x+.17*(j-2);Y=y+bend(x)+.08*sin(j);sz=(.09,d*.82,.11);r=v[12]+j*.12
  keypose(ob,frame-1,(X,Y,z),(0,0,r),(0,0,0))
  for step in range(0,16,3):
   f=step/15
   keypose(ob,frame+step,(X+f*.36*sin(j),Y+f*.28*cos(j),z*(1-f*f)+.18*f*f),(f*pi*2,f*.17,r+f*cos(j)),sz)
  keypose(ob,frame+31,(X+.36*sin(j),Y+.28*cos(j),.17),(2*pi,0,r+cos(j)),sz)
  keypose(ob,frame+32,(X,Y,.17),(0,0,r),(0,0,0))
# Material accents on the river
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.render.engine='CYCLES';sc.cycles.samples=8;sc.cycles.use_denoising=True


sc.frame_set(1249)
for area in B.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_perspective='CAMERA'
  area.spaces.active.shading.color_type='RANDOM'
B.ops.wm.save_as_mainfile(filepath=str(root/'London.blend'),compress=True)
B.ops.file.make_paths_relative();B.ops.wm.save_as_mainfile(filepath=str(root/'London.blend'),compress=True)
print('saved',len(sc.objects),len(city.objects))

