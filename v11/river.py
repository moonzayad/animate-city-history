from math import hypot
from eras import *
import eras as A,inspect,textwrap
G=A.G=defaultdict(list);A.r=random.Random(22);R=A.R=A.r.uniform;pick=A.pick=A.r.choice
def piece(fn,start,end,x,t,scale=1,stop=99):
 A.G=defaultdict(list)
 src=inspect.getsource(fn);src=src[src.index(start):]
 if end:src=src[:src.index(end)]
 exec(textwrap.dedent(src),globals())
 for k,vs in A.G.items():
  for v in vs:
   v[0]+=x;v[9]=t+scale*max(0,v[9]);v[10]*=scale;v[11]=stop
   if fn in (norman,wren,west,rome,tudor):
    step=min(.95,v[2]/{norman:6,wren:11,west:10,rome:2.8,tudor:4.3}[fn])
    v[9]+=step*v[10]*.82;v[10]*=max(.14,1-step)
   if fn==tudor and v[2]>=1.6:v[11]=32.8 if v[1]>-3 else 39
   G[k].append(v)
 A.G=G
land(True)
piece(rome,' for i in range(22):',' b(-2,13',2,0,1.2,16)
piece(rome,' b(0,10,.1,9.4',None,0,1,1,11.4)
piece(norman,' for j in [-1,1]:\n  for i in range(75)',None,15,12)
piece(tudor,' for j in range(12):',' for i in range(11)',0,16.5,1.22,42)
piece(wren," c='e3d6bc'",None,-15,35.8,.67)
piece(west," c='d9b57c'",None,-41,41)
for k,vs in town.items.items():
 for v in vs:
  x,y=v[:2];a=v.copy()
  if v[9]>=1886 and sum(v[9:11])==1894 and abs(y+6)<1:
   a[0]=16-y;a[1]=x-town.river(-6)-6;a[12]+=pi/2;a[9]=47+(v[9]-1886)*.5;a[10]*=.5
  elif v[9]>=1966 and (v[13]==2 or v[9]==2009) and abs(x)<24 and abs(y)<23:
   a[0]=10-y;a[1]=x if x>0 else x-10;a[9]=np.interp(v[9],[1966,1999,2016],[52,54,57]);a[10]=1.55
  else:continue
  G[k].append(a)
for j in range(-25,50):
 b(0,j*.66-12*(j<0),.08,1.3,.68,.08,'dabc84',5,2.7+abs(j)*.066,.42)
for side in [-1,1]:
 for j in range(1,94):
  x=j*.68*side;t=4+j*.13
  for y in [.56,4.5,16.25,-12.68]:
   if 8<x<22 and y==4.5:continue
   b(x,y,.08,.71,.69,.064,'d7b987',5,t+(y<0)*10,.46,stop=11.1 if y>1 else 99)
  if j%10==0 and not 8<x<22:b(x,18,.08,.66,34,.06,'bbab84',5,36+t*.19,.8)
# architecture in local plot coordinates
def site(x,y,angle,t,end):
 def put(u,v,z,w,d,h,c,m=0,k='box',a=0):
  phase=min(.94,z/4+(.23 if k=="roof" else 0)+(.09 if m==14 else 0))
  b(x+u*cos(angle)-v*sin(angle),y+u*sin(angle)+v*cos(angle),z,w,d,h,c,m,t+phase*.61,.16 if h<.5 else .38,k,angle+a,stop=end)
 return put
wood='432919'
def hall(x,y,a,t,end,scale):
 P=site(x,y,a,t,end)
 w=scale*R(1.16,1.75);d=w*R(1.22,1.94);h=R(.48,.77)
 P(0,0,.1,w,d,h,pick(['a87d49','7d5632','bba175','c09a68']),14)
 P(0,0,h+.08,w+.45,d+.43,w*.75,pick(['b88d47','98723b','caab65','957041']),13,'roof')
 P(0,0,h+w*.75+.04,.16,d+.46,.12,'674621')
 for j in [-1,1]:
  P(0,j*d*.51,.1,.39,.07,.56,'372213')
  for i in range(5):P(j*w*.5,(i-2)*d*.242,.09,.085,.093,h+.04,wood)
  P(j*(w*.5+.32),0,.1,.067,d+.9,.26,'80532a')
for i in range(85):
 x=R(-18,18);y=R(1.7,17)
 if abs(x)<1.5 or any(hypot(x-a,y-c)<3.4 for a,c in globals().get('ham',[])):continue
 globals().setdefault('ham',[]).append((x,y))
 hall(x,y,R(-1,1),11.78+R(0,.69),R(15,17),R(.64,1.07))
for i in [-1,1]:
 for j in range(6):
  x=i*(3.1+j*4.3);y=R(2.1,2.55)
  P=site(x,y,0,6.55+j*.48,11.04)
  if (i+j)%3==0:
   hall(x,y,.1,6.42+j*.48,11.06,.8)
   continue
  for u in [-1.37,1.37]:
   P(u,0,.11,1,2.68,.79,'d9bc91',14)
   P(u,0,.88,1.2,2.94,.45,'a14322',6,'roof')
  P(0,1,.1,3.81,.83,1.14,'f0cf9f',9)
  P(0,1,1.22,1,4,.42,'b74928',6,'roof',pi/2)
  for k in range(6):P(-.85+k*.34,-.96,.1,.083,.083,.69,'ebce9d')
  P(0,-.96,.77,1.97,.55,.13,'c0592f')
 for j in range(4):
  for k in range(4):
   x=i*(7+j*3.65);y=6.42+k*3.14
   P=site(x,y,0,7+j*.45+k*.42,11.1)
   P(0,0,.1,2.81,1.8,.95,'d7ba87',9)
   P(0,0,1.05,2.03,3.06,.52,'a54928',6,'roof',pi/2)
# parish clusters
parishes=[(-6,6),(-14,11),(6,11),(3,18),(-22,3),(10,-18),(-9,-16)]
for x,y in parishes:
 t=15+abs(x)*.32;end=34 if y>0 else 47
 P=site(x,y,R(-.42,.42),t,end)
 P(0,0,.1,1.6,3.4,1.83,'aa9778',5)
 P(0,0,1.91,1.82,3.61,.91,'534f45',6,'roof')
 P(0,0,.1,3.34,1.25,1.57,'bcad92',5)
 P(0,0,1.67,1.46,3.55,.76,'4f5151',6,'roof',pi/2)
 P(0,-1.42,.1,1.31,1.26,3.89,'bdab8e',5)
 for u in [-.32,0,.32]:P(u,-2.06,2.84,.13,.06,.65,'312a20')
 P(0,-1.42,3.96,1.72,1.71,R(2.18,3.9),'384245',0,'cone')
 for j in range(7):
  for u in [-1,1]:P(.82*u,-1.32+j*.47,.69,.07,.17,.94,'332b21')
