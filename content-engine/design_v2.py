#!/usr/bin/env python3
"""V2 deterministic Instagram renderer. Drafts only; no publishing integration."""
import json, math, re, argparse, tempfile, shutil
from pathlib import Path
from urllib.parse import urlparse, urlencode
from datetime import date
from PIL import Image, ImageDraw, ImageFont
from render import palette, ROOT, CATEGORIES

W,H=1080,1350
LABELS={**CATEGORIES,"reel":"TRADING INSIGHTS"}
FONT=ROOT/"fonts"/"InterVariable.ttf"
def font(size,weight=400):
    f=ImageFont.truetype(str(FONT),size)
    f.set_variation_by_axes([14,weight])
    return f

def luminance(c):
    rgb=[int(c[i:i+2],16)/255 for i in (1,3,5)]
    return sum(a*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for a,v in zip((.2126,.7152,.0722),rgb))
def contrast(a,b):
    x,y=sorted((luminance(a),luminance(b)))
    return (y+.05)/(x+.05)

class Canvas:
    def __init__(self,p):
        self.p=p;self.im=Image.new("RGB",(W,H),p["bg"]);self.d=ImageDraw.Draw(self.im);self.audit=[]
    def text(self,text,rect,size=64,minimum=34,weight=400,color="text",bg="bg"):
        x,y,w,h=rect
        if not (x>=64 and y>=48 and x+w<=1016 and y+h<=1302): raise ValueError("Unsafe text region")
        if contrast(self.p[color],self.p[bg])<4.5: raise ValueError("Text contrast below 4.5")
        for n in range(size,minimum-1,-1):
            f=font(n,weight);lines=[];failed=False
            for para in str(text).split("\n"):
                line=""
                for word in para.split():
                    if self.d.textlength(word,font=f)>w: failed=True;break
                    trial=(line+" "+word).strip()
                    if self.d.textlength(trial,font=f)>w: lines.append(line);line=word
                    else:line=trial
                if failed:break
                lines.append(line)
            if failed:continue
            step=math.ceil(n*1.25)
            boxes=[self.d.textbbox((x,y+i*step),line,font=f,anchor="lt") for i,line in enumerate(lines)]
            if boxes and all(a>=x and b>=y and c<=x+w and d<=y+h for a,b,c,d in boxes):
                for i,line in enumerate(lines):self.d.text((x,y+i*step),line,font=f,fill=self.p[color],anchor="lt")
                self.audit.append({"text":str(text),"font_px":n,"rect":rect,"contrast":round(contrast(self.p[color],self.p[bg]),2)})
                return
        raise ValueError("Text overflow: "+str(text)[:70])
    def card(self,rect):
        self.d.rounded_rectangle(rect,28,fill=self.p["surface"],outline=self.p["line"],width=3)
    def line(self,coords,color="line",width=3):
        self.d.line(coords,fill=self.p[color],width=width)

def valid(d):
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,70}",d["id"]):raise ValueError("Invalid id")
    if d["category"] not in LABELS or d.get("status")!="draft":raise ValueError("Draft category required")
    if not 3<=len(d["slides"])<=10 or not d.get("caption") or not d.get("sources"):raise ValueError("Missing editorial data")
    for s in d["sources"]:
        u=urlparse(s)
        if u.scheme!="https" or not u.hostname:raise ValueError("HTTPS sources required")
    u=urlparse(d["landingpage"])
    if u.scheme!="https" or u.hostname not in ("www.kling-trading.de","kling-trading.de") or u.query or u.fragment:raise ValueError("Invalid landing page")
    if d["category"] in ("news","aktion"):
        if d.get("fixture") is not True:raise ValueError("Live news/offers blocked until independent review implemented")
        if "DEMO" not in d["caption"]:raise ValueError("Demo label required")
    for s in d["slides"]:
        if not s.get("headline") or not s.get("body"):raise ValueError("Missing slide text")
        v=s.get("visual",{})
        if v:
            if v.get("type") not in ("ratio","comparison","drawdown","steps"):raise ValueError("Unsupported visual")
            if v.get("type")=="ratio":
                a,b=v["part"],v["total"]
                if not all(isinstance(z,(int,float)) and not isinstance(z,bool) and math.isfinite(z) for z in (a,b)) or not 0<=a<=b or b<=0:raise ValueError("Invalid ratio")
            if v.get("type")=="comparison":
                if not 1<=len(v["rows"])<=3 or any(len(row)!=3 for row in v["rows"]):raise ValueError("Invalid comparison")
            if v.get("type")=="drawdown":
                vals=v["equity"]; limit=v["limit"]
                if not 3<=len(vals)<=10 or not all(isinstance(z,(int,float)) and math.isfinite(z) for z in vals+[limit]) or limit<=0:raise ValueError("Invalid drawdown")
            if v.get("type")=="steps" and not 1<=len(v["items"])<=3:raise ValueError("Invalid steps")

