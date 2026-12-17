"""Draft-only vertical tutorial and story assets, no publishing or account credentials."""
import argparse, json, hashlib, subprocess, tempfile, shutil
from pathlib import Path
from datetime import date
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
from design_v2 import palette, ROOT
W,H=1080,1920
def font(n,weight=400):
    f=ImageFont.truetype(str(ROOT/"fonts"/"InterVariable.ttf"),n)
    f.set_variation_by_axes([14,weight]);return f
def text(d,s,x,y,n,p,weight=400,color="text",width=900):
    f=font(n,weight)
    line="";lines=[]
    for word in s.split():
        trial=(line+" "+word).strip()
        if d.textlength(trial,font=f)>width:
            if not line:raise ValueError("Text too wide")
            lines.append(line);line=word
        else:line=trial
    if line:lines.append(line)
    for i,line in enumerate(lines):
        if d.textlength(line,font=f)>width:raise ValueError("Text overflow")
        d.text((x,y+i*int(n*1.3)),line,font=f,fill=p[color],anchor="lt")
    return y+int(n*1.3)*len(lines)
def frame(p,section,headline,sub):
    im=Image.new("RGB",(W,H),p["bg"]);d=ImageDraw.Draw(im)
    d.text((80,240),"KLING",font=font(42,850),fill=p["text"],anchor="lt")
    x=80+round(d.textlength("KLING",font=font(42,850)))
    d.text((x,240),"TRADING",font=font(42,850),fill=p["accent"],anchor="lt")
    d.line((80,310,1000,310),fill=p["line"],width=3)
    text(d,section,80,360,29,p,800,"accent")
    end=text(d,headline,80,430,72,p,800)
    end=text(d,sub,80,end+45,40,p,450,"muted")
    if end>870:raise ValueError("Headline too long")
    d.line((80,1650,1000,1650),fill=p["line"],width=3)
    text(d,"KLING-TRADING.DE",80,1690,30,p,700,"accent")
    text(d,"Trading birgt Verlustrisiken.",80,1740,28,p,400,"muted")
    return im,d
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def render_stories(plan,p,out):
    out.mkdir(parents=True,exist_ok=False)
    manifest=[]
    for draft in plan["drafts"]:
        first=draft["slides"][0]
        im,d=frame(p,"WISSEN & TOOLS",first["headline"],"Neu im Feed")
        d.rounded_rectangle((76,900,1004,1510),radius=36,fill=p["surface"],outline=p["line"],width=3)
        end=text(d,first["body"],112,975,48,p,500,"text",850)
        if end>1380:raise ValueError("Story body overflow")
        text(d,"Mehr erfahren: Link im Profil",112,1400,36,p,700,"accent",850)
        f=out/(draft["id"]+".png");im.save(f)
        with Image.open(f) as check:assert check.size==(W,H);check.verify()
        manifest.append({"id":draft["id"]+"-story","file":f.name,"sha256":sha(f),"source":draft["landingpage"],"status":"draft","draft":True,"autoPublish":False,"publication":"blocked_pending_review"})
    (out/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
def tutorial(source,p,out):
    out.mkdir(parents=True,exist_ok=False)
    # Copy exact version of the website's HTML and static resources, then run a local server.
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp);root=tmp/"site";shutil.copytree(source/"public",root)
        for f in (source/"src/legacy").glob("*.html"):shutil.copy2(f,root/f.name)
        server=subprocess.Popen(["python","-m","http.server","8765","--bind","127.0.0.1","--directory",str(root)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        try:
            with sync_playwright() as pw:
                browser=pw.chromium.launch(headless=True)
                page=browser.new_page(viewport={"width":900,"height":1200},device_scale_factor=1)
                page.route("**/*",lambda route:route.continue_() if route.request.url.startswith("http://127.0.0.1:8765/") else route.abort())
                import time
                for attempt in range(10):
                    try:page.goto("http://127.0.0.1:8765/prop-trading-konsistenzregel.html");break
                    except Exception:
                        if attempt==9:raise
                        time.sleep(.3)
                page.locator("#konsistenz-rechner").scroll_into_view_if_needed()
                total=page.locator("#cons-total");best=page.locator("#cons-best");limit=page.locator("#cons-limit")
                total.fill("2500");best.fill("1200");limit.select_option("40");limit.dispatch_event("input")
                result=page.locator("#cons-results")
                assert "48,0 %" in result.inner_text() and "500,00" in result.inner_text() and "überschritten" in result.inner_text(),result.inner_text()
                card=page.locator("#cons-total").locator("xpath=../../..")
                assert card.locator("#cons-results").count()==1
                card.screenshot(path=str(out/"calculator-example.png"),animations="disabled")
                total.fill("3000")
                assert "40,0 %" in result.inner_text() and "eingehalten" in result.inner_text(),result.inner_text()
                card.screenshot(path=str(out/"calculator-comparison.png"),animations="disabled")
                total.fill("0");assert "gültige Werte" in page.locator("#cons-error").inner_text()
                browser.close()
        finally:server.terminate();server.wait(timeout=10)
    scenes=[("KONSISTENZRECHNER","48 % statt 40 %","Beispiel: 2.500 $ Gesamtgewinn, 1.200 $ bester Tag.","calculator-example.png"),("MATHEMATISCHER VERGLEICH","40 % bei 3.000 $","Nur bei unverändertem bestem Tag. Keine Aufforderung weiterzuhandeln.","calculator-comparison.png")]
    for i,(tag,title,sub,fn) in enumerate(scenes):
        im,d=frame(p,tag,title,sub)
        screen=Image.open(out/fn).convert("RGB");screen.thumbnail((920,770))
        im.paste(screen,((W-screen.width)//2,840))
        im.save(out/f"scene-{i:02d}.png")
    with (out/"concat.txt").open("w") as f:
        for i in range(len(scenes)):f.write(f"file 'scene-{i:02d}.png'\\nduration 7\\n".replace("\\n","\n"))
        f.write("file 'scene-01.png'\n")
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",str(out/"concat.txt"),"-t","14","-vf","fps=30","-c:v","libx264","-pix_fmt","yuv420p","-movflags","+faststart",str(out/"tutorial.mp4")],check=True)
    (out/"manifest.json").write_text(json.dumps({"status":"draft","publication":"blocked_pending_review","source":"https://www.kling-trading.de/prop-trading-konsistenzregel.html","capture":"actual browser screenshots of local production checkout, not live page or continuous recording","tests":["48% / 500 USD","40% / met","invalid input"],"sha256":sha(out/"tutorial.mp4")},indent=2))
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--source",type=Path,required=True);a.add_argument("--plan",type=Path,required=True);a.add_argument("--out",type=Path,required=True);x=a.parse_args()
    p=palette((x.source/"public/style.css").read_text())
    render_stories(json.loads(x.plan.read_text()),p,x.out/"stories")
    tutorial(x.source,p,x.out/"tutorial")
