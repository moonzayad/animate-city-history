import copy,json
from pathlib import Path
from research import parse_response
from produce import validate
from history import read
d=read(Path(__file__).parent/'examples'/'kyoto.json')
validate(d)
def fixture(x):
 return {'output':[{'type':'web_search_call','action':{'sources':[{'url':d['scenes'][0]['source']}]}},{'type':'message','content':[{'type':'output_text','text':json.dumps(x)}]}]}
assert parse_response(fixture(d))==d
for k,v in [('source','https://example.invalid'),('year',0),('from',[0,90,2]),('assets',[])]:
 x=copy.deepcopy(d);x['scenes'][1][k]=v
 try:validate(parse_response(fixture(x)))
 except ValueError:pass
 else:raise AssertionError(k)
print('Pack, citation, year, camera and asset tests passed')

from siteplan import site_plan
assert site_plan({'assets':[]},120) is None
plan={'assets':[{'kind':'road','rect':[5,1,4,1,.1]}]}
img=site_plan(plan,120)
assert img.size==(120,120) and img.mode=='RGBA'
plan['assets'][0]['kind']='water'
assert site_plan(plan,120).tobytes()!=img.tobytes()
assert site_plan(plan,120,True).tobytes()!=site_plan(plan,120).tobytes()
