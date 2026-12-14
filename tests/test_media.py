from pathlib import Path
import unittest, tempfile, shutil, sys
from history import run, join, probe
@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),'requires ffmpeg and ffprobe')
class TestMedia(unittest.TestCase):
    def test_concat(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)
            for i in (0,1):
                run('ffmpeg','-v','error','-f','lavfi','-i','color=s=320x180:r=24','-f','lavfi','-i','sine=frequency=440:sample_rate=48000','-t',1,'-c:v','libx264','-c:a','aac',p/f'{i}.mp4')
            join([p/'0.mp4',p/'1.mp4'],p/'joined.mp4')
            self.assertLess(abs(probe(p/'joined.mp4')[1]-2),.15)

