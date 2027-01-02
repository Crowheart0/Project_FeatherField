#!/usr/bin/python3
"""Re-render type without relying on pre-compositing background guesses."""
import argparse
from array import array
import ast
from collections import Counter
import csv
from functools import cache
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
from PIL import Image, ImageDraw

HERE=Path(__file__).resolve().parent
SUITES={"Q38":833,"STORY-04":1710,"extra":254,"more":464}
VIEWS=("normal","gray","protan","deutan","tritan")
SIZE=240*160
ARROWS=dict(zip(range(24,28),"↑↓←→"))


def need(valid,message):
    if not valid:
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def change(text,old,new):
    need(text.count(old)==1,f"需复核插桩位置 {old}")
    return text.replace(old,new)


def literal(source,needle):
    values=[v.value for v in ast.walk(ast.parse(source.read_text()))
            if isinstance(v,ast.Constant) and isinstance(v.value,str) and needle in v.value and "rules_init" in v.value]
    value,=values
    return value


def build(root,tmp,suite,log):
    qa=root/"scripts/qa"
    if suite=="more":
        main=(HERE/"more.c").read_text()
    else:
        path={"Q38":"layout.py","STORY-04":"story_layout.py","extra":"vision.py"}[suite]
        main=literal(qa/path,"int main(void)")
        if suite=="STORY-04":
            main=("static void frame(const char *s,int i,int save){page(s,i);redraw();}\n"
                  +main[main.index("int main(void)"):])
    main=change(main,"int main(void){","int main(int argc,char **argv){if(argc!=2)return 2;launch(argv[1]);")
    prep=(qa/"layout.c").read_text()
    prep=change(prep,"memset(occupied,","close_page();memset(occupied,")
    prep=change(prep,"++pages;","++pages;start_page();")
    game=root/"src/game"
    src=change((game/"game.c").read_text(),"static void text(","static void real_text(")
    src=change(src,"static void number(",'#include "pixels.h"\nstatic void number(')
    hook="int w,int h,Color c) {"
    src=change(src,hook,hook+"""
        if(w>=5 && h>=7)for(int j=y;j<y+h;j++)for(int i=x;i<x+w;i++)
            if((unsigned)i<240 && (unsigned)j<160)occupied[j*240+i]=0;
    """)
    (tmp/"view.c").write_text("#define GAME_PREVIEW\n#include <stdlib.h>\n"
        "static void close_page(void),start_page(void);\n"+prep+"\n"+src+"\n"+main)
    subprocess.run(["gcc","-std=c99","-O2","-I",HERE,"-I",game,"-I",root/"build/game_assets",
                    "view.c",game/"rules.c","-o","view"],cwd=tmp,check=True,stderr=log)
    for mode in ("normal","silent","tagged"):
        output=subprocess.run(["./view",mode],cwd=tmp,text=True,capture_output=True)
        msg=output.stdout.strip()
        print(suite,mode,output.returncode,msg,output.stderr.strip(),file=log,flush=True)
        need(output.returncode==0 and not output.stderr,f"{suite} {mode} {output.returncode}")
        if mode=="normal":
            if suite=="Q38":
                need(msg.split()[:8]==["833","0","13","1","1","1","114","148"]
                     and len(msg.split())==9 and int(msg.split()[8])>=18,msg)
            else:
                need(msg==f"pages={SUITES[suite]} text_issues=0",msg)
    need(sha(tmp/"normal")==sha(tmp/"silent")==sha(tmp/"tagged"),"三次绘字调用不同")
    for f in ("normal.raw","silent.raw"):
        need((tmp/f).stat().st_size==SIZE*2*SUITES[suite],f"{suite} 帧数异常")


def luminance(c):
    values=[]
    for v in c:
        x=v/255
        values.append(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)
    return sum(k*v for k,v in zip((.2126,.7152,.0722),values))


def quantized(x):
    x=min(1,max(0,x))
    return round(255*(12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055))


@cache
def rgb555(c):
    return tuple(((c>>k)&31)<<3 for k in (0,5,10))


@cache
def render_views(c):
    rgb=rgb555(c)
    lin=[x/255/12.92 if x<=10 else ((x/255+.055)/1.055)**2.4 for x in rgb]
    mono=(quantized(luminance(rgb)),)*3
    others=tuple(tuple(quantized(sum(a*b for a,b in zip(line,lin))) for line in mat) for mat in MATRICES)
    return (rgb,mono)+others


@cache
def ratios(a,b):
    def contrast(x,y):
        u,v=luminance(x)+.05,luminance(y)+.05
        return max(u,v)/min(u,v)
    return tuple(contrast(u,v) for u,v in zip(render_views(a),render_views(b)))