# cathedral before the Great Fire
P=site(-15,9,0,17,34.31)
for w,d in [(3.62,11),(8.1,3)]:
 P(0,0,.1,w,d,3.21,'bea98b',5);P(0,0,3.31,w+.18,d+.15,1.54,'495053',6,'roof')
P(0,0,3.2,2.51,2.51,3.73,'b6a484',5)
site(-15,9,0,17,24.7)(0,0,6.92,2.8,2.8,5.88,'4a4944',0,'cone')
for i in range(11):
 for u in [-1,1]:
  P(u*1.86,i-5,.1,.39,.18,3.36,'d6c4a1',5)
  P(u*1.84,i-4.55,.93,.09,.39,1.82,'383c39')
def merchant(P,w,d,floors):
 h=.11;plaster=pick(['dfc28b','dbc4ac','c69d75','eee1bf','ac7954'])
 for i in range(floors):
  height=R(.62,.89);w+=.062;d+=.09
  P(0,0,h,w,d,height,plaster,14)
  P(0,0,h,w+.062,d+.09,.089,wood)
  for j in [-1,1]:
   for u in [-.47,0,.47]:P(u*w,j*d*.507,h,.058,.059,height,wood)
   for u in [-.24,.24]:
    P(u*w,j*d*.52,h+.22,w*.28,.048,height*.46,'35291e')
    P(u*w,j*d*.54,h+.22,.031,.04,height*.46,'9e7a4f')
   P(j*w*.51,0,h,.064,.083,height,wood)
  h+=height
 P(0,0,h,w+.08,d+.12,.088,wood)
 P(0,0,h+.05,w+.21,d+.27,R(.45,.87)*w,pick(['554841','78361e','633a25','473e38','8a482d','5a5552']),6,'roof')
 P(w*.32,d*.24,h,.18,.2,R(.66,1.26),'743a28',5)
 if R(0,1)<.56:P(0,-d*.51,.65,w,.51,.12,pick(['aa542b','866333','565334']))
# winding plots grouped around lanes
for side in [-1,1]:
 for row in range(10):
  x=1.23
  while x<31:
   w=R(.78,1.73);x+=w/2
   X=x*side;y=2.23+row*2.55+.6*sin(x*.46+row)+R(-.18,.18)
   a=side*.27*cos(x*.46+row)+R(-.11,.11)
   x+=w/2+pick([.19,.23,.38,1.45])
   for Y in [y,-12-y]:
    if 8<X<22 and 0<Y<15 or abs(X+15)<5.5 and 0<Y<16 or any(hypot(X-u,Y-v)<2.51 for u,v in parishes):continue
    if Y<0 and (row>4 or R(0,1)<.25):continue
    t=13.45+abs(X)*.255+row*.53+R(0,1.55)
    if t<26 and R(0,1)<.29:hall(X,Y,a,t,24+R(0,2),.65);t=26.2
    if t>30:continue
    merchant(site(X,Y,a if Y>0 else -a,t,(min(35.48,34.04+max(0,3-X)*.059+Y*.026) if -17<X<5 and Y<14 else 36.8+abs(X)*.108) if Y>0 else 41),w*.87,R(1.05,1.78),pick([1,2,2,3,3,4]))
# later brick terraces, slate mansards and chimney pots
for i in range(-29,30):
 for j in range(-7,14):
  x=i*2.09;y=2.27+j*2.36 if j>=0 else -12+j*2.36
  if not i or (abs(x-15)<7 and 0<y<15) or (abs(x+15)<6 and 0<y<17) or (abs(x+41)<14 and 0<y<10) or j==1 or R(0,1)<.12:continue
  t=R(35.75,38.35)+abs(i)*.13 if y>0 else R(41.5,44.8)
  P=site(x+.17*sin(j),y+.23*cos(i),.14*sin(i),t,99)
  h=R(1.26,3.93);w=R(1.55,2.06)
  P(0,0,.1,w,1.73,h,pick(['95563d','ab7152','90573d','b49776','734536']),1)
  P(0,0,h+.1,w+.093,1.88,.16,'cebb98',5)
  if (i+j)%4:P(0,0,h+.25,1.76,w,R(.27,.64),'494b50',6,'roof',pi/2)
  P(w*.4,.31,h,.26,.38,1.03,'804b37',5)

for i in range(26):
 b(0,-11.8+i*.47,.69,1.63,.48,.25,'9c9588',5,42+i*.035)
 if i%5==2:b(0,-11.8+i*.47,.08,1.52,.41,.63,'968676',5,42+i*.035)
for j in range(235):
 x=A.pick([-1,1])*R(.67,1.61);y=R(-2.81,-.12);m=j%7==0
 b(x,y,R(3.9,4.8) if m else R(2.2,3.86),.95 if m else .34,.89 if m else .38,R(.91,1.97),'dc5012',12 if m else 11,28.7-y*.45+R(0,.65),.51,'tree',stop=33+R(0,.68))
def vessel(kind,x,y,t,end,s,v):
 def p(a,l,z,w,d,h,c,k='box',rot=0,m=43):
  b(x+a*s-v*t,y+l*s,z*s+.12,w*s,d*s,h*s,c,m,t,.2,k,rot,(v,0),end)
 p(0,0,0,1,1,1,'ffffff','@'+kind,0,41)
 if kind=='cog':
  p(0,0,.36,.095,.095,2.46,'503523')
  p(0,0,2.52,.065,1.76,.07,'764324')
  p(0,0,0,1,1,1,'ffffff','@canvas',0,42)
  p(-1.31,0,.78,.69,.88,.24,'754024')
  for j in [-1,1]:p(-1.31,j*.42,1,.73,.06,.26,'aa7445')
 elif kind=='steamer':
  p(0,0,.55,2.42,.81,.52,'e5dbc2')
  p(0,0,1.07,2.65,.88,.08,'383538')
  p(-.36,0,1.15,.31,.32,.74,'973f25')
  p(-.36,0,1.89,.32,.33,.12,'231e19')
  for j in range(7):p(-.98+j*.32,0,.78,.19,.83,.17,'364647')
 elif kind=='barge':
  for j in range(6):
   for side in [-1,1]:p(-1.15+.45*j,.21*side,.35,.41,.38,.25,'aaa18e')
 else:
  for j in range(4):p(-.9+.56*j,0,.37,.17,.75,.055,'af8056')
