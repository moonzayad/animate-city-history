import engine as E
from engine import *
from collections import defaultdict
import town
from bisect import bisect_right
T=[0,11,18,27,35,44,51,60]
names=['THE THAMES','THE WHITE TOWER','OLD LONDON BRIDGE','ST PAUL’S CATHEDRAL','WESTMINSTER','TOWER BRIDGE','THE CITY & SOUTHWARK']
def setup(i):
 global G,r,R,pick
 G=defaultdict(list);r=random.Random(142+i);R=r.uniform;pick=r.choice
 if i==0:rome()
 elif i==1:norman()
 elif i==2:tudor()
 elif i==3:wren()
 elif i==4:west()
 else:G=town.items
 E.objects=[E.upload(k,v) for k,v in G.items()]
def b(x,y,z,w,d,h,c,m=0,t=-5,s=1,k='box',a=0,v=(0,0),stop=3000):
 G[k].append([x,y,z,w,d,h,*[u/255 for u in bytes.fromhex(c)],t,s,stop,a,m,*v])
def tree(x,y,f=1,t=-4,stop=3000):
 b(x,y,.1,.08*f,.09*f,.65*f,'573821',t=t,stop=stop)
 b(x,y,.36*f,.81*f,.78*f,1.17*f,pick(['738334','375a38','797e35','43603b','5b7032','8a963e']),8,t,k='tree',stop=stop)
def land(natural=False,curve=False):
 b(0,20,-1,320,220,1,'748445' if natural else '82805c',4)
 b(0,-36,-.4,320,72,.48,'687947',4)
 for j in range(-110,110):
  y=sin(j*.17)*1.47 if curve else 0
  b(j,y-6,.087,1.04,12,.026,'42727d',3)
  for l in [0,-12]:
   b(j,l+y,.08,1.08,.56,.067,'bcab7d' if natural else 'a9997c',5)
   if natural:
    for _ in range(4):
     b(j+R(-.5,.5),l+y+R(-.4,.4),.11,R(.08,.31),.16,R(.09,.22),pick(['928b49','aaa056','bca46d']),8,k='tree')
 for _ in range(950 if natural else 260):
  x=R(-45,45);y=R(2.5,60) if R(0,1)>.24 else R(-39,-14)
  if y>20 or y< -14 or abs(x)>21:tree(x,y,R(.4,1.85))
def ship(x,y,t=-4,speed=.27,steam=False):
 def p(dx,z,w,d,h,c):
  b(x+dx,y,z,w,d,h,c,0,t,1,v=(speed,0))
 p(0,.13,1.82,.51,.2,'432a21');p(0,.33,1.64,.42,.046,'b79063')
 if steam:p(0,.36,1,.36,.26,'e1cfaf');p(0,.62,.15,.19,.44,'47362a')
 else:
  p(0,.35,.034,.05,1.34,'56381f')
  for j in range(10):p(.026*j,.48+j*.11,.73-.067*j,.045,.115,'e7cf9e')
  p(-.19,1.61,.36,.053,.14,'a63725')
def house(x,y,t,style,sz=1):
 w=R(.96,1.41)*sz;d=R(1.08,1.65)*sz
 roof=pick(['973f26','c35f39','bd512e']) if style==0 else pick(['403430','834c34','684532','996e43','424444','685951','503833','985e31'])
 c=pick(['dec69a','eddfb7','c2ad8c','dbc8aa']) if style<3 else pick(['945f48','a0745c','b28e70','c79976'])
 h=R(.58,.99) if style==0 else R(.65,1.12) if style==1 else R(1.3,2.45)
 b(x,y,.09,w,d,h,c,9 if style<3 else 1,t)
 b(x,y,h+.09,w*1.12,d*1.1,w*(.32 if style==0 else R(.41,.79)),roof,6,t,k='roof')
 if style>1:
  b(x+w*.29,y+.21,h,.16,.18,.85,'744531',1,t)
  if style==2 and abs(x)<16 and y<14:
   for j in [-.47,0,.47]:b(x+w*j,y-d*.51,.1,.055,.054,h,'472d22',0,t)
   for j in [.49,1]:b(x,y-d*.51,h*j,w,.085,.115,'402d25',0,t)
