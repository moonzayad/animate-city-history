"""Editorial layer over native Blender frames. No intermediate Windows renderer required."""
import numpy as np,sys,subprocess as sp,shutil,os,math,wave
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
from functools import lru_cache
root=Path(__file__).resolve().parent
os.chdir(root)
CUES=[
(0,"AD 43","How did this riverbank|become London?"),
(3,"c. AD 50","A Roman crossing|links the two banks"),
(7,"AD 60–61","Boudica’s revolt|leaves Londinium in ashes"),
(10,"c. AD 125","Roman London rebuilds"),
(12,"c. AD 125","Builders frame a house|around a courtyard"),
(15,"c. AD 125","Clay tiles cover|the timber rafters"),
(17.5,"c. AD 125","The forum anchors|a growing town"),
(20,"c. AD 200","A wall encloses the city"),
(23,"5th century","Roman rule ends.|The city falls quiet."),
(26,"886","Alfred restores London"),
(28,"886","Oak posts support|a timber hall"),
(31,"886","Thatch seals the roof"),
(35,"1078","Work begins on|the White Tower"),
(39,"1176","Masons begin a stone|bridge over the Thames"),
(42,"1209","London Bridge opens"),
(45,"1348","The Black Death|reaches London"),
(48,"1500s","Merchants build|along the waterfront"),
(51,"1500s","Upper floors project|over the street"),
(54,"1500s","Roofers finish|the merchant’s house"),
(58,"1600","Shops and homes line|London Bridge"),
(61,"1633","Fire breaks out at|the north end"),
(64.3,"1633","Flames destroy houses|on the bridge"),
(68,"1665","The Great Plague|strikes London"),
(71,"2 Sept 1666","A fire starts in a bakery|on Pudding Lane"),
(73.8,"1666","An east wind drives|the flames west"),
(76.5,"1666","The fire burns|for more than four days"),
(79,"1667","London begins to rebuild"),
(81.5,"1667","Brick and stone replace|exposed timber walls"),
(85,"1667","Chimneys rise above|the new rooftops"),
(88,"1684","The Thames freezes over"),
(91,"1684","Londoners set up|a fair on the ice"),
(94.5,"1684","Printers sell souvenirs|on the frozen river"),
(98,"1684","The ice thaws.|The fair disappears."),
(102,"1710","The new dome of St Paul’s|crowns the City"),
(105,"1800s","Steam transforms|the waterfront"),
(108,"1840","Westminster rises again"),
(111,"1859","The Great Clock starts"),
(113,"1863","Steam trains run|beneath London"),
(116,"1894","Tower Bridge opens"),
(119,"1940","The Blitz hits|London’s docks"),
(122,"1940","Fires light the waterfront"),
(125,"1950s","Postwar rebuilding begins"),
(128,"2000s","Steel frames rise|above the river"),
(132,"2000s","Glass panels enclose|the new towers"),
(136,"2012 onwards","The Shard rises|over Southwark"),
(138.4,"London","One river. Two millennia.")]
@lru_cache(None)
def font(size,face):
 for file in (['georgiab.ttf','DejaVuSerif-Bold.ttf'] if face=='serif' else ['arialbd.ttf','DejaVuSans-Bold.ttf']):
  try:return ImageFont.truetype(file,size)
  except OSError:pass
 return ImageFont.load_default(size=size)
W,H=1080,1920
@lru_cache(4)
def layer(i):
 start,year,phrase=CUES[i]
 y=np.arange(H)/H
 opacity=.70*np.clip(1-y/.23,0,1)**1.3+.83*np.clip((y-.61)/.21,0,1)
 im=Image.new('RGBA',(W,H),(10,18,24,0));im.putalpha(Image.fromarray(np.broadcast_to((opacity*255).astype('uint8')[:,None],(H,W))))
 d=ImageDraw.Draw(im)
 def write(x,y,s,sz,face,c,anchor,limit):
  while font(sz,face).getlength(s)>limit:sz-=1
  d.text((x,y),s,anchor=anchor,font=font(sz,face),fill=c,stroke_width=2,stroke_fill=(8,14,19,152))
 gold='#ffd995';white='#fff9ef'
 d.rectangle((68,119,74,259),fill=gold)
 write(100,141,'L O N D O N    /    A G E S   D E C O D E D',29,'sans',white,'lm',870)
 write(94,220,year,83,'serif',gold,'lm',870)
 lines=phrase.split('|')
 for j,line in enumerate(lines):write(511,1410+(j-(len(lines)-1)/2)*81,line,63,'serif',white,'mm',898)
 d.line((392,1542,630,1542),fill=gold,width=3)
 write(511,1592,'ILLUSTRATIVE RECONSTRUCTION',26,'sans','#e0d8ca','mm',880)
 return im
