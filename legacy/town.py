from engine import *
from collections import defaultdict
rng=random.Random(456);R=rng.uniform;pick=rng.choice
items=defaultdict(list)
def put(x,y,z,w,d,h,c,mat=0,start=1000,span=8,stop=3000,rot=0,shape='box',vel=(0,0)):
 c=bytes.fromhex(c) if isinstance(c,str) else c
 items[shape].append([x,y,z,w,d,h,*[a/255 for a in c],start,span,stop,rot,mat,*vel])
def river(y):return 2.5*sin(y*.084)+1.35*sin(y*.155)+2.68
def bank(y):return 4.6+.32*sin(y*.43)
put(0,50,-1,400,280,.72,'809060',4)
for j in range(-45,135):
 x=river(j);b=bank(j)
 put(x,j,-.35,2*b+.8,1.05,.35,'467278',3)
 for k in [-1,1]:
  put(x+k*(b+65),j,-.31,130,1.01,.5,'90936b',4)
  put(x+k*(b+.24),j,-.12,.55,1.02,.43,'b7a490',5)
  if j%4==1 and -29<j<45:
   put(x+k*(b-.39),j,.02,1.1,.32,.19,'765740',5,1720,10,1960)
def tree(x,y,s):
 put(x,y,.19,.085,.085,.48*s,'47392e')
 put(x,y,.33*s,.62*s,.58*s,.86*s,pick(['547044','67803e','546737','879450','344f32']),8,shape='tree')
stone='d6c7ac'; dark='3f4c50';blue='428699'
for side in [-1,1]:
 for row in range(-11,29):
  for ci in range(14):
   y=row*3.95+1.5+R(-.27,.27)
   x=river(y)+side*(6.85+ci*3.72+R(-.28,.28))
   if abs(x)>40 and y<38:continue
   if y< -26 or y>82:continue
   if side==1 and -5<y<3 and x<14:continue
   if side<0 and 7<y<15 and -13<x<-6:start=1700
   if side>0 and 6<y<20 and 11<x<21:start=1700
   if side>0 and 24<y<32 and x<15:continue
   rot=R(-.22,.22) if ci>0 else -atan((river(y+1)-river(y-1))/2)
   if abs(y+6)<1.9 and abs(x)<9:continue
   start=R(1660,1840)+max(0,abs(x)-17)*1.7+max(0,-y-5)*2
   if ci==0:start=1650
   if x>25 and y<20:start+=25
   if -25<y<60:
    put(x,y,.192,4.48,4.47,.022,'968e80',5,start,8,rot=rot)
   if rng.random()<.062:
    for i in range(12):tree(x+R(-1.4,1.4),y+R(-1.4,1.4),R(.55,1.1))
    continue
   put(x,y,.19,3.54,3.75,.045,'857d72',5,start,6,rot=rot)
   put(x,y,.23,3.17,3.33,.04,'b4aa91',5,start,6,rot=rot)
   modern=R(1950,2019) if rng.random()<.42 else 3000
   if side>0 and 6<y<20 and 11<x<21:modern=1970
   for i in range(3):
    for j in [-1,1]:
     dx=(i-1)*.99;dy=j*.84
     X=x+dx*cos(rot)-dy*sin(rot);Y=y+dy*cos(rot)+dx*sin(rot)
     h=R(.68,1.51) if ci<6 else R(.51,1.06)
     c=pick(['ba9676','ceaa8a','b98163','92684f','cfb99a','bb9277','ad826b','bba894'])
     s=start+R(0,17)
     put(X,Y,.23,.92,1.42,h,c,1,s,8,modern,rot)
     put(X,Y,.23+h,.99,1.49,R(.28,.55),pick(['80503d','945940','654d43','474549','635c55','ab6b4b']),6,s,8,modern,rot,'roof')
     if ci<6 and y<42:put(X+.26,Y+.34,.21+h,.13,.15,.55,'744837',0,s,8,modern,rot)
   if modern<2500:
    for j in [-1,1]:
     h=R(1.1,3.3)
     put(x+j*.76,y,.22,1.42,2.87,h,pick(['a59e8f','b4ab91','b8b7af','728894','9ba9ae']),pick([1,2]),modern,7,rot=rot)
     put(x+j*.76,y,h+.22,1.45,2.9,.09,'bab8ae',5,modern,7,rot=rot)
     put(x+j*.76,y,h+.31,.68,1,.25,'96999a',5,modern,7,rot=rot)
   if ci<5 and y<38:tree(x-1.65,y+1.3,.64)