def euro(n):
    return f"{n:,.0f}".replace(",",".")

def visual(c,v):
    c.card((76,590,1004,1020));p=c.p;d=c.d
    typ=v["type"]
    if typ=="ratio":
        a,b=v["part"],v["total"]
        c.text(f"{100*a/b:.1f} %".replace(".",","),(110,620,850,105),96,68,800,"accent","surface")
        c.text(f"{euro(a)} / {euro(b)} {v.get('unit','USD')}",(110,738,850,55),43,32,650,"text","surface")
        d.rounded_rectangle((110,825,970,863),16,fill=p["line"])
        if a>0:d.rounded_rectangle((110,825,110+max(1,round(860*a/b)),863),min(16,max(1,round(430*a/b))),fill=p["accent"])
        c.text(v.get("label","Anteil am Gesamtwert"),(110,905,850,85),34,28,400,"muted","surface")
    elif typ=="comparison":
        c.text(v.get("left","A"),(370,620,270,60),37,28,750,"accent","surface")
        c.text(v.get("right","B"),(660,620,290,60),37,28,750,"accent2","surface")
        for i,row in enumerate(v["rows"]):
            y=700+i*100;c.line((110,y-14,970,y-14))
            for j,(x,w) in enumerate(((110,240),(370,270),(660,290))):
                c.text(row[j],(x,y,w,80),32,26,650 if j==0 else 400,"muted" if j==0 else "text","surface")
    elif typ=="drawdown":
        vals=v["equity"];lim=v["limit"];peaks=[];peak=vals[0]
        for a in vals:peak=max(peak,a);peaks.append(peak-lim)
        lo=min(vals+peaks);hi=max(vals+peaks);span=max(hi-lo,1)
        def points(seq):return [(120+int(i*820/(len(seq)-1)),875-int((a-lo)/span*180)) for i,a in enumerate(seq)]
        c.text("Kontowert und Trailing-Grenze",(110,620,850,55),37,30,750,"text","surface")
        for y in (695,755,815,875):c.line((120,y,940,y))
        for seq,color in ((vals,"accent"),(peaks,"accent2")):
            pts=points(seq);c.line(pts,color,6)
            for x,y in pts:d.ellipse((x-5,y-5,x+5,y+5),fill=p[color])
        c.text("Kontowert",(110,916,360,45),30,26,650,"accent","surface")
        c.text("Trailing-Grenze",(510,916,450,45),30,26,650,"accent2","surface")
        c.text(f"Beispiel: Abstand {euro(lim)} USD",(110,965,850,35),27,25,400,"muted","surface")
    else:
        for i,item in enumerate(v["items"]):
            y=625+i*120
            c.text(f"{i+1:02d}",(110,y,105,75),54,42,800,"accent","surface")
            c.text(item,(235,y,720,98),40,30,600,"text","surface")