for spec in [('barge',6,-7,6,11.4,.69,.37),('wherry',17,-4,13,24,.57,-.31),('cog',4,-6.4,17,27,1,.26),('cog',-16,-9,18,26,.68,.35),('wherry',-27,-4,24,35,.73,.32),('wherry',8,-5,26,35,.71,.31),('wherry',-8,-6,39,46,.71,.32),('steamer',31,-8,42,53,.78,-.28),('steamer',-50,-8,42,50,.74,.43)]:vessel(*spec)
# Site life and event layers
def blaze(x,y,z,t,end,n=19):
 for j in range(n):
  smoke=j%4==0
  b(x+R(-.62,.62),y+R(-.52,.52),z+(.9 if smoke else 0),.88 if smoke else .4,.82 if smoke else .41,R(.7,1.75),'eb6922',12 if smoke else 11,t+R(0,.3),.4,'tree',stop=end)
def ruin(x,y,t,end):
 b(x,y,.09,1.76,1.75,.105,'403630',5,t,.5,stop=end)
 for _ in range(7):b(x+R(-.61,.61),y+R(-.61,.61),.17,.55,.24,R(.11,.48),'554437',5,t,.6,a=R(-2,2),stop=end)
for i in [-1,1]:
 for j in range(10):
  x=i*R(1.65,12);y=R(1.5,8)
  t=5.2+abs(x)*.055
  hall(x,y,R(-.74,.74),3.4+j*.09,t,R(.6,.91))
  blaze(x,y,.51,t,6.25,9)
  ruin(x,y,t,6.88)
for i in range(-18,19):
 if abs(i)<2:continue
 b(i,17,.1,1.02,.56,1.65,'b6a07d',5,9.5+abs(i)*.04,.5,stop=17)
 for a in [-.3,.3]:b(i+a,17,1.73,.29,.54,.36,'c3b197',5,9.5+abs(i)*.04,.5,stop=17)
 if i%5==0:b(i,17,.1,1.61,1.55,2.62,'a48c6b',5,10,.61,'tube',stop=18)
for i in range(55):
 x=R(-15,14);y=R(1,14)
 tree(x,y,R(.53,1.15),11.24,13.75)
# market stalls, quay cargo, striped awnings
def stall(x,y,z,t,end):
 c=pick(['984231','2c6768','b17d34','773735'])
 for u in [-.44,.44]:
  for v in [-.29,.29]:b(x+u,y+v,z,.046,.05,.65,'59361d',0,t,.4,stop=end)
 b(x,y,z,.91,.52,.28,'865532',5,t,.4,stop=end)
 for j in range(7):b(x-.45+j*.15,y,z+.62,.151,.85,.095,c if j%2 else 'efdbab',0,t,.4,stop=end)
for i in range(-10,11):
 if not i:continue
 x=i*1.29
 b(x,-.48,.1,1.24,1.65,.2,'906240',5,13+abs(i)*.5,stop=46)
 for j in [-.48,.48]:b(x+j,-1.23,.11,.092,.092,.55,'573929',0,15,stop=46)
 for j in range(3):b(x+R(-.4,.4),R(-1,-.55),.3,.29,.3,R(.25,.58),'a87239',5,17,1,'tube',stop=45)
 for start,end in [(17,19.6),(21.3,32.1),(37,43)]:stall(x,-.12,.29,start,end)
for i in range(12):
 stall(-4-i*1.47,-6+sin(i)*.7,.16,36.4,38.2)
for i in range(8):
 x=R(-9,9);v=.66;y=pick([.63,-12.59])
 def cart(a,z,w,h,c,l=0,d=.29):
  b(x+a-v*15,y+l,z,w,d,h,c,0,15,.41,v=(v,0),stop=47)
 cart(0,.29,.77,.39,'905831',d=.54)
 for j in [-1,1]:
  cart(0,.14,.41,.42,'392b1b',j*.29,.069)
  for a in [.68,1.07]:cart(a,.13,.069,.34,'392519',j*.09,.06)
 cart(.86,.42,.65,.31,'65341c');cart(1.13,.61,.2,.33,'65341c');cart(1.26,.81,.28,.16,'65341c')
# Scaffolds and masonry
for x,y,t,end,width,height in [(15,3.48,12,16,8,5),(-15,1.9,34.6,39.5,6,5),(-41,.86,41,45,20,4)]:
 for j in range(width+1):b(x-width/2+j,y,.1,.065,.081,height,'734927',0,t,.75,stop=end)
 for j in range(height):b(x,y,.7+j,width,.34,.075,'99693a',0,t+j*.21,.6,stop=end)
for i in range(33):
 x=R(-12,4);y=R(1,10);t=33.45+(.24*(5-x)+y*.15)*.22
 blaze(x,y,1.13,t,35.26,28);ruin(x,y,t,36.9)
# riverside mills, chimney smoke, steamer
for i in range(7):
 x=-29+i*1.8
 b(x,1.4,.13,1.6,2.25,2.3,'894938',1,40,.77,stop=53)
 b(x,1.4,2.43,1.75,2.41,.72,'474541',6,40,.77,'roof',stop=53)
 b(x,2.2,.1,.46,.46,5.47,'894d35',5,40,1,'tube',stop=53)
 for j in range(9):b(x+j*.03,2.2,5.42,.65,.65,.86,'665447',12,41,.7,'tree',stop=53)
for x,z,w,d,h,c in [(0,.11,4,1,.54,'292326'),(0,.65,3,.86,.56,'eee1bc'),(0,1.2,3.4,.95,.1,'362925'),(-.6,1.3,.31,.33,.86,'9d3522'),(.48,1.3,.31,.33,.86,'9d3522')]:
 b(-110+x,-6,z,w,d,h,c,0,39,.7,v=(1.75,0),stop=54)
# Blitz and reconstruction
for i in range(11):
 x=24+i*1.64
 b(x,1.55,.09,1.51,2.65,2.71,'874b36',1,44,1,stop=52.48)
 b(x,1.55,2.8,1.65,2.83,.72,'403a35',6,44,1,'roof',stop=52.48)
 blaze(x,1.22,1.62,52.03+i*.045,53.13,24);ruin(x,1.55,52.77,54.17)
 b(x,1.55,.11,1.5,2.62,3.3,'afa595',1,53.83,1.32)
# Ferris wheel at the south bank
for j in range(140):
 a=j*pi/70
 b(-32+4*cos(a),-14,5+4*sin(a),.23,.15,.21,'f0efdf',0,54.4,1.4)
 if j%7==0:
  b(-32+4*cos(a),-14,5+4*sin(a),.49,.4,.37,'9cbabe',2,54.4,1.4,'dome')
  for k in range(36):b(-32+k*.11*cos(a),-14,5+k*.11*sin(a),.065,.07,.09,'dddeda',0,54.4,1.4)
for j in range(45):
 for u in [-1,1]:b(-32+u*(1-j/45),-14,.1+j*.11,.18,.18,.14,'e6e9dc',0,54.4,1.4)