# Tower of London
put(9,-1,.21,7.9,6.6,.07,'6d8946',4)
for size in [2.17,2.88]:
 for side in [-1,1]:
  put(9+side*size,-1,.26,.21,2*size,.54,stone,1)
  put(9,-1+side*size,.26,2*size,.21,.54,stone,1)
  for j in [-1,0,1]:
   x=9+j*size;y=-1+side*size
   put(x,y,.26,.71,.71,.88,stone,1,shape='tube')
   put(x,y,1.14,.79,.79,.35,dark,shape='cone')
put(9,-1,.26,2,1.72,1.55,'e1d3b6',1)
put(9,-1,1.81,2.04,1.76,.13,dark)
for i in [-1,1]:
 for j in [-1,1]:
  put(9+i*.94,-1+j*.83,.26,.46,.46,2,stone,1,shape='tube')
  put(9+i*.94,-1+j*.83,2.26,.55,.55,.41,dark,shape='dome')
for i in range(22):tree(R(6.1,12),R(2.1,2.77),R(.6,1.1))
# river traffic
for i in range(36):
 rr=random.Random(1919+i)
 y=-29+i*2.2+rr.uniform(-1.05,1.05);k=(-1)**i;v=R(.23,.45)*k;X=river(y)+k*R(.62,1.45)*rr.uniform(.61,1.74)
 if abs(y+6)<5:X=river(y)+k*.86
 speed=((river(y+v*10)-river(y))*.1,v)
 size=R(.55,1.38)*.74
 def boat(z,w,d,h,c,born=1400,end=3000):
  put(X,y,z*size,w*size,d*size,h*size,c,0,born,5,end,vel=speed)
 if i%5==1:continue
 for side in [-1,1]:
  put(X+side*.27*size,y-k*.93*size,.014,.031*size,1.14*size,.012,'9ebfb5',0,1915,5,rot=side*k*.18,vel=speed)
 boat(.02,.39,1.27,.15,'44322a');boat(.17,.34,1.19,.04,'d3b98e');boat(.21,.28,.58,.15,'f6edcd',1845)
 boat(.36,.12,.14,.26,'443637',1845,1960);boat(.2,.038,.04,1.24,'493c2b',1400,1915 if y<7 else 1800)
 boat(.46,.56,.023,.81,'efe8ce',1400,1915 if y<7 else 1800);boat(.35,.31,.62,.12,'d5a055',1915);boat(.47,.25,.36,.1,'faf4e9',1915)
# London Bridge and railway crossings
for y,born in [(12,1600),(21,1865),(30,1769),(39,1817)]:
 x=river(y)
 put(x,y,.68,11,.86,.23,'b09f85',5,born)
 for j in [-4,-2,0,2,4]:
  put(x+j,y,0,.37,1,.78,'b4aa91',1,born)
 for j in [-1,1]:put(x,y+.39*j,.91,11,.07,.09,stone,0,born)
# Tower Bridge, two towers and suspended approaches
cx=river(-6);Y=-6
def bridge(x,y,z,w,d,h,c,kind='box',mat=0,start=1886):
 put(cx+x,Y+y,z,w,d,h,c,mat,start,1894-start,shape=kind)
bridge(0,0,.81,16,.7,.17,'5a6263')
for j in [-1,1]:
 bridge(0,j*.38,.8,15,.07,.25,blue,mat=7)
 bridge(0,j*.33,2.98,3.9,.16,.17,blue,mat=7)
 for a in range(24):bridge((a-12)*.15,j*.33,2.97,.031,.19,.23,stone)
for i in [-1,1]:
 x=i*1.96
 bridge(x,0,0,1.23,1.74,.62,'8e8073','tube')
 bridge(x,0,.61,1.03,1.51,.2,stone)
 for y in [-.53,.53]:
  bridge(x,y,.78,.85,.42,2.76,'c4b89e',mat=1)
  for a in [-1,1]:
   bridge(x+a*.39,y,.78,.165,.52,3.02,'e5d7b9')
   bridge(x+a*.39,y,3.78,.3,.5,.51,'42545a','cone')
   bridge(x+a*.39,y,4.28,.035,.035,.14,'d3a14d')
 for z in [1.62,2.61,3.28]:
  bridge(x,0,z,.98,1.55,.13,'e2d3b6')
 bridge(x,0,1.74,.8,.83,1.62,stone,mat=1)
 bridge(x,0,3.4,1,1.38,.64,dark,'roof')
 for a in range(42):
  t=a/42;z=1.02+1.86*(1-t)**2
  for j in [-1,1]:
   bridge(x+i*(.39+4.45*t),j*.39,z,.136,.096,.12,blue,mat=7)
   if a%3==0:bridge(x+i*(.39+4.45*t),j*.39,.94,.038,.039,z-.9,blue,mat=7)