def rome():
 land(True,True)
 for j in range(190):
  x=R(-20,20);y=R(2.4,21)
  if abs(x)<9 and y<14:continue
  tree(x,y,R(.55,1.21),stop=R(3.5,7.2))
 for i in range(22):
  y=-12+i*.62
  for side in [-1,1]:b(-2+side*.55,y,.09,.12,.13,.76,'614123',0,2.2+i*.066,.65)
  b(-2,y,.82,1.31,.628,.11,'9a6d44',5,2.5+i*.066,.55)
 b(-2,13,.088,1.4,28,.046,'cdad75',5,3,1)
 for j in range(10):
  y=2.9+j*2.67
  for i in range(-11,12):
   x=i*2.15+.16
   if abs(x+2)<1.5 or (-5<x<6 and 5<y<16):continue
   t=3.5+abs(x)*.19+j*.26+R(-.3,.8)
   house(x,y,t,0,1.35)
 for y in [4.1,15.15]:b(0,y,.09,34,.73,.078,'d2b681',5,4.7)
 for i in range(-9,11):
  x=i*2.4
  if -4<x<0:continue
  b(x,.18+1.45*sin(x*.17),.14,1.4,2.6,.17,'936747',5,4.1+abs(i)*.35)
 for j in range(10):ship(R(1,17),R(-10,-2),4+j*.48,.4)
 # Forum and basilica
 b(0,10,.1,9.4,8.3,.21,'d4b68c',5,5)
 for x in [-4,4]:
  b(x,10,.31,1.29,8.2,1.04,'cfb488',9,5.7,1.5)
  b(x,10,1.34,1.56,8.43,.57,'bc5431',6,5.7,1.5,'roof')
  for j in range(14):b(x*.8,6.1+j*.55,.31,.13,.13,1.08,'ffe8bb',0,5.4+j*.09,k='tube')
 b(0,12,.32,7.3,2.37,1.95,'ddbf92',9,6,1.5)
 b(0,12,2.26,2.87,7.9,.98,'ab4226',6,6,1.5,'roof',pi/2)
 for i in range(12):
  x=-3.28+i*.595
  b(x,10.43,.31,.24,.24,2.02,'ffedc9',0,6.25+i*.088,.8,'tube')
  b(x,10.43,2.3,.32,.35,.17,'f8dda6',0,6.25+i*.088,.8)
 b(0,10.4,2.46,7.12,.53,.24,'e5c79a',0,7.4,.8)
 for j in range(9):b(0,5.9-j*.16,.12,3,.18,.28-j*.03,'cfbc99',0,5.67)
def norman():
 land()
 for i in range(-14,15):
  for j in range(10):
   x=i*2.1+R(-.32,.32);y=1.4+j*2.4+R(-.3,.3)
   if abs(x)<7 and y<15:continue
   if R(0,1)<.35:tree(x,y)
   else:house(x,y,R(-5,3),1)
 for i in range(8):ship(-14+i*4,R(-9,-2))
 for j in [-1,1]:
  for i in range(75):
   c=pick(['8b6643','785338','996e4b'])
   b(j*6,1+i*.16,.07,.14,.15,R(.8,1.1),c,0,.15,.7)
   if abs(i-37)>5:b(-6+i*.16,7+j*6,.07,.15,.14,R(.8,1.1),c,0,.15,.7)
 c='d6c9af'
 b(0,7,.1,6.8,6.24,4.85,c,5,1.1,3.4)
 for l in range(3):
  for j in range(5):
   x=-2.6+j*1.3;z=1+l*1.31
   for k in [-1,1]:
    b(x,7+k*3.13,z,.23,.05,.54,'393b33',0,1.1,3.4)
    b(k*3.41,7+x,z,.05,.23,.54,'393b33',0,1.1,3.4)
 for k in [-1,1]:
  for q in [-2,0,2]:
   b(q,7+k*3.16,.1,.24,.21,4.85,'e6d9bf',5,1.1,3.4)
   b(k*3.44,7+q,.1,.21,.24,4.85,'e6d9bf',5,1.1,3.4)
  for j in range(15):
   b(j*.446-3.1,7+k*3,4.94,.27,.24,.34,c,5,1.1,3.4)
   b(k*3.26,4.2+j*.4,4.94,.24,.24,.34,c,5,1.1,3.4)
  for j in [-1,1]:
   b(k*3.24,7+j*3,.12,1.12,1.12,5.78,c,5,1.64,3.34,'tube' if k+j==2 else 'box')
   b(k*3.24,7+j*3,5.89,1.37,1.37,1.5,'514a42',0,1.64,3.34,'cone')
 b(0,3.81,.22,1.12,.24,2.05,'583a24',0,1.1,3.4)
 for i in range(10):
  b(0,3.36-i*.19,.1,1.16,.21,.8-i*.079,'ad9b82',5,1.1,3.4)
 for j in [-1,1]:b(j*1.57,7,4.96,2.67,5.38,1.06,'55483b',6,1.2,3.3,'roof')
 b(0,7,4.95,6.1,5.5,.12,'776450',5,1.1,3.4)
