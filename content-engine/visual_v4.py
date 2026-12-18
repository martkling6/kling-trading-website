"""V4 visual drafts and animated vertical reels."""
from reel_audio import prepare_audio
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
    c.text(["RISIKO","ZAHLEN","PAYOUT","CHECKLISTE","GRUNDLAGEN"][variant],(76,166,928,50),30,26,800,"accent")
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
        for i,item in enumerate(["Verlustgrenze","Gebühren","Handelsregeln"]):
            y=230+i*75
            dr.rounded_rectangle((76,y,136,y+54),12,outline=p["accent"],width=4)
            c.line((90,y+27,103,y+39,125,y+12),"accent",5)
            c.text(item,(165,y+6,820,60),37,30,650,"muted")
        c.text(s["headline"],(76,485,928,340),89,46,850)
        c.text(s["body"],(76,865,928,260),53,34,500,"muted")
    else:
        c.card((76,230,1004,490))
        c.text("KONTO ≠ KREDIT",(110,310,850,130),80,42,850,"accent","surface")
        c.text("Was bekommst du wirklich?",(76,550,928,290),87,46,850)
        c.text(s["body"],(76,880,928,250),52,34,500,"muted")
    c.line((76,1190,1004,1190))
    c.text("KLING-TRADING.DE",(76,1220,510,48),30,28,750,"muted")
    c.text("WEITER  →",(710,1220,294,48),29,26,750,"accent")
    return c

def interior(d,s,i,p):
    if s.get("visual"):return slide({**d,"_palette":p},s,i)
    c=Canvas(p)
    c.text("KLING TRADING / "+{"wissen":"WISSEN","vergleich":"VERGLEICH","fehler":"CHECKLISTE"}.get(d["category"],"INSIGHTS"),(76,64,730,55),34,30,750,"accent")
    c.text(f"{i:02d} / {len(d['slides']):02d}",(850,72,154,42),27,27,600,"muted")
    c.line((76,132,1004,132))
    c.text(s["headline"],(76,210,928,310),86,44,800)
    if i==len(d["slides"]):
        c.card((76,530,1004,1080))
        c.text("DEIN NÄCHSTER SCHRITT",(110,580,850,75),42,32,800,"accent","surface")
        c.text(s["body"],(110,680,850,340),58,36,500,"text","surface")
    else:
        c.line((76,530,76,1080),"accent",8)
        c.text(s["body"],(116,570,888,480),66,40,500,"text")
    c.line((76,1190,1004,1190))
    c.line((76,1190,76+round(928*i/len(d["slides"])),1190),"accent",6)
    c.text("KLING-TRADING.DE",(76,1220,510,48),30,28,750,"muted")
    c.text("LINK IM PROFIL" if i==len(d["slides"]) else "WEITER  →",(710,1220,294,48),29,26,750,"accent")
    return c

def reel_frames(images,p,out,d):
    # Dedicated video layout; keep meaningful text away from Instagram UI.
    fps=30; hold=150
    scripts={
      "konsistenz":[("2.500 $ Gewinn. Trotzdem kein Payout?","40-%-Regel im Beispiel","2.500 $","Gesamtgewinn"),("Dein bester Tag zählt.","1.200 $ von 2.500 $","48 %","Anteil am Gewinn"),("Rechnerische Grenze: 40 %","Bei unverändertem besten Tag","3.000 $","Nötiger Gesamtgewinn im Beispiel"),("Prüfe die Regel.","Kein Anlass, allein dafür weiterzuhandeln.","RECHNER","Link im Profil")],
      "drawdown":[("50.000 $ Konto. Wie viel Risiko?","Hypothetisches Verlustlimit","2.000 $","4 % der Kontogröße"),("Die Grenze entscheidet.","50.000 $ minus 2.000 $","48.000 $","Anfängliche Verlustschwelle"),("Nicht jede Grenze bleibt fest.","Intraday-Trailing kann steigen. EOD wird typischerweise zum Tagesende angepasst.","3 MODELLE","Statisch / EOD / Intraday"),("Prüfe die Vertragsregeln.","Der Drawdown-Ratgeber erklärt die Unterschiede.","RATGEBER","Link im Profil")]}
    scenes=scripts[d["topic_id"]]
    cmd=["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r",str(fps),"-i","-","-an","-c:v","libx264","-preset","fast","-crf","20","-pix_fmt","yuv420p","-movflags","+faststart",str(out)]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    try:
        for i,(headline,body,big,label) in enumerate(scenes):
            c=Canvas(p)
            c.text("KLING TRADING",(76,64,800,55),42,32,800,"accent")
            c.text(headline,(76,165,804,320),90,48,850)
            c.card((76,530,880,895))
            c.text(big,(110,595,730,145),116,52,850,"accent","surface")
            c.text(label,(110,760,730,110),42,32,600,"text","surface")
            c.text(body,(76,950,804,280),58,36,500,"muted")
            base=Image.new("RGB",(1080,1920),p["bg"]);base.paste(c.im,(0,260))
            for j in range(hold):
                frame=base.copy();fd=ImageDraw.Draw(frame)
                fd.rectangle((76,1560,880,1570),fill=p["line"])
                fd.rectangle((76,1560,76+round(804*(i*hold+j+1)/(len(scenes)*hold)),1570),fill=p["accent"])
                if j<6 and i>0:frame=Image.blend(previous,frame,(j+1)/6)
                proc.stdin.write(frame.tobytes())
                if j==hold-1:previous=frame
        proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError("ffmpeg failed")
    except BaseException:
        proc.kill();proc.wait();raise
    probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(out)]))
    stream=next(s for s in probe["streams"] if s["codec_type"]=="video")
    assert (stream["width"],stream["height"],stream["codec_name"],stream["pix_fmt"])==(1080,1920,"h264","yuv420p")
    assert abs(float(probe["format"]["duration"])-len(scenes)*5)<.2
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
            manifest["reel"]=reel_frames(images,p,folder/"reel.mp4",d)
            manifest["audio_status"]=prepare_audio(folder,d)
            manifest["reel"]["audio"]=manifest["audio_status"]=="audio_checked_pending_review"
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