for i in range(15):
 x=-11+i*1.52
 if abs(x)<1:continue
 b(x,14.95,.12,1.54,.58,1.94,'c7b494',5,9.47,.45,stop=11.36)
 for z in [-.55,0,.55]:b(x+z,14.95,2.06,.32,.57,.33,'ccb896',5,9.47,.45,stop=11.36)
for j in range(110):
 x=R(-42,38);y=pick([R(-23,-14),R(17,27)])
 tree(x,y,R(.83,1.54),-3,42)
for j in range(33):
 x=R(-13,-2);y=R(1,9)
 ruin(x,y,34.75,37.22)
for j in range(16):
 x=-13+j*1.4
 for t0,t1 in [(18,19.35),(22,31.6)]:
  for m in range(3):
   b(x,-.84+m*.18,.31,.37,.21,.42,'946239',5,t0,.38,stop=t1)
# bridge shopfronts and gables
for j in range(12):
 if j in [3,9]:continue
 for u in [-1,1]:
  y=-11.5+j
  P=site(1.15*u,y,pi/2,17.91+j*.49,32.8 if y>-3 else 39)
  for z in [1.74,2.42,3.08]:
   P(0,-u*.54,z,.93,.09,.083,'30201a')
   for l in [-.33,0,.33]:P(l,-u*.54,z,.04,.08,.62,'3c2315')
  P(0,-u*.68,2.33,.82,.42,.085,pick(['8b4229','c49754','5c6444']))
for i in range(11):
 x=-14+i*2.49
 for y in [2,7,13]:
  if abs(x)<1:continue
  tree(x,y,R(.65,1.42),-3,3.31+abs(x)*.22)
# Extra time for building sequences on the same representative riverside plot.
holds=[10.7,20.45,37.4,55.5,84.5]
starts=[u+6*i for i,u in enumerate(holds)]
def timeline(now):
 return now-sum(min(6,max(0,now-u)) for u in starts)
X,Y=3.44,2.63
# Clear plots as whole units for nearby construction
for name,arr in G.items():
 clean=[]
 for q in arr:
  x,y,z,w,d,h=q[:6];t=q[9]
  if .89<x<5.94 and .68<y<4.76 and w<5 and d<5 and q[13] not in (11,12) and not (3<t<6):continue
  clean.append(q)
 G[name]=clean
def build(which,at,expire):
 roman,saxon,tudor,brick,modern=[which==i for i in range(5)]
 W=[3.82,2.82,2.72,3.84,3.42][which];D=[2.6,3.86,3.46,3.13,3.24][which]
 F=[1,1,3,3,8][which];H=[1.52,1.24,1.17,1.21,.88][which]
 beam=['72492b','674122','341d11','583627','9ea6a7'][which]
 wall=['e5bf88','b18b54','f3dcac','a7492d','487b94'][which]
 def add(t,x,y,z,w,d,h,col,m=0,k='box',rot=0,end=None):
  b(X+x,Y+y,z,w,d,h,col,m,200+at+t,.09,k,rot,stop=200+(expire if end==None else at+end))
 # Stone footings and individual floor boards
 for j in range(10):
  for sign in [-1,1]:
   add(.12+j*.039,(j-4.5)*W/10,sign*D/2,.1,W/10+.012,.22,.23,beam if saxon else '968269',5)
   add(.12+j*.039,sign*W/2,(j-4.5)*D/10,.1,.22,D/10+.01,.23,beam if saxon else '8b795e',5)
  add(.42+j*.033,(j-4.5)*W/10,0,.25,W*.098,D,.085,'a1815a' if not modern else '858e91')
 for f in range(F):
  z=.33+f*H;start=.73+f*(3.49/F);dt=3.49/F
  width=W+.16*f*tudor
  # uprights, ties, diagonal braces and decks
  for sign in [-1,1]:
   for j in range(5):
    x=width*(j/4-.5)
    if not brick:add(start+j*dt*.045,x,sign*D/2,z,.113,.125,H,beam)
    if j not in [0,4] and not brick:add(start+.08*dt+j*dt*.045,sign*width/2,D*(j/4-.5),z,.125,.113,H,beam)
    if not brick:add(start+dt*(.25+j*.04),x,0,z+H-.091,.09,D+.15,.1,beam)
   if not brick:add(start+dt*.24,0,sign*D/2,z+H-.1,width+.12,.14,.132,beam)
   if tudor or saxon:
    for j in [-1,1]:add(start+dt*.38,j*width*.38,sign*(D*.5+.061),z+.06,width*.218,.074,H-.16,beam,0,'brace' if j==1 else 'backbrace')
  if brick:
   for row in range(8):
    for j in range(8):
     for side in [-1,1]:
      if (j in (1,2,5,6) and 1<=row<=5) or (f==0 and j in (3,4) and row<6 and side<0):continue
      add(start+dt*(row*.092+j*.017),(j-3.5)*W/8,side*D/2,z+row*H/8,W/8-.006,.145,H/8-.009,pick(['96472e','a35439','8d422c','ae5942']),5)
    for side in [-1,1]:add(start+dt*row*.103,side*W/2,0,z+row*H/8,.16,D,H/8-.008,wall,5)
   for side in [-1,1]:
    for j in [-1,1]:
     x=j*W*.25
     add(start+dt*.72,x,side*D/2,z+.16,.95,.082,.74,'253238')
     for u in [-.43,0,.43]:add(start+dt*.85,x+u,side*(D/2+.06),z+.14,.042,.056,.81,'efdfbf')
     for u in [.15,.55,.93]:add(start+dt*.85,x,side*(D/2+.06),z+u,.95,.052,.044,'efdfbf')
   if f==0:add(start+dt*.87,0,-D/2,z,.94,.094,.91,'27332c')
  else:
   for j in range(4):
    for sign in [-1,1]:
     x=(j-1.5)*width/4
     tt=start+dt*(.52+.083*j) if not modern else 3.33+f*.24+j*.052
     add(tt,x,sign*D/2,z+.02,width/4-.065,.077,H-.11,wall,2 if modern else 14)
     add(tt,sign*width/2,(j-1.5)*D*.25,z+.02,.079,D*.25-.071,H-.11,wall,2 if modern else 14)
     if not modern and (not saxon or j==2):
      door=f==0 and j==2
      add(tt+.11,x,sign*(D/2+.048),z+(.02 if door else .35),width*.144,.061,H*(.8 if door else .46),'322619')
      if not door:add(tt+.16,x,sign*(D/2+.082),z+.35,.035,.03,H*.46,'d9b575')
  if f<F-1 or modern or brick:add(start+dt*.91,0,0,z+H-.03,width+.2,D+.19,.09,'ababa0' if modern else 'c2aa85' if brick else beam)
 top=.33+F*H
 if not modern:
  rw=width+.38;rh=[.88,1.69,1.61,.72,0][which]
  for j in range(7):
   y=(j-3)*D/6
   for sign in [-1,1]:
    add(3.98+j*.09,sign*rw*.25,y,top,rw*.5,.081,rh,beam,0,'brace' if sign<0 else 'backbrace')
  for j in range(14):
   add(4.68+j*.071,0,(j-6.5)*(D+.44)/14,top,rw,(D+.44)/14+.008,rh,pick(['b78543','bf954d','c39b54']) if saxon else ['b34e28','','683729','494444'][which],13 if saxon else 6,'roof')
  if tudor or brick:
   for j in range(7):add(4.8+j*.12,.31*W,.24*D,top+j*.19,.39,.45,.19,'8d402a',5)
  if roman:
   for j in range(6):add(4.1+j*.17,(j-2.5)*.65,-1.92,.1,.17,.17,1.39,'e9cda3',0,'tube')
   add(5.28,0,-1.69,1.49,3.99,.92,.21,'a63e1d')
 else:add(5.56,0,.13,top,1.55,1.67,.38,'6b7276',5)
