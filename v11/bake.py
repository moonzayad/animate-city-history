"""Blender 4.5 offline rig, cloth and mesh baker for the London renderer."""
import bpy,sys,os,numpy as np
from math import *
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from rig import add_demo
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.fps=24;sc.frame_end=48
bpy.ops.object.camera_add();sc.camera=bpy.context.object
def cube(n,l,d,m):
 bpy.ops.mesh.primitive_cube_add(size=1,location=l)
 ob=bpy.context.object;ob.dimensions=d;ob.name=n;return ob
add_demo(sc,cube('Floor',(0,0,-.11),(25,25,.22),'stone'),cube)
rig=next(o for o in sc.objects if o.type=='ARMATURE')
for o in list(sc.objects):
 if o!=rig and o!=sc.camera:bpy.data.objects.remove(o,do_unlink=True)
cache={}
def rgb(c):
 return [v/255 for v in bytes.fromhex(c)]
def mesh(name,verts,faces,colors):
 m=bpy.data.meshes.new(name);m.from_pydata(verts,[],faces);m.update()
 o=bpy.data.objects.new(name,m);sc.collection.objects.link(o)
 for c in dict.fromkeys(colors):
  mat=bpy.data.materials.get(c) or bpy.data.materials.new(c)
  mat.diffuse_color=(*rgb(c),1);o.data.materials.append(mat)
 ids={c:i for i,c in enumerate(dict.fromkeys(colors))}
 for p,c in zip(m.polygons,colors):p.material_index=ids[c]
 return o
def rings(n,levels,c,sides=10):
 verts=[];faces=[]
 for z,w,d,x in levels:
  for i in range(sides):
   a=2*pi*i/sides
   verts.append((x+w*cos(a),d*sin(a),z))
 for i in range(len(levels)-1):
  for j in range(sides):
   a=i*sides+j;b=i*sides+(j+1)%sides
   faces.append((a,b,b+sides,a+sides))
 faces.append(tuple(reversed(range(sides))));faces.append(tuple(range(len(verts)-sides,len(verts))))
 return mesh(n,verts,faces,[c]*len(faces))
def faces(o):
 m=o.data;m.calc_loop_triangles()
 indices=np.array([tuple(t.vertices) for t in m.loop_triangles])
 return np.array([tuple(v.co) for v in m.vertices])[indices],np.array([o.data.materials[t.material_index].diffuse_color[:3] for t in m.loop_triangles])
def pack(tris,colors):
 a=np.concatenate(tris);n=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);n/=np.maximum(1e-7,np.linalg.norm(n,axis=1,keepdims=True))
 return np.column_stack([a.reshape(-1,3),n.repeat(3,0),np.concatenate(colors).repeat(3,0)]).astype('f')
