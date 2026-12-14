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

