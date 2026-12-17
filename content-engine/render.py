#!/usr/bin/env python3
"""Kling Trading Content Engine V1: deterministic, draft-only carousel renderer."""
import argparse, json, re, html
from pathlib import Path
from urllib.parse import urlparse, urlencode
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
W,H = 1080,1350
KEYS = dict(bg="08101d",surface="101c2c",line="26394d",text="f4f7fb",muted="a9bacb",accent="57d8b0",accent2="93c7ff")
CATEGORIES = {"wissen":"TRADING-WISSEN","vergleich":"ANBIETERVERGLEICH","fehler":"TRADING-FEHLER","news":"PROP NEWS","aktion":"PARTNERANGEBOTE","tools":"WISSEN & TOOLS"}
def palette(css):
    values = {}
    for k in KEYS:
        m = re.search(r"--"+k+r"\s*:\s*(#[0-9a-fA-F]{6})\b",css)
        if not m: raise ValueError("Missing website color: "+k)
        values[k]=m.group(1)
    return values

def font(size,bold=False):
    candidates = [ROOT/"fonts"/("Inter-Bold.ttf" if bold else "Inter-Regular.ttf"),
        Path("/usr/share/fonts/truetype/dejavu")/("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")]
    for p in candidates:
        if p.exists(): return ImageFont.truetype(str(p),size)
    raise RuntimeError("No supported font available")

def wrapped(draw,text,f,width):
    lines=[]
    for paragraph in text.split("\n"):
        line=""
        for word in paragraph.split():
            test=(line+" "+word).strip()
            if draw.textlength(word,font=f)>width: raise ValueError("Word too long: "+word)
            if line and draw.textlength(test,font=f)>width:
                lines.append(line);line=word
            else: line=test
        lines.append(line)
    return lines

def block(draw,text,y,width,maxheight,color,bold=False,start=64,minimum=34):
    for size in range(start,minimum-1,-2):
        f=font(size,bold); lines=wrapped(draw,text,f,width); step=int(size*1.25)
        if len(lines)*step<=maxheight:
            for i,line in enumerate(lines): draw.text((76,y+i*step),line,font=f,fill=color)
            return y+len(lines)*step
    raise ValueError("Text does not fit: "+text[:60])

def validate(d):
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,70}",d["id"]): raise ValueError("Invalid id")
    if d["category"] not in CATEGORIES: raise ValueError("Unknown category")
    if d.get("status")!="draft": raise ValueError("V1 renders drafts only")
    if not 3<=len(d["slides"])<=10: raise ValueError("3–10 slides required")
    if not d.get("sources") or not d.get("caption"): raise ValueError("Sources and caption required")
    for s in d["slides"]:
        if not s.get("headline") or not s.get("body"): raise ValueError("Missing slide text")
    u=urlparse(d["landingpage"])
    if u.scheme!="https" or u.hostname not in ("www.kling-trading.de","kling-trading.de") or u.query or u.fragment: raise ValueError("Use clean Kling Trading landing page")
    if d["category"] in ("aktion","news"):
        raise ValueError("Time-sensitive categories disabled until source/expiry review is implemented")

def render(d,p,out):
    validate(d)
    folder=out/d["id"]
    folder.mkdir(parents=True,exist_ok=False)
    count=len(d["slides"])
    for i,s in enumerate(d["slides"],1):
        im=Image.new("RGB",(W,H),p["bg"]); dr=ImageDraw.Draw(im)
        # Brand wordmark follows website's two-tone text treatment.
        f=font(36,True); dr.text((76,64),"KLING",font=f,fill=p["text"])
        dr.text((76+dr.textlength("KLING",font=f),64),"TRADING",font=f,fill=p["accent"])
        dr.text((1004,72),f"{i:02d} / {count:02d}",font=font(25),fill=p["muted"],anchor="ra")
        dr.line((76,132,1004,132),fill=p["line"],width=3)
        dr.text((76,174),CATEGORIES[d["category"]],font=font(25,True),fill=p["accent"])
        block(dr,s["headline"],240,928,350,p["text"],True,82,44)
        dr.rounded_rectangle((76,615,1004,1080),radius=28,fill=p["surface"],outline=p["line"],width=3)
        # Body inset is implemented on a separate canvas to keep padding exact.
        panel=Image.new("RGB",(928,465),p["surface"]); pd=ImageDraw.Draw(panel)
        block(pd,s["body"],48,776,350,p["text"],False,52,32)
        im.paste(panel,(76,615))
        dr=ImageDraw.Draw(im)
        dr.rounded_rectangle((76,615,1004,1080),radius=28,outline=p["line"],width=3)
        dr.rectangle((76,1120,76+int(928*i/count),1128),fill=p["accent"])
        dr.text((76,1180),"KLING-TRADING.DE",font=font(29,True),fill=p["muted"])
        dr.text((1004,1180),"WEITER  →" if i<count else "LINK IM PROFIL",font=font(25,True),fill=p["accent"],anchor="ra")
        dr.text((76,1260),"Trading verstehen. Besser entscheiden.",font=font(24),fill=p["muted"])
        im.save(folder/f"slide-{i:02d}.png")
    tracking=d["landingpage"]+"?"+urlencode({"utm_source":"instagram","utm_medium":"organic_social","utm_campaign":d["id"]})
    manifest={**d,"tracking_url":tracking,"media":[f"slide-{i:02d}.png" for i in range(1,count+1)],"dimensions":[W,H],"publication":"blocked_pending_review","font":"Inter if provided; otherwise DejaVu Sans"}
    (folder/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
    print(folder)
    return folder

if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("content",type=Path);a.add_argument("--out",type=Path,default=ROOT/"output");args=a.parse_args()
    render(json.loads(args.content.read_text(encoding="utf-8")),palette((ROOT.parent/"public/style.css").read_text(encoding="utf-8")),args.out)
