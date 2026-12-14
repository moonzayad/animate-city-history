"""Gentle synthesized ambience and short construction cues at assembly phases."""
import numpy as np,wave
def mix(o,d):
 r=48000
 with wave.open(str(o/'mix.wav'),'rb') as f:a=np.frombuffer(f.readframes(f.getnframes()),'<i2').astype(float)/32768
 rng=np.random.default_rng(8)
 n=len(a);t=np.arange(n)/r
 def noise(rate):return np.interp(t,np.arange(int(t[-1]*rate)+2)/rate,rng.normal(size=int(t[-1]*rate)+2))
 b=.005*noise(330)+.0016*noise(6100)
 if d.get('landscape')=='pond':
  b+=noise(1300)*(.002+.0014*np.sin(3*t))
  for at in np.arange(.85,t[-1]-.5,3.61):
   i=int(at*r);q=t[:10600]
   b[i:i+len(q)]+=.008*np.sin(6.283*(2100*q+170*np.sin(q*14)*q))*np.sin(np.pi*q/q[-1])**2
 if d.get('concept'):
  motor=np.sin(2*np.pi*58*t+2*np.sin(t*3))+.42*np.sin(2*np.pi*119*t)
  b+=(.01*motor+.009*noise(660))*np.clip(4.2-t,0,1)
  b+=.004*noise(210)*np.clip(14.5-t,0,1)
  for at in [1.2,2.85,3.9,5.25,6.8,8.4,10.2,11.5,13.2,14.4]:
   i=int(at*r);q=t[:int(.38*r)]
   b[i:i+len(q)]+=.032*np.exp(-16*q)*(np.sin(q*2*np.pi*(142 if at<4 else 428))+rng.normal(0,.51,len(q)))
 start=0
 for scene in d['scenes']:
  if scene.get('effect')=='embers':
   lo=start*r;hi=lo+scene['seconds']*r
   b[lo:hi]+=(noise(480)[lo:hi]*.008+noise(4700)[lo:hi]*.002)*np.linspace(1,0,hi-lo)
  for obj in [x for x in scene['assets'] if x.get('construct')][:1]:
   count=obj.get('floors',1)
   for j in range(count):
    for phase in [.08,.32,.6,.76]:
     i=int((start+scene['seconds']*(.04+.84*(j+phase)/count))*r)
     q=t[:min(n-i,9500)]
     b[i:i+len(q)]+=.039*(np.sin(6.283*rng.uniform(140,265)*q)+rng.normal(size=len(q))*.5)*np.exp(-q*30)*np.minimum(1,q*1200)
  start+=scene['seconds']
 b*=np.clip(np.minimum(t,t[-1]-t)*4,0,1)
 with wave.open(str(o/'mix.wav'),'wb') as f:
  f.setparams((1,2,r,0,'NONE','NONE'));f.writeframes((np.clip(a+b,-.96,.96)*32767).astype('<i2').tobytes())
