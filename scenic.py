from scenery import Mesh
from pathlib import Path
import math,numpy as np
def geometry(d):
 g=Mesh();start=0
 if d.get('landscape')=='pond':g.garden()
 else:g.box(0,0,-.3,180,180,.3,'878753')
 for s in d['scenes']:
  end=start+s['seconds']
  if s.get('crew') and d.get('landscape')=='pond':
   g.span=(start,end)
   for i in range(44):g.box((i-21.5)*.13,-3.04,.295,.126,.49,.24,'826444',4)
  for b in s['assets']:
   g.span=(start,end)
   k=b['kind'];x,y,w,h,z=b['rect']
   if k=='building':g.building(b,start,end,.6 if d.get('landscape')=='pond' else .25)
   elif k=='tree':g.pine(x,y,0,z)
   elif k=='water':g.box(x,y,-.03,w,h,.04,'456763',1)
   elif k=='road':g.box(x,y,0,w,h,z,'b79f79')
   elif k=='rubble':
    for i in range(116):
     g.blob(x+g.r.uniform(-.5,.5)*w,y+g.r.uniform(-.5,.5)*h,.46,.34,.22,g.r.uniform(.08,.45),g.r.choice(['433730','392e26','524943']))
   else:raise ValueError('Use Blender for '+k)
  start=end
 return g
def frames(d,indices):
 import scenic_gl as gl
 from dynamics import mobile
 g=geometry(d);print('triangles',len(g.rows)//3,flush=True)
 gl.init(g.rows,d['width']);del g
 for n in indices:
  t=n/24;u=t
  for s in d['scenes']:
   if u<s['seconds']:break
   u-=s['seconds']
  a,e,r=[(x+(y-x)*u/s['seconds'])*(math.pi/180 if i<2 else 1) for i,(x,y) in enumerate(zip(s['from'],s['to']))]
  at=np.array(s.get('focus',[0,0,1]),float)
  eye=at+r*np.array([math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)])
  effect=s.get('effect')
  lighting=s.get('light',[0,0])
  warmth=lighting[0]+(lighting[1]-lighting[0])*u/s['seconds']
  yield gl.frame(t,eye,at,1-u/s['seconds'] if effect=='embers' else 0, u/s['seconds'] if effect=='regild' else 0,mobile=mobile(s,u) or None,warmth=warmth,mist=s.get('mist',0))