# Pose transforms are sampled from the Blender armature. Each costume has distinct silhouettes.
for j,style in enumerate(['roman','saxon','tudor','stuart','victorian','modern']):
 parts=[]
 def part(bone,n,levels,c,sides=8):
  ob=rings(style+' '+n,levels,c,sides)
  tri,col=faces(ob);parts.append((bone,tri,col))
  ob.location=(j*2,4,0);ob.hide_render=True
 skin='c78f66';wool='ff00ff'
 for sign in [-1,1]:
  for name,L,rad,col in [('Thigh',.45,.091,'604635'),('Shin',.45,.072,'ad8059' if j==0 else '3c3530'),('Sleeve',.294,.081,wool),('Cuff',.275,.066,skin if j==0 else wool),('Boot',.24,.065,'38251a')]:
   part(name+str(sign),name,[(-.02,rad,rad,0),(L*.55,rad*.96,rad,0),(L+.012,rad*.72,rad*.74,0)],col,6)
  part('Cuff'+str(sign),'hand',[(.25,.044,.05,0),(.32,.05,.045,0),(.37,.024,.02,0)],skin,6)
 skirt=[-.19,-.13,-.06,-.26,-.29,.025][j]
 part('Body','tunic',[(skirt,.237,.246,0),(.18,.137,.158,0),(.49,.151,.207,0),(.595,.13,.196,0),(.66,.095,.09,0)],wool)
 part('Body','belt',[(.148,.158,.183,0),(.21,.152,.18,0)],'493021')
 part('Body','head',[(.619,.068,.083,.018),(.693,.116,.102,.01),(.82,.119,.109,0),(.91,.079,.091,0)],skin)
 part('Body','nose',[(.731,.028,.034,.101),(.768,.033,.031,.121),(.809,.016,.012,.113)],skin,5)
 part('Body','hair',[(.817,.122,.114,0),(.913,.109,.111,-.012),(.958,.062,.078,-.017)],'472f21')
 if j in (1,2,3,4):part('Body','mantle',[(.515,.183,.268,0),(.664,.131,.15,0)],['','5d422f','e1cfab','e7dbbd','272630'][j])
 if j in (2,3,4):
  rad=[0,0,.159,.235,.186][j]
  part('Body','hat',[(.855,rad,rad,0),(.883,rad,rad,0),(.89,.124,.124,0),(1.005 if j!=4 else 1.108,.134,.132,0)],'312723')
 if j==1:part('Body','hood',[(.85,.137,.13,0),(.948,.116,.12,-.025),(1.02,.043,.045,-.067)],'79432a')
 # Hood trim, facial planes, cap band, edging, sleeves and doublet buttons
 for side in [-1,1]:
  part('Body','ear',[(.725,.035,.12,-.012),(.795,.036,.12,-.012)],skin,8)
  part('Body','brow',[(.799,.116,.089,0),(.812,.116,.091,0)],'503429',10)
 for height in [.25,.345,.44,.53]:
  part('Body','fastening',[(height,.014,.018,.156),(height+.025,.014,.018,.156)],'b69b60' if j<5 else '252424',6)
 part('Body','hem',[(skirt-.01,.239,.249,0),(skirt+.02,.238,.247,0)],['812511','825831','463224','382722','232125','273247'][j])
 if j==0:part('Body','wrap',[(.53,.175,.264,0),(.652,.125,.147,0)],'ae632f')
 if j==5:part('Body','collar',[(.566,.158,.192,0),(.664,.106,.127,0)],'e0e1de')
 result=[]
 for frame in range(1,25):
  sc.frame_set(frame)
  tris=[];colors=[]
  for bone,t,c in parts:
   p=rig.pose.bones[bone];a=np.array(p.head);b=np.array(p.tail)
   a[0]-=(-1.65+1.24*(frame-1)/24);b[0]-=(-1.65+1.24*(frame-1)/24)
   z=(b-a)/np.linalg.norm(b-a);x=np.cross([0,1,0],z);x/=np.linalg.norm(x)
   tri=(t@np.column_stack([x,np.cross(z,x),z]).T+a)
   tri[:,:,2]-=.02
   tris.append(tri);colors.append(c)
  result.append(pack(tris,colors))
 cache[style]=np.stack(result)
 for task in ['lift','carry']:
  frames=[]
  for i in range(24):
   sc.frame_set(1 if task=='lift' else i+1)
   t0=i/24;u=(1-cos(2*pi*t0))*.5 if task=='lift' else .46
   tris=[];colors=[]
   for bone,t,c in parts:
    p=rig.pose.bones[bone];a=np.array(p.head);b=np.array(p.tail)
    off=-1.65+1.24*(sc.frame_current-1)/24
    a[0]-=off;b[0]-=off
    if bone.startswith(('Cuff','Sleeve')):
     sign=-1 if '-' in bone else 1
     arm=np.array([.035,.21*sign,1.45])
     mid=arm+np.array([.135+.125*u,0,-.26+.16*u])
     hand=mid+np.array([.23,.0,-.14+.28*u])
     a,b=(arm,mid) if bone.startswith('Sleeve') else (mid,hand)
    z=b-a;z=z/np.linalg.norm(z);x=np.cross([0,1,0],z);x/=np.linalg.norm(x)
    tri=t@np.column_stack([x,np.cross(z,x),z]).T+a;tri[:,:,2]-=.02
    tris.append(tri);colors.append(c)
   def block(center,size,col):
    v=np.array([[x,y,z] for x in [-.5,.5] for y in [-.5,.5] for z in [-.5,.5]])*size+center
    faces0=[]
    for a1,b1,c1,d1 in [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]:
     faces0.extend([[a1,b1,c1],[a1,c1,d1]])
    tris.append(v[faces0]);colors.append(np.tile(np.array(col),(12,1)))
   z0=1.03+.44*u
   for dz in [0,.089,.178]:block([.437,0,z0+dz],[.27,.39,.084],[.61,.34,.16])
   for dy in [-.133,.133]:block([.437,dy,z0+.089],[.277,.034,.275],[.29,.18,.105])
   frames.append(pack(tris,colors))
  cache[task+style]=np.stack(frames)
print('Rig baked',flush=True)
# Cloth panel restrained at the yard, animated with wind.
verts=[(.03*sin(i*pi/10),j*.155-.775,2.54-.135*i) for i in range(11) for j in range(11)]
quads=[(a,a+1,a+12,a+11) for i in range(10) for j in range(10) for a in [11*i+j]]
sail=mesh('Pinned sail',verts,quads,['dfc697']*100)
pin=sail.vertex_groups.new(name='Yard');pin.add(list(range(11))+[110,120],1,'REPLACE')
mod=sail.modifiers.new('Wind cloth','CLOTH');mod.settings.vertex_group_mass='Yard';mod.settings.quality=5
bpy.ops.object.effector_add(type='WIND',location=(-3,0,1.7),rotation=(0,pi/2,0))
bpy.context.object.field.strength=280;bpy.context.object.field.noise=1.8
panels=[]
for i in range(1,49):
 sc.frame_set(i);dg=bpy.context.evaluated_depsgraph_get()
 v,c=faces(sail.evaluated_get(dg));panels.append(pack([v],[c]))
assert np.max(abs(panels[-1][:,0]-panels[0][:,0]))>.002
cache['canvas']=np.stack(panels[12:36]+panels[35:11:-1])
print('cloth travel',max(abs(panels[-1][:,0])),flush=True)
for idx,name in enumerate(['barge','cog','wherry','steamer']):
 verts=[];quads=[];cols=[]
 for i in range(25):
  f=(i-12)/12
  w=max(.036,(1-abs(f)**(4 if idx==0 else 2))**.69)*[.6,.63,.4,.54][idx]
  h=[.32,.54,.27,.53][idx]+abs(f)**4*[.08,.37,.13,.08][idx]
  for y,z in [(-.68,0),(-1,.65),(-.93,1),(.93,1),(1,.65),(.68,0)]:
   verts.append((f*2,w*y,h*z))
  if i:
   for j in range(5):
    a=(i-1)*6+j;quads.append((a,a+6,a+7,a+1));cols.append(('392920','a47946','91613c','ab793c','402619')[j] if idx!=3 else ('202128','972e20','936941','972e20','202128')[j])
 hull=mesh(name,verts,quads,cols);hull.location=(idx*5,8,0)
 cache[name]=np.stack([pack(*[[a] for a in faces(hull)])])
np.savez_compressed(root/'baked.npz',**cache)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'library.blend'))