for j,at in enumerate(starts):build(j,at,[22,40,68,103,140][j])


keys=np.array([
[0,-26,-23,16,0,-6,0,56],[4,-9,-20,10,0,-5,0,49],[8,1,-10,10,0,6,0,53],[10,5,-2,6,0,10,1,48],[13,16,-13,16,13,5,1,62],[16,24,-8,9,15,7,2,51],[19,16,-14,12,1,-6,1,57],[22,10,-13,4.4,5.3,-6.4,1.5,47],[24,5,-14,6,1,-7,2,61],[26,0,-12,5,0,-4,2,59],[28,-4,-9,7,0,-2,2,55],[31,-12,-5,6,0,-1,3,55],[34,-10,-16,15,-4,1,2,63],[38,-9,-15,14,-15,9,3,49],[41,-23,-10,12,-16,9,5,52],[44,-43,-22,16,-39,4,3,61],[46,-45,-16,10,-35,2,5,48],[48,-25,-25,24,-10,-5,1,66],[50,10,-24,15,20,-6,2,57],[52,31,-13,7,22,-6,2,49],[55,27,-22,17,4,6,2,56],[57,14,-33,19,2,2,4,57],[60,-10,-54,30,0,0,5,52]],float)
keys=np.array([k for k in keys if k[0]<31 or k[0]>55]+[
[31,-12,-8,6,0,-1,2,55],[33,-8,-15,10,0,3,2,54],[34.9,4,-16,14,-5,5,1,52],[36.9,-3,-21,12,-12,-6,1,54],[38.4,-12,-21,14,-15,-3,2,53],[40,-22,-12,11,-15,8,4,54],[41.7,-31,-17,11,-28,2,3,52],[44,-45,-22,15,-40,3,3,52],[46,-40,-18,10,-35,2,4,54],[47.5,-24,-18,19,-14,6,2,55],[49,3,-25,19,17,-5,1,55],[51,27,-19,11,22,-6,2,52],[52.7,39,-17,12,29,2,2,53],[54,27,-24,17,17,3,1,56],[55.5,9,-30,20,0,4,4,56]],float)
keys=keys[keys[:,0].argsort()]
for key in keys:
 offset=key[1:4]-key[4:7]
 f=min(1,30/np.linalg.norm(offset))**2
 key[1:4]+=offset*(13*f/np.linalg.norm(offset))
 key[3]+=5*f
def camera(t):
 i=max(0,min(len(keys)-2,np.searchsorted(keys[:,0],t)-1));a,c=keys[i:i+2];u=(t-a[0])/(c[0]-a[0])
 d=np.gradient(keys,keys[:,0],axis=0)
 v=a+(c-a)*u*u*(3-2*u)+(c[0]-a[0])*u*(1-u)*((1-u)*d[i]-u*d[i+1])
 
 vec=v[1:4]-v[4:7]
 dist=np.linalg.norm(vec)
 eye=v[1:4]
 v[5]+=2.65*sin(v[4]*.103)+1.14*sin(v[4]*.21)
 delta=eye-v[4:7];eye=v[4:7]+delta*max(1,24/np.linalg.norm(delta))

 target=v[4:7].copy()
 eye=target+(eye-target)*(.83+.09*cos(t*.48))
 lens=54+.17*(v[7]-53)
 for j,start in enumerate(starts):
  u=E.clock8-start
  if not -2.8<u<8.8:continue
  f=min(1,(u+2.8)/2.8,(8.8-u)/2.8);f=f*f*(3-2*f)
  az=[-.48,.43,-.51,.57,-.49][j]+(.115 if j%2==0 else -.114)*(u-3)
  radius=[12.5,13,14.5,14.9,19.3][j]
  z=[1,1.12,1.69,1.76,3.12][j]
  focus=np.array([X,Y+2.65*sin(X*.103)+1.14*sin(X*.21),z])
  dest=focus+np.array([radius*sin(az),-radius*cos(az),radius*(.78-.057*min(6,max(0,u)))])
  target=target*(1-f)+focus*f;eye=eye*(1-f)+dest*f
  eye[2]+=4*f*(1-f)*4.7
  lens=lens*(1-f)+51*f
 eye=target+(eye-target)*1.125
 def glide(a,b,c,d):
  f=max(0,min(1,(E.live-a)/(b-a),(d-E.live)/(d-c)))
  return f*f*(3-2*f)
 f=glide(86.6,89.5,99.8,102.75)
 u=min(1,max(0,(E.live-88)/14))
 focus=np.array([-7.5-u*9,-9.6-u*2.6,.45])
 eye=eye*(1-f)+f*(focus+np.array([4-8*u,-11.8,15.4+1.6*cos(u*2*pi)]))
 target=target*(1-f)+focus*f
 f=glide(53.75,56.75,60.3,62.7)
 eye=eye*(1-f)+f*np.array([1.2-(E.live-57)*.75,-18.5,17.8])
 target=target*(1-f)+f*np.array([0.,-6.,1.55])
 f=glide(61.9,63.5,66.5,69.6)
 eye=eye*(1-f)+f*np.array([-3.8,-16.4,18.3])
 target=target*(1-f)+f*np.array([0.,-4.,2.1])
 return E.render(t,t,eye,target,lens)
# Animated street and river life. Positions use the original river coordinates.
people_rng=random.Random(981)
rr=people_rng.uniform;choice=people_rng.choice
coats=['932c19','22535a','38252c','ca7026','313b54','75373a','473b25','744221','294131','a73122']
def moving(x,y,z,start,end,vx=0,vy=0):
 def put(a,l,h,w,d,H,c,m=20,k='box',rot=0):
  b(x+a,y+l,z+h,w,d,H,c,m,start,.13,k,rot,(vx,vy),end)
 return put
