from pathlib import Path
exec((Path(__file__).parent/'city.py').read_text(encoding='utf-8-sig').split('def cloud(')[0])
def put(k,mesh,xyz,desc):
 o=obj(k,mesh,city);o.location=xyz;o.asset_mark();o.asset_data.description=desc
 return o
def assemble(k,items,xyz):
 verts=[];colors=[]
 for key,v in items:
  x,y,z,w,d,h,r,g,b,t,s,end,a,mat,dx,dy=v
  if key.startswith('@'):
   data=A[key[1:].split(':')[0]][0];local=data[:,:3];rgb=data[:,6:9]
  else:
   local=D['M'+key][:,:3];rgb=np.tile([r,g,b],(len(local),1))
  rot=np.array([[cos(a),sin(a),0],[-sin(a),cos(a),0],[0,0,1]])
  verts.append((local*[w,d,h])@rot+[x,y,z]);colors.append(rgb)
 pts=np.concatenate(verts);rgb=np.concatenate(colors)
 pts-=[*np.mean([pts[:,:2].min(0),pts[:,:2].max(0)],0),pts[:,2].min()]
 m=tris(k,pts);attr(m,'paint',np.c_[rgb**2,np.ones(len(pts))],'FLOAT_COLOR');m.materials.append(cloth)
 put(k,m,xyz,'Illustrative model from the London timeline. Proportions are schematic.')
 print(k,len(items))
for j,(t,k) in enumerate(zip([10.7,26.45,49.4,73.5,108.5],['Roman courtyard frontage','Saxon hall','Timber merchant house','Brick townhouse','Glass office'])):
 age=200+t+5.92
 assemble(k,[(name[1:],v) for name in D if name.startswith('I') for v in D[name] if 199<v[9]<=age<v[11]],(6*j,5,0))
for j,key in enumerate(['barge','cog','wherry','steamer']):
 ref=D['I@'+key][0];s=ref[3];items=[]
 for name in D:
  if not name.startswith('I'):continue
  for v in D[name]:
   if name.startswith('I@lift') or v[5]==.012:continue
   if v[13] not in [41,42,43] or v[9]!=ref[9] or v[14]!=ref[14]:continue
   row=v.copy();row[:3]=(v[:3]-ref[:3])/s;row[3:6]/=s
   items.append((name[1:],row))
 assemble(key,items,(6*j,0,0))
for j,key in enumerate([action+k for action in ['','lift','carry'] for k in ['roman','saxon','tudor','stuart','victorian','modern']]):
 data=A[key][0];m=tris(key,data);rgb=data[:,6:9].copy();rgb[np.all(rgb==[1,0,1],axis=1)]=[.54,.21,.12]
 attr(m,'paint',np.c_[rgb**2,np.ones(len(data))],'FLOAT_COLOR');m.materials.append(cloth)
 o=put(key,m,(3*(j%6),-3-2*(j//6),0),'Costume study with a looping action. For medium and wide shots.')
 o.shape_key_add(name='Basis');keys=m.shape_keys;keys.use_relative=False
 for i,frm in enumerate(list(A[key][1:])+[data]):
  sk=o.shape_key_add(name=str(i+1),from_mix=False);sk.data.foreach_set('co',np.ascontiguousarray(frm[:,:3]).ravel())
 keys.driver_add('eval_time').driver.expression='((frame-1)%24)*10'
for area in B.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_location=(11,1,1);area.spaces.active.region_3d.view_distance=32
  area.spaces.active.shading.color_type='RANDOM'
assert len(city.objects)==27
B.ops.wm.save_as_mainfile(filepath=str(root/'Assets.blend'),compress=True)