def tudor():
 land()
 for i in range(-16,17):
  for j in range(14):
   x=i*1.8;y=1.53+j*1.99
   if not i:continue
   house(x,y,R(-5,5),2)
   if j<6:house(x,-12-y,R(-3,6),2)
 for j in range(12):
  y=-11.5+j
  t=-.6+j*.13
  b(0,y-.48,.05,3,.27,1.42,'c5ac87',5,t)
  for k in range(9):
   h=.54-.43*sin(k*pi/8)
   b(0,y-.4+k*.1,1.46-h,2.97,.11,h,'bca78a',0,t)
  b(0,y,1.43,2.94,1,.19,'b8a182',5,t)
  if j in [3,9]:continue
  for side in [-1,1]:
   x=side*1.15;h=R(1.57,2.89);u=1.03+j*.41+R(0,.8)
   b(x,y,1.62,1,.91,h,'e9d2ac',9,u)
   b(x,y,1.62+h,1.09,1.15,.6,pick(['943e2e','6b4430','4c4e48']),6,u,1,'roof',pi/2)
   for z in [0,h*.5,h]:b(x,y,1.62+z,1.06,.98,.067,'462b1b',0,u)
   for a in [-1,1]:
    for m in [-1,1]:b(x+a*.48,y+m*.45,1.62,.078,.075,h,'402619',0,u)
   b(x,y+.29,1.62+h,.15,.15,.71,'683b28',1,u)
 for i in range(11):ship((-1 if i%2 else 1)*(6+i*1.65),R(-10,-2),-2,.21)
 for x,y in [(6,4),(-12,8),(12,11),(-6,16)]:
  b(x,y,.1,1.84,1.82,4.23,'a1957d',1)
  b(x,y,4.33,2,2,4.6,'445055',k='cone')
def wren():
 land()
 for i in range(-14,15):
  for j in range(14):
   x=i*2.05;y=1.1+j*2.2
   if abs(x)<6 and y<17:continue
   house(x,y,R(-4,4),3,1.35)
 for j in range(7):ship(-17+j*5,R(-9,-1))
 c='e3d6bc';top='697b7a'
 b(0,9,.09,10,13,.23,'b3a58c',5,-3)
 for w,d in [(4.6,11),(8.8,3.2)]:
  b(0,9,.32,w,d,3.26,c,1,.2,2.8)
  b(0,9,3.58,w+.22,d+.22,.21,c,0,.2,2.8)
  b(0,9,3.78,w,d,.73,top,0,.2,2.8,'roof')
 for side in [-1,1]:
  x=1.84*side
  b(x,3.57,.34,1.23,1.3,4.72,c,1,1.5,2.8)
  for j in range(4):b(x,3.57,2.1+j,1.36,1.47,.14,c,0,1.5,2.8)
  b(x,3.57,5.22,.92,.92,.87,c,1,1.5,2.8,'tube')
  b(x,3.57,6.09,1.06,1.06,.65,top,0,1.5,2.8,'dome')
  b(x,3.57,6.74,.08,.08,.44,'d8a341',0,1.5,2.8)
 for i in range(11):
  b(-2.25+i*.45,2.19,.31,.21,.21,3.46,'fff0cf',0,.3,2.7,'tube')
 for z in [1.98,3.72]:b(0,2.25,z,4.9,.65,.17,c,0,.3,2.7)
 for z,diam,h in [(3.4,4.86,.49),(3.89,4.12,2.02),(5.91,4.75,.22),(6.13,4.24,.84),(6.97,4.58,.19)]:
  b(0,9,z,diam,diam,h,c,1,2.1,2.54,'tube')
 for j in range(32):
  a=j*pi/16;b(2.25*cos(a),9+2.25*sin(a),3.89,.205,.205,2.02,'fff1cc',0,2.1,2.54,'tube')
 b(0,9,7.16,4.46,4.46,2.48,top,0,3.6,2.3,'dome')
 for z,w,h in [(9.64,.89,.13),(9.77,.63,.73),(10.5,.81,.13),(10.63,.43,.42),(11.05,.06,.48)]:
  b(0,9,z,w,w,h,'dfc584',0,4.74,1.47,'tube')
 b(0,9,11.39,.4,.05,.055,'ffd474',0,4.74,1.47)
