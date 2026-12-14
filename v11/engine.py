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
vs="""
layout(location=0) in vec3 pos;
layout(location=1) in vec3 norm;
layout(location=2) in vec3 center;
layout(location=3) in vec3 size;
layout(location=4) in vec3 tint;
layout(location=5) in vec4 timevec;
layout(location=7) in vec3 pigment;
layout(location=6) in vec3 param;
uniform mat4 view,light;
uniform float yr,sec,clock8,live;
out vec3 N,P,C,sh,plume;
out vec2 uv;
flat out float mat;
void main(){
 plume=vec3(0.);float age=timevec.x>=199.?clock8+200.:yr;
 float fac=smoothstep(timevec.x,timevec.x+timevec.y,age);
 if(age>=timevec.z)fac=0.;
 if(fac<.001){gl_Position=vec4(2.,2.,2.,1.);return;}
 float r=timevec.w;
 mat2 rot=mat2(cos(r),sin(r),-sin(r),cos(r));
 vec3 p=pos*size;
 uv=vec2(abs(norm.x)>.6?p.y:p.x,p.z);
 p.xy=rot*p.xy;
 p.z+=center.z;
 if(timevec.x>=199.){if(fac<.5){gl_Position=vec4(2.,2.,2.,1.);return;}}
 else if(param.x==8.||param.x==11.||param.x==12.)p.z=center.z+pos.z*size.z*fac;
 else if(param.x<40. && size.z>.2 && param.x!=6. && param.x!=13. && center.z<.4) p.z=min(p.z,center.z+ceil(fac*size.z*7.)/7.);
 else if(fac<.42){gl_Position=vec4(2.,2.,2.,1.);return;}
 if(param.x>=20. && param.x<=40.){
  float speed=length(param.yz);
  float elapsed=(yr-timevec.x)*(timevec.x>36.45 && timevec.x<36.7?5.8:1.34);
  vec2 dir=param.yz/max(speed,.001);
  p.xy+=center.xy+param.yz*elapsed;
  if(param.x>=30. && param.x<=37.){
   float travel=elapsed*speed;
   float phase=fract(travel/.48+.5*mod(param.x,2.));
   float stepX=phase<.5?.12-phase*.48:-.12+.24*smoothstep(.5,1.,phase);
   float lift=phase<.5?0.:.09*sin((phase-.5)*6.2831853);
   float activeStep=smoothstep(.004,.055,speed);
   float knee=.5*stepX+lift*.91;
   if(param.x<32.)p.xy+=dir*activeStep*knee*(1.-pos.z);
   else if(param.x<34.)p.xy+=dir*activeStep*mix(stepX,knee,pos.z);
   else if(param.x<36.)p.xy+=dir*activeStep*stepX;
   else p.xy+=dir*activeStep*stepX*(1.-pos.z);
   if(param.x<36.)p.z+=lift*activeStep*(param.x<32.?.48*(1.-pos.z):param.x<34.?1.-.52*pos.z:1.);
  }
  if(param.x==23.){p.x+=1.89*sin(live*2.73);p.y+=.57*cos(live*3.65);p.z+=.16*abs(sin(8.*live));}
 }else p.xy+=center.xy+param.yz*sec;
 if(param.x==11. || param.x==12.){
 float f=fract(live*(param.x==11.?1.54:.39)+center.x*7.31+center.y*2.31);
 plume=vec3(pos.xy,f);
 if(param.x==12.)p.xy+=pos.xy*(.54+f*1.8);
 else {p.xy-=pos.xy*f*.28;p.x+=pos.z*pos.z*.28*sin(live*8.+center.y*7.);}
 p.y+=f*.27*sin(7.*f+live+center.x);p.x+=.21*f*sin(f*9.+2.*live+center.y);p.z+=f*(param.x==11.?1.48:6.4);
 p.x+=sin(11.*live+center.y*19.)*.11*f+f*f*(param.x==11.?.34:3.);
 }
 float bend=2.65*sin(p.x*.103)+1.14*sin(p.x*.21);
 if(timevec.x>=199.)p.y+=1.626;
 else p.y+=bend+.43*sin(.33*p.x+.42*p.y)*smoothstep(0.,5.,p.y);
 if(param.x==3. || param.x>=41.)p.z+=(.022*sin(live*3.+p.x*1.6)+.012*sin(live*4.+p.y*3.-p.x))*(1.-smoothstep(36.,36.55,sec)+smoothstep(38.4,39.,sec));
 N=vec3(rot*norm.xy,norm.z);C=tint;if(param.x>=40. && param.x<=42. && pigment!=vec3(1.,0.,1.))C=pigment;P=p;mat=param.x;
 if(mat==7. && yr<1977.)C=vec3(.42,.28,.16);
 gl_Position=view*vec4(p,1.);
 sh=(light*vec4(p,1.)).xyz*.5+.5;
}
"""
fs="""
in vec3 N,P,C,sh,plume;
in vec2 uv;
flat in float mat;
uniform float yr,sec,clock8,live;
uniform vec3 eye;
uniform sampler2D sm;
out vec4 color;
float hash(vec2 p){vec3 p3=fract(vec3(p.xyx)*.1031);p3+=dot(p3,p3.yzx+33.33);return fract((p3.x+p3.y)*p3.z);}
float noise(vec2 p){
 vec2 a=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(hash(a),hash(a+vec2(1,0)),f.x),mix(hash(a+vec2(0,1)),hash(a+1.),f.x),f.y);
}
void main(){
 vec3 base=C;vec3 n=normalize(N);
 vec3 l=normalize(vec3(-.74,-.42,.68)),v=normalize(eye-P);
 float nd=max(dot(n,l),0.);
 float shadow=0.;
 if(all(lessThan(abs(sh.xy-.5),vec2(.499)))){
 for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++)
 shadow+=step(texture(sm,sh.xy+vec2(a,b)/3072.).r+.00022,sh.z)/9.;}
 float spec=0.; if(mat==9. && abs(n.z)<.1){
  vec2 win=fract(uv*vec2(1.95,1.47)+vec2(.52,.0));
  float glass=step(.24,win.x)*step(win.x,.76)*step(.21,win.y)*step(win.y,.78);
  base=mix(base,vec3(.19,.135,.09),glass*.88);
  base*=.85+.15*noise(P.xy*17.+P.z);
 }
 if(mat==5. && abs(n.z)<.12){
  vec2 p=uv*vec2(3.2,6.7);
  p.x+=.5*mod(floor(p.y),2.);
  base*=.89+.14*hash(floor(p))-.10*step(.945,fract(p.y))-.07*step(.95,fract(p.x));
 }
 if(mat==13.){
  float fibre=hash(floor(vec2(uv.x*63.,uv.y*3.)));
  base*=.71+.42*fibre+.14*noise(P.xy*14.)-.17*step(.91,fract(P.z*6.));
 }
 if(mat==14.){
  base*=.79+.24*noise(P.xy*6.+P.z*3.)+.13*noise(P.xy*20.);
  if(yr<17.)base*=.74+.33*hash(floor(uv*vec2(13.,.3)));
 }
 if(mat==6.){
  vec2 tile=vec2(P.x+P.y,P.z)*vec2(9.,15.);
  base*=.88+.17*hash(floor(tile))-.20*step(.87,fract(tile.y));
 }

 if(mat==1. || mat==2.){
 if(abs(n.z)<.1){
 vec2 coord=uv*vec2(mat==1.?4.:6.,3.15);
 vec2 w=fract(coord);
 float pane=step(.17,w.x)*step(w.x,.83)*step(.16,w.y)*step(w.y,.81);
 float light=hash(floor(coord)+floor(P.xy*.12));
 if(mat==1.)base=mix(base,mix(vec3(.144,.168,.18),vec3(.92,.69,.38),step(.94,light)),pane*.88);
 else{
 base=mix(base,vec3(.67,.79,.82),.28*(1.-w.y)+.45*step(.93,w.x)+.45*step(.9,w.y));
 base*=.82+.22*light;
 spec=.38*pow(max(dot(reflect(-v,n),l),0.),6.);
 }
 }else base*=.84+.19*noise(P.xy*15.);
 }
 if(mat==3.){
 vec2 p=P.xy;
 float a=noise(p*vec2(2.,17.)+vec2(sec*.5,sec))*.55+noise(p*vec2(.5,6.)-sec*.5)*.45;
 a+=.1*sin(14.*p.y+2.*sin(p.x+live)+live*3.)+.055*sin(21.*p.y-p.x*4.-live*4.);base=mix(vec3(.09,.24,.28),vec3(.36,.49,.48),a);
 spec=.41*smoothstep(.70,.96,a)*(.5+.5*cos(p.x*.8+p.y*.21))+noise(p*.65)*.04;
 }
 if(mat==4.)base*=.69+.32*noise(P.xy*.34)+.14*noise(P.xy*5.);
 if(mat==5.)base*=.81+.17*noise(P.xy*11.);
 if(mat==6.)base*=.86+.22*noise(P.xy*21.);
 if(mat==8.)base*=.8+.32*noise(P.xy*6.);
 vec3 ambient=vec3(.54,.62,.74)*(.8+.2*n.z);
 vec3 lit=base*(ambient+vec3(.97,.83,.62)*nd*(1.-shadow*.88))+spec*(1.-shadow);
 float fog=smoothstep(35.,96.,length(eye-P));
 lit=mix(lit,vec3(.79,.832,.834),fog*.94);
 vec2 screenUV=gl_FragCoord.xy/vec2(1080,1920);
 lit=(lit-.42)*1.09+.42;
 lit*=1.-.28*dot(screenUV-.5,screenUV-.5);
 lit+=(hash(gl_FragCoord.xy)-.5)*.024;
float heat=smoothstep(28.6,30.,sec)*(1.-smoothstep(33.1,33.5,sec))+smoothstep(33.5,34.,sec)*(1.-smoothstep(35.2,36.,sec))+smoothstep(5.,5.6,sec)*(1.-smoothstep(6.25,7.,sec))+smoothstep(51.8,52.25,sec)*(1.-smoothstep(53.,53.8,sec));
 float ice=smoothstep(36.,36.6,sec)*(1.-smoothstep(38.35,39.25,sec));
 if(mat==3.)lit=mix(lit,vec3(.69,.81,.84)+.18*noise(P.xy*2.),ice);
 else lit=mix(lit,vec3(.86,.91,.95),ice*.66*max(0.,n.z));
 if(mat==9.||mat==6.||mat==5.)lit*=.81+.26*noise(P.xy*4.+P.z*3.);
 if(mat==4.)lit*=.78+.35*noise(P.xy*.18);
 float dusk=smoothstep(23.,26.,sec)*(1.-smoothstep(31.,34.,sec));
 lit*=mix(vec3(1.),vec3(1.08,.84,.72),dusk);
 if(mat==9. && abs(n.z)<.1 && base.r<.26)lit+=vec3(.74,.41,.09)*dusk;
 float storm=smoothstep(31.6,32.3,sec)*(1.-smoothstep(33.25,33.65,sec));
 lit=mix(lit,vec3(.42,.47,.49),storm*.36);
 vec2 q=gl_FragCoord.xy; q.x+=q.y*.22;
 float rain=step(.985,hash(floor(q/vec2(3.,49.)+vec2(0.,sec*65.))));
 lit+=storm*rain*.115;
 float flake=step(.989,hash(floor(gl_FragCoord.xy/4.+vec2(6.,17.)*live)));
 lit+=ice*flake*.33;
 lit=mix(lit,vec3(.73,.76,.74),smoothstep(58.,104.,length(eye-P))*.8);
 
 lit*=mix(vec3(1.1,.98,.81),vec3(1.),smoothstep(34.,47.,sec));
 lit*=1.-heat*.54;
 lit+=heat*vec3(1.,.29,.028)*exp(-length(P-vec3(0.,-1.,3.))*.43)*(.96+.15*sin(sec*29.));
 if(mat==11.)lit=vec3(1.65,.21+.79*noise(P.xy*5.+P.z-live*9.),.025);
 if(mat==12. || mat==11.){
 float edge=noise(P.xy*3.+vec2(P.z-live,P.z*.8-live*1.7))*.53+noise(P.xy*8.-live)*.21;
 float grain=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.005837))));
 float density=(1.-smoothstep(.17,.54,length(plume.xy)))*(.48+edge)*(1.-smoothstep(.48,1.,plume.z));
 if(grain>(mat==12.?.73:1.26)*density)discard;
 } if(mat==12.)lit=vec3(.16,.14,.13)*(.6+noise(P.xy*2.+P.z))+.014*P.z;
 lit=mix(lit,vec3(.79,.832,.834),smoothstep(76.,108.,length(eye-P))); color=vec4(lit,1.);
}
"""
def unit(a):return a/np.linalg.norm(a)
def look(eye,target):
 z=unit(eye-target);x=unit(np.cross([0,0,1],z));y=np.cross(z,x)
 m=np.eye(4);m[:3,:3]=[x,y,z];m[:3,3]=-m[:3,:3]@eye;return m
