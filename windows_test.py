"""Generate a disposable five-minute moving target and verify Windows decode."""
from pathlib import Path
import sys, tempfile, math, struct
sys.path.insert(0,str(Path(__file__).parent/'legacy'))
from mf import Encoder, Image
from PIL import ImageDraw
with tempfile.TemporaryDirectory() as folder:
    path=Path(folder)/'motion.mp4'
    enc=Encoder(str(path),320,180,24)
    sound=b''.join(struct.pack('<hh',v,v) for v in (int(2100*math.sin(i*2*math.pi*432/48000)) for i in range(2000)))
    for i in range(7200):
        im=Image.new('RGB',(320,180),'#153046')
        pen=ImageDraw.Draw(im)
        x=i%300
        pen.rectangle((x,90,x+16,106),fill='#ffbc68')
        pen.text((20,18),str(i),fill='white')
        enc.frame(i,im,sound)
    enc.close()
    data=path.read_bytes()
    timescale,total=struct.unpack_from('>II',data,data.index(b'mvhd')+16)
    print('Seconds',total/timescale,'Bytes',len(data),flush=True)
    assert abs(total/timescale-300)<.15
    import verify_win
    verify_win.verify(path,7200)
