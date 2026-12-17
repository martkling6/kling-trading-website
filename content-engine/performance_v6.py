"""V6: conservative performance scoring, no publishing side effects."""
import math, statistics, json
from datetime import datetime, timezone
from pathlib import Path
WEIGHTS={"reach":25,"shares":25,"saves":20,"interactions":15,"website_visits":15}
def value(v):
    try:
        n=float(v)
        return n if math.isfinite(n) and n>=0 else None
    except (TypeError,ValueError):return None
def features(p):
    r=value(p.get("reach"))
    if not r:return {}
    f={"reach":r}
    for k in ("shares","saves","interactions","website_visits"):
        n=value(p.get(k))
        if n is not None:f[k]=n/r
    return f
def score(p,peers):
    if p.get("age_hours",0)<72 or not p.get("published"):return None
    cohort=[features(x) for x in peers if x.get("format")==p.get("format") and x.get("published") and 72<=x.get("age_hours",0)<=168 and x.get("id")!=p.get("id")]
    if len(cohort)<5 or p.get("age_hours",0)>168:return None
    f=features(p);parts={}
    for k,v in f.items():
        vals=[x[k] for x in cohort if k in x]
        if len(vals)<5:continue
        parts[k]=100*(sum(x<v for x in vals)+.5*sum(x==v for x in vals))/len(vals)
    coverage=sum(WEIGHTS[k] for k in parts)
    if coverage<65 or "reach" not in parts:return None
    return {"score":round(sum(parts[k]*WEIGHTS[k] for k in parts)/coverage,1),"coverage":coverage,"peer_count":len(cohort),"components":parts}
def report(posts):
    ranked=[]
    for p in posts:
        s=score(p,posts)
        if s is not None:ranked.append({"id":p["id"],"format":p["format"],**s})
    return {"scored":sorted(ranked,key=lambda p:p["score"],reverse=True),"sample_size":len(posts),"recommendation":"Keep testing; insufficient comparable data" if not ranked else "Review format-specific results; do not infer causation","publication_enabled":False}
if __name__=="__main__":
    import argparse
    a=argparse.ArgumentParser();a.add_argument("input",type=Path);a.add_argument("output",type=Path);x=a.parse_args()
    x.output.write_text(json.dumps(report(json.loads(x.input.read_text())),indent=2))
