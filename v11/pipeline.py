"""Fresh working directories only. Blender and FFmpeg are separate system dependencies."""
import argparse,subprocess as sp,shutil,sys,os,hashlib,json
from pathlib import Path
src=Path(__file__).resolve().parent
def run(*cmd):sp.run(list(map(str,cmd)),check=True)
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('mode',choices=['setup','check','build','render','review','encode','all'])
 ap.add_argument('--preset',choices=['draft','standard','cinema'],default='standard')
 args=ap.parse_args();os.chdir(src);py=sys.executable
 if args.mode=='setup':
  run(py,'-m','pip','install','-r',src.parent/'requirements.txt')
  return
 from qa import audit,video
 audit()
 if args.mode=='check':return
 def blender(script,*args,scene=None):
  base=['blender','-b']+([scene] if scene else ['--factory-startup'])
  run(*base,'--python-exit-code','1','-P',script,*args)
 if args.mode in ('build','all'):
  for f in ('gas.py','city.py','catalog.py'):blender(f)
 if args.mode in ('render','all'):
  dest=src/args.preset;dest.mkdir(exist_ok=True)
  state=dest/'inputs.json'
  hashes={name:hashlib.sha256(Path(name).read_bytes()).hexdigest() for name in ('London.blend','native.py')}
  if state.exists() and hashes!=json.loads(state.read_text()):raise SystemExit('Render settings or scene changed. Use a fresh working copy.')
  state.write_text(json.dumps(hashes))
  blender('native.py','--',args.preset,scene='London.blend')
 if args.mode in ('review','all'):run(py,'edit.py','inspect',args.preset)
 if args.mode in ('encode','all'):
  run(py,'sound.py');run(py,'edit.py','encode',args.preset)
  video('London-V11-'+args.preset+'.mp4')
if __name__=='__main__':main()
