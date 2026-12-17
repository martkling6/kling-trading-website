"""V5.1: verify artifact pairs and export a non-publishing import receipt.
A remote file reference is supplied by the host connector, not committed to Git.
"""
import argparse,json,sqlite3,hashlib
from pathlib import Path
from publisher_v5 import verify, Ledger, digest, canonical

def check(media,queue,out):
    q=json.loads((queue/"review-queue.json").read_text())
    if q["publication_enabled"] is not False or q["mode"]!="dry_run":raise ValueError("Publication lock missing")
    ids=set();topics=set();records=[]
    db=sqlite3.connect("file:"+str((queue/"test-ledger.sqlite").resolve())+"?mode=ro",uri=True)
    if db.execute("PRAGMA integrity_check").fetchone()[0]!="ok":raise ValueError("Ledger corrupt")
    for p in q["proposals"]:
        if p["id"] in ids or p["topic"] in topics:raise ValueError("Duplicate")
        ids.add(p["id"]);topics.add(p["topic"])
        folder=media/p["id"].rsplit("-",1)[0];verify(p,folder)
        row=db.execute("SELECT fingerprint,state FROM posts WHERE id=?",(p["id"],)).fetchone()
        if row!=(p["fingerprint"],"draft"):raise ValueError("Ledger mismatch")
        records.append({"id":p["id"],"fingerprint":p["fingerprint"],"media":p["media"],"state":"verified_draft","remote_import":"not_attempted"})
    db.close()
    out.mkdir(parents=True,exist_ok=False)
    (out/"bridge-verification.json").write_text(json.dumps({"publication_enabled":False,"records":records},indent=2))
    print(f"Verified {len(records)} packages, {sum(len(r['media']) for r in records)} files. No remote writes.")
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--media",type=Path,required=True);a.add_argument("--queue",type=Path,required=True);a.add_argument("--out",type=Path,required=True);x=a.parse_args();check(x.media,x.queue,x.out)
