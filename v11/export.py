from pathlib import Path
src=Path("river.py").read_text(encoding="utf8")
exec(src[:src.index('E.init(G,')])
exec(src[src.index('seconds=['):src.index('def shot(real)')].replace('from film import score,Encoder',''))
E.render=lambda yr,sec,eye,target,lens:[yr,E.clock8,*eye,*target,lens]
cam=[]
for frame in range(3360):
 E.live=frame/24
 E.clock8=np.interp(E.live,newclock,oldclock)
 cam.append(camera(np.interp(timeline(E.clock8),seconds,years)))
out={'cam':np.array(cam)}
for k,vs in G.items():
 out['I'+k]=np.array(vs)
 if not k.startswith('@'):out['M'+k]=E.meshdata(k)
print(len(G),len(cam),np.min(np.diff(out['cam'][:,0])),[(k,len(v)) for k,v in G.items() if not k.startswith('@')])
np.savez_compressed('scene.npz',**out)
