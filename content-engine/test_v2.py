import json, tempfile, unittest, copy
from pathlib import Path
from PIL import Image, ImageFont
from design_v2 import render, valid, palette, ROOT, FONT, contrast

P=palette((ROOT.parent/"public/style.css").read_text())
BASE={"id":"kt-v2","status":"draft","caption":"Hypothetisches Beispiel. Trading birgt Risiken.","sources":["https://www.kling-trading.de/was-ist-proptrading.html"],"landingpage":"https://www.kling-trading.de/was-ist-proptrading.html"}
SLIDES={
"wissen":[{"headline":"50.000 $ Konto. Wie viel Risiko?","body":"Hypothetisches Beispiel: Das Verlustlimit ist nicht die Kontogröße.","visual":{"type":"ratio","part":2500,"total":50000,"unit":"USD","label":"Statisches Verlustlimit im Beispiel"}},{"headline":"So funktioniert Trailing Drawdown.","body":"Vereinfachtes Beispiel ohne weitere Anbieterregeln.","visual":{"type":"drawdown","equity":[50000,51000,50700,52000,51500],"limit":2500}}],
"vergleich":[{"headline":"Statisch oder nachlaufend?","body":"Konkrete Regeln unterscheiden sich je nach Anbieter.","visual":{"type":"comparison","left":"Statisch","right":"Trailing","rows":[["Grenze","Fest","Kann steigen"],["Prüfung","Regelwerk","Regelwerk"],["Risiko","Verlustlimit","Verlustlimit"]]}}],
"fehler":[{"headline":"Nicht nur auf Rabatte achten.","body":"Prüfe die laufenden Gebühren, Verlustgrenzen und Auszahlungsregeln."}],
"news":[{"headline":"Regeländerung richtig einordnen.","body":"Demonstration ohne tatsächliche Anbieteränderung."}],
"aktion":[{"headline":"Rabatt ist nicht alles.","body":"Demonstration ohne gültiges Angebot oder Rabattcode."}],
"reel":[{"headline":"Drei Fragen vor deiner Challenge.","body":"Ein Beispiel für ein späteres Reel-Storyboard.","visual":{"type":"steps","items":["Verlustgrenze prüfen","Gebühren vergleichen","Payout-Regeln lesen"]}}]
}
def fixture(cat):
    d={**BASE,"id":"kt-v2-"+cat,"category":cat}
    if cat in ("news","aktion"):d.update(fixture=True,caption="DEMO – keine aktuelle Meldung oder Aktion.")
    d["slides"]=SLIDES[cat]+[{"headline":"Was solltest du prüfen?","body":"Lies die konkreten Regeln des Anbieters."},{"headline":"Informiert entscheiden.","body":"Mehr Grundlagen auf kling-trading.de."}]
    return d

class QA(unittest.TestCase):
    def test_inter(self):
        self.assertIn("Inter",ImageFont.truetype(str(FONT),40).getname()[0])
    def test_contrast(self):
        self.assertGreaterEqual(contrast(P["accent"],P["bg"]),4.5)
    def test_all_layouts(self):
        with tempfile.TemporaryDirectory() as t:
            for cat in SLIDES:
                d=fixture(cat);folder=render(d,P,Path(t))
                manifest=json.loads((folder/"manifest.json").read_text())
                self.assertEqual(manifest["publication"],"blocked_pending_review")
                self.assertEqual(len(manifest["media"]),len(d["slides"]))
                for name in manifest["media"]:
                    with Image.open(folder/name) as im:self.assertEqual((im.size,im.mode),((1080,1350),"RGB"))
                for a in json.loads((folder/"qa.json").read_text()):
                    self.assertTrue(all(x["contrast"]>=4.5 and x["font_px"]>=25 for x in a["checks"]))
                with self.assertRaises(FileExistsError):render(d,P,Path(t))
    def test_reject(self):
        for key,value in [("status","approved"),("landingpage","https://example.org"),("sources",[]),("id","../bad")]:
            d=fixture("wissen");d[key]=value
            with self.assertRaises(ValueError):valid(d)
        d=fixture("wissen");d["slides"]=copy.deepcopy(d["slides"]);d["slides"][0]["visual"]["part"]=60000
        with self.assertRaises(ValueError):valid(d)
        d=fixture("aktion");d["fixture"]=False
        with self.assertRaises(ValueError):valid(d)
    def test_overflow_atomic(self):
        d=fixture("fehler");d["slides"]=copy.deepcopy(d["slides"]);d["slides"][0]["headline"]="X"*200
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaises(ValueError):render(d,P,Path(t))
            self.assertEqual(list(Path(t).iterdir()),[])
if __name__=="__main__":
    unittest.main()
