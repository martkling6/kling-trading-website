import unittest,json,tempfile
from pathlib import Path
from datetime import date
from editorial_v3 import plan,ROOT,extract
class QA(unittest.TestCase):
    def test_extract(self):
        self.assertEqual(extract("<main>Hallo<script>bad</script> Welt</main>"),"Hallo Welt")
    def test_source_and_duplicates(self):
        t=json.loads((ROOT/"editorial_catalog.json").read_text())[0]
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp);(p/(t["slug"]+".html")).write_text("<main>"+ " ".join([t["section"],*t["anchors"]])+"</main>")
            result=plan([t,t],p,{},date(2026,12,21),"test")
            self.assertEqual(len(result["drafts"]),1)
            self.assertEqual(result["rejected"][0][1],"duplicate")
            self.assertEqual(len(plan([t],p,{"topic_ids":[t["id"]]},date(2026,12,21),"test")["drafts"]),0)
            (p/(t["slug"]+".html")).write_text("<main>changed</main>")
            self.assertEqual(len(plan([t],p,{},date(2026,12,21),"test")["drafts"]),0)
