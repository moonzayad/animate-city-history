from highrise import study,machine,city,structure,Mesh
import numpy as np
d=study(360)
assert sum(x['seconds'] for x in d['scenes'])==16
assert d['concept']
g=Mesh()
city(g)
structure(g,d)
a=np.asarray(g.rows)
assert np.isfinite(a).all() and len(a)%3==0
assert np.count_nonzero(a[:,8]==5)>0
assert not machine(0,d)
assert np.max(a[a[:,6]==0,2])<.02
assert len(np.unique(a[a[:,8]==0,6]))>500
for t in [1,2.1,4.1,6,9.2,12,14.5]:
 m=np.asarray(machine(t,d))
 assert 0<len(m)<=100000 and np.isfinite(m).all()
assert machine(15.2,d)!=machine(15.3,d)
from highrise import locator
from PIL import Image
plots=[]
city(Mesh(),plots)
assert len(plots)>200 and all(start>0 for x,y,w,start in plots)
def plan(t,x):
 return locator(Image.new('RGB',(360,640)),plots,t,(x,0,8),(0,0,0)).crop((255,38,338,121)).tobytes()
assert plan(0,15)!=plan(15,15)!=plan(15,-15)
assert machine(7,d)!=machine(7.1,d)
print('Site geometry, machine motion, staging and camera timing passed')

assert len(a[(a[:,6]==0)&(a[:,8]==6)])==20*36
