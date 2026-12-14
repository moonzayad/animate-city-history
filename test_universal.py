from universal import *
from copy import deepcopy
for kind,name in zip(profiles,['Berlin','Japan','Indus Valley','Roman Empire','Eilean Donan']):
 d=plan(kind,name,62)
 d['sources']['test']=dict(url='https://example.org',locator='synthetic',supports='test only',reviewer='fixture',**{'from':2000,'to':2010})
 for i,s in enumerate(d['shots']):
  s.update(year=2000+i,anchor='river',site='A' if i<5 or kind in ['landmark','city'] else 'B',change='fixture',sound='water',narration='test',features=[dict(kind='water',label='test',points=[[0,0],[50+i,1]],certainty='illustrative')],evidence=['test'],map_source='test')
 assert check(layout(d))==1488
 for field,value in [('year',1999),('evidence',[]),('anchor','')]:
  bad=deepcopy(d);bad['shots'][2][field]=value
  try:check(bad)
  except ValueError:pass
  else:raise AssertionError(field)
 print(kind,'passed')
