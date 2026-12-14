"""Articulated figures and deterministic, time-dependent scene elements."""
import math as m
import random
from scenery import Mesh

def rod(g,p,q,r,s,color):
    dx,dy,dz=[b-a for a,b in zip(p,q)]
    h=m.hypot(dx,dy,dz)
    if h<1e-7:return
    dx,dy,dz=dx/h,dy/h,dz/h
    a=m.hypot(dx,dy)
    x,y=(-dy/a,dx/a) if a else (1,0)
    u=(x,y,0);v=(-y*dz,x*dz,dx*y-dy*x)
    def ring(o,w):
        return [tuple(o[j]+w*(m.cos(t)*u[j]+m.sin(t)*v[j]) for j in range(3)) for t in [i*m.pi/4 for i in range(8)]]
    b,c=ring(p,r),ring(q,s)
    g.poly(b,color);g.poly(c,color)
    for i in range(8):g.poly([b[i-1],b[i],c[i],c[i-1]],color)

def step(t,leg):
    # The planted foot stays in world space for half of each stride.
    f=(t+leg*.5)%1
    u=max(0,2*f-1)
    return .23-.92*f+.92*u*u*(3-2*u),.104*m.sin(m.pi*u)

def figure(g,t,origin,heading,coat,scale,work=False):
    c,s=m.cos(heading),m.sin(heading)
    skin='b87d56';pants='38363a';shoe='251e1b'
    def P(x,y,z):return (origin[0]+scale*(x*c-y*s),origin[1]+scale*(x*s+y*c),origin[2]+scale*z)
    def bar(a,b,r,end,col):rod(g,P(*a),P(*b),r*scale,end*scale,col)
    wave=m.sin(2*m.pi*t)
    hip=.855+.021*m.cos(4*m.pi*t) if not work else .835
    lean=.17+.062*wave if work else .035
    bar((0,0,hip-.075),(lean,0,hip+.43),.158,.192,coat)
    bar((.018,0,hip+.02),(.021,0,hip+.07),.17,.17,pants)
    bar((lean,0,hip+.38),(lean,0,hip+.54),.07,.063,skin)
    bar((lean,0,hip+.49),(lean,0,hip+.72),.092,.122,skin)
    bar((lean-.02,0,hip+.65),(lean-.02,0,hip+.77),.14,.093,'292623')
    bar((lean+.105,0,hip+.61),(lean+.131,0,hip+.59),.027,.015,skin)
    if work:bar((lean,0,hip+.69),(lean,0,hip+.727),.148,.14,'d9cba5')
    for i in range(2):
        sign=(-1)**i
        x,z=step(t,i) if not work else (.15*sign,0)
        y=sign*.105
        # Equal-length two-link IK, forward knee bend.
        h=hip-.09-z
        k=m.sqrt(max(0,.434**2-(h*h+x*x)/4))/m.hypot(h,x)
        knee=(.5*x+k*h,y,hip-.5*h+k*x)
        bar((0,y,hip),knee,.10,.081,pants)
        bar(knee,(x,y,z+.09),.081,.054,pants)
        bar((x-.04,y,z+.061),(x+.146,y,z+.058),.063,.055,shoe)
        shoulder=(lean,.194*sign,hip+.367)
        elbow=(lean+.023-.135*sign*wave,.228*sign,hip+.083)
        wrist=(lean+.118-.244*sign*wave,.217*sign,hip-.116)
        if work:
            elbow=(lean+.13,.24*sign,hip+.144)
            wrist=(lean+.35,.12*sign,hip+.17+.15*wave)
        bar(shoulder,elbow,.091,.074,coat)
        bar(elbow,wrist,.074,.043,coat)
        bar(wrist,(wrist[0]+.055,wrist[1],wrist[2]-.045),.045,.036,skin)
    if work:
        bar((lean+.35,-.12,hip+.16+.15*wave),(lean+.46,-.12,hip+.29+.20*wave),.021,.021,'9f7545')
        bar((lean+.42,-.12,hip+.29+.2*wave),(lean+.54,-.12,hip+.29+.2*wave),.044,.044,'55514e')

def mobile(scene,t):
    g=Mesh()
    for person in scene.get('crew',[]):
        start=person.get('start',0)
        if t<start:continue
        q=t-start;scale=person['scale'];angle=m.radians(person['heading'])
        work=person['action']=='work'
        phase=q*person.get('pace',1)
        travel=0 if work else phase*.92*scale
        x,y,z=person['origin']
        figure(g,phase,(x+travel*m.cos(angle),y+travel*m.sin(angle),z),angle,person['coat'],scale,work)
    rng=random.Random(18)
    for event in scene.get('dynamics',[]):
        x,y,z=event['origin'];span=event['span'];kind=event['kind']
        u=t/scene['seconds']
        if kind=='flood':
            height=event['height']*u*u*(3-2*u)
            g.box(x,y,z+height-.025,span,span,.025,'46777d',1)
        elif kind=='snow':
            for i in range(340):
                q=(rng.random()*8-t*rng.uniform(.8,1.7))%8
                g.blob(x+rng.uniform(-.5,.5)*span+.31*m.sin(q+t),y+rng.uniform(-.5,.5)*span,z+q,.022,.022,.023,'e5edf1',0,4)
        elif kind=='debris':
            for i in range(52):
                a=rng.uniform(0,6.283);v=rng.uniform(.2,span*.5);q=max(0,t-rng.uniform(0,.65))
                h=max(0,event['height']-4.905*q*q)
                r=v*min(q,m.sqrt(event['height']/4.905))
                g.blob(x+r*m.cos(a),y+r*m.sin(a),z+h+.084,.128,.13,.08,'736457')
    if scene.get('effect')=='embers':
        for i in range(76):
            a=rng.random()*6.283;age=(rng.random()*1.7+t)%1.7
            h=(2.6*age-.64*age*age);size=.034*(1-age/1.7)*(1-t/scene['seconds'])
            g.blob(1.45*m.cos(a)+.28*h+.17*m.sin(t*3+a),m.sin(a),.6+h,size,size,size*1.7,'ffa338',0,4)
    if scene.get('models'):
        from cast_library import instance
        for item in scene['models']:g.rows.extend(instance(item,t))
    return g.rows
