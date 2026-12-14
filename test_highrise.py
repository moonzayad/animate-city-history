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
assert not machine(15.2,d)
assert machine(7,d)!=machine(7.1,d)
print('Site geometry, machine motion, staging and camera timing passed')