def citizen(x,y,z,start,end,vx,vy,scale=1,game=False):
 style=['roman','saxon','tudor','stuart','victorian','modern'][sum(start>=q for q in [11.45,16.6,26,41,52])]
 s=.42*scale*rr(.93,1.07)
 rate=(5.8 if 36.45<start<36.7 else 1.34)
 speed=hypot(vx,vy)
 freq=round(rate*speed/(1.24*s)*4)/4
 if speed: vx,vy=[u*freq*1.24*s/(rate*speed) for u in (vx,vy)]
 b(x,y,z,s,s,s,choice(coats),40,start,.13,'@%s:%s:%s'%(style,freq,choice([0,.5])),atan2(vy,vx),(vx,vy),end)
# Two quays, bridge street and Roman road
for start,end,density in [(4.21,5.3,5),(7.1,11,12),(12,15.6,6),(16.1,19.65,14),(21,28.8,29),(29,31.94,10),(35.9,39.8,11),(40,51.82,27),(54,63,22)]:
 for lane in [-1,1]:
  for i in range(density):
   x=-27+54*(i+rr(.14,.84))/density
   y=choice([.5,-12.67])+.18*lane+rr(-.066,.066)
   citizen(x,y,.16,start,end,lane*rr(.41,.67),0,.89)
  if start>=21 and end<=29 or start==7.1 or start==40 or start==54:
   z=1.65 if start==21 else .97
   if start!=40:
    for i in range(10):
     y=-11.7+i*1.17
     speed=.37*lane
     citizen(.24*lane,y,z,start,min(end,start+((-y if lane>0 else y+12)/.37)),0,speed,.84)
 for i in range(density):
  citizen(rr(-10,9),-12.25,.16,start,end,rr(-.34,.34),0,.98)
for i in range(18):
 for t0,t1 in [(7.8,10.8),(16.4,19.35),(21.4,31.6),(37,42)]:
  citizen(rr(-.42,.42),rr(2,12),.17,t0,t1,0,rr(-.28,.29),.8)
# Boardwalk crowds in front of the market
for i in range(36):
 for t0,t1 in [(17.3,19.48),(21.65,28.91),(37.6,42)]:
  citizen(rr(-13,12),rr(-1.12,-.64),.32,t0,t1,rr(-.12,.12),0,.91)
# carts and traffic
for j in range(12):
 v=choice([-1,1])*rr(.76,1.18)
 P=moving(-26+j*4.6,-12.75 if j%2 else .57,.17,17.45,31.8,v,0)
 side=1 if v>0 else -1
 P(0,0,.21,.79,.54,.37,'88421f')
 for l in [-1,1]:
  P(0,l*.28,.01,.42,.082,.43,'41251b')
  P(0,l*.33,.16,.12,.052,.12,'c68a43')
  for a in [.57,1.02]:P(side*a,l*.087,.01,.086,.084,.35,'412414',21 if l<0 else 22)
 P(.82*side,0,.31,.77,.32,.343,'753b1b')
 P(1.1*side,0,.52,.22,.25,.38,'643017')
 P(1.25*side,0,.77,.31,.25,.15,'79391b')
for j in range(34):
 side=1 if j%2 else -1
 P=moving(-47+j*2.85,-12.63+side*.24,.15,53.9,66,side*rr(1.24,1.62),0)
 bus=j%7==0;c='be2519' if bus else choice(['28323b','e2d9c1','282627','903422','b7b7ae'])
 P(0,0,.07,1.77 if bus else .89,.39,.74 if bus else .24,c)
 P(0,0,.28,1.78 if bus else .57,.397,.15,'344b52')
 P(0,0,.44,1.78 if bus else .59,.4,.055,c)
 if bus:P(0,0,.61,1.78,.403,.135,'28373c')
# Frost fair shop lane
for i in range(13):
 x=-21+1.45*i;y=-3.49+.18*sin(i)
 stall(x,y,.145,36.47,38.39)
 for j in range(2):citizen(x+rr(-.51,.51),y-.79-j*.45,.16,36.55,38.4,rr(-.06,.06),0,.95)
 if i%3==1:
  P=moving(x,y,.14,36.51,38.4)
  P(0,0,0,.058,.062,1.84,'54301b')
  P(.28,0,1.49,.54,.046,.34,choice(['bf371b','b88d24','21676f']))
for i in range(39):
 x=rr(-22,-5);y=rr(-8.62,-7.55)
 citizen(x,y,.15,36.55,38.38,rr(-.25,.25),0,.92)
for i in range(28):
 x=rr(-22,-5);y=rr(-11.46,-10.78)
 citizen(x,y,.15,36.6,38.31,rr(-.53,.53),0,1.03)
# football gathering and a ball with an oscillating path
for j in range(10):
 a=2*pi*j/10
 citizen(-11+2.42*cos(a),-9.94+1.08*sin(a),.155,36.63,38.26,-.12*cos(a),0,.92)
moving(-11,-9.94,.14,36.63,38.26)(0,0,0,.32,.32,.32,'582b13',23,'tree')
for i in range(3):
 for j in range(3):moving(-17.45+i*.24,-9.5+j*.24,.15,36.6,38.32)(0,0,0,.117,.12,.37,'a66024',20,'tube')
# Escape from the bridge and quay
for i in range(15):
 citizen(rr(-.39,.39),rr(-5.65,-3.55),1.64,29.21,32.2,0,-.78,.9)
for i in range(20):
 citizen(rr(-5,5),rr(.34,.75),.17,33.6,35.26,choice([-1,1])*.79,0,.94)


for j in range(20):
 citizen((1 if j%2 else -1)*.22,-10.8+j*.42,1.65,23,28.96,0,.21 if j%2 else -.11,.91)
for side in [-1,1]:
 for i in range(16):
  citizen(rr(-.38,.38),rr(-10,-2),.95,54,61,0,.14*side,.87)
# Workers with hand-bound loads. Operate on scene-clock time.
for style,t,end in [('roman',6.82,9.5),('saxon',12.15,13.24),('tudor',21.65,25.9),('stuart',35.52,36.34),('modern',54.7,58.4)]:
 for j in range(3):
  b(1.77+j*1.66,.86,.16,.395,.395,.395,['806037','743527','65644b'][j],40,t,.05,'@lift'+style+':0.65:'+str(j*.3),pi/2,(0,0),end)
 for j in range(5):
  b(-3+j*1.24,.39,.165,.39,.39,.39,coats[j%len(coats)],40,t,.11,'@carry'+style+':0.86:'+str(j%2*.5),0,(.31,0),end)
