"""Procedural scenery in local model coordinates, never survey data."""
import random,math
from math import sin,cos,pi
from functools import lru_cache
import numpy as np
@lru_cache(None)
def rgb(h):return tuple(i/255 for i in bytes.fromhex(h))
class Mesh:
 def __init__(self):self.rows=[];self.span=(0,1e5);self.r=random.Random(72)
 def poly(self,pts,h,k=0):
  attr=(*rgb(h),*self.span,k)
  a=[(*p,*attr) for p in pts]
  for i in range(2,len(a)):self.rows.extend([a[0],a[i-1],a[i]])
 def box(self,x,y,z,w,d,h,c,k=0):
  a=[(x+u*w*.5,y+v*d*.5,z+t*h) for t in [0,1] for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  for ids in [(0,1,2,3),(4,5,6,7),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]:self.poly([a[i] for i in ids],c,k)
 def blob(self,x,y,z,w,d,h,c,k=0,n=6):
  pts=[]
  for j in range(n):
   a=2*pi*j/n;r=self.r.uniform(.73,1.19)
   pts.append((x+cos(a)*w*r,y+sin(a)*d*r,z+self.r.uniform(-.36,.36)*h))
  for i,p in enumerate(pts):
   for sign in [-1,1]:self.poly([p,pts[i-1],(x+.1*w,y,z+h*sign)],c,k)
 def pine(self,x,y,z,h,fall=False,near=True):
  r=self.r
  self.box(x,y,z,h*.044,h*.049,h*.84,'49372a',4)
  palette=r.choice([['324a38','4a6343','536f43','657740'],['203d36','354f40','436045','506b42'],['664320','904320','ac5425','cc7829'] if fall else ['394c31','586630','72823a','929647']])
  for j in range(15 if near else 5):
   u=j/(15 if near else 5);a=j*2.4;rad=h*(.22-.14*u)
   dx=rad*cos(a);dy=rad*sin(a);Z=z+h*(.43+.51*u)
   if near:
    self.poly([(x,y,Z-.21*h),(x+dx,y+dy,Z),(x+.038*h,y,Z-.17*h)],'4c3827')
   self.blob(x+dx,y+dy,Z,rad*1.16,rad,rad*.59,palette[int(u*3.95)],3,7)
   if near or (j%2==0 and abs(x)<28 and y<25):
    for _ in range(10 if near else 5):
     self.blob(x+dx+rad*r.uniform(-1,1),y+dy+rad*r.uniform(-.9,.9),Z+rad*r.uniform(-.26,.61),rad*.36,rad*.36,rad*.3,r.choice(palette),3,5)
 def garden(self):
  r=self.r
  self.box(0,0,-.06,215,215,.06,'346655',1)
  def h(x,y):
   return .34+max(0,y-6)*(.31+.17*sin(.17*x+.12*y)+.11*cos(y*.26))+.09*sin(2*x+y)+.11*cos(y)
  edge=shoreline
  for j in range(56):
   for i in range(100):
    x=(i-50)*1.35
    def pt(a,b):
     X=x+a*1.35;Y=edge(X)+(j+b)*1.35
     return X,Y,h(X,Y)
    self.poly([pt(0,0),pt(1,0),pt(1,1),pt(0,1)],r.choice(['566333','616335','636837','666e43']))
  for i in range(330):
   x=r.uniform(-29,29);y=edge(x);s=r.uniform(.16,.66)
   self.blob(x,y,.14,s,s,s*.88,r.choice(['726d5e','545749','817c70','46483b']))
   if abs(x)>4:self.blob(x,y+.23,.5,s,s,.32,'657238',3)
  for i in range(450):
   x=r.uniform(-48,48);y=r.uniform(8,56);self.pine(x,y,h(x,y)-.3,r.uniform(4,11),i%12==0,False)
  for i in range(54):
   x=r.choice([-1,1])*r.uniform(5.6,20);y=r.uniform(-3,12)
   self.pine(x,y,h(x,y)-.3,r.uniform(2.6,8.3),i%6==0)
  for i in range(100):
   x=r.uniform(-13,13);y=r.uniform(3.7,8)
   self.blob(x,y,.54,1,1,r.uniform(.5,1.65),'5e7333',3)
  for x,y in [(-6,-8),(8,-11),(-11,-14)]:
   self.blob(x,y,-.13,2.4,1.6,.74,'534c3c');self.blob(x,y,.31,1.7,1.3,.41,'6a7936',3)
   self.pine(x,y,.48,2.6)
 def building(self,b,t0,t1,base=.45):
  x,y,w,d,h=b['rect'];n=b.get('floors',1);H=h/n
  colors={'stone':'aea48b','plaster':'eadbc2','brick':'a9553a','timber':'694330','gold':'efb845','glass':'74959c','tile':'925843','slate':'3c3733','iron':'3f4347'}
  B=self.box
  def settime(u):self.span=(t0+(t1-t0)*(.04+.84*u) if b.get('construct') else t0,t1)
  settime(0)
  B(x,y,base-.23,w*1.12,d*1.12,.22,'827466')
  for j in range(n):
   W=w*b.get('taper',1)**j;D=d*b.get('taper',1)**j;z=base+H*j
   m=b.get('upper',b['material']) if j else b['material'];gold=m=='gold'
   trim='efb842' if gold else '68402a';k=2 if gold else 4
   settime(j/n)
   B(x,y,z,W*1.18,D*1.18,.13,'572f1c',4)
   for l in range(17):B(x,y+D*(l-8)*.068,z+.13,W*1.16,D*.066,.032,'936540',4)
   for ix in range(5):
    for iy in range(5):
     if ix in (0,4) or iy in (0,4):
      settime((j+.08+.16*(ix+iy)/8)/n)
      B(x+(ix-2)*W*.212,y+(iy-2)*D*.212,z+.15,.102,.102,H-.19,trim,k)
   settime((j+.32)/n)
   B(x,y,z+.17,W*.822,D*.822,H-.23,colors.get(m,'b79875'),k)
   for axis in [0,1]:
    def plank(u,v,a,du,dv,dh,c,g=0):
     B(x+(v if axis else u),y+(u if axis else v),z+a,dv if axis else du,du if axis else dv,dh,c,g)
    U,V=(D,W) if axis else (W,D)
    for sign in (-1,1):
     for l in range(4):
      settime((j+.35+l*.057)/n)
      u=(l-1.5)*U*.212
      plank(u,sign*.415*V,H*.25,U*.143,.035,H*.51,'30241c')
      for q in range(-4,5):
       plank(u+q*U*.015,sign*(.415*V+.026),H*.25,.017,.022,H*.51,trim,k)
      for q in [0,1,2]:plank(u,sign*(.415*V+.037),H*(.25+.25*q),U*.145,.022,.029,trim,k)
     settime((j+.6)/n)
     for a in [.21,.32,.51,H-.22,H-.1]:
      plank(0,sign*(.55 if a<.6 else .44)*V,a,U*1.12,.048,.051,trim,k)
     for q in range(17):plank(U*.068*(q-8),sign*.55*V,.15,.043,.043,.42,trim,k)
   settime((j+.76)/n)
   B(x,y,z+H-.24,W*1.25,D*1.25,.14,'34221b')
   if b.get('roof','flat')!='flat' and (j==n-1 or b.get('tiers')):
    c=colors.get(b.get('cover'),'494039')
    for face in range(4):
     def pt(u,v):
      a=.67*(1-v)+.22*v;b1=.67*(1-v)
      if j<n-1:a=b1=.67*(1-v)+.335*v
      X,Y=[(u*a,-b1),(a,u*b1),(-u*a,b1),(-a,-u*b1)][face]
      return (x+W*X,y+D*Y,z+H+(.0 if j==n-1 else .025)+H*((.16*v+.31*v*v if j==n-1 else .063*v-.12)+.065*abs(u)**5*(1-v)))
     for l in range(28):
      u=l/14-1;U=u+1/14
      for q in range(6):
       v=q/6;V=(q+1)/6
       settime((j+.76+.17*v)/n)
       self.poly([pt(u,v),pt(U,v),pt(U,V),pt(u,V)],c if q else '5b5042',4)
       a=pt(u,v);a1=pt(u,V)
       self.poly([a,a1,(a1[0]+.017,a1[1],a1[2]+.024),(a[0]+.017,a[1],a[2]+.024)],'877a62')
    if j==n-1:B(x,y,z+H*1.47,W*.51,.14,.12,'383533')
  if b.get('upper')=='gold':
   self.blob(x,y,base+h+.47*H+.25,.1,.09,.22,'ffc84e',2)
   for s in (-1,1):self.poly([(x,y,base+h+.47*H+.25),(x+s*.35,y,base+h+.47*H+.53),(x+s*.18,y,base+h+.47*H+.23)],'ffc84e',2)

def shoreline(x):return -3.45-.72*sin(.91*x)-1.7*sin(.29*x)**2
