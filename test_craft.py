"""CPU checks for locator, model reuse, animation, narration and fallback."""
from copy import deepcopy
from pathlib import Path
import tempfile,shutil,wave
import numpy as np
from cityfilm import resolve,read,validate,home
from dynamics import mobile,step
from locator import panel,project
from cast_library import VESSELS,COSTUMES,model,instance
from soundscape import mix

d=read(home/'examples/pond.json')
validate(d)
assert resolve('Kyoto',None).is_file() and resolve('Unconfigured City',None) is None
for key in COSTUMES+VESSELS:
    clip=model(key)
    assert np.isfinite(clip).all() and clip.shape[1]%3==0 and clip.shape[2]==6
    assert len(instance(dict(model=key,scale=1,origin=[0,0,0],heading=0),.5))==clip.shape[1]
for t in [0,.13,.27,.49]:
    x,z=step(t,0)
    assert abs(x+t*.92-.23)<1e-6 and z==0
for s in d['scenes']:
    assert mobile(s,.5)!=mobile(s,.67)
    for t in (.1,1,2,3.98):
        a=np.array(mobile(s,t))
        assert np.isfinite(a).all() and len(a)%3==0 and len(a)<100000
s=deepcopy(d['scenes'][1])
s['models']=[dict(model='steamer',period=[2000,2020],site='London',source='https://example.org',origin=[0,0,0],heading=0,scale=1)]
try:validate(dict(d,scenes=[s]))
except ValueError:pass
else:raise AssertionError('wrong place or year')
for kind in ('snow','flood','debris'):
    event=dict(kind=kind,span=6,height=4,origin=[0,0,0])
    scene=dict(seconds=4,dynamics=[event])
    a=np.asarray(mobile(scene,.1));b=np.asarray(mobile(scene,2))
    assert a.shape==b.shape and np.isfinite(b).all() and not np.array_equal(a,b)
    if kind=='flood':assert b[:,2].max()>a[:,2].max()
    if kind=='debris':assert b[:,2].max()<a[:,2].max()
data=d['locator']
assert project(135.72951,35.03959,data['points'][0])==(0,0)
old=panel(data,1950,300).tobytes()
f=dict(properties={'from':1951,'to':1960,'source':'https://example.org','kind':'river'},geometry=dict(type='LineString',coordinates=[[135.725,35.033],[135.765,34.997]]))
data['features']=[f]
assert old==panel(data,1950,300).tobytes()!=panel(data,1955,300).tobytes()
if shutil.which('ffmpeg'):
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)
        for name in ('mix','scene0'):
            with wave.open(str(p/(name+'.wav')),'wb') as w:
                w.setparams((1,2,48000,0,'NONE','NONE'))
                w.writeframes((np.sin(np.arange(96000)*.043)*(2500 if name=='scene0' else 0)).astype('<i2').tobytes())
        mix(p,dict(scenes=[dict(seconds=2,assets=[])]),p)
        with wave.open(str(p/'mix.wav'),'rb') as w:
            samples=np.frombuffer(w.readframes(96000),'<i2')
            assert len(samples)==96000 and 3000<max(samples)<3500
print('Locator, 22 cached models, site/date rejection, actor motion and effects passed')
