import ctypes as C,struct,math,random,os,sys,time
from math import *
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
V=C.c_void_p;I=C.c_int;F=C.c_float;S=C.c_char_p;U=C.c_uint;B=C.byref
gl=C.WinDLL('opengl32');user=C.windll.user32;gdi=C.windll.gdi32
user.CreateWindowExW.restype=V;user.GetDC.restype=V;gl.wglCreateContext.restype=V;gl.wglGetProcAddress.restype=V
hw=V(user.CreateWindowExW(0,'STATIC','',0,0,0,32,32,None,None,None,None));dc=V(user.GetDC(hw))
pfd=C.create_string_buffer(struct.pack('<HHIBB',40,1,36,0,32)+bytes(13)+bytes([24])+bytes(16))
pf=gdi.ChoosePixelFormat(dc,pfd);assert gdi.SetPixelFormat(dc,pf,pfd)
ctx=V(gl.wglCreateContext(dc));assert gl.wglMakeCurrent(dc,ctx)
gl.glGetString.restype=S
print(gl.glGetString(7937),gl.glGetString(7938),flush=True)
def fn(name,ret,*ty):
 ptr=gl.wglGetProcAddress(('gl'+name).encode())
 if ptr:return C.WINFUNCTYPE(ret,*ty)(ptr)
 method=getattr(gl,'gl'+name);method.argtypes=ty;method.restype=ret;return method
def new(n):
 a=U();fn('Gen'+n,None,I,V)(1,B(a));return a.value
def program(v,f):
 p=fn('CreateProgram',U)()
 for t,src in [(35633,v),(35632,f)]:
  a=fn('CreateShader',U,U)(t)
  fn('ShaderSource',None,U,I,V,V)(a,1,B(S(('#version 330 core\n'+src).encode())),None)
  fn('CompileShader',None,U)(a);buf=C.create_string_buffer(3000);fn('GetShaderInfoLog',None,U,I,V,V)(a,3000,None,buf)
  if buf.value:print(buf.value)
  fn('AttachShader',None,U,U)(p,a)
 fn('LinkProgram',None,U)(p)
 fn('GetProgramInfoLog',None,U,I,V,V)(p,3000,None,buf);assert not buf.value,buf.value
 return p
def tex(w,h,dep):
 t=new('Textures');gl.glBindTexture(3553,t)
 gl.glTexImage2D(3553,0,33190 if dep else 32856,w,h,0,6402 if dep else 6408,5125 if dep else 5121,None)
 for k in [10240,10241]:gl.glTexParameteri(3553,k,9729)
 for k in [10242,10243]:gl.glTexParameteri(3553,k,33071)
 return t
bind=fn('BindFramebuffer',None,U,U)
def target(w,h,depth=False):
 f=new('Framebuffers');bind(36160,f)
 d=tex(w,h,True)
 attach=fn('FramebufferTexture2D',None,U,U,U,U,I)
 attach(36160,36096,3553,d,0)
 if not depth:attach(36160,36064,3553,tex(w,h,False),0)
 else:gl.glDrawBuffer(0);gl.glReadBuffer(0)
 assert fn('CheckFramebufferStatus',U,U)(36160)==36053
 return f,d
def unit(a):return a/np.linalg.norm(a)
def look(eye,target):
 z=unit(eye-target);x=unit(np.cross([0,0,1],z));y=np.cross(z,x)
 m=np.eye(4);m[:3,:3]=[x,y,z];m[:3,3]=-m[:3,:3]@eye;return m
