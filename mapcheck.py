"""Report independent holdout error for a measured map. No cartographic data is downloaded."""
import json, math,sys
from pathlib import Path
def check(data):
 pts=data['anchors']
 if len({p['name'] for p in pts})!=len(pts):raise ValueError('duplicate control')
 if not data['plan'].startswith("https://") or not data['units'].strip():raise ValueError("source and units required")
 if not data['valid_from']<=data['scene_year']<=data['valid_to']:raise ValueError('wrong period')
 train=[p for p in pts if p['role']=='fit']
 test=[p for p in pts if p['role']=='holdout']
 if len(train)<3 or len(test)<2:raise ValueError('three controls and two independent holdouts required')
 def z(p,key):
  x,y=p[key]
  if not (math.isfinite(x) and math.isfinite(y)):raise ValueError('non-finite coordinate')
  return complex(x,-y if key=='pixel' else y)
 x=[z(p,'pixel') for p in train];y=[z(p,'world') for p in train]
 if len(set(z(p,'pixel') for p in pts))!=len(pts):raise ValueError('duplicate pixel')
 if len(set(z(p,'world') for p in pts))!=len(pts):raise ValueError('duplicate world position')
 x0=sum(x)/len(x);y0=sum(y)/len(y)
 if not any(abs(((p-x[0])*(x[1]-x[0]).conjugate()).imag)>1e-8 for p in x):raise ValueError('collinear controls')
 scale=sum((v-y0)*(u-x0).conjugate() for u,v in zip(x,y))/sum(abs(u-x0)**2 for u in x)
 if abs(scale)<1e-12:raise ValueError('degenerate scale')
 delta=y0-scale*x0
 residual={p['name']:abs(scale*z(p,'pixel')+delta-z(p,'world')) for p in pts}
 rms=math.sqrt(sum(residual[p['name']]**2 for p in test)/len(test))
 return dict(scale=abs(scale),angle_deg=math.degrees(math.atan2(scale.imag,scale.real)),translation=[delta.real,delta.imag],units=data['units'],errors=residual,holdout_rms=rms,within_tolerance=all(residual[p['name']]<=data['tolerance'] for p in test),warning='A low error does not establish historical authenticity.')
if __name__=='__main__':
 result=check(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig')))
 print(json.dumps(result,indent=2))
 sys.exit(0 if result['within_tolerance'] else 1)

