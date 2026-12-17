import json, tempfile, unittest, copy
from pathlib import Path
from unittest.mock import patch
from datetime import datetime,timezone
from PIL import Image
from publisher_v5 import pack, Ledger, metricool_draft, verify, digest

class QA(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        self.folder=self.root/"kt-test";self.folder.mkdir()
        for i in (1,2):Image.new("RGB",(1080,1350)).save(self.folder/f"slide-{i:02d}.png")
        d={"id":"kt-test","status":"draft","publication":"blocked_pending_review","sources":["https://www.kling-trading.de/"],"evidence":{"revision":"test"},"caption":"Test only","first_comment":"Welche Frage ist noch offen?","category":"wissen","topic_id":"test","media":["slide-01.png","slide-02.png"],"landingpage":"https://www.kling-trading.de/","date":"2099-12-21"}
        (self.folder/"manifest.json").write_text(json.dumps(d))
        self.p=pack(self.folder,"POST");self.ledger=Ledger(self.root/"ledger.sqlite");self.ledger.add(self.p)
        self.urls=[{"sha256":m["sha256"],"url":"https://example.invalid/"+m["name"]} for m in self.p["media"]]
    def tearDown(self):self.ledger.close();self.tmp.cleanup()
    def approve(self):
        self.ledger.mark_reviewed(self.p,"unit-test")
        self.ledger.approve(self.p,"unit-test",self.p["fingerprint"])
    def test_requires_approval(self):
        with self.assertRaises(ValueError):metricool_draft(self.p,self.folder,self.ledger,self.urls,[])
        with self.assertRaises(ValueError):self.ledger.approve(self.p,"unit-test",self.p["fingerprint"])
    def test_draft_only(self):
        self.approve();r=metricool_draft(self.p,self.folder,self.ledger,self.urls,[])
        self.assertTrue(r["info"]["draft"]);self.assertFalse(r["info"]["autoPublish"])
        self.assertEqual(len(r["info"]["media"]),2)
        self.assertEqual(r["info"]["firstCommentText"],"Welche Frage ist noch offen?")
        altered=copy.deepcopy(self.p);altered["first_comment"]="Changed comment"
        with self.assertRaises(ValueError):verify(altered)
        self.ledger.record_remote_draft(self.p,"test-id","test-uuid")
        with self.assertRaises(ValueError):metricool_draft(self.p,self.folder,self.ledger,self.urls,[])
    def test_mutation(self):
        self.approve();p=copy.deepcopy(self.p);p["caption"]="Changed"
        with self.assertRaises(ValueError):metricool_draft(p,self.folder,self.ledger,self.urls,[])
        Image.new("RGB",(1080,1350),"red").save(self.folder/"slide-01.png")
        with self.assertRaises(ValueError):metricool_draft(self.p,self.folder,self.ledger,self.urls,[])
    def test_duplicates(self):
        with self.assertRaises(ValueError):self.ledger.add(self.p)
        self.approve()
        with self.assertRaises(ValueError):metricool_draft(self.p,self.folder,self.ledger,self.urls,[{"text":"TEST ONLY"}])
    def test_upload_mismatch(self):
        self.approve()
        with self.assertRaises(ValueError):metricool_draft(self.p,self.folder,self.ledger,self.urls[:1],[])
        self.urls[0]["sha256"]="wrong"
        with self.assertRaises(ValueError):metricool_draft(self.p,self.folder,self.ledger,self.urls,[])
    def test_wrong_approval(self):
        self.ledger.mark_reviewed(self.p,"unit-test")
        with self.assertRaises(ValueError):self.ledger.approve(self.p,"unit-test","wrong")
    def test_persistence(self):
        self.ledger.close();self.ledger=Ledger(self.root/"ledger.sqlite")
        with self.assertRaises(ValueError):self.ledger.add(self.p)
