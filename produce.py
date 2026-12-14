"""One command from researched asset brief to captioned illustrative video."""
import sys
import argparse,os,json,subprocess as sp,shutil,wave,math
from pathlib import Path
import numpy as np
from PIL import Image,ImageFont,ImageDraw
from universal import profiles,plan
from history import require,read
home=Path(__file__).resolve().parent
def validate(doc):
 require(isinstance(doc['scenes'],list) and 0<len(doc['scenes'])<=120,'invalid scene count')
 require(doc['scope'] in profiles and doc['subject'].strip() and doc['scenes'],'missing scope or subject')
 prev=None
 for s in doc['scenes']:
  from cast_library import validate_visuals
  validate_visuals(s)
  y=s['year']
  require(type(y)==int and y!=0 and s['source'].startswith('https://') and s['site'].strip(),'year, source or site missing')
  require(type(s['seconds'])==int and s['seconds']>=2 and s['lines'] and all(0<len(x.strip())<=75 for x in s['lines']),'use short speech phrases')
  require(isinstance(s['assets'],list) and 1<=len(s['assets'])<=150,'invalid number of assets')
  require(isinstance(s['lines'],list) and all(isinstance(line,str) for line in s['lines']),'expected phrase list')
  require(len(s.get('focus',[0,0,1]))==3 and all(math.isfinite(v) for v in s.get('focus',[])),'invalid focus')
  require(s.get('effect') in (None,'embers','regild'),'unknown effect')
  if prev:
   require(y>=prev['year'],'reversed year')
   if s['site']==prev['site']:require(s['from']==prev['to'] and s.get('focus')==prev.get('focus'),'camera jump')
   else:require(s.get('map_source','').startswith('https://'),'missing map evidence')
  for v in [s['from'],s['to']]:require(len(v)==3 and all(math.isfinite(x) for x in v) and 10<=v[1]<=75 and v[2]>0,'camera')
  for b in s['assets']:
   require(b['kind'] in ('building','tower','tree','rubble','water','road') and b.get('roof','flat') in ('flat','hip','pyramid','dome'),'unsupported asset')
   require(all(b.get(k,'stone') in 'stone timber brick plaster gold glass slate tile ash tree iron road water earth'.split() for k in ('cover','upper','material')) and 'material' in b and .45<=b.get('taper',1)<=1 and type(b.get('floors',1))==int,'material or floor count')
   require(len(b['rect'])==5 and all(math.isfinite(x) for x in b['rect']) and min(b['rect'][2:])>0 and 1<=b.get('floors',1)<=100,'dimensions')
   if 'period' in b:require(b['period'][0]<=y<=b['period'][1],'asset outside period')
  prev=s
def stamp(t):
 m,ms=divmod(round(t*1000),60000)
 return f'{m//60:02}:{m%60:02}:{ms//1000:02},{ms%1000:03}'
