"""V3 source-grounded weekly draft planner; deterministic, no live provider claims."""
import argparse, json, hashlib, re, subprocess, unicodedata
from datetime import date,timedelta
from pathlib import Path
from html.parser import HTMLParser
from design_v2 import render, palette, ROOT
class Extract(HTMLParser):
    def __init__(self):super().__init__(convert_charrefs=True);self.main=False;self.skip=0;self.parts=[]
    def handle_starttag(self,tag,attrs):
        if tag=="main":self.main=True
        if tag in ("script","style"):self.skip+=1
    def handle_endtag(self,tag):
        if tag=="main":self.main=False
        if tag in ("script","style"):self.skip=max(0,self.skip-1)
    def handle_data(self,data):
        if self.main and not self.skip:self.parts.append(data)
def norm(s):return " ".join(unicodedata.normalize("NFKC",s).casefold().split())
def extract(raw):
    p=Extract();p.feed(raw);return " ".join(" ".join(p.parts).split())
def fingerprint(s):return hashlib.sha256(norm(s).encode()).hexdigest()
def score(t):
    s=t["scores"];return round(.4*s["reach"]+.35*s["relevance"]+.25*s["affiliate"],2)
def plan(catalog,source_dir,history,monday,revision):
    if monday.weekday()!=0:raise ValueError("Week must start on Monday")
    seen=set(history.get("topic_ids",[]));seen_hooks=set(history.get("hooks",[]))
    selected=[];rejected=[];inventory=[]
    for t in sorted(catalog,key=score,reverse=True):
        slug=t["slug"];path=source_dir/(slug+".html")
        if not path.is_file():rejected.append([t["id"],"missing source"]);continue
        raw=path.read_text(encoding="utf-8");txt=extract(raw)
        digest=fingerprint(txt);inventory.append({"slug":slug,"hash":digest,"changed":history.get("source_hashes",{}).get(slug)!=digest})
        anchors=[t["section"],*t["anchors"]]
        missing=[a for a in anchors if norm(a) not in norm(txt)]
        if missing:rejected.append([t["id"],"missing evidence",missing]);continue
        h=fingerprint(t["slides"][0]["headline"])
        if t["id"] in seen or h in seen_hooks:rejected.append([t["id"],"duplicate"]);continue
        seen.add(t["id"]);seen_hooks.add(h)
        selected.append((t,digest))
    drafts=[]
    for i,(t,digest) in enumerate(selected[:5]):
        day=monday+timedelta(days=i);url="https://www.kling-trading.de/"+t["slug"]+".html"
        caption=t["slides"][0]["headline"]+"\n\n"+ " ".join(s["body"] for s in t["slides"][:-1])+"\n\nMehr dazu auf kling-trading.de – Link im Profil. Trading birgt Verlustrisiken.\n\n#proptrading #tradingwissen #futurestrading"
        first_comment=t.get("first_comment","").strip()
        if len(first_comment)>500 or first_comment==caption.strip():raise ValueError("Invalid first comment")
        drafts.append({"first_comment":first_comment,"id":f"kt-{day:%Y%m%d}-{t['id']}","topic_id":t["id"],"category":t["category"],"status":"draft","date":str(day),"suggested_time":"19:00","timezone":"Europe/Berlin","hook":t["hook"],"caption":caption,"slides":t["slides"],"landingpage":url,"sources":[url],"score":score(t),"score_components":t["scores"],"evidence":{"section":t["section"],"anchors":t["anchors"],"source_hash":digest,"revision":revision,"verification":"anchor match only; human fact review required"},"publication":"blocked_pending_review"})
    return {"week":str(monday),"source_revision":revision,"drafts":drafts,"inventory":inventory,"rejected":rejected}
def main():
    a=argparse.ArgumentParser();a.add_argument("--source",type=Path,required=True);a.add_argument("--week",type=date.fromisoformat,required=True);a.add_argument("--revision",required=True);a.add_argument("--history",type=Path,default=ROOT/"editorial_history.json");a.add_argument("--out",type=Path,default=ROOT/"output-v3");args=a.parse_args()
    history=json.loads(args.history.read_text());catalog=json.loads((ROOT/"editorial_catalog.json").read_text())
    p=plan(catalog,args.source/"src/legacy",history,args.week,args.revision)
    args.out.mkdir(parents=True,exist_ok=False)
    (args.out/"weekly-plan.json").write_text(json.dumps(p,ensure_ascii=False,indent=2),encoding="utf-8")
    colors=palette((args.source/"public/style.css").read_text())
    for d in p["drafts"]:render(d,colors,args.out)
    print(f"{len(p['drafts'])} drafts; {len(p['rejected'])} rejected")
if __name__=="__main__":main()
