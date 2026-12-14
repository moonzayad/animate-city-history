"""Local scene footprints only. No assumed roads or geographic coordinates."""
from PIL import Image, ImageDraw

def site_plan(scene,width,pond=False):
    items=scene['assets']
    if not items:
        return None
    fx,fy=scene.get('focus',[0,0,1])[:2]
    radius=16. if pond else 1.
    for item in items:
        x,y,w,h,_=item['rect']
        radius=max(radius,abs(x-fx)+w/2,abs(y-fy)+h/2)
    m=480
    k=209/radius
    layer=Image.new('RGBA',(m,m))
    draw=ImageDraw.Draw(layer)
    draw.rounded_rectangle((1,1,478,478),32,fill=(23,38,42,222),outline='#dfcca3',width=4)
    if pond:
        from scenery import shoreline
        bank=[(240+(i*1.35-fx)*k,240-(shoreline(i*1.35)-fy)*k) for i in range(-50,51)]
        draw.rectangle((30,30,450,450),fill='#53683f')
        water=Image.new('L',layer.size)
        ImageDraw.Draw(water).polygon(bank+[(bank[-1][0],480),(bank[0][0],480)],fill=255)
        layer.paste('#347881',(30,30,450,450),water.crop((30,30,450,450)))

    colors={'water':'#498ba0','road':'#f2d2a0','tree':'#74935c','rubble':'#ae745c','building':'#d6bd8e','tower':'#db9e52'}
    for kind,color in colors.items():
        for item in items:
            if item['kind']!=kind:continue
            x,y,w,h,_=item['rect']
            u=240+(x-fx)*k
            v=240-(y-fy)*k
            a,b=max(2,w*k/2),max(2,h*k/2)
            shape=draw.ellipse if kind=='tree' else draw.rectangle
            shape((u-a,v-b,u+a,v+b),fill=color)
    draw.ellipse((221,221,259,259),outline='white',width=6)
    draw.ellipse((233,233,247,247),fill='#fe673b')
    return layer.resize((width,width),Image.Resampling.LANCZOS)