def audio(d,o):
 rate=48000
 bed=np.zeros(rate*sum(s['seconds'] for s in d['scenes']),dtype='f')
 pos=idx=0;cues=[]
 for s in d['scenes']:
  clips=[]
  for text in s['lines']:
   path=o/f'line{idx}.wav';idx+=1
   raw=sp.check_output(['ffmpeg','-v','error','-i',str(path),'-ar',str(rate),'-ac','1','-f','f32le','-'])
   x=np.frombuffer(raw,'<f4')
   active=np.where(abs(x)>.002)[0];require(len(active)>0,'silent voice')
   clips.append((text,x[max(0,active[0]-800):active[-1]+1200]))
  gap=int(.14*rate)
  end=pos+s['seconds']*rate
  require(sum(len(x)+gap for _,x in clips)+gap<=end-pos,'shorten narration for '+str(s['year']))
  for text,x in clips:
   pos+=gap;bed[pos:pos+len(x)]=x*.62/max(.01,max(abs(x)))
   cues.append((pos/rate,(pos+len(x))/rate,text));pos+=len(x)
  pos=end
 with wave.open(str(o/'mix.wav'),'wb') as w:
  w.setparams((1,2,rate,0,'NONE','NONE'));w.writeframes((bed*32767).astype('<i2').tobytes())
 (o/'captions.srt').write_text(''.join(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{t}\n\n' for i,(a,b,t) in enumerate(cues)),encoding='utf8')
 return cues
def compose(d,o,cues,images=None):
 W=d['width'];H=W*16//9;dest=o/'study.mp4'
 def font(n):
  for name in ['arialbd.ttf','DejaVuSans-Bold.ttf']:
   try:return ImageFont.truetype(name,round(W*n))
   except OSError:pass
  return ImageFont.load_default(size=round(W*n))
 small,large,sub=font(.031),font(.063),font(.048)
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i',str(o/'mix.wav'),'-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',str(dest)]
 n=0
 with sp.Popen(cmd,stdin=sp.PIPE) as enc:
  for s in d['scenes']:
   from siteplan import site_plan
   from locator import panel
   geo=s.get('locator',d.get('locator'))
   card=panel(geo,s['year'],round(W*.425)) if geo else None
   first=n
   inset=site_plan(s,round(.22*W),d.get('landscape')=='pond') if d.get('site_plan',True) else None
   for _ in range(s['seconds']*24):
    im=next(images) if images is not None else Image.open(o/f'{n+1:06}.png').convert('RGB');draw=ImageDraw.Draw(im,'RGBA')
    if card is not None and (n<66 or ('locator' in s and n-first<66)):
     im.paste(card,(round(W*.052),round(H*.526)),card)
    elif inset is not None:
     im.paste(inset,(round(.055*W),round(.58*H)),inset)
     draw.text((.165*W,.715*H),'SITE PLAN',font=small,anchor='mm',fill='white',stroke_width=max(1,W//360),stroke_fill='#162027')
    if n==0:im.save(o/'opening.jpg')
    y=s['year'];label=str(abs(y))+(' BCE' if y<0 else '')
    def put(x,y,t,f,c='white',anchor='la'):
     draw.text((x*W,y*H),t,font=f,fill=c,anchor=anchor,stroke_width=max(1,W//360),stroke_fill='#162027')
    for row in range(int(H*.21)):
     draw.line((0,row,W,row),fill=(7,20,25,int(142*(1-row/(H*.21))**1.3)))
    for row in range(int(H*.32)):
     draw.line((0,H-row-1,W,H-row-1),fill=(6,19,22,int(145*min(1,row/(H*.09))*(1-row/(H*.32)))))
    put(.06,.062,s['site'].upper()+'   /   '+d['subject'].upper() if s['site']!=d['subject'] and len(d['subject'])<22 else s['site'].upper(),small)
    put(.06,.086,s.get('stage',label),large,'#ffdc98')
    put(.5,.87,'CONCEPT MODEL' if d.get('concept') else 'ILLUSTRATIVE RECONSTRUCTION',small,anchor='mm')
    txt=next((t for a,b,t in cues if a<=n/24<b),'')
    lines=['']
    for word in txt.split():
     t=(lines[-1]+' '+word).strip()
     if sub.getlength(t)>W*.81:lines.append(word)
     else:lines[-1]=t
    for j,t in enumerate(lines):put(.48,.805-(len(lines)-1-j)*.036,t,sub,anchor='mm')
    enc.stdin.write(im.tobytes());n+=1
  enc.stdin.close();require(enc.wait()==0,'encode failed')
 sp.run(['ffmpeg','-xerror','-v','error','-i',str(dest),'-f','null','-'],check=True)
 info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(dest)]))['streams']
 require(int(info[0]['nb_frames'])==n and abs(float(info[1]['duration'])-n/24)<.07,'duration mismatch')
 (o/'sources.txt').write_text('\n'.join(str(s['year'])+' '+s['source'] for s in d['scenes']),encoding='utf8')
 with (o/'sources.txt').open('a',encoding='utf8') as log:
  for record in [d]+d['scenes']:
   for a in record.get('models',[]):log.write('\n'+a['model']+' '+a['source'])
   loc=record.get('locator',{})
   for pt in loc.get('points',[]):log.write('\n'+pt['name']+' '+pt['source'])
   for f in loc.get('features',[]):log.write('\n'+f['properties']['source'])
 print(dest,n,'frames verified')
def main():
 p=argparse.ArgumentParser()
 p.add_argument('subject');p.add_argument('--out',type=Path,required=True)
 p.add_argument('--scope',choices=profiles,default='city')
 p.add_argument('--width',type=int,choices=[360,720,1080],default=720)
 p.add_argument('--scenic',action='store_true')
 p.add_argument('--recordings',type=Path)
 p.add_argument('--online',action='store_true')
 p.add_argument('--model')
 p.add_argument('--seconds',type=int,default=62)
 p.add_argument('--resume',action='store_true')
 voices=p.add_mutually_exclusive_group()
 voices.add_argument('--voice-dir',type=Path)
 voices.add_argument('--voice',choices=['aiden','ryan','system','auto'],default='auto')
 p.add_argument('--qwen-dir',type=Path)
 p.add_argument('--seed',type=int,default=37)
 a=p.parse_args();o=a.out.resolve();o.mkdir(parents=True,exist_ok=a.resume)
 src=Path(a.subject) if a.subject.endswith('.json') else home/'examples'/('pond.json' if os.name=='nt' and a.scenic and a.subject.casefold() in ('kyoto','golden pavilion','kinkaku-ji') else 'kyoto.json' if a.subject.casefold() in ('kyoto','golden pavilion','kinkaku-ji') else 'unconfigured')
 if a.online:
  from research import research
  require(not a.resume,'resume using an existing pack')
  src=o/'research.json'
  src.write_text(json.dumps(research(a.subject,a.scope,a.seconds,a.model)),encoding='utf8')
 if not src.is_file():
  if a.subject.endswith('.json'):raise FileNotFoundError(src)
  with (o/'brief.json').open('x',encoding='utf8') as f:json.dump(plan(a.scope,a.subject,a.seconds),f,indent=2)
  raise SystemExit('Research required. Agent should prepare a sourced scene pack following PRODUCTION.md.')
 d=read(src);validate(d);d['width']=a.width
 if a.scenic or d.get('landscape')=='pond':
  require(os.name=='nt','the scenic renderer requires Windows OpenGL')
  require(all(b['kind']!='tower' and b.get('roof') not in ('pyramid','dome') for s in d['scenes'] for b in s['assets']),'use Blender for this geometry')
  require(sum(b.get('floors',1) for s in d['scenes'] for b in s['assets'])<=250,'split this study into smaller chapters')
 else:
  require(not any(any(sc.get(key) for key in ('crew','dynamics','models','light','mist')) for sc in d['scenes']),'this pack needs Windows --scenic to preserve cast, lighting or effects')
 job=o/'plan.json'
 if a.resume:require(read(job)==d,'different plan, use fresh output')
 else:job.write_text(json.dumps(d),encoding='utf8')
 if a.voice_dir:
  for i in range(sum(len(s['lines']) for s in d['scenes'])):shutil.copyfile(a.voice_dir/f'line{i}.wav',o/f'line{i}.wav')
 elif not a.resume or not all((o/f'line{i}.wav').is_file() for i in range(sum(len(s['lines']) for s in d['scenes']))):
  voice=a.voice
  if voice=='auto':
   from qwen_cpu import snapshot
   try:
    snapshot(a.qwen_dir)
    voice='aiden'
   except FileNotFoundError:
    if a.qwen_dir:raise
    voice='system'
  if voice=='system':
   print('Using system speech',flush=True)
   sp.run([os.environ.get('HISTORY_PS','pwsh'),'-NoProfile','-File',str(home/'speak.ps1'),str(o)],check=True)
  else:
   cmd=[sys.executable,str(home/'qwen_cpu.py'),str(job),str(o),'--voice',voice,'--seed',str(a.seed)]
   if a.qwen_dir:cmd.extend(['--qwen-dir',str(a.qwen_dir)])
   sp.run(cmd,check=True)
 cues=audio(d,o)
 if a.scenic or d.get('landscape')=='pond':
  from scenic import frames
  from soundscape import mix
  mix(o,d,a.recordings)
  compose(d,o,cues,frames(d,range(sum(s['seconds'] for s in d['scenes'])*24)))
  return
 if not a.resume or not all((o/f'{i+1:06}.png').is_file() for i in range(sum(s['seconds'] for s in d['scenes'])*24)):
  sp.run([os.environ.get('HISTORY_BLENDER','blender'),'-b','--factory-startup','--python-exit-code','1','-P',str(home/'architecture.py'),'--',str(job),str(o)],check=True)
 from soundscape import mix
 mix(o,d,a.recordings)
 compose(d,o,cues)
if __name__=='__main__':main()
