"""Local launcher. No authentication, downloads or paid calls."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
from datetime import datetime

root = Path(__file__).resolve().parent

def setup():
    env = os.environ.copy()
    for base in (root.parent, root.parent.parent):
        tools = base / "LocalApps"
        av = tools / "av/ffmpeg/binaries/bin"
        blender = sorted(tools.glob("blender*/blender.exe"))
        if (av / "ffmpeg.exe").is_file() and not shutil.which("ffmpeg", path=env["PATH"]):
            env["PATH"] = str(av) + os.pathsep + env["PATH"]
        if blender and not shutil.which("blender", path=env["PATH"]):
            env.setdefault("HISTORY_BLENDER", str(blender[-1]))
    return env

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("task", choices=["tower","kyoto","pack","check"])
    p.add_argument("file", nargs="?", type=Path)
    p.add_argument("--width",type=int,choices=[360,720,1080],default=720)
    a = p.parse_args()
    env = setup()
    if a.task=="check":
        from qwen_cpu import snapshot
        print("Local voice:",snapshot().name)
        for name in ("ffmpeg","ffprobe"):
            exe=shutil.which(name,path=env["PATH"])
            if not exe:raise SystemExit("Missing "+name)
            subprocess.run([exe,"-version"],check=True,stdout=subprocess.DEVNULL)
        subprocess.run([sys.executable,str(root/"test_highrise.py")],check=True,env=env)
        print("Local tools ready")
        return
    out=root/"out"/(a.task+"-"+datetime.now().strftime("%Y%m%d-%H%M%S-%f"))
    if a.task=="tower":
        cmd=[str(root/"highrise.py")]
    elif a.task=="kyoto":
        cmd=[str(root/"produce.py"),"Kyoto","--scenic","--voice","aiden"]
    else:
        if not a.file or not a.file.is_file() or a.file.suffix!=".json":p.error("Supply a reviewed .json scene pack")
        cmd=[str(root/"produce.py"),str(a.file.resolve()),"--voice","aiden"]
    subprocess.run([sys.executable,*cmd,"--width",str(a.width),"--out",str(out)],env=env,check=True)
    print(out/"study.mp4")
if __name__=="__main__":
    main()
