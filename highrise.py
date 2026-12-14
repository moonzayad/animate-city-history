"""An illustrative high-rise set with a mobile excavation rig and climbing crane."""
import math
from math import sin,cos,pi
import numpy as np
from scenery import Mesh

def ease(a):
 a=max(0.,min(1.,a))
 return a*a*(3-2*a)

def beam(g,a,b,w,c):
 a,b=np.asarray(a,float),np.asarray(b,float)
 u=b-a
 if np.linalg.norm(u)<1e-6:return
 u/=np.linalg.norm(u)
 v=np.cross(u,[1,0,0] if abs(u[2])>.9 else [0,0,1])
 v*=.5*w/np.linalg.norm(v);q=np.cross(u,v)
 corners=[v+q,q-v,-q-v,v-q]
 for i,r in enumerate(corners):
  s=corners[i-1];g.poly([a+r,b+r,b+s,a+s],c)

def city(g,plots=None):
 B=g.box;r=g.r
 B(0,0,-.98,300,300,.21,'a48264')
 # Remove shallow strips across the pit before the pile crew arrives.
 for row in range(16):
  g.span=(0,.64+row*.109)
  B(0,-5.625+row*.75,-.77,12,.753,.78,'cdb993',6)
 g.span=(0,16)
 for side in (-1,1):
  g.span=(0,16)
  B(0,side*78,-.79,300,144,.8,'cdb993',6)
  B(side*78,0,-.79,144,12,.80,'cdb993',6)
  for axis in [0,1]:
   def rect(x,y,w,d,z,h,c):B(y if axis else x,x if axis else y,z,d if axis else w,w if axis else d,h,c)
   for n in range(-35,35):
    g.span=(.85+abs(n)*.062+axis*.39,16)
    rect(n*3+1.5,side*10,3.01,3,.018,.025,'505457')
   g.span=(3.65,16)
   for x in range(-90,91,2):rect(x,side*10,.85,.04,.047,.01,'faf4d8')
   for x in range(-8,9,2):
    g.span=(2.9+.08*(x+8),16)
    rect(x,side*8.32,.045,.045,.03,1.7,'504944')
    rect(x,side*8.38,.09,.32,1.73,.052,'eee7c9')
   for x in range(-6,7):
    g.span=(.54+.042*(x+6),16)
    rect(x,side*6.4,.97,.08,.024,.45,'607677' if x%4 else 'd4cbab')
 for i in range(-10,11):
  for j in range(-10,11):
   if (abs(i)<3 and abs(j)<3) or abs(i)==2 or abs(j)==2:continue
   x=i*5;y=j*5;w=r.uniform(2.3,4.6);h=r.uniform(1,6)*(2.8 if r.random()<.21 else 1)
   start=2.2+r.uniform(0,7.4)+.021*math.hypot(x,y)
   if plots is not None:plots.append((x,y,w,start))
   duration=1.65+min(2.5,h*.22)
   g.span=(start,16)
   B(x,y,.02,w+.14,3.95,.1,'9b9082')
   wall=r.choice(['bbaa93','d6cab3','93a3a8','b8afa2','998779'])
   glass=['425f6c','435365','796e64','4c6261','375069'][(i*7+j*3)%5]
   floors=max(1,round(h/.91));dz=h/floors
   for level in range(floors):
    z=.12+level*dz
    g.span=(start+duration*level/floors,16)
    B(x,y,z,w*.57,2.42,dz,'9b9084')
    g.span=(start+duration*(level+.35)/floors,16)
    B(x,y,z+dz-.11,w,3.8,.11,'dfd4be')
    g.span=(start+duration*(level+.7)/floors,16)
    B(x,y,z,w-.04,3.75,dz-.115,wall)
    g.span=(start+duration*(level+.97)/floors,16)
    B(x,y,z+dz*.28,w+.01,3.82,dz*(.36+.075*((i+j)%4)),glass)
   g.span=(start+duration,16)
   B(x,y,h+.12,w+.1,3.9,.12,'efe6d8')
   B(x,y,h+.24,1.2,1,.47,'877e76')
   if abs(x)<=25 and abs(y)<=25:
    if (i+j)%3==0:
     B(x-.35,y,h+.24,w*.56,2.35,.85,wall)
     B(x-.35,y,h+1.09,w*.59,2.41,.09,'ddd4c6')
    for side in (-1,1):
     B(x,y+side*1.89,h+.24,w,.075,.19,wall)
     for bay in range(1,5):
      g.span=(start+duration,16)
      B(x+w*(bay/5-.5),y+side*1.924,.12,.084,.065,h,'bba88e' if j%2 else 'e4d8bf')
    B(x+.81,y+.68,h+.24,.42,.58,.29,'555f67')
 # Sidewalk paving and planted verges
 for sign in (-1,1):
  for n in range(-25,26):
   if 7<=abs(n)<=12:continue
   g.span=(4.7+.095*abs(n),16)
   for axis in range(2):
    x,y=(n,sign*12.16) if axis else (sign*12.16,n)
    B(x,y,.035,.984,.984,.075,'beb6a5')
    if n%3==0:
     B(x,y,.11,.077,.077,.65,'705744')
     g.blob(x,y,.85,.42,.4,.53,'58704a')
     g.blob(x+.12,y,.99,.32,.33,.38,'859453')
 g.span=(1.24,16)
 for i in range(45):
  x=r.uniform(-5.9,5.9);y=r.uniform(-5.8,-4.75)
  g.blob(x,y,-.65,.72,.52,r.uniform(.2,.7),'a58666')
 for i in range(4):
  g.span=(1.45+i*.22,16)
  B(-7.25,-4+i*2.38,.035,1.5,2.2,.84,'dcd7c8')
  B(-7.25,-4+i*2.38,.89,1.57,2.27,.09,'637887')
  B(-6.49,-4+i*2.38,.43,.03,1.23,.33,'374553')

