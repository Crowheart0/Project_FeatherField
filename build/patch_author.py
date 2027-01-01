#!/usr/bin/env python3
"""Patch the demo's author line: render ASCII identity over the baked bar."""
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BAR = (0x19, 0x3b, 0x36)
TEXT = (0xb8, 0xc9, 0xa5)
LABEL = "WANG LIANWEN   524030910003"

font = ImageFont.truetype(FONT, 15)
probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
w = int(probe.textlength(LABEL, font=font)) + 16
patch = Image.new("RGB", (max(w, 340), 24), BAR)
d = ImageDraw.Draw(patch)
d.text((0, 3), LABEL, font=font, fill=TEXT)
patch.save(ROOT / "build" / "author-patch.png")

src = ROOT / "demo-raw.mp4"
if not src.exists():
    src = ROOT / "demo.mp4"
dst = ROOT / "demo-patched.mp4"
subprocess.run([
    "ffmpeg", "-v", "error", "-y", "-i", str(src),
    "-i", str(ROOT / "build" / "author-patch.png"),
    "-filter_complex", "[0:v][1:v]overlay=29:57",
    "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p",
    "-c:a", "copy", "-movflags", "+faststart", str(dst)], check=True)
print("patched", dst, dst.stat().st_size)
