"""V11 rolling weekly draft production. No remote publishing or writes to history.
Run only on a fresh output directory; history is updated from verified remote receipts.
"""
from reel_audio import prepare_audio
import argparse,json,hashlib,subprocess
from datetime import date,datetime,timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
from PIL import Image,ImageDraw
from editorial_v3 import extract,norm,fingerprint
from design_v2 import render,palette,ROOT
from multimedia_v8 import render_stories
TZ=ZoneInfo("Europe/Berlin")
def next_week(history,today):
    dates=[date.fromisoformat(r["date"]) for r in history["records"] if r["state"] in ("scheduled","published")]
    last=max([today,*dates])
    return last+timedelta(days=7-last.weekday())
def build(catalog,history,source,revision,today,week=None):
    week=week or next_week(history,today)
    if week.weekday()!=0 or week<next_week(history,today):raise ValueError("Week must be a future, unreserved Monday")
    seen={r["topic"] for r in history["records"] if r["state"] in ("scheduled","published")}
    aliases=history.get("aliases",{})
    used=set(seen);chosen=[];rejected=[]
    for t in catalog:
        key=aliases.get(t["id"],t["id"])
        if key in used:
            rejected.append([t["id"],"duplicate"]);continue
        f=source/"src/legacy"/(t["slug"]+".html")
        if not f.is_file():rejected.append([t["id"],"source missing"]);continue
        raw=extract(f.read_text(encoding="utf-8"))
        missing=[s for s in [t["section"],*t["anchors"]] if norm(s) not in norm(raw)]
        if missing:rejected.append([t["id"],"evidence missing",missing]);continue
        used.add(key);chosen.append((t,fingerprint(raw)))
    if len(chosen)<5:raise ValueError("Fewer than five unused verified candidates: "+json.dumps(rejected,ensure_ascii=False))
    days=[week+timedelta(days=i) for i in range(7)]
    # Avoid New Year's Day and Christmas Day; no invented activity estimates.
    days=[d for d in days if (d.month,d.day) not in ((1,1),(12,25))]
    drafts=[]
    for day,(t,digest) in zip(days,chosen[:5]):
        slug=t["slug"];url="https://www.kling-trading.de/"+slug+".html"
        cap=t["hook"]+"\n\n"+" ".join(x["body"] for x in t["slides"])+"\n\nMehr auf kling-trading.de – Link im Profil. Trading birgt Verlustrisiken."
        drafts.append({"id":f"kt-{day:%Y%m%d}-{t['id']}","topic_id":t["id"],"date":str(day),"timezone":"Europe/Berlin","suggested_time":"10:00","suggested_story_time":"12:00" if (day.month,day.day)==(12,31) else "18:00","status":"draft","publication":"blocked_pending_review","format":t["format"],"category":t["category"],"hook":t["hook"],"caption":cap,"first_comment":t["first_comment"],"slides":t["slides"],"landingpage":url,"sources":[url],"evidence":{"section":t["section"],"anchors":t["anchors"],"source_hash":digest,"revision":revision,"verification":"anchor match only; human fact review required"}})
    return {"week":str(week),"drafts":drafts,"rejected":rejected,"publication_enabled":False,"source_revision":revision}
def reel(folder,p,slides):
    # Reuse actual reviewed slide art with aspect ratio preserved in vertical safe area.
    frames=[]
    for name in slides:
        im=Image.new("RGB",(1080,1920),p["bg"]);s=Image.open(folder/name).convert("RGB")
        s.thumbnail((900,1125));im.paste(s,((1080-s.width)//2,265))
        frames.append(im)
    out=folder/"reel.mp4"
    proc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-an","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-movflags","+faststart",str(out)],stdin=subprocess.PIPE)
    try:
        for i,base in enumerate(frames):
            for j in range(150):
                im=base.copy();d=ImageDraw.Draw(im);d.rounded_rectangle((90,1510,990,1520),5,fill=p["line"]);d.rounded_rectangle((90,1510,90+int(900*(i*150+j+1)/(150*len(frames))),1520),5,fill=p["accent"])
                proc.stdin.write(im.tobytes())
        proc.stdin.close()
        if proc.wait()!=0:raise ValueError("Reel encoding failed")
    except BaseException:proc.kill();proc.wait();raise
    subprocess.run(["ffmpeg","-v","error","-i",str(out),"-f","null","-"],check=True)
    s=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-of","json",str(out)]))["streams"][0]
    assert (s["width"],s["height"],s["codec_name"],s["pix_fmt"])==(1080,1920,"h264","yuv420p")
    assert abs(float(s["duration"])-len(slides)*5)<.1
    frames[0].save(folder/"reel-cover.png")
def run(args):
    history=json.loads((ROOT/"production_history.json").read_text())
    catalog=json.loads((getattr(args,"catalog",None) or ROOT/"weekly_catalog_v11.json").read_text())
    today=args.today or datetime.now(TZ).date()
    plan=build(catalog,history,args.source,args.revision,today,args.week)
    p=palette((args.source/"public/style.css").read_text())
    args.out.mkdir(parents=True,exist_ok=False)
    for draft in plan["drafts"]:
        folder=render(draft,p,args.out/"media")
        if draft["format"]=="reel":
            manifest=json.loads((folder/"manifest.json").read_text())
            reel(folder,p,manifest["media"])
            draft["audio_status"]=manifest["audio_status"]=prepare_audio(folder,draft)
            (folder/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
    (args.out/"weekly-plan.json").write_text(json.dumps(plan,ensure_ascii=False,indent=2))
    render_stories(plan,p,args.out/"stories")
    files=[{"path":str(f.relative_to(args.out)),"sha256":hashlib.sha256(f.read_bytes()).hexdigest()} for f in sorted(args.out.rglob("*")) if f.is_file()]
    (args.out/"verification.json").write_text(json.dumps({"publication_enabled":False,"files":files,"count":len(plan["drafts"])},indent=2))
    print("V11 draft production:",plan["week"],len(plan["drafts"]),"topics; no remote writes")
if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("--source",type=Path,required=True);a.add_argument("--revision",required=True);a.add_argument("--out",type=Path,required=True);a.add_argument("--today",type=date.fromisoformat);a.add_argument("--week",type=date.fromisoformat)
    run(a.parse_args())
