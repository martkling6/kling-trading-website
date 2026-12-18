"""V5: immutable review packages and fail-closed Metricool draft payloads.
No live publishing calls are made here. Keep the durable ledger outside public Git.
"""
from reel_audio import check_reel
import argparse, hashlib, json, sqlite3, re, subprocess
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urlparse, urlencode
from zoneinfo import ZoneInfo
from PIL import Image

def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
    return h.hexdigest()
def canonical(obj):
    return json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
def digest(obj):return hashlib.sha256(canonical(obj)).hexdigest()
def now():return datetime.now(timezone.utc).isoformat()
def caption_hash(s):return digest(" ".join(s.casefold().split()))
def safe_media(folder,name):
    if not re.fullmatch(r"slide-[0-9]{2}\.png|reel\.mp4",name):raise ValueError("Invalid media filename")
    p=folder/name
    if not p.is_file() or p.is_symlink():raise ValueError("Missing or unsafe media")
    if p.suffix==".png":
        with Image.open(p) as im:
            if im.size!=(1080,1350) or im.format!="PNG":raise ValueError("Invalid image format")
            im.verify()
    else:
        check_reel(p)
        probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(p)]))
        v=next(s for s in probe["streams"] if s["codec_type"]=="video")
        if (v["width"],v["height"],v["codec_name"],v["pix_fmt"])!=(1080,1920,"h264","yuv420p"):raise ValueError("Invalid reel")
        if not 3<=float(probe["format"]["duration"])<=90:raise ValueError("Invalid duration")
    return {"name":name,"sha256":sha(p),"bytes":p.stat().st_size}

def pack(folder,kind,hour=10):
    d=json.loads((folder/"manifest.json").read_text(encoding="utf-8"))
    if kind == "REEL" and d.get("audio_status") == "missing_narration":
        raise ValueError("Missing Albrecht narration")
    if d["id"]!=folder.name or d["publication"]!="blocked_pending_review" or d["status"]!="draft":raise ValueError("Invalid draft manifest")
    if not d.get("sources") or not d.get("evidence") or not d.get("caption"):raise ValueError("Missing evidence")
    if d.get("fixture") or d["category"] in ("news","aktion"):raise ValueError("Unverified current claims")
    if not 0<=hour<=23:raise ValueError("Invalid hour")
    names=d["media"] if kind=="POST" else ["reel.mp4"]
    if kind=="POST" and names!=[f"slide-{i:02d}.png" for i in range(1,len(names)+1)]:raise ValueError("Carousel order invalid")
    if kind=="POST" and not 2<=len(names)<=10:raise ValueError("Invalid carousel count")
    media=[safe_media(folder,n) for n in names]
    url=urlparse(d["landingpage"])
    if url.scheme!="https" or url.hostname not in ("kling-trading.de","www.kling-trading.de") or url.query or url.fragment:raise ValueError("Invalid landing page")
    local=datetime.fromisoformat(d["date"]+f"T{hour:02d}:00:00").replace(tzinfo=ZoneInfo("Europe/Berlin"))
    tracking=d["landingpage"]+"?"+urlencode({"utm_source":"instagram","utm_medium":"organic_social","utm_campaign":d["id"],"utm_content":kind.lower()})
    payload={"id":d["id"]+"-"+kind.lower(),"topic":d["topic_id"],"format":kind,"caption":d["caption"],"scheduled_at":local.isoformat(),"timezone":"Europe/Berlin","media":media,"source_revision":d["evidence"]["revision"],"sources":d["sources"],"tracking_url":tracking}
    comment=d.get("first_comment","").strip()
    if len(comment)>500 or comment==d["caption"].strip():raise ValueError("Invalid first comment")
    if comment and kind in ("POST","REEL"):payload["first_comment"]=comment
    return {**payload,"fingerprint":digest(payload)}

def verify(p,folder=None):
    if p["fingerprint"]!=digest({k:v for k,v in p.items() if k!="fingerprint"}):raise ValueError("Package changed")
    if folder:
        for m in p["media"]:
            if safe_media(folder,m["name"])!=m:raise ValueError("Media changed")

