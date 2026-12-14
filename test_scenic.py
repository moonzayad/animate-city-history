from pathlib import Path
from tempfile import TemporaryDirectory
import wave
import numpy as np
from produce import validate,read
from scenic import geometry
from soundscape import mix

d=read(Path(__file__).resolve().parent/'examples'/'pond.json')
validate(d)
assert sum(s['seconds'] for s in d['scenes'])==12
g=geometry(d)
a=np.asarray(g.rows,dtype=np.float32)
assert len(a)%3==0 and a.shape[1]==9 and np.isfinite(a).all()
assert (a[:,6]<a[:,7]).all()
assert {1,2,3,4}.issubset(set(a[:,8]))
assert len(set(a[:,6]))>20
assert (a[:,6]>4).any()
with TemporaryDirectory() as path:
 p=Path(path)
 with wave.open(str(p/'mix.wav'),'wb') as w:
  w.setparams((1,2,48000,0,'NONE','NONE'))
  w.writeframes(bytes(48000*2*12))
 mix(p,d)
 with wave.open(str(p/'mix.wav'),'rb') as w:
  assert w.getnframes()==576000
  y=np.frombuffer(w.readframes(576000),'<i2')
  assert 0<np.max(abs(y))<32767
print(len(a)//3,'triangles, staged timing and ambience passed')