def color(c):
    return "/".join(str(v>>3) for v in rgb555(c))


def histogram(field):
    return {int(pair.split(":")[0]):int(pair.split(":")[1]) for pair in field.split(",") if pair}


def floor(fg,bg):
    return tuple(map(min,zip(*(ratios(fg,b) for b in bg),strict=True)))


def digest(root):
    files=[root/"src/kernel/drivers.c",root/"build/game_assets/backgrounds.h",
           root/"build/feather.gba",root/"build/kernel.elf"]
    files.extend(sorted((root/"src/game").glob("*.[ch]")))
    files.extend(root/"scripts/qa"/n for n in ("layout.c","layout.py","story_layout.py","vision.py","vision_probe.h"))
    res={str(path.relative_to(root)):sha(path) for path in files}
    for name in ("pixels.h","compare.py","more.c"):
        res["probe/"+name]=sha(HERE/name)
    return res


def stat_row():
    return {"calls":0,"visible":0,"covered":0,"pixels":0,"edge_samples":0,
            "mixed":0,"edge_other":0,"any_lt3":0,"any_lt45":0,
            "edge_any_lt3":0,"edge_any_lt45":0,"min":22,"edge_min":22,
            "lt3":dict.fromkeys(VIEWS,0),"lt45":dict.fromkeys(VIEWS,0),
            "lowest":dict.fromkeys(VIEWS,22)}


def observe(stats,v,b,bg,edge):
    stats["calls"]+=1
    if not bg:
        stats["covered"]+=1
        return
    stats["visible"]+=1
    stats["pixels"]+=sum(bg.values())
    stats["edge_samples"]+=sum(edge.values())
    stats["mixed"]+=int(len(bg)>1)
    stats["edge_other"]+=int(set(edge)!=set(bg))
    stats["any_lt3"]+=int(min(v)<3)
    stats["any_lt45"]+=int(min(v)<4.5)
    stats["edge_any_lt3"]+=int(min(b)<3)
    stats["edge_any_lt45"]+=int(min(b)<4.5)
    stats["min"]=min(stats["min"],*v)
    stats["edge_min"]=min(stats["edge_min"],*b)
    for name,r in zip(VIEWS,v):
        stats["lt3"][name]+=int(r<3)
        stats["lt45"][name]+=int(r<4.5)
        stats["lowest"][name]=min(r,stats["lowest"][name])


def arrow_check(frame,choice):
    shape=(0,2,6,31,6,2,0)
    scores=[]
    for row in (0,1):
        y=81+32*row
        bg=frame[y*240+14]
        for dy,mask_row in enumerate(shape):
            for dx in range(5):
                fg=frame[(y+dy)*240+15+dx]
                if choice==row and mask_row&(16>>dx):
                    scores.append(min(ratios(fg,bg)))
                elif fg!=bg:
                    return 0
    return min(scores)


def pl110(play,frame,top):
    path=play/"09-choice.png"
    state=play/"09-choice.json"
    values=json.loads(state.read_text())
    need([values[k] for k in ("phase","bond_page","bond_choice","friends_0")]==[25,1,1,1],
         "需要 STORY-02 委托页南汇第二选项状态")
    with Image.open(path) as image:
        need(image.size==(640,480),"要求 PL110 原始 640×480 截图")
        src=image.convert("RGB").load()
    # Compare the fixed left part of both cards. Live trip costs can vary.
    x0,x1,y0,y1=8,156,76,137
    errors=0
    pixels=0
    for oy in range(400):
        y=(2*oy+1)//5
        if not y0<=y<y1: continue
        for ox in range(600):
            x=(2*ox+1)//5
            if not x0<=x<x1: continue
            pixels+=1
            errors+=src[20+ox,36+oy]!=rgb555(frame[240*y+x])
    need(pixels>50000 and not errors,f"PL110 选择页画面差异 {errors}/{pixels}")
    return {"sha256":sha(path),"state_sha256":sha(state),"pixels":pixels,"errors":errors,
            "region":[x0,y0,x1,y1],"host":top}


def contact(out,frames,keys):
    for prefix,group in keys.items():
        sheet=Image.new("RGB",(4+244*len(group),4+177*len(VIEWS)),"#1a2224")
        pen=ImageDraw.Draw(sheet)
        for x,name in enumerate(group):
            for y,mode in enumerate(VIEWS):
                left=4+244*x;top=4+177*y
                pen.text((left,top),name+" / "+mode,"white")
                sample=Image.new("RGB",(240,160))
                sample.putdata([render_views(c)[y] for c in frames[name]])
                sheet.paste(sample,(left,top+13))
        sheet.save(out/(prefix+".png"))