class Ledger:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("CREATE TABLE IF NOT EXISTS posts (id TEXT PRIMARY KEY, fingerprint TEXT NOT NULL, topic TEXT NOT NULL, caption TEXT NOT NULL, state TEXT NOT NULL, remote_id TEXT, remote_uuid TEXT)")
        self.db.execute("CREATE TABLE IF NOT EXISTS events (seq INTEGER PRIMARY KEY AUTOINCREMENT, id TEXT NOT NULL, at TEXT NOT NULL, event TEXT NOT NULL, detail TEXT NOT NULL)")
        self.db.commit()
    def close(self):self.db.close()
    def event(self,id,event,detail):
        self.db.execute("INSERT INTO events(id,at,event,detail) VALUES (?,?,?,?)",(id,now(),event,detail))
    def add(self,p):
        verify(p)
        with self.db:
            old=self.db.execute("SELECT id FROM posts WHERE id=? OR fingerprint=? OR caption=? OR topic=?",(p["id"],p["fingerprint"],caption_hash(p["caption"]),p["topic"])).fetchone()
            if old:raise ValueError("Duplicate or alternative format of existing topic: "+old[0])
            self.db.execute("INSERT INTO posts VALUES (?,?,?,?,?,?,?)",(p["id"],p["fingerprint"],p["topic"],caption_hash(p["caption"]),"draft",None,None))
            self.event(p["id"],"draft","review package registered")
    def transition(self,p,expected,target,detail):
        verify(p)
        with self.db:
            r=self.db.execute("UPDATE posts SET state=? WHERE id=? AND fingerprint=? AND state=?",(target,p["id"],p["fingerprint"],expected))
            if r.rowcount!=1:raise ValueError("State or fingerprint mismatch")
            self.event(p["id"],target,detail)
    def mark_reviewed(self,p,reviewer):
        if not reviewer.strip():raise ValueError("Reviewer required")
        self.transition(p,"draft","reviewed",reviewer)
    def approve(self,p,reviewer,confirmation):
        if confirmation!=p["fingerprint"] or not reviewer.strip():raise ValueError("Explicit fingerprint approval required")
        self.transition(p,"reviewed","approved",reviewer)
    def record_remote_draft(self,p,remote_id,remote_uuid):
        if not remote_id or not remote_uuid:raise ValueError("Remote receipt required")
        verify(p)
        with self.db:
            r=self.db.execute("UPDATE posts SET state='remote_draft', remote_id=?,remote_uuid=? WHERE id=? AND fingerprint=? AND state='approved'",(remote_id,remote_uuid,p["id"],p["fingerprint"]))
            if r.rowcount!=1:raise ValueError("No matching approval")
            self.event(p["id"],"remote_draft",remote_uuid)
    def assert_approved(self,p):
        verify(p)
        if self.db.execute("SELECT 1 FROM posts WHERE id=? AND fingerprint=? AND state='approved'",(p["id"],p["fingerprint"])).fetchone() is None:raise ValueError("Approval required")

def metricool_draft(p,folder,ledger,urls,existing):
    verify(p,folder);ledger.assert_approved(p)
    if datetime.fromisoformat(p["scheduled_at"])<=datetime.now(timezone.utc):raise ValueError("Publication date in past")
    for e in existing:
        if e.get("fingerprint")==p["fingerprint"] or caption_hash(e.get("text",""))==caption_hash(p["caption"]):raise ValueError("Remote duplicate")
    if len(urls)!=len(p["media"]):raise ValueError("Media URLs incomplete")
    for m,u in zip(p["media"],urls):
        if u["sha256"]!=m["sha256"]:raise ValueError("Upload receipt does not match approved bytes")
        parsed=urlparse(u["url"])
        if parsed.scheme!="https" or not parsed.hostname or parsed.username or parsed.password:raise ValueError("HTTPS media URL required")
    dt=datetime.fromisoformat(p["scheduled_at"])
    return {"date":p["scheduled_at"],"info":{"draft":True,"autoPublish":False,"providers":[{"network":"instagram"}],"publicationDate":{"dateTime":dt.strftime("%Y-%m-%dT%H:%M:%S"),"timezone":p["timezone"]},"text":p["caption"],"firstCommentText":p.get("first_comment","") if p["format"] in ("POST","REEL") else "","media":[u["url"] for u in urls],"instagramData":{"type":p["format"],"isAiGenerated":True}}}

def run(root,out):
    out.mkdir(parents=True,exist_ok=False)
    proposals=[]; ledger=Ledger(out/"test-ledger.sqlite")
    for folder in sorted(root.glob("kt-*")):
        if not folder.is_dir():continue
        # One format per topic, alternate format only shown as an option.
        kind="REEL" if (folder/"reel.mp4").exists() else "POST"
        p=pack(folder,kind);ledger.add(p);proposals.append(p)
        if kind=="REEL":
            alt=pack(folder,"POST")
            (out/(alt["id"]+"-alternative.json")).write_text(json.dumps(alt,ensure_ascii=False,indent=2))
    ledger.close()
    (out/"review-queue.json").write_text(json.dumps({"mode":"dry_run","publication_enabled":False,"proposals":proposals},ensure_ascii=False,indent=2))
    print(f"{len(proposals)} draft packages; zero remote writes")
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--media",type=Path,required=True);a.add_argument("--out",type=Path,required=True);args=a.parse_args();run(args.media,args.out)