va=fn('BindVertexArray',None,U)
draw=fn('DrawArraysInstanced',None,U,I,I,I)
use=fn('UseProgram',None,U)
loc=fn('GetUniformLocation',I,U,S)
mat4=fn('UniformMatrix4fv',None,I,I,U,V)
vs="""
layout(location=0) in vec3 p;
layout(location=1) in vec3 col;
layout(location=2) in vec3 rangeMat;
uniform mat4 vp,light;
uniform float time;
out vec3 c,w,shadow;flat out float k;
void main(){
 w=p;c=col;k=rangeMat.z;
 if(time<rangeMat.x||time>=rangeMat.y){gl_Position=vec4(3.,3.,3.,1.);return;}
 if(k==3.)w.x+=.023*sin(1.6*time+p.x*2.+p.z);
 shadow=(light*vec4(w,1.)).xyz*.5+.5;
 gl_Position=vp*vec4(w,1.);
}"""
fs="""
in vec3 c,w,shadow;flat in float k;out vec4 frag;
uniform sampler2D sm,mirror;uniform vec3 eye;uniform float time,passNo;
uniform vec2 dim;uniform float embers,regild,warmth,mist;
float hash(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.103,.0973));q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float noise(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);}
vec3 haze(vec3 a,vec3 v,float dist){
 if(embers<=0.||passNo!=2.||v.y<=.01)return a;
 for(int i=5;i>=-5;i--){
  float t=(float(i)*.43-eye.y)/v.y;
  if(t<=0.||t>dist)continue;
  vec3 q=eye+v*t;
  float z=q.z-.46;
  if(z<0.||z>9.)continue;
  vec2 p=q.xy-vec2(.29*z+.14*time,0.);
  float n=noise(p*1.2+vec2(z*.54,z*.8-time*1.32))*.7+.3*noise(p*3.+vec2(z,-time*2.));
  float s=exp(-dot(p,p)/(2.9+.46*z))*(1.-smoothstep(2.,9.,z));
  a=mix(a,vec3(.33,.32,.31)+n*.27,embers*s*n*.28);
  float f=max(0.,n*1.47-.57-z*.39)*s*embers;
  a=mix(a,vec3(1.,.32+.48*f,.061),clamp(f*2.,0.,1.));
 }
 return a;
}
void main(){
 if(passNo==1. && (w.z<0.||k==1.))discard;
 float d=length(w-eye);vec3 V=normalize(eye-w);
 vec3 N=normalize(cross(dFdx(w),dFdy(w)));
 vec3 L=normalize(vec3(-.52,-.44,.89-.47*warmth));
 vec2 p=w.xy+w.z*vec2(.35,1.);
 vec3 sky=vec3(.84,.87,.84);
 if(k==1.){
  vec2 uv=gl_FragCoord.xy/dim;
  float wave=noise(w.xy*vec2(2.,15.)+vec2(.38,-.82)*time)+.55*noise(w.xy*vec2(6.,33.)+time*.72)-.79;
  vec3 reflected=texture(mirror,vec2(uv.x,1.-uv.y)+vec2(.005,.023)*wave).rgb;
  vec3 a=mix(vec3(.126,.256,.246),reflected,clamp(.89-V.z*.66,.32,.82));
  a+=.043*wave+smoothstep(.46,.64,wave)*.12;
  frag=vec4(a,1.);return;
 }
 float sun=0.;
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)
  sun+=step(shadow.z-.00074,texture(sm,shadow.xy+vec2(i,j)/3072.).r)/9.;
 if(max(abs(shadow.x-.5),abs(shadow.y-.5))>.49)sun=1.;
 float nd=max(dot(N,L),0.);
 float f=noise(p*2.)*.12+noise(p*13.)*.088+noise(p*55.)*.09-.15;
 if(k==3.){
  float leaf=noise(p*7.2)+.54*noise(p*24.);
  leaf+=.47*noise(p*68.)-.235;
  if(leaf<.48)discard;
  f+=leaf*.52-.39;
  nd=.46+.31*nd;
 }
 if(k==4.){
  vec2 grain=vec2(abs(N.z)>.6?w.x:w.x+w.y,abs(N.z)>.6?w.y:w.z);
  float knots=noise(grain*2.1);
  float stripe=noise(vec2(grain.x*2.8,grain.y*110.+knots*4.));
  f+=(stripe-.5)*.28-.15*smoothstep(.65,.86,knots);
  f-=.23*(1.-smoothstep(.018,.045,abs(stripe-.31)))*smoothstep(.61,.81,knots);
 }
 if(k==2.)f+=.085*noise(p*86.)-.10*noise(p*.84);
 vec3 a=c*(1.+f)*(vec3(.55,.63,.72)*(.75+.25*N.z)+sun*(.16+nd*.61)*vec3(1.11,.99,.8));
 if(k==6.)a=c*(.92+f+.1*noise(w.xy*.32)+.034*sin(15.*w.x+noise(w.xy)*3.))*(.79+.21*sun);
 if(k==5.){
  vec3 ray=reflect(-V,N);
  float block=noise(floor(ray.xy*20.)+3.);
  float edge=smoothstep(-.02,.01,ray.z+.23-block*.26);
  vec3 env=mix(vec3(.13,.24,.31)+block*.19,vec3(.66,.81,.89)-.26*ray.z,edge);
  a=mix(a,env,.44+.38*pow(1.-abs(dot(V,N)),2.));
  a+=vec3(1.,.87,.58)*pow(max(0.,dot(ray,L)),85.)*.75;
 }
 if(k==2.)a+=vec3(.36,.26,.10)*sun*pow(max(0.,dot(reflect(-L,N),V)),8.);
 if(k==3.)a+=vec3(.073,.064,.011)*sun;
 a*=mix(vec3(1.),vec3(1.16,.89,.69),warmth);
 sky=mix(sky,vec3(1.,.78,.55),warmth);
 a=mix(a,sky,1.-exp(-max(0.,d-17.)*(.016+.038*mist)));
  if(k==2. && regild>0.)a*=mix(vec3(.82,.78,.69),vec3(1.24,1.17,1.02),smoothstep(w.x-.35,w.x+.35,8.*regild-4.));
 frag=vec4(haze(a,-V,d),1.);
}"""
def init(arr,width):
 global W,H,screen,reflect,depth,ls,main,sun,count
 W=width;H=width*16//9
 sun=program(vs,'void main(){}');main=program(vs,fs)
 arr=np.ascontiguousarray(arr,dtype='f').reshape(-1,9);count=len(arr)
 vao=new('VertexArrays');va(vao);buf=new('Buffers')
 fn('BindBuffer',None,U,U)(34962,buf)
 fn('BufferData',None,U,C.c_ssize_t,V,U)(34962,arr.nbytes+3600000,None,35048)
 fn("BufferSubData",None,U,C.c_ssize_t,C.c_ssize_t,V)(34962,0,arr.nbytes,arr.ctypes.data)
 for j in range(3):
  fn('EnableVertexAttribArray',None,U)(j)
  fn('VertexAttribPointer',None,U,I,U,U,I,V)(j,3,5126,0,36,V(12*j))
 depth=target(3072,3072,True);screen=target(W,H)
 reflect=target(W//2,H//2)
 col=tex(W//2,H//2,False)
 fn('FramebufferTexture2D',None,U,U,U,U,I)(36160,36064,3553,col,0)
 reflect=(reflect[0],col)
 ls=np.diag([1/22,1/22,-1/150,1])@look(np.array([-52,-44,89]),np.zeros(3))
 ls[2,3]-=np.linalg.norm([-52,-44,89])/150
 gl.glEnable(2929)
def frame(time,eye,focus,embers=0,regild=0,mobile=None,warmth=0,mist=0):
 extra=0
 if mobile:
  buf=np.ascontiguousarray(mobile,dtype='f').reshape(-1,9)
  extra=len(buf)
  if extra>100000:raise ValueError('mobile mesh budget')
  fn('BufferSubData',None,U,C.c_ssize_t,C.c_ssize_t,V)(34962,count*36,buf.nbytes,buf.ctypes.data)
 a=1.99
 def vp(e,t):return np.array([[a,0,0,0],[0,a*W/H,0,0],[0,0,-1.0006,-.24],[0,0,-1,0]])@look(e,t)
 flip=np.array([1,1,-1])
 lighting=ls
 if warmth:
  origin=np.array([-52,-44,89-47*warmth])
  lighting=np.diag([1/22,1/22,-1/150,1])@look(origin,np.zeros(3))
  lighting[2,3]-=np.linalg.norm(origin)/150
 for idx,(pr,fb,x,y,m) in enumerate([(sun,depth,3072,3072,lighting),(main,reflect,W//2,H//2,vp(eye*flip,focus*flip)),(main,screen,W,H,vp(eye,focus))]):
  bind(36160,fb[0]);gl.glViewport(0,0,x,y);gl.glClearColor(F(.84+.16*warmth if warmth or mist or mobile is None else .75),F(.87-.09*warmth if warmth or mist or mobile is None else .83),F(.84-.29*warmth if warmth or mist or mobile is None else .87),F(1));gl.glClear(16640)
  use(pr)
  for name,A in [(b'light',lighting),(b'vp',m)]:
   mm=np.ascontiguousarray(A.T,'f');mat4(loc(pr,name),1,0,mm.ctypes.data)
  for name,num in [(b'time',time),(b'passNo',idx),(b'embers',embers),(b'regild',regild),(b'warmth',warmth),(b'mist',mist)]:fn('Uniform1f',None,I,F)(loc(pr,name),num)
  fn('Uniform3f',None,I,F,F,F)(loc(pr,b'eye'),*eye)
  fn('Uniform2f',None,I,F,F)(loc(pr,b'dim'),x,y)
  for i,name,texture in [(1,b'mirror',reflect[1] if idx==2 else 0),(0,b'sm',depth[1] if idx else 0)]:
   fn('ActiveTexture',None,U)(33984+i);gl.glBindTexture(3553,texture);fn('Uniform1i',None,I,I)(loc(pr,name),i)
  gl.glDrawArrays(4,0,count+extra)
 pix=np.empty((H,W,3),'uint8')
 fn('ReadPixels',None,I,I,I,I,U,U,V)(0,0,W,H,6407,5121,pix.ctypes.data)
 assert not gl.glGetError()
 return Image.fromarray(pix[::-1])
