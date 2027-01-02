#!/usr/bin/python3
"""迁移前只读比对一份备份和对应的摄影卡带。槽号用 1 至 4。关闭使用该盘的游戏后再运行。"""
import argparse
import hashlib
import json
from pathlib import Path
import struct
from photo_save_roundtrip import VERSIONS, BASE, STRIDE
from photo_import_boundaries import fnv

# Release pair (full SHA-256, FNV-1a). Unknown local rebuilds must not be
# classified as a known format only because they happen to be in build/.
CURRENT_ROM = ('c229610090c15431686a9af6342140ba63cbaf9b5e53109e338c58059773405a', 0x07a298ac)

def require(ok,message):
    if not ok:
        raise ValueError(message)

def check_record(raw,rom_sha):
    supported={sha:(kind,int(key,16)) for kind,(key,sha) in VERSIONS.items()}
    if CURRENT_ROM:
        supported[CURRENT_ROM[0]]=('current',CURRENT_ROM[1])
    require(rom_sha in supported,'仅检查说明中已登记的摄影卡带')
    kind,key=supported[rom_sha]
    require(len(raw)==STRIDE,'槽位长度不完整')
    magic,version,length,rom_id,checksum=struct.unpack_from('<5I',raw)
    require((magic,version,length)==(0x53415645,3,0x78470),'没有完整的摄影版 v3 存档')
    require(rom_id==key,'槽位的卡带标识和提供的 ROM 不符')
    image=raw[20:20+length]
    require(checksum==fnv(image),'虚拟机镜像校验失败')
    require(struct.unpack_from('<2I',image,84)==(0,0x80000),'ROM 指针或大小不符合历史布局')
    story=kind in ('stories','stability','course','current')
    s=struct.unpack_from('<896I' if story else '<887I',image,112)
    require(s[0]==0x46454154,'找不到游戏状态')
    if story:
        on,alt,ready,done,found=s[887:892]
        require(not (on|alt|ready|done|found)&~4095 and not (ready&~on or on&done or alt&~(on|done)),
                '委托或观察点字段不合法')
    def total(points):
        parts=[(points>>(5*i))&31 for i in range(5)]
        require(points>>25==0 and max(parts)<=20,'摄影评分越界')
        return sum(parts)
    def best_index(i,pose):
        return 419+3*(4*i+pose)
    def scene_ok(n,meta,scene):
        station=meta>>6&15
        require(meta>>14==0 and (meta&3) and ((meta>>4)&3)<3,'照片标记越界')
        if n>30:
            require(station==12 and (meta>>2&3)==3 and (scene>>10&7)<6,'海上照片目标或动作越界')
            require(kind in ('stability','course','current') or not scene>>13,'旧海照带有无法识别的曝光编号')
        else:
            require(station<12 and not scene>>27 and (scene>>16&3)<3 and (scene>>18&7)<=4,'陆地照片场景越界')
    count=0
    for i in range(39):
        for pose in range(4):
            off=best_index(i,pose)
            meta,points,scene=s[off:off+3]
            if not meta:
                require(not points and not scene,'空白行为格带有多余数据')
                continue
            require(total(points)>0 and ((meta>>2)&3)==pose and s[247+i] and
                    s[208+i]&(1<<pose),'行为最佳与该鸟的记录不符')
            scene_ok(i+1,meta,scene)
            count+=1
    for label,id_at,start in [('最近',363,371),('首次',186,374),('置顶',185,377)]:
        n=s[id_at]
        meta,points,scene=s[start:start+3]
        require(n<=39,label+'物种编号越界')
        if not points:
            # Older albums can have a pin with metadata only, or no first image.
            require(not scene and (label!='最近' or (not n and not meta)),label+'照片不完整')
            continue
        require(n and meta and s[247+n-1],label+'照片缺少物种记录')
        scene_ok(n,meta,scene)
        pose=(meta>>2)&3
        b=best_index(n-1,pose)
        require(s[208+n-1]&(1<<pose) and s[b] and total(s[b+1])>=total(points),
                label+'照片缺少对应行为或高于该行为最佳分')
    return dict(version=kind,rom_sha256=rom_sha,record_sha256=hashlib.sha256(raw).hexdigest(),
                rated_behaviors=count,latest=s[363],first=s[186],pinned=s[185])

def inspect(ram,rom,slot):
    require(1<=slot<=4,'槽号应为 1 至 4')
    require(ram.is_file() and ram.stat().st_size==128*1024*1024,'存档不是完整的 128 MiB 盘')
    require(rom.is_file() and rom.stat().st_size==0x80000,'需要 512 KiB 的原版游戏卡带')
    sha=hashlib.sha256(rom.read_bytes()).hexdigest()
    with ram.open('rb') as f:
        f.seek(BASE+(slot-1)*STRIDE)
        return dict(slot=slot,**check_record(f.read(STRIDE),sha))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--ram',type=Path,required=True)
    p.add_argument('--rom',type=Path,required=True)
    p.add_argument('--slot',type=int,choices=range(1,5),required=True)
    a=p.parse_args()
    try:
        print(json.dumps(inspect(a.ram,a.rom,a.slot),ensure_ascii=False,indent=2))
    except (OSError,ValueError) as e:
        p.exit(1,'检查未通过，保留原件并复核来源。'+str(e)+'\n')
if __name__=='__main__':main()