# Mills, food stalls, mooring bollards and waterfront barrels
for j in range(23):
 x=-13+j*1.16
 for t,end in [(17.3,19.6),(22,32.1),(37.1,42)]:
  for i in range(3):
   b(x+i*.18,-.24,.85,.131,.139,.106,['c99c40','b34621','739247'][(j+i)%3],0,t,.06,'egg',stop=end)
  if j%3==0:
   b(x,-.64,.26,.28,.28,.36,'895533',0,t,.1,'tube',stop=end)
   for h in [.32,.53]:b(x,-.64,h,.29,.29,.036,'423730',0,t,.1,'tube',stop=end)
for j in range(-17,18):
 if abs(j)>1:b(j*1.36,-1.13,.11,.116,.12,.35,'493729',0,17,.35,'tube',stop=51)
# Boats carry deckhands and a raised gunwale. Trails fade during freeze.
for k in ['barge','cog','wherry','steamer']:
 for row in G['@'+k]:
  x,y,z,s=row[:4];t,end,v=row[9],row[11],row[14]
  for side in [-1,1]:
   h={'cog':.61,'barge':.37,'wherry':.34,'steamer':.56}[k]
   d={'cog':.54,'barge':.49,'wherry':.33,'steamer':.46}[k]
   b(x,y+side*d*s,z+h*s,s*2.68,.051*s,.086*s,'553421',43,t,.1,'box',0,(v,0),end)
  if k!='steamer':
   style={'cog':'tudor','barge':'roman','wherry':'stuart' if t>25 else 'saxon'}[k]
   f=.245*s
   b(x+1.23*s,y,z+h*s,f,f,f,'813721',41,t,.1,'@lift'+style+':.33:0',pi,(v,0),end)
  for side in [-1,1]:
   for m in range(6):
    b(x-copysign(1.62+.24*m,v)*s,y+side*(.29+.129*m)*s,.121,.28*s,.038*s,.012,'a1b6ac',43,t,.1,'box',-copysign(.48,v)*side,(v,0),end)
# Occupied boats carrying goods during the evacuation
for j in range(3):vessel('wherry',-3.1-j*4,-2.7-j*1.1,33.55+j*.19,35.66,.72,-1.21)
for j in range(14):
 citizen(1.5-j*.68,.34+.32*(j%2),.17,33.56+j*.016,35.31,-.81,0,.91)
# Dense housing beyond the fire perimeter
for j in range(17):
 for k in range(4):
  x=1.7*j-17;y=15.5+2.4*k
  if abs(x)<1:continue
  merchant(site(x,y,.09*sin(j),23+k*.55,38.1+j*.04),1.18,1.61,2+(j+k)%2)
E.init(G,1080,1920)
from film import score,Encoder
events=[
(0,'AD 43','Before London, a river'),(3,'c. AD 50','A timber bridge connects|the two banks'),(7,'AD 60–61',"Boudica’s revolt leaves|Londinium in ashes"),(10,'AD 125','A Roman forum rises|above the river'),(14,'c. AD 200','A wall surrounds the city'),(17,'5th century','Roman London falls quiet'),(20,'886','Alfred fortifies London'),(23,'1078','Work begins on|the White Tower'),(27,'1176','Stone piers rise|in the Thames'),(30,'1209','London Bridge opens'),(33,'1348','The Black Death arrives'),(36,'1500s','A busy port grows|beside the bridge'),(40,'1600','The bridge itself|becomes a street'),(43,'1633','Fire tears through homes|at the north end'),(47,'1665','The Great Plague|empties the streets'),(50,'1666','The Great Fire spreads|across the City'),(54,'1667','London rebuilds|in brick and stone'),(57,'1684','A frost fair opens|on the frozen Thames'),(61,'1710',"St Paul’s crowns|the rebuilt City"),(64,'1800s','Steam changes|the waterfront'),(67,'1840','Westminster rises again'),(70,'1859','The Great Clock starts'),(72,'1863','Steam trains run|beneath London'),(75,'1894','Tower Bridge opens'),(78,'1940','The Blitz strikes|the London docks'),(81,'1950s','The city rebuilds again'),(84,'2000s','Glass towers reshape|the skyline'),(87,'2012–2026','The Shard stands|above the Thames')]
seconds=[0,3,7,9,10,14,17,20,23,27,30,33,36,40,43,47,50,54,57,60,61,64,67,70,72,75,77,78,81,84,87,90]
years=[0,2.7,5.26,6.59,7,9.64,11.46,12.35,13.32,16.63,19,19.86,22,26,29,32.4,33.55,35.65,36.65,38.45,40,41.55,43,46,47,50.95,51.8,52.16,53.62,55.3,58.4,60]
def audio90():
 a=np.frombuffer(score(),'<i2').reshape(-1,2).astype(float)/32768
 r=48000;out=np.concatenate([a[:44*r],a[14*r:]])*.78
 rng=np.random.default_rng(805)
 def sound(start,dur,fn):
  i=int(start*r);t=np.arange(int(dur*r))/r;v=fn(t)*np.minimum(1,t*12)*np.minimum(1,(dur-t)*6)
  out[i:i+len(t)]+=v[:,None]*np.array([1,.86])
 for start in [7,43,50,78]:
  sound(start,3.35,lambda t:(np.convolve(rng.normal(size=len(t)),np.ones(67)/67,'same')*.48+rng.normal(size=len(t))*(rng.random(len(t))<.006)*.15)*np.sin(pi*t/3.35))
 for start in [1,2,4,11,20,21,58,59]:
  sound(start,.42,lambda t:.034*np.sin(6.28*(1630*t+101*t*t+13*np.sin(t*17)))*np.sin(t*7)**2)
 for start in [30,33,34,47,48,61,70,71,81]:
  sound(start,2.7,lambda t:.078*(np.sin(t*1660)+.52*np.sin(t*3430)+.33*np.sin(t*4590))*np.exp(-t*1.6))
 for start in [27,36,39,66]:
  for j in range(12):sound(start+j*.24+(j%2)*.055,.12,lambda t:.09*np.sin(820*t+1200*t*t)*np.exp(-29*t))
 for start in [0,3,36,47,58,64,72]:
  sound(start,3,lambda t:np.convolve(rng.normal(size=len(t)),np.ones(18)/18,'same')*.087*np.sin(t*pi/3))
 return (np.tanh(out)*32000).astype('<i2').tobytes()

