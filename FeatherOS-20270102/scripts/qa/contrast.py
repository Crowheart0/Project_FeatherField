"""Measure the pixels actually sent to PL110, without replacing the renderer."""
from pathlib import Path
import sys,json
from PIL import Image, ImageChops,ImageOps
from collections import Counter
src,out=map(Path,sys.argv[1:])
out.mkdir(exist_ok=False,parents=True)
def lum(rgb):
    values=[v/255 for v in rgb]
    return sum((c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)*w for c,w in zip(values,[.2126,.7152,.0722]))
def ratio(c,d):
    v,w=sorted([lum(c),lum(d)])
    return (w+.05)/(v+.05)
def frame(key,path):
    raw=Image.open(src/path).convert('RGB')
    assert raw.size==(640,480)
    view=raw.crop((20,36,620,436))
    small=Image.new('RGB',(240,160))
    for y in range(160):
        for x in range(240):
            small.putpixel((x,y),view.getpixel((x*5//2,y*5//2)))
    for y in range(400):
        for x in range(600):
            assert view.getpixel((x,y))==small.getpixel(((x*2+1)//5,(y*2+1)//5))
    for scale in (1,2):
        rgb=small.resize((240*scale,160*scale),Image.Resampling.NEAREST)
        rgb.save(out/f'{key}-{scale}x.png')
        ImageOps.grayscale(rgb).save(out/f'{key}-{scale}x-grey.png')
    return small
def evaluate(name,im,box,colors):
    counts=Counter(im.crop(box).getdata())
    assert all(counts[c]>10 for c in colors),(name,counts.most_common(8))
    contrast=ratio(*colors)
    assert contrast>=4.5,(name,contrast)
    return dict(id=name,box=box,colors=colors,pixels=[counts[c] for c in colors],ratio=round(contrast,2))
pan=frame('find','audio/pan.png')
page=frame('limit','cue/time-label.png')
frame('reminders','cue/booked-masked.png')
paper=(232,224,184)
checks=[evaluate('find',pan,(5,99,95,112),[(232,168,72),(32,64,72)]),
        evaluate('hint',pan,(2,126,235,142),[next(c for c in [(24,104,80),(72,96,88)]
            if c in set(pan.crop((2,126,235,142)).getdata())),paper]),
        evaluate('only',page,(65,126,99,139),[(128,72,16),paper])]
(out/'summary.json').write_text(json.dumps(checks,indent=2))
print('PASS',[(i['id'],i['ratio']) for i in checks],'3 frame round trips')
