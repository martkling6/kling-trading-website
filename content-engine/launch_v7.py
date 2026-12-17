import json, argparse, subprocess
from pathlib import Path
from design_v2 import render, palette, ROOT
from editorial_v3 import extract, norm, fingerprint

TOPICS=[
("mission","ueber-mich","Warum es Kling Trading gibt.",["Orientierung statt Versprechen.","Prop-Trading-Regeln können komplex sein. Wir möchten dir helfen, sie verständlich einzuordnen.","Keine Gewinnversprechen.","Wir bieten Orientierung und keine Garantie für Trading-Erfolg.","Deine Entscheidung bleibt deine.","Informiere dich über Risiken und Vertragsbedingungen."]),
("methodik","prop-trading-auszahlung","So vergleichen wir Prop-Firmen.",["Kontomodelle statt nur Firmennamen.","Wir betrachten Verlustgrenzen, Gebühren und Auszahlungsbedingungen getrennt.","Quellen und Grenzen.","Offizielle Bedingungen haben Vorrang. Unklare Angaben müssen als solche erkennbar bleiben.","Transparenz bei Partnerlinks.","Kling Trading nutzt Affiliate-Links. Eine mögliche Vergütung ersetzt keine sachliche Prüfung."]),
("mehrwert","prop-trading-konsistenzregel","Was du bei Kling Trading findest.",["Wissen, das du anwenden kannst.","Verstehe Regeln und ihre Auswirkungen anhand konkreter Beispiele.","Kostenloser Konsistenzrechner.","Berechne den Anteil deines besten Handelstags am Gesamtgewinn.","Vergleiche vor deiner Entscheidung.","Nutze die Ratgeber. Maßgeblich bleiben die offiziellen Anbieterbedingungen."])]
def main(source,out):
    p=palette((source/"public/style.css").read_text())
    rev=subprocess.check_output(["git","-C",str(source),"rev-parse","HEAD"],text=True).strip()
    for topic,slug,hook,lines in TOPICS:
        path=source/"src/legacy"/(slug+".html")
        txt=extract(path.read_text())
        if len(txt)<150:raise ValueError("Source unavailable")
        url="https://www.kling-trading.de/"+slug+".html"
        d={"id":"kt-launch-"+topic,"topic_id":topic,"category":"wissen","status":"draft","landingpage":url,"sources":[url],"caption":hook+"\n\n"+" ".join(lines[1::2])+"\n\nMehr auf kling-trading.de. Trading birgt Verlustrisiken.","slides":[{"headline":hook,"body":lines[0]}]+[{"headline":lines[i],"body":lines[i+1]} for i in (2,4)]+[{"headline":"Trading verstehen. Besser entscheiden.","body":lines[5]}],"evidence":{"revision":rev,"source_hash":fingerprint(txt),"verification":"editorial review required"}}
        render(d,p,out)
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--source",type=Path,required=True);a.add_argument("--out",type=Path,required=True);x=a.parse_args();main(x.source,x.out)