font=lambda n:ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',n)
oldclock=[0,61,65,68,72,81,85,102,105,120]
newclock=[0,61,68,71,79,88,102,119,125,140]
def shot(real):
 E.live=real
 now=np.interp(real,newclock,oldclock)
 E.clock8=now
 t=timeline(now)
 im=camera(np.interp(t,seconds,years));d=ImageDraw.Draw(im)
 at,year,label=next(e for e in reversed(events) if e[0]<=t)
 for j,start in enumerate(starts):
  u=now-start
  if 0<=u<6:
   year=['AD 125','886','1500s','1667','2000s'][j]
   title=['Roman portico house','Saxon timber hall','Timber merchant house','Brick townhouse','Steel and glass'][j]
   phase=['Stone footings','Posts and beams','Wall panels','Roof framing','Fired clay tiles']
   if j==1:phase[0]='Timber sill';phase[4]='Layered thatch'
   if j==2:phase[2]='Jettied storeys'
   if j==3:phase=['Stone footings','Brick courses','Window openings','Roof timbers','Slate and chimney']
   if j==4:phase=['Foundation','Steel columns','Floor slabs','Curtain wall','Glass panels']
   label=title+'|'+phase[sum(u>=a for a in [.76,2.45,4,4.82])]
 if 88<=real<102:
  year='1684'
  label='The Thames freezes over' if real<90.7 else 'Market stalls line|the ice' if real<94.4 else 'Londoners play football|on the frozen river' if real<98 else 'The ice begins to thaw'
 if 63.3<=real<66.75:label='Crowds flee along|London Bridge'
 if 77.35<=real<79:label='The waterfront is|left in ruins'
 if 122.3<=real<125:label='Fire lights up|the docks'
 d.text((58,159),'L O N D O N',font=font(35),fill='white',stroke_width=3,stroke_fill='#212524')
 d.text((56,206),str(year),font=font(76),fill='#ffdf91',stroke_width=4,stroke_fill='#212524')
 d.text((540,1660),'ILLUSTRATIVE RECONSTRUCTION',font=font(33),anchor='mm',fill='white',stroke_width=3,stroke_fill='#20201e')
 d.line((456,1310,624,1310),'#ffdc83',6)
 for j,line in enumerate(label.split('|')):d.text((540,1370+76*j),line,font=font(53),anchor='mm',fill='white',stroke_width=5,stroke_fill='#20201e')
 if 72<=t<75:
  f=(t-72)/3
  y=1010
  layer=Image.new('RGBA',(1080,268));g=ImageDraw.Draw(layer)
  g.rounded_rectangle((52,2,1028,265),24,fill='#231e1b',outline='#dab375',width=4)
  for row in range(6):
   for j in range(30):
    x=73+j*32+row%2*15
    g.rectangle((x,66+row*26,x+29,89+row*26),'#4c3730')
  g.text((540,34),'METROPOLITAN RAILWAY   /   SECTION',font=font(28),anchor='mm',fill='#ffe3a1')
  for yy in [219,228]:g.line((65,yy,1011,yy),'#ac9d81',5)
  x=int(-100+1500*f)
  for j in range(5):
   a=x-190*j
   g.rectangle((a-172,130,a,200),'#833928' if j else '#224640')
   g.rectangle((a-177,119,a+3,131),'#161b1c')
   for k in range(5):
    if j or k>2:g.rectangle((a-29-k*33,137,a-6-k*33,166),'#ffdc90')
   for k in [26,58,134]:
    g.ellipse((a-k-17,184,a-k+17,218),'#171b1b','#cda15c',3)
  g.rectangle((x-40,94,x-19,132),'#191919')
  for j in range(17):
   a=x-34-j*17;u=84+6*sin(j+f*32)
   g.ellipse((a-18,u-8,a+18,u+11),'#c1b7a3')
  layer=layer.crop((53,0,1027,268));im.paste(layer,(53,y),layer)
 return im
if 'check' in sys.argv:
 sheet=Image.new('RGB',(800,1780))
 for j,t in enumerate([7,14,28,38,46,52,57,59,64,72,76,84,89,92,95,98,101,113,121,138]):
  sheet.paste(shot(t).resize((200,356)),(j%4*200,j//4*356))
 sheet.save('test.jpg',quality=92)
else:
 base=np.frombuffer(audio90(),dtype='<i2').reshape(-1,2).astype(float)
 parts=[];prev=0
 for hold in holds:
  n=round(hold*48000);parts.append(base[prev:n]);prev=n
  bed=base[n-144000:n+144000].copy()
  ramp=np.linspace(0,1,12000)[:,None]
  bed[:12000]=base[n:n+12000]*(1-ramp)+bed[:12000]*ramp
  bed[-12000:]=base[n-12000:n]*ramp+bed[-12000:]*(1-ramp)
  for j in range(14):
   x=np.arange(6100)/48000;idx=11520+j*19000
   bed[idx:idx+len(x)]+=((np.sin(x*(1230+j*47))+.4*np.sin(x*3420))*np.exp(-41*x)*3200)[:,None]
  parts.append(bed)
 parts.append(base[prev:])
 original=np.concatenate(parts);r=48000
 extended=[]
 for i,(a,b) in enumerate(zip(oldclock,oldclock[1:])):
  block=original[a*r:b*r].copy()
  length=newclock[i+1]-newclock[i]
  if length>b-a:
   # Crossfade extra bars into the event
   extra=(length-(b-a))*r
   pos=len(block)//2
   ext=original[a*r+pos-extra:a*r+pos].copy()*.76
   f=np.linspace(0,1,14400)[:,None]
   ext[:14400]=block[pos:pos+14400]*(1-f)+ext[:14400]*f
   block=np.concatenate([block[:pos],ext,block[pos:]])
  extended.append(block)
 mix=np.concatenate(extended)
 rng=np.random.default_rng(950)
 for start,dur in [(42,6),(55,6),(89,11),(127,8)]:
  for j in range(dur*6):
   t=np.arange(12800)/r;freq=rng.uniform(135,330)
   v=np.sin(t*pi/t[-1])**2*np.sin(2*pi*(freq*t+25*t*t))*.017
   n=int((start+rng.uniform(0,dur))*r)
   mix[n:n+len(v)]+=v[:,None]*32000
 audio=np.clip(mix,-32767,32767).astype('<i2').tobytes()
 assert len(audio)==3360*8000
 enc=Encoder('London-Streets-V11.mp4',1080,1920,24)
 import mf
 ns={"__name__":"compact"}
 exec(open("mf.py").read().replace("8900000","1220000"),ns)
 lite=ns["Encoder"]("London-V11.mp4",432,768,24)
 for i in range(3360):
  if i%120==0:print(i,flush=True)
  frame=shot(i/24)
  enc.frame(i,frame,audio[i*8000:i*8000+8000])
  lite.frame(i,frame.resize((432,768),2),audio[i*8000:i*8000+8000])
 enc.close();lite.close()
 sys.argv=['decode','London-Streets-V11.mp4']
 exec(open('decode.py').read())





