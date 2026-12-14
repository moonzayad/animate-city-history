"""Generate interpolated in-between frames before adding crisp titles."""
from pathlib import Path
import subprocess as sp,os
from edit import encode
root=Path(__file__).parent.resolve()
os.chdir(root)
def interpolate(source,dest,n):
 dest.mkdir(exist_ok=True)
 ff=['ffmpeg','-loglevel','error','-y','-framerate','12','-start_number','0','-i',str(source/'%04d.jpg'),'-vf','tpad=stop_mode=clone:stop=3,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:mb_size=16:search_param=16','-frames:v',str(2*n),'-q:v','2','-start_number','0',str(dest/'%04d.jpg')]
 sp.run(ff,check=True)
 if not all((dest/f'{i:04}.jpg').exists() for i in range(2*n)):raise ValueError('Incomplete interpolation')
if __name__=='__main__':
 folder=Path('smooth')
 for i in range(1680):
  if not (Path('standard')/f'{i:04}.jpg').exists():raise SystemExit(f'Frame {i} missing')
 interpolate(Path('standard'),folder,1680)
 encode(folder,24,Path('London-V11-HD.mp4'),Path('sound.wav'))