def focus_samples(out,frames):
    """Show the boundary as raw normal + grayscale pixels, with no overlay."""
    sheet=Image.new("RGB",(984,406),"#172327")
    pen=ImageDraw.Draw(sheet)
    for row,(key,box) in enumerate((("gold-48",(166,109,238,134)),
                                    ("sharp-9",(4,109,134,134)))):
        for mode in (0,1):
            pixels=frames[key]
            image=Image.new("RGB",(240,160))
            image.putdata([render_views(c)[mode] for c in pixels])
            tile=image.crop(box)
            y=4+row*201+mode*100
            if not mode:
                sheet.paste(image,(4,4+row*201))
            pen.text((254,y),f"{key}   {VIEWS[mode]}   y=109..133   3x nearest","white")
            sheet.paste(tile.resize((tile.width*3,tile.height*3),Image.Resampling.NEAREST),(254,y+18))
            # Compare adjacent rows at the boundary using the bare paper at x=4.
            pairs=[x for x in range(box[0],box[2]) if pixels[120*240+x]!=pixels[120*240+4]
                   and pixels[121*240+x]!=pixels[121*240+4]]
            pen.text((660,y+42),"y120 / y121   x = "+str(pairs),"white")
    sheet.save(out/"focus-edges.png")


def focus_gap(pixels,label,totals):
    paper=pixels[121*240+4]
    def row(y):
        return {x for x in range(240) if pixels[y*240+x]!=paper}
    top,mid,tip=row(121),row(122),row(123)
    kind=label.split("-")[0]
    expected=kind in ("gold","goldmove","sharp")
    if kind!="sharp":
        need(bool(top)==expected,f"金区出现条件不符 {label}")
        if expected:
            need(min(top)==28+3*int(label.split("-")[1]),f"三角位置异常 {label}")
    if top:
        left=min(top)
        need([top,mid,tip]==[set(range(left+i,left+6-i)) for i in range(3)],
             f"倒三角形状异常 {label}")
        totals["with_notch"]+=1
    else:
        need(not mid and not tip,f"多余标记 {label}")
    totals["frames"]+=1
    totals["empty_y120"]+=int(not row(120))
    totals["contacts"]+=len(row(120)&top)


def audit_frames(tmp,suite,ref,writer,args,state,frames):
    labels={}
    with (tmp/"normal.raw").open("rb") as data:
        for n,line in enumerate((tmp/"pages.tsv").read_text().splitlines(),1):
            idx,label,phase,region,choice,friends,row=line.split()
            need(n==int(idx),f"页号不连续 {suite}/{n}")
            labels[n]=label
            raw=data.read(2*SIZE);digest=hashlib.sha256(raw).hexdigest()
            if args.vision and suite!="more":
                entry=next(ref)
                need([entry[k] for k in ("suite","page","label","rgb555_frame_sha256")]
                     ==[suite,idx,label,digest],f"原探针截帧不一致 {suite}/{n}")
                state["matching_frames"]+=1
            writer.writerow([suite,n,label,phase,region,choice,friends,row,digest])
            if label.split("-")[0] in ("gold","goldmove","nogold","plainmove","sharp"):
                focus_gap(array("H",raw),label,state["focus"])
            if label.startswith("choice-"):
                pixels=array("H",raw)
                value=arrow_check(pixels,int(choice))
                need(value>=1.5 and not arrow_check(pixels,1-int(choice)),f"委托箭头异常 {suite}/{n}")
                state["arrows"]+=1
                state["min_arrow"]=min(value,state["min_arrow"])
                name="choice-"+region+"-"+choice
                if int(region)%3==0 and (int(region),int(friends)) in ((0,1),(3,0),(6,0),(9,0)):
                    frames.setdefault(name,pixels)
                    if args.story and region=="0" and choice=="1" and not state["pl110"]:
                        state["pl110"]=pl110(args.story,pixels,[suite,n,label])
            if label in ("paused-1","paused-29","port-12","wardrobe-11","atlas-9","atlas-10",
                         "sharp-9","routes-1","gold-48","daily-2","happy-1","load-6"):
                frames.setdefault(label,array("H",raw))
    need(len(labels)==SUITES[suite],"缺少页面")
    return labels


def normalized(raw):
    return bytes.fromhex(raw).decode("latin1").translate(ARROWS)


