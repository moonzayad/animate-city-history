import ctypes as c,uuid
from PIL import Image
V=c.c_void_p; U=c.c_uint; L=c.c_longlong; B=c.byref
def g(s):return c.create_string_buffer(uuid.UUID(s).bytes_le)
def ok(n):
 if n<0:raise Exception(hex(n&0xffffffff))
def call(o,i,*args):
 addr=c.cast(o,c.POINTER(c.POINTER(V)))[0][i]
 f=c.WINFUNCTYPE(c.c_long,V,*[type(a) if isinstance(a,c._SimpleCData) else U if isinstance(a,int) else V for a in args])(addr)
 n=f(o,*args)
 if i!=2:ok(n)
 return n
P=c.WinDLL('mfplat'); R=c.WinDLL('mfreadwrite')
c.windll.ole32.CoInitializeEx(None,0);ok(P.MFStartup(0x20070,0))
def new(fn,*args):
 o=V();ok(fn(*args,B(o)));return o
def typ(video,sub):
 o=new(P.MFCreateMediaType)
 call(o,24,g('48eba18e-f8c9-4687-bf11-0a74c9f96a8f'),g(('73646976' if video else '73647561')+'-0000-0010-8000-00aa00389b71'))
 call(o,24,g('f7e34c9a-42e8-4714-b74b-cb29d72c35e5'),g(sub+'-0000-0010-8000-00aa00389b71'))
 return o
def val(o,k,v):call(o,21,g(k),v)
class Encoder:
 def __init__(self,path,w,h,fps):
  s=self.s=new(R.MFCreateSinkWriterFromURL,c.c_wchar_p(path),None,None)
  self.fps=fps
  for video in [True,False]:
   idx=U()
   for out in [True,False]:
    o=typ(video,('34363248' if out else '00000016') if video else ('00001610' if out else '00000001'))
    if video:
     val(o,'e2724bb8-e676-4806-b4b2-a8d6efb44ccd',2)
     for k,x,y in [('1652c33d-d6b2-4012-b834-72030849a37d',w,h),('c459a2e8-3d2c-4e44-b132-fee5156c7bb0',fps,1),('c6376a1e-8d0a-4027-be45-6d9a0ad39bb6',1,1)]:call(o,22,g(k),L((x<<32)+y))
     if out:val(o,'20332624-fb0d-4d9e-bd0d-cbf6786c102e',8900000)
    else:
     for k,v in [('37e48bf5-645e-4c5b-89de-ada9e29b696a',2),('5faeeae7-0290-4c31-9e8a-c534f68d9dba',48000),('f2deb57f-40fa-4764-aa33-ed4f2d1ff669',16),('1aab75c8-cfef-451c-ab95-ac034b8e1731',16000 if out else 192000)]:val(o,k,v)
     if not out:val(o,'322de230-9eeb-43bd-ab7a-ff412251541d',4)
    if out:call(s,3,o,B(idx))
    else:call(s,4,idx,o,None)
    call(o,2)
  call(s,5)
 def write(self,i,data,t,d):
  buf=new(P.MFCreateMemoryBuffer,len(data));p=V()
  call(buf,3,B(p),None,None);c.memmove(p,data,len(data));call(buf,4);call(buf,6,len(data))
  sm=new(P.MFCreateSample);call(sm,42,buf);call(sm,36,L(t));call(sm,38,L(d));call(self.s,6,i,sm);call(sm,2);call(buf,2)
 def frame(self,i,img,aud):
  t=i*10000000//self.fps;d=(i+1)*10000000//self.fps-t
  self.write(0,img.tobytes('raw','BGRX',0,-1),t,d);self.write(1,aud,t,d)
 def close(self):call(self.s,11);call(self.s,2)
if __name__=='__main__':
 e=Encoder('check.mp4',720,1280,24)
 for i in range(24):e.frame(i,Image.new('RGB',(720,1280),'red'),bytes(8000))
 e.close()