def slide(d,s,i):
    c=Canvas(d["_palette"]);p=c.p
    c.text("KLING",(76,64,140,50),34,34,850)
    x=76+math.ceil(c.d.textlength("KLING",font(34,850)))
    c.text("TRADING",(x,64,245,50),34,34,850,"accent")
    c.text(f"{i:02d} / {len(d['slides']):02d}",(860,72,144,42),27,27,600,"muted")
    c.line((76,132,1004,132))
    cat=d["category"];label=LABELS[cat]
    if cat=="aktion":label="WERBUNG / "+label
    if d.get("fixture"):label="DEMO / "+label
    c.text(label,(76,170,928,50),29,25,800,"accent")
    c.text(s["headline"],(76,240,928,300),86,46,800)
    if s.get("visual"):
        visual(c,s["visual"])
        c.text(s["body"],(76,1040,928,130),38,30,450,"muted")
    elif cat=="fehler":
        c.card((76,590,1004,1035))
        c.text("ACHTUNG",(110,630,850,70),47,40,800,"accent","surface")
        c.text(s["body"],(110,730,850,260),52,34,500,"text","surface")
    elif cat=="news":
        c.card((76,590,1004,1035));c.text("WAS BEDEUTET DAS?",(110,630,850,70),42,32,800,"accent2","surface")
        c.text(s["body"],(110,730,850,260),52,34,500,"text","surface")
    elif cat=="aktion":
        c.card((76,590,1004,1035));c.text("KONDITIONEN PRÜFEN",(110,630,850,70),42,32,800,"accent","surface")
        c.text(s["body"],(110,730,850,260),52,34,500,"text","surface")
    elif cat=="vergleich":
        c.card((76,590,1004,1035));c.text("VERGLEICHSKRITERIUM",(110,630,850,70),42,32,800,"accent2","surface")
        c.text(s["body"],(110,730,850,260),52,34,500,"text","surface")
    elif cat=="reel":
        c.card((76,590,1004,1035));c.text("KURZ ERKLÄRT",(110,630,850,70),42,32,800,"accent","surface")
        c.text(s["body"],(110,730,850,260),52,34,500,"text","surface")
    else:
        c.card((76,590,1004,1035));c.text(s["body"],(110,650,850,335),60,36,500,"text","surface")
    c.line((76,1190,1004,1190))
    c.line((76,1190,76+round(928*i/len(d["slides"])),1190),"accent",6)
    c.text("KLING-TRADING.DE",(76,1220,510,48),30,28,750,"muted")
    c.text("WEITER  →" if i<len(d["slides"]) else "LINK IM PROFIL",(710,1220,294,48),29,26,750,"accent")
    return c

def render(d,p,out):
    valid(d);d={**d,"_palette":p};out.mkdir(parents=True,exist_ok=True)
    target=out/d["id"]
    if target.exists():raise FileExistsError(target)
    tmp=Path(tempfile.mkdtemp(dir=out,prefix=".draft-"))
    try:
        audits=[];media=[]
        for i,s in enumerate(d["slides"],1):
            c=slide(d,s,i);name=f"slide-{i:02d}.png";c.im.save(tmp/name)
            with Image.open(tmp/name) as check:
                check.verify()
            audits.append({"slide":i,"checks":c.audit});media.append(name)
        m={k:v for k,v in d.items() if k!="_palette"}
        m.update(media=media,dimensions=[W,H],font="Inter Variable",publication="blocked_pending_review",tracking_url=d["landingpage"]+"?"+urlencode({"utm_source":"instagram","utm_medium":"organic_social","utm_campaign":d["id"]}))
        (tmp/"manifest.json").write_text(json.dumps(m,ensure_ascii=False,indent=2))
        (tmp/"qa.json").write_text(json.dumps(audits,ensure_ascii=False,indent=2))
        tmp.rename(target)
    except Exception:shutil.rmtree(tmp,ignore_errors=True);raise
    return target

if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("content",type=Path);a.add_argument("--out",type=Path,default=ROOT/"output");args=a.parse_args()
    print(render(json.loads(args.content.read_text()),palette((ROOT.parent/"public/style.css").read_text()),args.out))
