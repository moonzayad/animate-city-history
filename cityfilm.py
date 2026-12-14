"""One city argument. Local scene packs take precedence over optional online research."""
from pathlib import Path
import argparse, os, sys, subprocess, json, datetime, re, shutil
from produce import validate,home,read

def resolve(name,folder):
    match=name.strip().casefold()
    if match in ('kyoto','kinkaku-ji','golden pavilion'):
        return home/'examples'/('pond.json' if os.name=='nt' else 'kyoto.json')
    if folder:
        for path in sorted(folder.glob('*.json')):
            pack=read(path)
            if pack.get('subject','').strip().casefold()==match:
                validate(pack)
                return path
    return None

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('city')
    ap.add_argument('--packs',type=Path)
    ap.add_argument('--out',type=Path)
    ap.add_argument('--width',type=int,choices=[360,720,1080],default=1080)
    ap.add_argument('--seconds',type=int,default=60)
    ap.add_argument('--voice-dir',type=Path)
    ap.add_argument('--recordings',type=Path)
    args=ap.parse_args()
    if not args.city.strip() or args.city.startswith('-') or args.city.lower().endswith('.json'):ap.error('give a place name')
    out=args.out or Path('out')/(re.sub('[^a-zA-Z0-9]+','-',args.city)+'-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    src=resolve(args.city,args.packs)
    cmd=[sys.executable,str(home/'produce.py'),str(src or args.city),'--out',str(out),'--width',str(args.width)]
    if src:
        doc=read(src);validate(doc)
        print('Local study:',doc['subject'],sum(x['seconds'] for x in doc['scenes']),'seconds',flush=True)
        if os.name=='nt' and (doc.get('landscape')=='pond' or doc.get('renderer')=='scenic'):cmd.append('--scenic')
    elif os.getenv('OPENAI_API_KEY') and os.getenv('HISTORY_MODEL'):
        cmd+=['--online','--model',os.environ['HISTORY_MODEL'],'--seconds',str(args.seconds)]
    else:
        from universal import plan
        out.mkdir(parents=True,exist_ok=False)
        (out/'brief.json').write_text(json.dumps(plan('city',args.city,args.seconds),indent=2),encoding='utf8')
        raise SystemExit(f'No matching pack or configured web research. Saved {out}/brief.json only.')
    if not (shutil.which('ffmpeg') and shutil.which('ffprobe')):
        raise SystemExit('Install ffmpeg and ffprobe on PATH before rendering.')
    if not (src and ('--scenic' in cmd or doc.get('landscape')=='pond')) and not shutil.which(os.getenv('HISTORY_BLENDER','blender')):
        raise SystemExit('Set HISTORY_BLENDER to Blender or install it on PATH before production.')
    if args.voice_dir:cmd+=['--voice-dir',str(args.voice_dir)]
    if args.recordings:cmd+=['--recordings',str(args.recordings)]
    subprocess.run(cmd,check=True)
    print('Review draft:',out/'study.mp4')
if __name__=='__main__':main()