def west():
 land()
 for j in range(14):
  for i in range(-18,19):
   x=i*2.2;y=1+j*2.46
   if abs(x)<14 and y<9:continue
   if R(0,1)<.15:tree(x,y)
   else:house(x,y,R(-3,3),3,1.44)
 for j in range(9):ship(-19+j*5,R(-10,-2),speed=.53,steam=True)
 c='d9b57c';gold='ffd483';dark='454848'
 b(0,4,.08,27,8,.22,'b1a58c',5)
 b(0,4,.3,20,5,3.1,c,1,0,3.34)
 b(0,4,3.4,5.1,20,1.5,dark,0,0,3.34,'roof',pi/2)
 for j in range(61):
  x=j/3-10
  b(x,1.37,.36,.075,.31,3.27,'f9d28a',0,0,3.34)
  if j%3==0:b(x,1.38,3.63,.14,.14,.68,c,0,0,3.34,'cone')
 for z in [1.1,2.36,3.36]:b(0,1.25,z,20.21,.17,.12,gold,0,0,3.34)
 for x,h in [(-9.54,7.4),(-4,4.6),(1,4.74),(6.43,8.3),(9.4,5.1)]:
  y=1.4;t=1.1 if h<7 else 2.14
  b(x,y,.3,1.63,1.63,h,c,1,t,3.79)
  for u in [-1,1]:
   for v in [-1,1]:
    b(x+u*.79,y+v*.79,.3,.16,.16,h+.39,gold,0,t,3.79)
    b(x+u*.79,y+v*.79,h+.68,.24,.24,.73,dark,0,t,3.79,'cone')
  for z in [.5,1.5,h-1.58,h+.25]:b(x,y,z,1.85,1.85,.16,gold,0,t,3.79)
  if h<8:continue
  b(x,y,h+.39,1.66,1.66,1.44,dark,0,t,3.79,'cone')
  b(x,y,h+1.41,.61,.61,.61,c,1,t,3.79)
  b(x,y,h+2.02,.81,.81,1.42,dark,0,t,3.79,'cone')
  b(x,y,h+3.44,.067,.067,.54,gold,0,t,3.79)
  for k in range(48):
   a=k*pi/24
   b(x+.65*cos(a),y-.849,h-.61+.65*sin(a),.108,.07,.112,'573d27',0,t,3.79)
   b(x+.55*cos(a),y-.901,h-.61+.55*sin(a),.37,.073,.34,'fff5d7',0,t,3.79)
  b(x,y-.923,h-.86,1.05,.082,.62,'fff5d7',0,t,3.79)
  for k in range(12):
   a=k*pi/6
   b(x+.539*cos(a),y-.99,h-.61+.539*sin(a),.065,.05,.068,'36261a',0,t,3.79)
  for k in range(14):
   b(x+.021*k,y-.99,h-.61+.025*k,.048,.043,.057,'222022',0,t,3.79)
   b(x-.022*k,y-.99,h-.61+.013*k,.059,.052,.052,'222022',0,t,3.79)
 for j in range(10):
  b(11.8,-11+j*1.25,.06,.55,.43,1.18,'8d886a',0,3,3)
 b(11.8,-5.36,1.23,1.28,14,.31,'446959',0,3,3)
def shot(i,t):
 f=t/(T[i+1]-T[i]);label=names[i];year=t
 if i==0:
  yr=np.interp(t,[0,2,3.8,8.4,11],[43,47,55,125,200])
  eye=(-10+f*18,-24+f*16,16-5*f);tar=(0,1+6*f,0)
  if t>2.2:label='ROMAN LONDINIUM'
 elif i==1:
  yr=1078+22*f;eye=(13-21*f,-12,12-f*3);tar=(0,7,2.4)
 elif i==2:
  yr=np.interp(t,[0,2.5,9],[1209,1280,1600]);eye=(17-5*f,-19-2*f,9+5*f);tar=(0,-6+.8*f,1.6)
 elif i==3:
  yr=1675+35*f;eye=(-14+f*24,-17+6*f,12+2*f);tar=(0,8,2.7+f*1.3)
 elif i==4:
  yr=1840+20*f;eye=(18-16*f,-27+6*f,14-2*f);tar=(1+4.15*f,2,5.3)
 elif i==5:
  yr=np.interp(t,[0,5.6,7],[1886,1894,1900]);year=yr;eye=(-10+f*15,-21-4*f,9+4*f);tar=(.4,-4,1.5);t=3+f*1.6
 else:
  yr=np.interp(t,[0,2,4,6,7.8,9],[1900,1950,1990,2010,2026,2026]);year=yr;eye=(5+f*6,-25-17*f,13+f*19);tar=(.4+f*4,-4+f*13,1.5);t=4.6+f*5.4
 im=E.render(year,t,np.array(eye,dtype=float),np.array(tar,dtype=float),53)
 return im,round(yr),label
def initall():
 E.init({},1080,1920)
if __name__=='__main__':
 initall();sheet=Image.new('RGB',(4*270,2*480))
 for j,(i,t) in enumerate([(0,0),(0,9),(1,6),(2,8),(3,7),(4,8),(5,6),(6,8.8)]):
  setup(i);im,_,_=shot(i,t)
  sheet.paste(im.resize((270,480)),((j%4)*270,(j//4)*480))
 sheet.save('check.jpg',quality=93)

