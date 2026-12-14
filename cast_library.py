"""Reuse bundled London meshes only with explicit place and time evidence."""
from pathlib import Path
from functools import lru_cache
import numpy as np
import math
BASE=Path(__file__).resolve().parent/'v11'
VESSELS=('cog','barge','wherry','steamer')
COSTUMES=tuple(prefix+name for prefix in ('','lift','carry') for name in ('roman','saxon','tudor','stuart','victorian','modern'))

@lru_cache(24)
def model(key):
    if key not in VESSELS+COSTUMES:raise ValueError('unknown library model')
    with np.load(BASE/'baked.npz',allow_pickle=False) as bake:
        if key in COSTUMES:
            data=bake[key][:,:,[0,1,2,6,7,8]].copy()
            rgb=data[:,:,3:]
            rgb[(rgb==[1,0,1]).all(axis=-1)]=[.4,.23,.14]
            return data
        with np.load(BASE/'scene.npz',allow_pickle=False) as src:
            ref=src['I@'+key][0]; parts=[]
            for tag in ('I@'+key,'I@canvas','Ibox'):
                for row in src[tag]:
                    if row[13] not in (41,42,43) or row[9]!=ref[9] or row[14]!=ref[14]:continue
                    if tag.startswith('I@'):
                        mesh=bake[tag[2:]][0];rgb=mesh[:,6:9]
                    else:
                        mesh=src['Mbox'];rgb=np.tile(row[6:9],(len(mesh),1))
                    xyz=(mesh[:,:3]*row[3:6]+row[:3]-ref[:3])/ref[3]
                    parts.append(np.column_stack([xyz,rgb]))
            return np.concatenate(parts)[None,:,:]

def instance(a,t):
    clip=model(a['model'])
    phase=t*a.get('pace',1)*len(clip)
    j=int(phase)%len(clip)
    mesh=(1-phase%1)*clip[j]+(phase%1)*clip[(j+1)%len(clip)]
    theta=math.radians(a['heading']);c=math.cos(theta);s=math.sin(theta)
    shift=np.array(a['origin'])+t*a.get('speed',0)*np.array([c,s,0])
    xyz=(mesh[:,:3]*a['scale'])@np.array([[c,s,0],[-s,c,0],[0,0,1]])+shift
    return np.column_stack((xyz,mesh[:,3:],np.tile([0,1e5,0],(len(mesh),1)))).tolist()

def validate_visuals(scene):
    from history import require
    require(len(scene.get('crew',[]))<=12 and len(scene.get('models',[]))<=12 and len(scene.get('dynamics',[]))<=3,'scene motion budget')
    require(len(scene.get('light',[0,0]))==2 and all(0<=v<=1 for v in [*scene.get('light',[]),scene.get('mist',0)]),'lighting range')
    for field in ('crew','models','dynamics'):
        for a in scene.get(field,[]):
            require(len(a['origin'])==3 and all(math.isfinite(x) for x in a['origin']),'bad origin')
            if field=='dynamics':
                require(a['kind'] in ('debris','flood','snow') and 0<a['span']<=500,'invalid effect')
                if a['kind']!='snow':require(0<a['height']<=100,'event height')
                continue
            require(0<a['scale']<=50 and math.isfinite(a['heading']) and 0<a.get('pace',1)<=5 and math.isfinite(a.get('speed',0)),'motion range')
            if field=='crew':
                require(a['action'] in ('work','walk') and len(bytes.fromhex(a['coat']))==3 and 0<=a.get('start',0)<scene['seconds'],'bad actor')
            else:
                require(a['model'] in VESSELS+COSTUMES and a['site']==scene['site'] and a['source'].startswith('https://') and a['period'][0]<=scene['year']<=a['period'][1],'unsupported model, site or year')
                if a['model'] in VESSELS:
                    require(any(b['kind']=='water' for b in scene['assets']),'vessel needs a water surface')