def atmosphere(im,t):
 # Soft atmospheric perspective and animated soot. All silhouettes come from Cycles.
 a=np.asarray(im,dtype=np.float32)
 h,w=a.shape[:2];y,x=np.ogrid[:h,:w];y=y.astype('f')*960/h;x=x.astype('f')*540/w
 def fade(lo,hi,r=1):return max(0,min(1,(t-lo)/r,(hi-t)/r))
 cold=fade(87,101.5,1.6)
 fire=max(fade(6.8,10),fade(61,69),fade(70.9,79),fade(118.5,125))
 fog=np.clip((400-y)/400,0,1)**2
 tint=np.array([194,205,212] if not fire else [98,84,82],'f')
 a+=((.24+.25*cold)*fog[:,:,None])*(tint-a)
 if cold:
  a+=cold*(np.array([181,199,226],'f')-a)*.075
  rng=np.random.default_rng(1684)
  for i in range(3):
   n=90+i*20
   px=(rng.random(n)*540+t*(6+i*2)+np.sin(t*1.4+np.arange(n))*4)%540
   py=(rng.random(n)*960+t*(21+12*i))%960
   ix=(px*w/540).astype(int);iy=(py*h/960).astype(int)
   for j in range(1+(i==2)):a[(iy+j)%h,ix]+=cold*66
 if fire:
  r,g,b=a.transpose(2,0,1)
  hotspot=np.clip((r-g-43)/53,0,1)*np.clip((r-141)/65,0,1)*np.clip((g-b-14)/45,0,1)
  def noise(k,dt):
   p=x*k;q=(y+t*dt)*k
   return np.sin(p+.87*np.sin(q*1.17)+1.3*np.cos(p*.41-q*.57))*np.cos(q+.94*np.sin(p*.71+q*.17))
  f=noise(.125,78)*.48+noise(.25,106)*.32+noise(.64,89)*.2
  a+=fire*(hotspot*(f*1.25-.18))[:,:,None]*np.array([59,122,51],'f')
  blur=Image.fromarray((hotspot*255).astype('uint8')).filter(ImageFilter.GaussianBlur(28*w/540))
  a+=fire*np.array(blur,dtype='f')[:,:,None]*np.array([.33,.099,.02],'f')
  a+=(np.maximum(0,1-a/126)**2)*fire*13
 return Image.fromarray(np.clip(a,0,255).astype('uint8'))

def finish(src,t):
 im=atmosphere(src.convert("RGB"),t)
 # Reflectance variation confined to cool, saturated river pixels.
 if not 87.5<t<101:
  a=np.asarray(im).astype('f');r,g,b=a.transpose(2,0,1)
  wet=np.clip((g-r-25)/40,0,1)*np.clip((b-g+3)/14,0,1)*np.clip((185-b)/22,0,1)
  y,x=np.ogrid[:im.height,:im.width];x=x.astype('f')*540/im.width;y=y.astype('f')*960/im.height
  ripple=np.sin(y*1.46+2*np.sin(x*.064+y*.12+t*1.15)+t*2.3)*np.sin(y*.51+x*.07-t)
  a+=(wet*(ripple*14+np.maximum(ripple-.78,0)*121))[:,:,None]
  im=Image.fromarray(np.clip(a,0,255).astype('uint8'))
 im=im.resize((W,H),Image.Resampling.LANCZOS).filter(ImageFilter.UnsharpMask(1.3,57,4))
 idx=max(i for i,c in enumerate(CUES) if t>=c[0])
 lay=layer(idx);im.paste(lay,(0,0),lay)
 return im
def inspect_frames(folder,fps):
 im=Image.new('RGB',(900,1600))
 for n,t in enumerate([0,4,8,13,28,36,42,52,59,64,75,84,93,116,121,139]):
  src=folder/f'{t*fps:04}.jpg'
  if src.exists():im.paste(finish(Image.open(src),t).resize((225,400)),((n%4)*225,(n//4)*400))
 im.save('review.jpg',quality=95)
def encode(folder,fps,output,audio,limit=140):
 assert not output.exists(),output
 partial=output.with_suffix('.partial.mp4')
 ff=shutil.which('ffmpeg')
 assert ff and audio.exists()
 # Equal cadence progressive frames. The 12 fps setting remains 12 fps.
 cmd=[ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(fps),'-i','-','-i',str(audio),'-t',str(limit),'-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(partial)]
 with sp.Popen(cmd,stdin=sp.PIPE) as enc:
  for n in range(limit*fps):
   with Image.open(folder/f'{n:04}.jpg') as src:enc.stdin.write(finish(src,n/fps).tobytes())
  enc.stdin.close()
  if enc.wait():raise RuntimeError('encoding failed')
 sp.run([ff,'-v','error','-xerror','-i',str(partial),'-f','null','-'],check=True)
 partial.rename(output)
if __name__=='__main__':
 mode,preset=sys.argv[1:3];fps={'standard':12,'cinema':24,'draft':4}[preset]
 if mode=='inspect':inspect_frames(Path(preset),fps)
 elif mode=='encode':encode(Path(preset),fps,Path('London-V11-'+preset+'.mp4'),Path('sound.wav'))
 else:raise ValueError(mode)

