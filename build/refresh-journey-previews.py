from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import hashlib,json
root=Path.cwd()
v=root/'tests/visual'
assets=root/'build/game_assets'
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',18)
near=Image.Resampling.NEAREST
box=(20,36,620,436)
def pic(name):return Image.open(root/name).convert('RGB').crop(box).resize((480,320),near)
places=[('上海','外滩渡口'),('浙江','茶山梯田'),('江苏','芦苇滩涂'),
        ('福建','土楼水湾'),('江西','鄱阳湖码头'),('湖南','丹霞急流'),
        ('四川','竹林沟谷'),('云南','高原湖泊'),('贵州','喀斯特瀑布'),
        ('黑龙江','白桦湿地'),('吉林','火山口湖'),('辽宁','红海滩')]
districts=['长三角','东南山湖','西南山地','东北雪林']
accents=['#46817b','#b46c3b','#736592','#6d8198']
sheet=Image.new('RGB',(1480,1042),'#f5f1e5')
draw=ImageDraw.Draw(sheet)
title=ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttc',21)
label=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',17)
for i,(province,place) in enumerate(places):
    row,column=divmod(i,3)
    x=12+column*488
    y=10+row*260
    if column==0:
        draw.rectangle((x,y+2,x+5,y+27),fill=accents[row])
        draw.text((x+13,y),districts[row],font=title,fill='#213e3b')
    shot=Image.open(root/'tests'/'journey'/f'map-{i+1}.png').convert('RGB')
    sheet.paste(shot.crop((20,76,620,306)).resize((480,184),near),(x,y+36))
    draw.text((x,y+224),f'{province}  ·  {place}',font=label,fill='#203e39')
    if column==2:
        mark='首领调查'
        draw.text((x+479-draw.textlength(mark,font=label),y+224),mark,font=label,fill=accents[row])
sheet.save(v/'province-journey.png')
for src,dst in [('title','dumpling-title'),('results','dumpling-results'),('focus','focus-preview')]:
 Image.open(assets/(src+'.ppm')).resize((960,640),near).save(v/(dst+'.png'))
allbirds=Image.new('RGB',(1440,960))
for i in range(9):allbirds.paste(pic('tests/collection/bird-%d.png'%i),((i%3)*480,(i//3)*320))
allbirds.save(root/'tests/collection/all-birds.png')
stamps=Image.new('RGB',(990,376),'#eee9d8');draw=ImageDraw.Draw(stamps)
for i,(name,label) in enumerate([('tests/results/tracking.png','白鹭 · 追焦后按准中央金格'),('tests/collection/complete.png','上海站 · 九鸟、76 分、三枚印章')]):
 x=10+i*490;draw.text((x,8),label,font=font,fill='#244349');stamps.paste(pic(name),(x,44))
stamps.save(v/'field-assignment.png')
vpath=v/'validation.json'
d=json.loads(vpath.read_text(encoding='utf8'))
def sha(name): return hashlib.sha256((root/'src/game'/name).read_bytes()).hexdigest()
for key,name in [('art_sha256','bird_art.h'),('game_renderer_sha256','game.c'),('focus_effects_sha256','focus_art.h'),('flight_art_sha256','flight_art.h'),('overworld_art_sha256','overworld_art.h')]: d[key]=sha(name)
d.pop('unchanged_pixels_after_scaling_simplification',None)
d['province_landscapes_sha256']=sha('province_landscapes.h')
d['journey_preview']='province-journey.png (the landscape from each of the 12 keyboard-driven QEMU map captures in G11)'
vpath.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Current QEMU captures and native previews refreshed.')