# St Paul's
x=10;y=28
put(x,y,.2,3.4,6.4,1.96,stone,1)
put(x,y,2.16,3.35,6.5,.66,'767b78',shape='roof')
put(x,y,2.28,2.46,2.46,1.25,'ebe1ce',1,shape='tube')
put(x,y,3.53,2.68,2.68,1.6,'778588',shape='dome')
put(x,y,5.12,.36,.36,.72,stone,shape='tube')
# Shard
for i in range(66):
 f=i/66;w=3*(1-f)+.085
 put(-7+f*.36,10+f*.51,.24+f*14.5,w,w*.81,.224,'6596ac',2,2009,3,rot=.27)
 if i%2==0:put(-7+f*.36,10+f*.51,.23+f*14.5,w+.03,w*.81+.03,.024,'c6dcdd',0,2009,3,rot=.27)
for x,y,h,born,w in [(13,10,6.1,2011,2.2),(17,14,8.8,1976,1.6),(16,11,10,2016,2.5),(19,8,6.8,2011,1.8),(14,17,6.7,1992,2),(18,19,5.2,1985,1.6),(11,14,3.9,1966,2.4),(21,15,8.2,2014,1.7)]:
 for j in range(3):
  put(x,y,.21+h*j/3,w-j*.17,w-j*.17,h/3,'688b9c',2,born,4,rot=.18)
  put(x,y,.21+h*(j+1)/3,w+.08-j*.17,w+.08-j*.17,.085,'b2c7cb',0,born,4,rot=.18)
put(15,7,.23,2.98,2.98,8.3,'608294',2,2001,3,shape='egg')
# riverside warehouses
for k in [-1,1]:
 for j in range(-22,31,3):
  if abs(j+6)<3:continue
  if k==1 and -4<j<4:continue
  put(river(j)+5.5*k,j,.21,.42,.44,3.15,'845742',1,R(1815,1865),7,1958,shape='tube')
  for i in range(2):tree(river(j)+5.11*k,j+i,.64)
for k in [-1,1]:
 for i in range(22):
  x=-6+i*.54
  put(x,Y+k*.17,.99,.28,.119,.16 if i%5==0 else .083,pick(['793130','cdb274','384148','e9e1cd']),0,1894,1,vel=(.57*k,0))
 for j in range(18):
  xx=cx+k*(5.65+j*.57)
  put(xx,Y,.2,.69,.84,max(.075,.73-j*.078),'817970',5,1888,6)
  if j%2==0:tree(xx,Y+.63,.64)
for j in range(100):
 y=R(-22,43);s=pick([-1,1]);x=river(y)+s*(5.23+R(0,.42))
 if abs(y+6)>1 and abs(y-12)>1:tree(x,y,R(.34,1.1))
for i in range(170):
 x=R(-30,32);y=R(2,54)
 if abs(x-river(y))<9 or abs(x)<14 and y<9:continue
 if i%4==0:
  put(x,y,.25,.47,.5,2.41,'c4b99f',1)
  put(x,y,2.66,.65,.65,1.79,'434d4d',shape='cone')
 else:tree(x,y,1.54)
print('instances',sum(map(len,items.values())),flush=True)
def pic(t):
 f=t/10
 eye=np.array([-6+f*11,-25-15*f,14+14*f])
 tar=np.array([1.5+f*2,0.4+4*f,1.1])
 yr=float(np.interp(t,[0,1.6,3.2,4.45,6.2,7.65,8.75,9.55,10],[1800,1845,1886,1894,1960,2001,2012,2026,2026]))
 im=render(yr,t,eye,tar,52)
 return im,round(yr)
if __name__=='__main__':
 init(items,1080,1920)
 for i in [0,4.6,9.8]:
  im,_=pic(i);im.resize((405,720)).save('look'+str(i)+'.jpg',quality=93)