def meshdata(shape):
 m=[]
 def face(*p):
  a,b,c=np.array(p[:3]);n=unit(np.cross(b-a,c-a))
  for i in range(1,len(p)-1):
   for j in [0,i,i+1]:m.append([*p[j],*n])
 if shape in ['brace','backbrace']:
  slope=1 if shape=='brace' else -1
  pts=[(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]
  def v8(i,h):
   x,y=pts[i%4];return x,y,.5+slope*x*.92+h*.08
  for i in range(4):face(v8(i,0),v8(i+1,0),v8(i+1,1),v8(i,1))
  face(*[v8(i,1) for i in range(4)])
  face(*[v8(i,0) for i in reversed(range(4))])
 elif shape in ['box','roof']:
  pts=[(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]
  for i,(x,y) in enumerate(pts):
   u,v=pts[(i+1)%4]
   if shape=='box':face((x,y,0),(u,v,0),(u,v,1),(x,y,1))
   elif i%2==0:face((x,y,0),(u,v,0),(0,y,1))
   else:face((x,y,0),(u,v,0),(0,v,1),(0,y,1))
  if shape=='box':face(*[(x,y,1) for x,y in pts])
 else:
  count=6 if shape=='tree' else 20
  profile={'tree':[(0,.13),(.35,.48),(.69,.39),(1,.04)],'tube':[(0,.5),(1,.5)],'cone':[(0,.5),(1,.001)],'dome':[(sin(a*pi/20),.5*cos(a*pi/20)) for a in range(10)]+[(1,.001)],'egg':[(i/14,.32+.17*sin(i*pi/11)-.27*(i/14)**6) for i in range(15)]}[shape]
  for i in range(count):
   a=i*2*pi/count;b=(i+1)*2*pi/count
   for (z,r),(h,s) in zip(profile,profile[1:]):
    face((r*cos(a),r*sin(a),z),(r*cos(b),r*sin(b),z),(s*cos(b),s*sin(b),h),(s*cos(a),s*sin(a),h))
   face((0,0,h),(s*cos(a),s*sin(a),h),(s*cos(b),s*sin(b),h))
 return np.array(m,'f')
from pathlib import Path
cache=dict(np.load(Path(__file__).with_name('baked.npz')))
dynamic=[]
def upload(shape,items):
 vao=new('VertexArrays');va(vao)
 key=shape[1:].split(":")[0] if shape.startswith("@") else None
 m=cache[key][0] if key else meshdata(shape)
 for arr,layout in [(m,[(0,3),(1,3)]+([(7,3)] if key else [])),(np.array(items,'f'),[(2,3),(3,3),(4,3),(5,4),(6,3)])]:
  buf=new('Buffers');fn('BindBuffer',None,U,U)(34962,buf)
  fn('BufferData',None,U,C.c_size_t,V,U)(34962,arr.nbytes,arr.ctypes.data,35044)
  if key and arr is m and len(cache[key])>1:dynamic.append((buf,key,shape,min(i[9] for i in items),max(i[11] for i in items)))
  offset=0
  for k,n in layout:
   fn('EnableVertexAttribArray',None,U)(k);fn('VertexAttribPointer',None,U,I,U,U,I,V)(k,n,5126,0,arr.strides[0],offset)
   if 2<=k<=6:fn('VertexAttribDivisor',None,U,U)(k,1)
   offset+=4*n
 return vao,len(m),len(items),min(i[9] for i in items),max(i[11] for i in items)
va=fn('BindVertexArray',None,U)
draw=fn('DrawArraysInstanced',None,U,I,I,I)
use=fn('UseProgram',None,U)
loc=fn('GetUniformLocation',I,U,S)
mat4=fn('UniformMatrix4fv',None,I,I,U,V)
def init(items,w=1440,h=2560):
 global sun,main,objects,shadow,screen,light,W,H
 W=w;H=h
 sun=program(vs,'void main(){}');main=program(vs,fs)
 objects=[upload(k,v) for k,v in items.items()]
 shadow=target(3072,3072,True);screen=target(W,H)
 light=np.diag([1/58,1/58,-1/150,1])@look(np.array([-74,-42,68]),np.zeros(3))
 light[2,3]-=.72
 gl.glEnable(2929)
def render(yr,sec,eye,target,angle=49):
 for buf,key,shape,lo,hi in dynamic:
  if not lo<=yr<hi:continue
  phase=live*.48 if key=='canvas' else yr*float(shape.split(':')[1])+float(shape.split(':')[2])
  arr=cache[key][int(phase%1*len(cache[key]))]
  fn('BindBuffer',None,U,U)(34962,buf)
  fn('BufferData',None,U,C.c_size_t,V,U)(34962,arr.nbytes,arr.ctypes.data,35040)

 a=1/tan(radians(angle/2))
 view=np.array([[a*H/W,0,0,0],[0,a,0,0],[0,0,-1.0006,-.24],[0,0,-1,0]])@look(eye,target)
 for pr,f,w,h,m in [(sun,shadow[0],3072,3072,light),(main,screen[0],W,H,view)]:
  bind(36160,f);gl.glViewport(0,0,w,h);gl.glClearColor(F(.79),F(.832),F(.834),F(1));gl.glClear(16640)
  use(pr)
  for name,A in [(b'light',light),(b'view',m)]:
   mm=np.ascontiguousarray(A.T,'f');mat4(loc(pr,name),1,0,mm.ctypes.data)
  for name,num in [(b'yr',yr),(b'sec',sec),(b'clock8',clock8),(b'live',live)]:fn('Uniform1f',None,I,F)(loc(pr,name),num)
  fn('Uniform3f',None,I,F,F,F)(loc(pr,b'eye'),*eye)
  gl.glBindTexture(3553,shadow[1] if pr==main else 0)
  for vao,count,n,start,end in objects:
   if start>=199 or start<=yr<end:va(vao);draw(4,0,count,n)
 pix=np.empty((H,W,3),'uint8')
 fn('ReadPixels',None,I,I,I,I,U,U,V)(0,0,W,H,6407,5121,pix.ctypes.data)
 assert not gl.glGetError()
 return Image.fromarray(pix[::-1])




