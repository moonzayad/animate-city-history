"""Preflight for native footage and the chronological cue sheet."""
from pathlib import Path
import json,sys,subprocess,ast,shutil
from fractions import Fraction
def need(flag,text):
 if not flag:raise ValueError(text)
def validate(cues,cam,meshes,actions):
 import numpy as np
 need(cam.shape==(3360,9) and np.isfinite(cam).all(),'bad camera buffer')
 need(np.all(np.diff(cam[:,0])>=0),'timeline runs backwards')
 need(np.linalg.norm(cam[:,2:5]-cam[:,5:8],axis=1).min()>8,'camera too close')
 need(cues[0][0]==0 and cues[-1][0]<140 and all(a[0]<b[0] for a,b in zip(cues,cues[1:])),'cue order')
 for _,year,title in cues:
  need(year and title and len(title.split('|'))<=2,'missing or overflowing caption')
 for k,v in meshes.items():
  if not k.startswith('I'):continue
  need(v.shape[1]==16 and np.isfinite(v).all(),k)
  if k.startswith('I@'):need(k[2:].split(':')[0] in actions,'missing actor cache')
 for k,arr in actions.items():
  need(np.isfinite(arr).all(),k)
  if k=='canvas':need(len(arr)==48 and np.ptp(arr[:,:,0])>.02,'cloth not moving')
  if k in ('roman','saxon','tudor','stuart','victorian','modern'):
   need(len(arr)==24 and np.min(arr[:,:,2])>-.08 and np.max(arr[:,:,2])<2.3,'rig bounds')
   need(np.max(np.abs(arr[0,:,:3]-arr[12,:,:3]))>.12,'static gait')
   for action in ('lift','carry'):need(action+k in actions,'missing work cycle')
 print('PASS | camera, cached models, gait, work cycles and cues')
def audit():
 import numpy as np
 r=Path(__file__).parent
 cues=ast.literal_eval(next(n.value for n in ast.parse((r/'edit.py').read_text(encoding='utf-8-sig')).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='CUES'))
 with np.load(r/'scene.npz') as scene,np.load(r/'baked.npz') as actions:validate(cues,scene['cam'],dict(scene),dict(actions))
def video(p):
 info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))['streams']
 need(len(info)==2 and [s['codec_name'] for s in info]==['h264','aac'],'expected H264/AAC')
 v,a=info
 need(v['width']*16==v['height']*9 and v['pix_fmt']=='yuv420p','format')
 need(abs(float(v['duration'])-140)<.05 and abs(float(a['duration'])-140)<.07,'timeline drift')
 need(int(v['nb_frames'])==140*Fraction(v['avg_frame_rate']),'missing frames')
 subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True)
 print(p,v['width'],v['height'],v['nb_frames'],v['avg_frame_rate'],'Full decode OK')
if __name__=='__main__':
 if len(sys.argv)==1:audit()
 else:
  for p in sys.argv[1:]:video(p)