def structure(g,cfg):
 B=g.box;F=cfg['levels'];H=cfg['height']/F
 for i in range(8):
  for j in range(8):
   g.span=(2.4+.09*i+.04*j,16)
   B((i-3.5)*.85,(j-3.5)*.85,-.77,.34,.34,.54,'85705e')
 for j in range(9):
  g.span=(3.42+j*.086,16)
  B(0,(j-4)*.77,-.28,7,.77,.43,'afa693')
 for i in range(F):
  t=4.25+i*8.65/F;z=.15+i*H
  w=6.2-(i//8)*.88;d=w*.88
  g.span=(t,16);B(0,0,z,1.9,1.86,H+.09,'b8aa91')
  for a in range(4):
   for b in range(4):
    if a in (0,3) or b in (0,3):
     g.span=(t+.055+.012*(a+b),16)
     B((a-1.5)*(w-.48)/3,(b-1.5)*(d-.48)/3,z,.16,.16,H,'c9bda6')
  g.span=(t+.19,16)
  B(0,0,z+H-.14,w,d,.14,'e1d4ba')
  g.span=(t+.2,t+1.11)
  B(0,0,z+H-.21,w+.08,d+.08,.125,'e99425')
  for axis in (0,1):
   for sign in (-1,1):
    W,D=(d,w) if axis else (w,d)
    def wall(u,v,du,dv,h,c,k=0):
     B(v if axis else u,u if axis else v,z,dv if axis else du,du if axis else dv,h,c,k)
    for l in range(10):
     g.span=(7.7+6.24*(i+l*.1)/F,16)
     pos=(l-4.5)*W/10
     wall(pos,sign*D*.502,W*.1,.045,H-.08,'477188' if l%3 else '577e90',5)
     wall(pos-W*.05,sign*D*.51,.029,.05,H,'c9cfc9')
 g.span=(13.7,16)
 B(0,0,.15+F*H,2.2,1.9,1.13,'69757c')
 g.span=(14.15,16)
 B(0,0,1.28+F*H,.14,.14,2.6,'b8c2c6')
 g.span=(14.4,16)
 B(0,0,3.88+F*H,.07,.07,1.7,'bc4732')

def machine(t,cfg):
 if t<.65:return []
 g=Mesh();B=g.box
 gold='f3ac28';black='242b32';red='ca412c';white='fff0d4'
 if t>=4.6:
  for lane in (-1,1):
   for i in range(6):
    x=lane*((t*4.7+i*13)%78-39);y=lane*10+lane*.57
    B(x,y,.115,.93,.4,.15,('934338','294359','e7e1cb')[i%3])
    B(x,y,.265,.53,.37,.12,'445768')
    for v in (-1,1):
     for u in (-1,1):B(x+u*.30,y+v*.19,.06,.16,.075,.145,black)
 if t<3.37:
  x=-3.6-.95*ease((t-2.45)/1.6);y=-5.08+1.72*ease((t-.65)/.92)
  for s in [-1,1]:
   B(x,y+s*.54,-.75,2.27,.36,.4,black)
   for i in range(11):B(x+(i-5)*.2,y+s*.54,-.38,.145,.38,.064,'5a5549')
  B(x,y,-.3,1.83,1.49,.42,gold)
  B(x-.35,y-.33,.1,.83,.79,.84,black)
  B(x-.35,y-.33,.29,.85,.81,.58,'5991a2')
  B(x-.35,y-.33,.89,.94,.87,.1,gold)
  u=t*3.7
  a=(x+.32,y,.06);b=(x+1.28,y,.95+.78*(.5+.5*sin(u)));c=(x+2.07+.55*cos(u),y,b[2]-1.33)
  beam(g,a,b,.23,gold);beam(g,b,c,.18,gold)
  beam(g,(x+.62,y-.16,.02),(b[0]-.22,y-.16,b[2]-.4),.071,'c4c7be')
  B(*c,.57,.71,.35,'423c32')
  B(c[0]-.24,y,c[2]-.04,.43,.71,.1,gold)
 if t<4.3:
  x=4.38;y=-4.95+1.12*t
  B(x,y,-.43,1.3,2.8,.28,black)
  B(x,y+.98,-.14,1.34,.9,1.06,'eddbb8')
  B(x,y+.98,.25,1.38,.95,.45,'324756')
  B(x,y-.49,-.15,1.55,1.95,.58,gold)
  B(x,y-.49,.43,1.36,1.81,.075,'907356')
  for j in [-1,1]:
   for m in [-.92,.86]:B(x+j*.64,y+m,-.73,.34,.6,.6,black)
 if 3.8<t<14.6:
  a=1.2*ease((t-3.8)/.7)+cfg['height']*min(1,max(0,(t-4.25)/8.65))
  z=4.7+a;cx=3.94;cy=.24
  # Red and white lattice mast, jib and suspended beam.
  for j in range(math.ceil((z+.73)/.84)):
   low=-.73+j*.84;high=min(low+.84,z);color=red if j%4<2 else white
   for s in (-1,1):
    for r in (-1,1):B(cx+s*.27,cy+r*.27,low,.066,.066,high-low,color)
    B(cx,cy+.27*s,low,.60,.055,.055,color)
    beam(g,(cx-.27,cy+s*.27,low),(cx+.27,cy+s*.27,high),.044,color)
    beam(g,(cx+s*.27,cy+.27,low),(cx+s*.27,cy-.27,high),.044,color)
  for h in np.arange(3,z-5,4):
   beam(g,(cx,cy,h),(1,0,h),.11,'905143')
  B(cx,cy,z,1.24,1.14,.34,white)
  B(cx,cy-.4,z+.31,.64,.65,.64,'31434c')
  B(cx,cy-.4,z+.94,.72,.7,.08,white)
  angle=pi+.95*cos((t-4)*2.32)
  def pt(u,v):return cx+cos(angle)*u,cy+sin(angle)*u,z+v
  for i in range(-4,12):
   c=red if i%4<2 else white
   u=i*.63
   for h in [.45,.78]:beam(g,pt(u,h),pt(u+.63,h),.09,c)
   beam(g,pt(u,.45),pt(u+.63,.78),.069,c)
  beam(g,pt(0,.61),pt(0,2.11),.11,white)
  for i in [-2.45,4,7.48]:beam(g,pt(0,2.11),pt(i,.78),.026,black)
  B(*pt(-1.95,.31),.86,.88,.68,'737373')
  q=4.25+1.06*sin(t*2.32);v=-1.89-.9*cos(t*4.64)
  beam(g,pt(q,.45),pt(q,v),.048,black)
  for sign in [-1,1]:beam(g,pt(q,v),pt(q+sign*.79,v-.58),.022,black)
  beam(g,pt(q-1.12,v-.58),pt(q+1.12,v-.58),.18,gold)
 return g.rows


def locator(im,plots,t,eye,at):
 # Orthographic local plan. The live camera and scene share XY coordinates.
 from PIL import Image,ImageDraw
 w=im.width;m=420;k=5
 tile=Image.new('RGBA',(m,m));pen=ImageDraw.Draw(tile)
 pen.rounded_rectangle((1,1,m-2,m-2),40,fill=(14,33,41,224),outline='#e3d9b9',width=4)
 def xy(x,y):return (210+x*k,210-y*k)
 def box(x,y,a,b,c):pen.rectangle((xy(x-a/2,y+b/2),xy(x+a/2,y-b/2)),fill=c)
 for x,y,width,start in plots:
  if start<=t and max(abs(x),abs(y))<=35:box(x,y,width,3.8,'#88a09e')
 for side in (-1,1):
  for axis in range(2):
   extent=min(76,max(0,(t-.85-axis*.39)*6/.062))
   if extent:box(side*10 if axis else 0,0 if axis else side*10,3 if axis else extent,extent if axis else 3,'#d8ceaf')
 box(0,0,12,12,'#e6aa4b')
 if t>=4.25:box(0,0,6.2,5.46,'#ffefd0')
 x,y=xy(*eye[:2]);a=math.atan2(eye[1]-at[1],at[0]-eye[0])
 pen.polygon([(x,y)]+[(x+65*cos(a+b),y+65*sin(a+b)) for b in (-.44,.44)],fill='#57bdb5')
 pen.ellipse((x-11,y-11,x+11,y+11),fill='white',outline='#143238',width=3)
 size=round(.23*w)
 tile=tile.resize((size,size),Image.Resampling.LANCZOS)
 im.paste(tile,(round(w*.708),round(im.height*.06)),tile)
 draw=ImageDraw.Draw(im)
 draw.rectangle((.06*w,.138*im.height,.06*w+.54*w*t/16,.138*im.height+max(2,w//230)),fill='#ecb659')
 return im

def render_frames(d,indices):
 import scenic_gl as gl
 plots=[];g=Mesh();city(g,plots);structure(g,d)
 gl.init(g.rows,d['width']);del g
 H=d['height']
 # Keep the working floor near the centre before revealing the skyline.
 keys=np.array([[0,-64,47,30,0,0,0],[1.7,-48,32,19,-1,-2,0],[3.6,-24,63,21,0,0,0],[5.45,-12,19,15,1.2,0,4.4],[7.1,-2,9,17,1,0,9.5],[9.35,10,13,29,0,0,10],[11.7,22,8,16,1.5,0,21],[13.6,38,8,19,1.6,0,25],[16,56,12,39,0,0,14]],float)
 keys[:,6]*=H/24
 keys[:,3]*=max(1,H/24)
 times=keys[:,0];poses=keys[:,1:]
 slopes=np.gradient(poses,times,axis=0)
 slopes[1:-1][np.diff(poses,axis=0)[1:]*np.diff(poses,axis=0)[:-1]<=0]=0
 slopes[-1]=0
 for n in indices:
  t=n/24;j=min(len(keys)-2,np.searchsorted(times,t,side='right')-1)
  dt=times[j+1]-times[j];u=(t-times[j])/dt
  a,e,r,x,y,z=poses[j]+ease(u)*(poses[j+1]-poses[j])+dt*u*(1-u)*((1-u)*slopes[j]-u*slopes[j+1])
  a,e=math.radians(a),math.radians(e)
  at=np.array([x,y,z]);eye=at+r*np.array([sin(a)*cos(e),-cos(a)*cos(e),sin(e)])
  yield locator(gl.frame(t,eye,at,mobile=machine(t,d)),plots,t,eye,at)

def study(width,levels=24,height=24):
 if not (12<=levels<=32 and 20<=height<=30):raise ValueError('unsupported proportions')
 scenes=[]
 for stage,duration,line in [('Groundworks',5,'First, the excavator clears the site.'),('Core & frame',5,'The crane lifts steel above the core.'),('Facade',6,'Glass panels follow, floor by floor.')]:
  scenes.append(dict(site='High-rise',stage=stage,year=0,seconds=duration,lines=[line],assets=[],source='Original procedural demonstration'))
 return dict(scenes=scenes,width=width,levels=levels,height=height,concept=True,subject='Site study')

if __name__=='__main__':
 import argparse,json,subprocess,sys
 from pathlib import Path
 from produce import audio,compose
 from soundscape import mix
 p=argparse.ArgumentParser()
 p.add_argument('--out',type=Path,required=True)
 p.add_argument('--width',type=int,choices=[360,720,1080],default=720)
 p.add_argument('--levels',type=int,default=24)
 p.add_argument('--height',type=float,default=24)
 p.add_argument('--voice-dir',type=Path)
 a=p.parse_args();o=a.out.resolve();d=study(a.width,a.levels,a.height)
 o.mkdir(parents=True)
 (o/'plan.json').write_text(json.dumps(d),encoding='utf8')
 if a.voice_dir:
  from shutil import copyfile
  for j in range(3):copyfile(a.voice_dir/f'line{j}.wav',o/f'line{j}.wav')
 else:
  subprocess.run([sys.executable,str(Path(__file__).with_name('qwen_cpu.py')),str(o/'plan.json'),str(o)],check=True)
 cues=audio(d,o);mix(o,d)
 compose(d,o,cues,render_frames(d,range(384)))
