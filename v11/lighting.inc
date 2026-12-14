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

