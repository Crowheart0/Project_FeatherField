import glob
import subprocess
import sys

print("python", sys.version.split()[0])
try:
    from PIL import Image, ImageFont  # noqa: F401
    import PIL
    print("pillow", PIL.__version__)
except Exception as exc:  # noqa: BLE001
    print("pillow missing:", exc)
for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
          "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
    import os
    print("font", os.path.exists(f), f)
print("ffmpeg", subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True).stdout.splitlines()[0])
print("demo", glob.glob("/mnt/d/files/OS/final/**/demo.mp4", recursive=True)[:3])
