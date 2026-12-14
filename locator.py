"""Small-area geographic locator. Layers use dated GeoJSON WGS84 LineStrings."""
import math
from PIL import Image,ImageDraw,ImageFont

def project(lon,lat,origin):
    if not (-180<=lon<=180 and -90<=lat<=90):raise ValueError('bad WGS84 point')
    dx=((lon-origin['lon']+180)%360)-180
    return 111195*dx*math.cos(math.radians(origin['lat'])),111195*(lat-origin['lat'])

def panel(data,year,width):
    points=data['points']
    if not 1<=len(points)<=6:raise ValueError('use one to six landmarks')
    ref=points[0]
    coords=[project(p['lon'],p['lat'],ref) for p in points]
    paths=[]
    for p in points:
        if not p['source'].startswith('https://'):raise ValueError('missing coordinate evidence')
    for f in data.get('features',[]):
        meta=f['properties']
        if not meta['from']<=year<=meta['to']:continue
        if not meta['source'].startswith('https://') or f['geometry']['type']!='LineString':
            raise ValueError('dated geographic line required')
        line=[project(x,y,ref) for x,y in f['geometry']['coordinates']]
        paths.append((meta['kind'],line))
        coords.extend(line)
    X,Y=zip(*coords)
    span=max(max(X)-min(X),max(Y)-min(Y),300)
    if span>80000:raise ValueError('use a regional projection instead')
    k=min(260/max(300,max(X)-min(X)),328/max(300,max(Y)-min(Y)))
    def xy(p):return 56+(p[0]-min(X))*k,89+(max(Y)-p[1])*k
    im=Image.new('RGBA',(650,508))
    draw=ImageDraw.Draw(im)
    draw.rounded_rectangle((1,1,648,506),28,fill=(12,31,38,230),outline='#d8bd83',width=4)
    def label(x,y,text,size,ink='white'):
        try:font=ImageFont.truetype('arialbd.ttf',size)
        except OSError:font=ImageFont.load_default(size=size)
        draw.text((x,y),text,font=font,fill=ink,anchor='lm')
    label(30,37,data['title'][:18]+'  /  LOCATOR',32,'#fad695')
    label(565,38,'N ^',29)
    for i in range(60,636,55):draw.line((i,70,i,434),fill='#30454a')
    for i in range(78,435,55):draw.line((24,i,626,i),fill='#30454a')
    for kind,line in paths:
        draw.line([xy(p) for p in line],fill={'river':'#6fbec9','road':'#ded1b5','boundary':'#b78475'}[kind],width=7)
    for j,p in enumerate(points):
        x,y=xy(coords[j]);col='#ffc265' if j==0 else '#e8f3ed'
        draw.ellipse((x-11,y-11,x+11,y+11),fill=col)
        if j==0:draw.ellipse((x-21,y-21,x+21,y+21),outline=col,width=4)
        label(x+28,y,p['name'][:15],36,col)
    length=10**math.floor(math.log10(165/k))
    draw.line((35,467,35+k*length,467),fill='white',width=6)
    label(52+k*length,468,str(length)+' m',28)
    label(331,468,'WGS84',26,'#aed1d1')
    return im.resize((width,round(width*508/650)),Image.Resampling.LANCZOS)