def audit_strings(tmp,suite,labels,refs,writers,args,state):
    calls,flags=writers
    existing,prior=refs
    checked=state["checks"]
    stats=state["stats"]
    stage="additional" if suite=="more" else "original"
    names=state["groups"]
    with (tmp/"normal").open() as f,(tmp/"pixels.tsv").open() as g:
        for line,trace in zip(f,g,strict=True):
            idx,k,x,y,scale,fg,raw=line.rstrip("\n").split("\t")
            ab,cd,ink,visible,paper,near=trace.rstrip("\n").split("\t")
            need(idx==ab and k==cd,"调用索引错位")
            text=normalized(raw)
            label=labels[int(idx)]
            if not text.strip(" "):
                need(not int(ink),"空串误画")
                continue
            h,e=histogram(paper),histogram(near)
            need(int(ink)>0 and int(visible)==sum(h.values()),"像素计数错误")
            need(int(ink)==int(visible) or (not int(visible) and label.startswith("alert-")),
                 f"出现新覆盖 {suite}/{idx} {text}")
            fg=int(fg)
            need(bool(h)==bool(e),"缺少字形边界")
            v,b=(floor(fg,h),floor(fg,e)) if h else ((),())
            grp=label.split("-")[0]
            if grp in ("gold","nogold","sharp") and y in ("113","114") and x in ("8","177"):
                state["focus"]["at_y"+y]+=1
            for metric in (stats[stage],stats["total"],names.setdefault(grp,stat_row())):
                observe(metric,v,b,h,e)
            identity=[suite,idx,k,label,text]
            if args.vision and suite!="more":
                original=next(existing)
                need([original[m] for m in ("suite","page","x","y","scale","hex","fg555","ink")]
                     ==[suite,idx,x,y,scale,raw,str(fg),ink],f"原探针绘字不一致 {identity}")
                old_bg=int(original["bg555"])
                need(all(abs(r-float(original[m]))<.000051 for m,r in zip(VIEWS,ratios(fg,old_bg))),
                     f"原探针对比差异 {identity}")
                checked["reference_calls"]+=1
                if h:
                    checked["visible_matching_bg"]+=int(old_bg==max(h,key=h.get))
                    checked["visible_matching_all_pixels"]+=int(set(h)=={old_bg})
                if float(original["normal"])<3:
                    checked["reference_lt3"]+=1
                    checked["reference_lt3_confirmed"]+=int(bool(h) and v[0]<3 and set(h)=={old_bg})
            if args.before:
                previous=next(prior)
                need([previous[m] for m in ("suite","page","call","label","text")]==identity,
                     f"基线与新版调用顺序不同 {identity}")
                need(previous["ink"]==ink and previous["visible"]==visible,"不能通过遮住文字降低计数")
                checked["matched_previous"]+=1
                if v:
                    if suite!="more" and float(previous["normal"])<3:
                        checked["original_lt3"]+=1
                        checked["original_lt3_fixed_all_modes"]+=int(min(v)>=4.5)
                    checked["new_below45"]+=int(min(float(previous[m]) for m in VIEWS)>=4.5 and min(v)<4.5)
            measures=[f"{r:.8f}" for r in v+b] if h else [""]*10
            record=identity+[x,y,scale,ink,visible,color(fg),paper,near]+measures
            calls.writerow(record)
            if not h or len(h)>1 or set(h)!=set(e) or min(v+b)<4.5:
                flags.writerow(record)


def input_csv(path,packed=False):
    opener=gzip.open if packed else open
    with opener(path,"rt",encoding="utf-8-sig",newline="") as f:
        yield from csv.DictReader(f)


