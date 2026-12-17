"""V4 visual drafts and animated, silent vertical reels."""
import json, math, subprocess, shutil, tempfile
from pathlib import Path
from PIL import Image, ImageDraw
from design_v2 import Canvas, font, valid, visual, slide, palette, ROOT, W,H

def cover(d,s,p,variant):
    c=Canvas(p); dr=c.d
    c.text("KLING",(76,64,140,50),34,34,850)
    x=76+math.ceil(dr.textlength("KLING",font(34,850)))
    c.text("TRADING",(x,64,245,50),34,34,850,"accent")
    c.line((76,132,1004,132))
    c.text(["01 / RISIKO","02 / ZAHLEN","03 / PAYOUT","04 / CHECKLISTE","05 / GRUNDLAGEN"][variant],(76,166,928,50),30,26,800,"accent")
    if variant in (0,1):
        c.text(s["headline"],(76,240,928,300),96,46,850)
        visual(c,s["visual"])
        c.text(s["body"],(76,1040,928,130),38,30,450,"muted")
    elif variant==2:
        c.text("?",(76,220,210,210),190,120,800,"accent2")
        c.text(s["headline"],(76,450,928,310),89,46,850)
        c.card((76,800,1004,1130))
        c.text(s["body"],(110,840,850,245),57,34,500,"text","surface")
    elif variant==3:
        for i in range(3):
            y=230+i*75
            dr.rounded_rectangle((76,y,136,y+54),12,outline=p["accent"],width=4)
            c.line((90,y+27,103,y+39,125,y+12),"accent",5)
            c.line((165,y+27,450+i*120,y+27),"line",8)
        c.text(s["headline"],(76,485,928,340),89,46,850)
        c.text(s["body"],(76,865,928,260),53,34,500,"muted")
    else:
        c.card((76,230,1004,490))
        c.text("KONTO ≠ KREDIT",(110,310,850,130),80,42,850,"accent","surface")
        c.text(s["headline"],(76,550,928,290),87,46,850)
        c.text(s["body"],(76,880,928,250),52,34,500,"muted")
    c.line((76,1190,1004,1190))
    c.text("KLING-TRADING.DE",(76,1220,510,48),30,28,750,"muted")
    c.text("WEITER  →",(710,1220,294,48),29,26,750,"accent")
    return c

def interior(d,s,i,p):
    if s.get("visual"):return slide({**d,"_palette":p},s,i)
    c=Canvas(p)
    c.text("KLING TRADING / WISSEN",(76,64,730,55),34,30,750,"accent")
    c.text(f"{i:02d} / {len(d['slides']):02d}",(850,72,154,42),27,27,600,"muted")
    c.line((76,132,1004,132))
    c.text(s["headline"],(76,210,928,310),82,44,800)
    c.card((76,550,1004,1070))
    c.text(s["body"],(120,610,840,395),60,36,500,"text","surface")
    c.line((76,1190,1004,1190))
    c.line((76,1190,76+round(928*i/len(d["slides"])),1190),"accent",6)
    c.text("KLING-TRADING.DE",(76,1220,510,48),30,28,750,"muted")
    c.text("LINK IM PROFIL" if i==len(d["slides"]) else "WEITER  →",(710,1220,294,48),29,26,750,"accent")
    return c

def reel_frames(images,p,out):
    # Vertical 9:16. Static text stays legible; animated progress and short fades.
    fps=30; hold=120
    cmd=["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r",str(fps),"-i","-","-an","-c:v","libx264","-preset","fast","-crf","20","-pix_fmt","yuv420p","-movflags","+faststart",str(out)]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    try:
        for i,im in enumerate(images):
            base=Image.new("RGB",(1080,1920),p["bg"]);base.paste(im,(0,260))
            dr=ImageDraw.Draw(base);dr.text((76,135),"KLING TRADING • KURZ ERKLÄRT",font=font(36,750),fill=p["accent"])
            dr.text((76,1710),"Mehr Wissen im Profil",font=font(38,600),fill=p["muted"])
            for j in range(hold):
                frame=base.copy();fd=ImageDraw.Draw(frame)
                fd.rectangle((76,1800,1004,1810),fill=p["line"])
                fd.rectangle((76,1800,76+round(928*(i*hold+j+1)/(len(images)*hold)),1810),fill=p["accent"])
                if j<8:frame=Image.blend(Image.new("RGB",frame.size,p["bg"]),frame,(j+1)/8)
                proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError("ffmpeg failed")
    except BaseException:
        proc.kill();proc.wait();raise
    probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(out)]))
    stream=next(s for s in probe["streams"] if s["codec_type"]=="video")
    assert (stream["width"],stream["height"],stream["codec_name"],stream["pix_fmt"])==(1080,1920,"h264","yuv420p")
    assert abs(float(probe["format"]["duration"])-len(images)*4)<.2
    return {"width":1080,"height":1920,"codec":"h264","duration":float(probe["format"]["duration"]),"audio":False}

def run(plan,source,out):
    p=palette((source/"public/style.css").read_text());out.mkdir(parents=True,exist_ok=False)
    variants={"drawdown":0,"konsistenz":1,"auszahlung":2,"anbieterwahl":3,"grundlagen":4}
    thumbs=[]
    for d in plan["drafts"]:
        valid(d);folder=out/d["id"];folder.mkdir();images=[];qa=[]
        for i,s in enumerate(d["slides"],1):
            c=cover(d,s,p,variants[d["topic_id"]]) if i==1 else interior(d,s,i,p)
            name=f"slide-{i:02d}.png";c.im.save(folder/name)
            with Image.open(folder/name) as check:assert check.size==(1080,1350);check.verify()
            images.append(c.im);qa.append(c.audit)
        thumbs.append(images[0].resize((324,405)))
        manifest={**d,"publication":"blocked_pending_review","media":[f"slide-{i:02d}.png" for i in range(1,len(images)+1)]}
        if d["topic_id"] in ("drawdown","konsistenz"):
            manifest["reel"]=reel_frames(images,p,folder/"reel.mp4")
            subprocess.run(["ffmpeg","-v","error","-ss","2","-i",str(folder/"reel.mp4"),"-frames:v","1",str(folder/"reel-preview.png")],check=True)
        (folder/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
        (folder/"qa.json").write_text(json.dumps(qa,ensure_ascii=False,indent=2))
    sheet=Image.new("RGB",(324*len(thumbs),405),p["bg"])
    for i,im in enumerate(thumbs):sheet.paste(im,(324*i,0))
    sheet.save(out/"covers.png")
if __name__=="__main__":
    import argparse
    a=argparse.ArgumentParser();a.add_argument("--plan",type=Path,required=True);a.add_argument("--source",type=Path,required=True);a.add_argument("--out",type=Path,required=True);args=a.parse_args()
    run(json.loads(args.plan.read_text()),args.source,args.out)
