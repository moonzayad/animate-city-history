import numpy as np, wave,math
from math import *
from pathlib import Path
def make():
 s=48000
 rng=np.random.default_rng(1633)
 mix=np.zeros((s*140,2),np.float32)
 def play(at,v,pan=0):
  pos=int(at*s);a=mix[pos:pos+len(v)]
  if len(a):a+=v[:len(a),None]*np.array([1-pan,1+pan])
 def time(d):return np.arange(round(s*d))/s
 def noise(t,n):
  return np.convolve(rng.normal(size=len(t)),np.ones(n)/sqrt(n),'same')
 def edge(t):return np.minimum(t*18,1)*np.minimum((t[-1]-t)*12,1)
 def ring(at,hz,dur,gain,pan,ratio=(1,2.02,3.12),decay=3):
  t=time(dur)
  y=sum(np.sin(t*tau*hz*q)*np.exp(-t*decay*q/dur)/q for q in ratio)
  play(at,y*edge(t)*gain,pan)
 for side in [-1,1]:
  for i in range(14):
   t=time(10.5)
   play(i*10,.007*edge(t)*noise(t,243)*(.71+.21*np.sin(t*1.25+i)),.68*side)
 for at,end in [(0,7),(11,25),(34,44),(48,61),(73,79),(102,118),(126,140)]:
  for j in np.arange(at,end,.62):
   t=time(.77)
   play(j,noise(t,34)*np.sin(pi*t/.77)**2*.011,rng.uniform(-.65,.65))
 for at in [1,2.4,4.9,12.2,26,31,38,55,89,100,135]:
  for k in range(2):
   t=time(.21)
   play(at+k*.26,.019*np.sin(tau*((1910+80*k)*t+1170*t*t+6*np.sin(22*t)))*np.sin(t*pi/.21)**2,.34)
 for at,end in [(10.9,16.6),(26.8,32.1),(38.3,41.9),(49.4,55.5),(80.6,86.3),(129.6,135.3)]:
  for j,p in enumerate(np.arange(at,end,.4)):
   t=time(.23);hit=at>120
   play(p,.11*(noise(t,9)*.56+np.sin(t*tau*(152 if not hit else 370)))*np.exp(-t*31),.31*cos(j))
   if hit or j%4==0:ring(p,868,.35,.036,-.29,decay=6)
 for start in [7,61.2,71,119]:
  dur={7:2.8,61.2:6.3,71:7.6,119:5.5}[start]
  t=time(dur)
  play(start,edge(t)*(.042*noise(t,138)+.015*noise(t,7))*np.sin(pi*t/dur)**.65)
  for i in range(int(dur*41)):
   u=time(.032);play(start+rng.uniform(0,dur),rng.uniform(.03,.17)*noise(u,3)*np.exp(-u*231),rng.uniform(-.67,.67))
 for at in [65.2,66.7,74.8,76.2,77.3,120.6,121.5]:
  t=time(1.45);play(at,(noise(t,238)*.091+.18*np.sin(tau*(79*t-17*t*t)))*np.exp(-3.1*t),-.11)
 for at in [37.6,42,44.2,59,68.2,70,72,102,111,112.3]:
  ring(at,217,3,.091,.16,(1,1.51,2.02,2.65,3.9))
 for at,end in [(41,44),(48,60),(88,98),(104,109)]:
  for j in np.arange(at,end,.11):
   hz=rng.uniform(104,277);ring(j,hz,.39,.008,rng.uniform(-.6,.6),(1,2,3,4),1)
  if at==88:continue
  for i,j in enumerate(np.arange(at,end,.21)):
   t=time(.082);play(j+.055*(i%2),(.12*np.sin(t*tau*139)+.063*noise(t,13))*np.exp(-t*40),.32*sin(j))
 for at in [89,98.9,99.41]:
  t=time(.56);play(at,.049*(np.sin(tau*(902*t-681*t*t))+noise(t,6))*np.exp(-7*t),-.4)
 for j in range(15):
  t=time(.21);play(112.95+j*.195,.055*noise(t,24)*edge(t),-.7+.09*j)
 for at in [105,114,116.5]:
  ring(at,371,1.34,.051,.34,(1,1.46,2.01),1.3)
 for at in np.arange(0,139,3.5):
  base=[110,130.81,98,87.31,110,146.83,130.81,98][int(at/3.5)%8]
  for j,q in enumerate([.5,1,1.5,2,3]):
   t=time(4.4);f=base*q
   play(at+.08*j,.021*(np.sin(tau*f*t)+.31*np.sin(tau*f*t*1.004))*np.sin(pi*t/4.4)**1.6,(-1)**j*.26)
 mix[-s*2:]*=np.linspace(1,0,s*2)[:,None]
 peak=np.max(np.abs(mix));print('unscaled peak',peak)
 with wave.open('sound.wav','wb') as o:
  o.setparams((2,2,s,0,'NONE','NONE'));o.writeframes((np.tanh(mix*1.82)*30900).astype('<i2').tobytes())
if __name__=='__main__':make()