def main():
    global MATRICES
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path)
    p.add_argument("--project",type=Path,default=Path.cwd())
    p.add_argument("--vision",type=Path,help="相同构建的 vision.py 输出目录")
    p.add_argument("--story",type=Path,help="相同构建的 STORY-02/play 实机证据")
    p.add_argument("--before",type=Path,help="旧构建本脚本输出目录")
    p.add_argument("--strict",action="store_true",help="有任一笔画底色或紧邻边低于 4.5 时失败")
    p.add_argument("--strict-ink",action="store_true",help="有任一笔画底色低于 4.5 时失败，仍列出紧邻边")
    args=p.parse_args()
    out,root=args.out.resolve(),args.project.resolve()
    need(not out.is_relative_to(root),"请使用工程外的新输出目录")
    out.mkdir(parents=True,exist_ok=False)
    module=ast.parse((root/"scripts/qa/vision.py").read_text())
    MAT,=(ast.literal_eval(n.value) for n in module.body if isinstance(n,ast.Assign) and n.targets[0].id=="MATRICES")
    MATRICES=MAT
    need(len(MATRICES)==3 and len(ratios(0,32767))==5,"色觉视图缺失")
    need(ratios(0,0)==(1,)*5 and ratios(0,32767)[0]>19,"亮度比对照失败")
    state={"inputs":digest(root),"suite_pages":SUITES,"stats":{k:stat_row() for k in ("original","additional","total")},
           "checks":Counter(),"groups":{},"matching_frames":0,"arrows":0,"min_arrow":22,"pl110":{},
           "focus":Counter(frames=0,empty_y120=0,with_notch=0,contacts=0,at_y113=0,at_y114=0)}
    for key in ("reference_lt3","reference_lt3_confirmed","original_lt3",
                "original_lt3_fixed_all_modes","new_below45"):
        state["checks"][key]=0
    ref=existing=prior=iter(())
    if args.vision:
        ref=input_csv(args.vision/"pages.csv")
        existing=input_csv(args.vision/"strings.csv.gz",True)
        state["reference"]={k:sha(args.vision/k) for k in ("pages.csv","strings.csv.gz")}
    if args.before:
        prior=input_csv(args.before/"calls.csv.gz",True)
        state["baseline"]={k:sha(args.before/k) for k in ("summary.json","calls.csv.gz")}
    frames={}
    metrics=["suite","page","call","label","text","x","y","scale","ink","visible","rgb555","under","outer",
             *VIEWS,*("edge_"+m for m in VIEWS)]
    with (out/"render.log").open("x") as log,(out/"frames.csv").open("x",newline="") as pf, \
            gzip.open(out/"calls.csv.gz","xt",newline="",encoding="utf-8-sig") as cf, \
            gzip.open(out/"review.csv.gz","xt",newline="",encoding="utf-8-sig") as rf:
        pages,calls,flags=map(csv.writer,(pf,cf,rf))
        pages.writerow(["suite","page","label","phase","map","choice","friends_0","menu","rgb555_sha256"])
        calls.writerow(metrics);flags.writerow(metrics)
        for suite in SUITES:
            with tempfile.TemporaryDirectory(dir=out) as td:
                tmp=Path(td)
                build(root,tmp,suite,log)
                labels=audit_frames(tmp,suite,ref,pages,args,state,frames)
                audit_strings(tmp,suite,labels,(existing,prior),(calls,flags),args,state)
                print(suite,"完成",len(labels),"状态",flush=True)
    for source in (ref,existing,prior):
        need(next(source,None) is None,"参考记录未消费完")
    need(state["arrows"]==192 and state["min_arrow"]>=1.5,"选择状态覆盖不足")
    focus=state["focus"]
    need(focus["frames"]==152 and focus["with_notch"]==77
         and focus["at_y113"]+focus["at_y114"]==52,"对焦分支缺失")
    state["focus_gap"]="PASS" if focus["empty_y120"]==152 and focus["at_y113"]==52 else "REVIEW"
    if args.story:need(bool(state["pl110"]),"没有实机对照")
    total=state["stats"]["total"]
    need((total["calls"],total["covered"])==(51979,54),"需复核绘字或遮挡计数")
    need(state["stats"]["original"]["calls"]==43333,"原方案调用缺失")
    need(digest(root)==state["inputs"],"执行中输入变化")
    sets={"districts-"+str(choice):["choice-"+str(region)+"-"+str(choice) for region in (0,3,6,9)]
          for choice in (0,1)}
    sets["menus"]=["paused-1","paused-29","port-12","wardrobe-11"]
    sets["details"]=["atlas-9","atlas-10","sharp-9","routes-1"]
    sets["cards"]=["gold-48","daily-2","happy-1","load-6"]
    contact(out,frames,sets)
    focus_samples(out,frames)
    state["status"]="PASS"
    state["under_ink"]="REVIEW" if total["any_lt45"] else "PASS"
    state["contrast"]="REVIEW" if total["any_lt45"] or total["edge_any_lt45"] else "PASS"
    state["human_readability"]="REVIEW"
    (out/"summary.json").write_text(json.dumps(state,ensure_ascii=False,indent=2)+"\n")
    for name,stats in state["stats"].items():
        print(name,"笔画下低于 3 / 4.5",stats["any_lt3"],stats["any_lt45"],
              "紧邻边低于 3 / 4.5",stats["edge_any_lt3"],stats["edge_any_lt45"])
    print(state["checks"],state["pl110"])
    print("像素复核通过，对比度",state["contrast"],"可读性待人工复核")
    return int((args.strict and (state["contrast"]!="PASS" or state["focus_gap"]!="PASS")) or
               (args.strict_ink and state["under_ink"]!="PASS"))


if __name__=="__main__":
    raise SystemExit(main())


