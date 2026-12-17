"""V12 scheduler: calendar-scoped, read-only draft production. No publishing calls."""
import argparse,json,tempfile
from argparse import Namespace
from datetime import date,datetime,timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
from weekly_v11 import build,run,next_week,ROOT
TZ=ZoneInfo("Europe/Berlin")
def upcoming(today):
    return today+timedelta(days=7-today.weekday())
def choose(today,history,mode):
    if mode=="test":return next_week(history,today),"produce"
    week=upcoming(today)
    occupied=[r for r in history["records"] if r["state"] in ("scheduled","published") and week<=date.fromisoformat(r["date"])<week+timedelta(days=7)]
    if occupied:
        if len(occupied)>=5:return week,"already_reserved"
        raise ValueError(f"{week}: partial reservation, manual review required")
    if week<next_week(history,today):raise ValueError("Future reservation conflict; manual review required")
    return week,"produce"
def batches(catalog):
    result={};ids=set()
    for t in catalog:
        if t["id"] in ids:raise ValueError("Duplicate editorial topic")
        ids.add(t["id"])
        day=date.fromisoformat(t["production_week"])
        if day.weekday()!=0:raise ValueError("Non-Monday batch")
        result.setdefault(day,[]).append(t)
    if any(len(v)!=5 for v in result.values()):raise ValueError("Each week requires five topics")
    return result
def validate(source,revision,history,groups):
    # Every current/future batch must still have source evidence; no expired offers.
    for week,catalog in sorted(groups.items()):
        today=week-timedelta(days=3)
        if week<next_week(history,today):continue
        p=build(catalog,history,source,revision,today,week)
        assert len(p["drafts"])==5 and p["publication_enabled"] is False
        assert {d["topic_id"] for d in p["drafts"]}=={t["id"] for t in catalog}
        assert all(d.get("first_comment") and len(d["first_comment"])<=500 for d in p["drafts"])
        print("Source and editorial checks passed:",week)
def main():
    a=argparse.ArgumentParser()
    a.add_argument("--source",type=Path,required=True);a.add_argument("--revision",required=True)
    a.add_argument("--out",type=Path,required=True);a.add_argument("--mode",choices=["test","scheduled"],required=True)
    a.add_argument("--today",type=date.fromisoformat)
    args=a.parse_args();today=args.today or datetime.now(TZ).date()
    history=json.loads((ROOT/"production_history.json").read_text())
    groups=batches(json.loads((ROOT/"weekly_catalog_v11.json").read_text()))
    week,status=choose(today,history,args.mode)
    if args.mode=="test":validate(args.source,args.revision,history,groups)
    if status=="already_reserved":
        args.out.mkdir(parents=True,exist_ok=False)
        (args.out/"status.json").write_text(json.dumps({"week":str(week),"status":status,"publication_enabled":False},indent=2))
        print("Week already reserved:",week)
        return
    if week not in groups:raise ValueError(f"No unused editorial batch for {week}; replenish catalog. No posts produced.")
    with tempfile.TemporaryDirectory() as tmp:
        catalog=Path(tmp)/"catalog.json";catalog.write_text(json.dumps(groups[week],ensure_ascii=False))
        run(Namespace(source=args.source,revision=args.revision,out=args.out,today=today,week=week,catalog=catalog))
    plan=json.loads((args.out/"weekly-plan.json").read_text())
    assert plan["publication_enabled"] is False and len(plan["drafts"])==5
    assert {d["topic_id"] for d in plan["drafts"]}=={t["id"] for t in groups[week]}
    assert len(list((args.out/"stories").glob("*.png")))==5
    assert len(list((args.out/"media").glob("*/reel.mp4")))==2
    print("Completed:",week,"5 feed drafts, 5 stories, no remote writes")
if __name__=="__main__":main()
