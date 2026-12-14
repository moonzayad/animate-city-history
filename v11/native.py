import bpy as b,sys,time
from pathlib import Path
s=b.context.scene
preset=sys.argv[-1] if '--' in sys.argv else 'standard'
pct,samples,stride={'draft':(30,1,6),'standard':(50,1,2),'cinema':(100,12,1)}[preset]
s.render.engine='CYCLES';s.cycles.samples=samples;s.cycles.max_bounces=0 if samples==1 else 3;s.cycles.use_denoising=True
s.render.use_persistent_data=True;s.render.resolution_percentage=pct
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=97
s.view_settings.exposure=.45
root=Path(__file__).parent/preset;root.mkdir(exist_ok=True)
s.render.use_file_extension=True
start=time.time()
for step in [24,12,6,stride]:
 for i in range(0,3360,step):
  if i%stride:continue
  dest=root/('%04d.jpg'%(i//stride))
  if dest.exists() and dest.stat().st_size>2048 and dest.read_bytes()[-2:]==b'\xff\xd9':continue
  s.frame_set(i+1);s.render.filepath=str(dest)
  b.ops.render.render(write_still=True)
  print('PROGRESS',i,len(list(root.glob('*.jpg'))),time.time()-start,flush=True)

