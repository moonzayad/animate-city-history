"""Offline scene and evidence checks, OSM XML import and chapter assembly."""
import json, math, argparse, subprocess, shutil, hashlib, tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

def require(ok,msg):
    if not ok: raise ValueError(msg)

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def assess(doc,strict=False):
    require(doc['shots'] and doc['fps'] in (24,25,30,50,60),'shots or fps')
    total=0
    for shot in doc['shots']:
        y=shot['year']
        require(type(y)==int and y!=0,'year')
        frames=shot['seconds']*doc['fps']
        require(frames>0 and frames==int(frames),'duration')
        total+=int(frames)
        require(shot['features'],'empty shot')
        for obj in shot['features']:
            kind=obj['kind']
            require(kind in ('ship','road','building','event','water','terrain','person','vehicle'),'kind')
            require(obj['label'].strip() and obj['certainty'] in ('documented','inferred','illustrative'),'label or certainty')
            if strict: require(not shot.get('sandbox_demo'),'demo only')
            if strict: require(obj['certainty']=='documented','uncertainty: '+obj['label'])
            if obj['certainty']!='illustrative':
                require(obj.get('evidence'),'missing evidence')
                for key in obj['evidence']:
                    src=doc['sources'][key]
                    require(src['from']<=y<=src['to'],'date mismatch: '+key)
                    require(src['url'].startswith('https://') and src['locator'].strip() and src['supports'].strip(),'incomplete reference')
                    if strict: require(src.get('reviewer') and src.get('rights_checked') is True,'review pending')
            if kind in ('ship','building','vehicle'):
                require(obj['period'][0]<=y<=obj['period'][1],'asset outside period')
                require(obj['material'].strip() and obj['form'].strip(),'missing design details')
            if obj.get('basis')=='osm':
                require(obj['snapshot']==y,'OSM snapshot mismatch')
                require('OpenStreetMap' in doc.get('credit',''),'missing attribution')
            if strict:
                require(obj.get('evidence') and obj.get('reviewed_geometry') is True,'visual review pending')
    return total

def osm(path,year):
    tree=ET.parse(path)
    nodes={x.get('id'):(float(x.get('lon')),float(x.get('lat'))) for x in tree.findall('node')}
    lon,lat=next(iter(nodes.values()))
    features=[]
    for way in tree.findall('way'):
        tags={x.get('k'):x.get('v') for x in way.findall('tag')}
        kind='building' if 'building' in tags else 'road' if 'highway' in tags else None
        if not kind: continue
        coords=[nodes[n.get('ref')] for n in way.findall('nd')]
        require(len(coords)>=2 and (kind!='building' or len(coords)>=4 and coords[0]==coords[-1]),'broken way')
        pts=[[round(math.radians(x-lon)*6371000*math.cos(math.radians(lat)),3),round(math.radians(y-lat)*6371000,3)] for x,y in coords]
        features.append(dict(kind=kind,basis='osm',snapshot=year,points=pts,label=tags.get('name',way.get('id')),certainty='illustrative',period=[year,year],material='unknown',form='footprint only'))
    require(features,'no roads or closed building ways')
    return dict(origin=[lon,lat],credit='© OpenStreetMap contributors | https://www.openstreetmap.org/copyright',fps=24,sources={},shots=[dict(year=year,seconds=6,features=features)])

def run(*cmd):
    subprocess.run(list(map(str,cmd)),check=True)

def probe(path):
    data=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)]))
    media=data['streams']
    require(len(media)==2 and [s['codec_type'] for s in media]==['video','audio'],'need video and audio')
    return [(s['codec_name'],s.get('width'),s.get('height'),s.get('pix_fmt'),s.get('r_frame_rate'),s.get('sample_rate'),s.get('channels'),s['time_base']) for s in media],float(media[0].get('duration',data['format']['duration']))

def join(paths,out):
    require(paths and not out.exists(),'provide inputs and fresh output')
    info=[probe(p) for p in paths]
    require(all(x[0]==info[0][0] for x in info),'incompatible streams')
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        root=Path(tmp)
        lines=[]
        for i,p in enumerate(paths):
            name=f'part{i:05}.mp4'
            shutil.copyfile(p,root/name)
            lines.extend(['file '+name, 'duration %.9f' % info[i][1] ])
        manifest=root/'chapters.txt'
        manifest.write_text(chr(10).join(lines)+'\n')
        result=root/'film.mp4'
        run('ffmpeg','-v','error','-xerror','-f','concat','-safe','1','-i',manifest,'-c:v','copy','-af','aresample=async=1:first_pts=0','-c:a','aac','-t',sum(i[1] for i in info),'-movflags','+faststart',result)
        require(abs(probe(result)[1]-sum(i[1] for i in info))<.15+.04*len(paths),'duration drift')
        run('ffmpeg','-v','error','-xerror','-i',result,'-f','null','-')
        result.rename(out)

def render(path,root):
    doc=read(path)
    assess(doc)
    root.mkdir(parents=True,exist_ok=True)
    here=Path(__file__).resolve().parent
    clips=[]
    for i,shot in enumerate(doc['shots']):
        key=hashlib.sha256(path.read_bytes()+(here/'scene.py').read_bytes()+(here/'motion.py').read_bytes()+str(i).encode()).hexdigest()[:16]
        work=root/key
        work.mkdir(exist_ok=True)
        count=int(shot['seconds']*doc['fps'])
        clip=work/'chapter.mp4'
        if not clip.exists():
            run('blender','-b','--factory-startup','--python-exit-code','1','-P',here/'scene.py','--',path.resolve(),i,work.resolve())
            for n in range(1,count+1):require((work/f'{n:06}.png').stat().st_size>32,'frame incomplete')
            temp=work/'draft.mp4'
            run('ffmpeg','-y','-v','error','-xerror','-framerate',doc['fps'],'-start_number',1,'-i',work/'%06d.png','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',shot['seconds'],'-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac',temp)
            require(abs(probe(temp)[1]-shot['seconds'])<.1,'chapter duration')
            temp.rename(clip)
        clips.append(clip)
    join(clips,root/'film.mp4')

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('mode',choices=['audit','osm','join','render','doctor'])
    a.add_argument('files',type=Path,nargs='*')
    a.add_argument('--year',type=int)
    a.add_argument('--strict',action='store_true')
    a.add_argument('--out',type=Path)
    o=a.parse_args()
    if o.mode=='doctor':
        for tool in ('blender','ffmpeg','ffprobe'):print(tool,shutil.which(tool) or 'missing')
    elif o.mode=='audit':print('frames',assess(read(o.files[0]),o.strict))
    elif o.mode=='osm':
        require(o.year and o.year>=2004 and o.out and not o.out.exists(),'provide actual OSM snapshot year and fresh output')
        o.out.write_text(json.dumps(osm(o.files[0],o.year),indent=2),encoding='utf8')
    elif o.mode=='join':join(o.files,o.out)
    else:render(o.files[0],o.out)

