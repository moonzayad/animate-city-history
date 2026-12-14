from eras import *
cuts=list(range(0,61,4))
from mf import Encoder
def score():
 rate=48000
 rng=np.random.default_rng(156)
 a=np.zeros((rate*60,2),'f')
 def add(start,snd,pan=0):
  i=int(start*rate);b=a[i:i+len(snd)]
  b[:,0]+=snd[:len(b)]*(1-pan)
  b[:,1]+=snd[:len(b)]*(1+pan)
 def note(at,m,length,gain,pad=False,pan=0):
  t=np.arange(int(rate*length))/rate;f=2*pi*440*2**((m-69)/12);p=t*f
  if pad:
   snd=(np.sin(p)+.42*np.sin(p*1.003)+.25*np.sin(p*2.002)+.11*np.sin(p*3))*np.sin(pi*t/length)**.75
  else:
   snd=(np.sin(p)+.42*np.sin(2*p)*np.exp(-3*t)+.18*np.sin(p*3.012)*np.exp(-5*t)+.055*np.sin(p*5.07))*np.exp(-4.7*t/length)*np.minimum(t*140,1)*np.minimum((length-t)*16,1)
  add(at,snd*gain,pan)
 chords=[[38,45,53,57,64],[34,41,50,53,60],[41,48,53,57,64],[36,43,52,55,62],[33,40,48,52,58],[34,41,50,53,60],[38,45,53,57,64],[36,43,52,55,62],[38,45,53,57,64]]
 for i,at in enumerate(cuts[:-1]):
  ch=chords[[0,1,2,3,0,1,2,4,5,6,7,1,2,3,8][i]];dur=cuts[i+1]-at
  for j,m in enumerate(ch):note(at,m,dur+.69,.077 if j<2 else .046,True,(-1)**j*.23)
  for j in range(dur*2):
   if (i<2 or i in [3,7]) and j%2:continue
   n=ch[[2,3,4,3,1,3,2,4,3,1][(j+i*2)%10]]+12
   note(at+j*.5,n,2.25,.095 if j%2==0 else .052,False,.32*sin(j*2))
  note(at,ch[0]+36,3.5,.133,False,-.22)
  for j in range(0,dur,1 if 3<=i<=7 else 2):
   t=np.arange(24000)/rate
   add(at+j,.18*np.sin(2*pi*(51*t+2.5*(1-np.exp(-29*t))))*np.exp(-8*t))
  if i:
   t=np.arange(48000)/rate
   noise=np.convolve(rng.normal(size=len(t)),np.ones(46)/46,'same')
   add(at-.72,noise*.38*np.sin(pi*t)**2)
 for delay,gain in [(.24,.18),(.44,.11),(.75,.07)]:
  n=int(delay*rate);a[n:]+=a[:-n,::-1]*gain
 a[-96000:]*=np.linspace(1,0,96000)[:,None]
 a=np.tanh(a*1.85)
 print('peak',np.abs(a).max(),'rms',np.sqrt((a*a).mean()),flush=True)
 return (a*30300).astype('<i2').tobytes()
if __name__=='__main__':
 initall()
 audio=score()
 enc=Encoder('London-Evolution-V3.mp4',1080,1920,24)
 title=ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',100)
 city=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',36)
 place=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',32)
 fade=Image.new('RGBA',(1080,470))
 pen=ImageDraw.Draw(fade)
 for j in range(470):pen.line((0,j,1080,j),fill=(11,24,30,int(219*(1-j/470)**1.17)))
 prev=None
 for i in range(1440):
  t=i/24;idx=bisect_right(T,t)-1;u=t-T[idx]
  if u==0:setup(idx);print(i,time.time(),flush=True)
  im,yr,label=shot(idx,u)
  if idx and u<.375:im=Image.blend(prev,im,(u+.04166)/.417)
  if (i+1)/24 in T:prev=im.copy()
  im.paste(fade,(0,0),fade)
  d=ImageDraw.Draw(im)
  d.text((540,100),'L O N D O N',anchor='mm',font=city,fill='#fff8e5',stroke_width=2,stroke_fill='#28333b')
  d.text((540,205),('AD ' if yr<1000 else '')+str(yr),anchor='mm',font=title,fill='#ffe6a5',stroke_width=4,stroke_fill='#20292e')
  d.line((408,274,672,274),'#fff0ce',2)
  d.text((540,320),label,anchor='mm',font=place,fill='#fff4df',stroke_width=2,stroke_fill='#1d292c')
  if i in [0,48,120,220,390,601,797,1015,1210,1439]:im.resize((270,480)).save('frame%d.jpg'%i,quality=95)
  enc.frame(i,im,audio[i*8000:i*8000+8000])
 enc.close()
 sys.argv.append('London-Evolution-V3.mp4')
 exec(open('decode.py').read())

