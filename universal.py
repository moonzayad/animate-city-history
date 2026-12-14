"""Ages Decoded, per-place planning, camera layout and evidence preflight."""
import argparse,json,math
from pathlib import Path
from history import require,read,assess
profiles={
 'city':'Keep a river bend, street or square visible. Trace growth beyond the old core.',
 'country':'Choose representative regions. Link sites with dated maps, never assume modern borders.',
 'civilization':'Trace settlements, trade and cultural exchange. Distinguish influence from political control.',
 'empire':'Show a core, a regional centre and shifting extent. Label uncertain borders and successor states.',
 'landmark':'Keep the whole site in frame. Compare footprint, material, loss and restoration against the terrain.'}
beats=['geographic hook','earliest supported state','staged construction','daily routes','turning point','visible aftermath','later change','matching comparison']
def plan(kind,name,seconds):
    require(name.strip() and seconds>=16,'name and at least 16 seconds')
    shots=[]
    for i,role in enumerate(beats):
        t=round(seconds*[0,.06,.18,.33,.45,.61,.73,.89,1][i]*24)
        end=round(seconds*[0,.06,.18,.33,.45,.61,.73,.89,1][i+1]*24)
        shots.append(dict(role=role,seconds=(end-t)/24,site='',year=None,anchor='',change='',narration='',sound='',features=[],evidence=[],transition='orbit',checks=[]))
    return dict(subject=name,scope=kind,direction=profiles[kind],seconds=seconds,fps=24,resolution=[720,1280],sources={},shots=shots)
def layout(d):
    shots=d['shots']
    require(len(shots)>0,'missing scenes')
    bounds={}
    for s in shots:
        require(s['site'].strip() and s['features'],'research and add geometry before camera layout')
        pts=bounds.setdefault(s['site'],[])
        for f in s['features']:pts.extend(f.get('points',[]))
    prev=None
    for s in shots:
        pts=bounds[s['site']]
        require(pts,'missing plan coordinates')
        c=[(min(x)+max(x))/2 for x in zip(*pts)]
        r=max(12,max(math.dist(p,c) for p in pts))
        move=prev and prev['site']!=s['site']
        if move:s['transition']='dated map'
        start=prev['view']['end'] if prev and not move else [-28,36,2.85]
        focus=s['role'] in ('turning point','visible aftermath','staged construction')
        target=[start[0]+min(24,s['seconds']*(1.1 if focus else 3)),32 if focus else 43,2.48 if focus else 2.85]
        s['view']=dict(center=c,radius=r,start=start,end=target)
        prev=s
    return d
def check(d):
    frames=assess(d)
    require(frames==round(d['seconds']*d['fps']),'duration drift')
    prev=None
    for s in d['shots']:
        tag=str(s['year'])
        require(s['year']!=0 and all(s[k].strip() for k in ('anchor','site','change','narration','sound')),tag+' incomplete scene')
        require(s['evidence'],tag+' missing event sources')
        for k in s['evidence']:
            e=d['sources'][k]
            require(e['from']<=s['year']<=e['to'] and e['url'].startswith('https://') and e['locator'] and e['supports'] and e['reviewer'],tag+' evidence')
        v=s['view']
        require(all(20<=a[1]<=65 and 2.25<=a[2]<=3.6 for a in [v['start'],v['end']]),tag+' framing')
        if prev:
            require(prev['year']<=s['year'],tag+' reversed timeline')
            if prev['site']==s['site']:
                require(prev['view']['end']==v['start'] and all(prev['view'][k]==v[k] for k in ('center','radius')),tag+' camera jump')
            else:require(s['transition']=='dated map' and s.get('map_source') in s['evidence'],tag+' missing map')
        prev=s
    return frames
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=[*profiles,'layout','check'])
    p.add_argument('subject')
    p.add_argument('--seconds',type=int,default=62)
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.mode=='check':print('Preflight frames',check(read(Path(a.subject))))
    else:
        doc=layout(read(Path(a.subject))) if a.mode=='layout' else plan(a.mode,a.subject,a.seconds)
        with a.out.open('x',encoding='utf8') as f:json.dump(doc,f,indent=2,ensure_ascii=False)
