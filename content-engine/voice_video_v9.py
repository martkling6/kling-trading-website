"""V9 vertical explainer, using a locally supplied approved voice track.
No speech synthesis, credentials, uploads or publication. Internal review only.
"""
import argparse, math, subprocess, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
BG="#08101d"; SUR="#101c2c"; LINE="#26394d"; WHITE="#f4f7fb"; MUTED="#a9bacb"; MINT="#57d8b0"; BLUE="#93c7ff"; AMBER="#f6bb78"
# Phrase boundaries from the original Albrecht synthesis response; no uniform word timing.
CUES=[
(.299,2.52,"Du hast 2.500 Dollar Gewinn"),
(2.56,4.14,"erzielt und darfst trotzdem"),
(4.181,5.931,"keine Auszahlung beantragen?"),
(6.229,8.083,"Das kann an der\nKonsistenzregel liegen."),
(8.231,10.663,"Bei einer angenommenen\nGrenze von 40 Prozent"),
(11.004,12.455,"darf dein bester Handelstag"),
(12.583,15.798,"höchstens 40 Prozent deines\nGesamtgewinns ausmachen."),
(16.026,17.776,"Mit dem kostenlosen\nKonsistenzrechner"),
(17.818,20.287,"auf Kling Trading kannst\ndu das überprüfen.")]
REG="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
from functools import lru_cache
@lru_cache(maxsize=40)
def font(n,b=False):
    return ImageFont.truetype(BOLD if b else REG,n)
def tx(d,x,y,s,n=42,c=WHITE,b=False,anchor="lt"):
    f=font(n,b)
    d.text((x,y),s,font=f,fill=c,anchor=anchor)
def rr(d,box,r=24,fill=SUR,outline=None,width=2):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def smooth(a):
    a=max(0,min(1,a));return a*a*(3-2*a)
def bar(d,x,y,w,h,share,color):
    rr(d,(x,y,x+w,y+h),h//2,LINE)
    if share>0: rr(d,(x,y,x+max(h,int(w*share)),y+h),h//2,color)
def base():
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
    for x in range(80,1001,92):d.line((x,300,x,1390),fill="#0b1625",width=1)
    for y in range(310,1391,92):d.line((80,y,1000,y),fill="#0b1625",width=1)
    tx(d,84,210,"KLING",36,WHITE,True)
    tx(d,84+int(d.textlength("KLING",font=font(36,True))),210,"TRADING",36,MINT,True)
    tx(d,84,270,"PROP TRADING  /  WISSEN",26,MUTED,True)
    d.line((84,326,996,326),fill=LINE,width=2)
    tx(d,84,1632,"kling-trading.de",28,MINT,True)
    tx(d,84,1680,"Beispiel · Regeln je Anbieter unterschiedlich.",24,MUTED)
    tx(d,84,1716,"Trading birgt Verlustrisiken.",24,MUTED)
    return im
BASE=base()
def frame(t,dur):
    im=BASE.copy();d=ImageDraw.Draw(im)
    if t<6.229:
        tx(d,84,400,"Gewinn ist nicht",65,WHITE,True)
        tx(d,84,482,"gleich Auszahlung.",65,WHITE,True)
        rr(d,(84,655,996,1190),32,SUR,LINE)
        tx(d,132,716,"BEISPIEL: GESAMTGEWINN",30,MUTED,True)
        tx(d,132,810,"2.500 $",130,MINT,True)
        d.line((132,1000,948,1000),fill=LINE,width=2)
        tx(d,132,1060,"Auszahlung möglich?",47,WHITE,True)
        rr(d,(845,1045,930,1130),42,LINE)
        tx(d,887,1087,"?",54,AMBER,True,"mm")
    elif t<8.231:
        tx(d,84,410,"Die Konsistenzregel",66,WHITE,True)
        rr(d,(84,620,996,1230),32,SUR,LINE)
        tx(d,132,688,"Bester Handelstag",46,WHITE,True)
        d.line((132,782,948,782),fill=MINT,width=5)
        tx(d,132,837,"Gesamtgewinn",46,WHITE,True)
        tx(d,132,1020,"= Anteil in Prozent",51,MINT,True)
        tx(d,132,1128,"Je nach Anbieter gelten andere Grenzen.",30,MUTED)
    elif t<16.026:
        tx(d,84,405,"Beispiel: 40 %-Grenze",61,WHITE,True)
        tx(d,84,500,"Wie viel zählt der beste Tag?",42,MUTED)
        rr(d,(84,650,996,1290),30,SUR,LINE)
        tx(d,132,708,"GESAMTGEWINN",30,MUTED,True)
        tx(d,948,708,"2.500 $",44,WHITE,True,"rt")
        bar(d,132,786,816,42,1,BLUE)
        tx(d,132,886,"BESTER TAG (BEISPIEL)",30,MUTED,True)
        tx(d,948,886,"1.200 $",44,WHITE,True,"rt")
        f=smooth((t-8.231)/1.0)*.48
        bar(d,132,964,816,52,f,AMBER)
        marker=132+int(816*.40)
        d.line((marker,940,marker,1040),fill=WHITE,width=4)
        tx(d,marker,1058,"40 %",30,WHITE,True,"mt")
        tx(d,132,1158,"48 %",70,AMBER,True)
        tx(d,948,1178,"Grenze überschritten",33,WHITE,True,"rt")
        tx(d,84,1330,"1.200 ÷ 2.500 = 0,48",35,MUTED)
    else:
        tx(d,84,410,"Selbst nachrechnen.",68,WHITE,True)
        tx(d,84,505,"Kostenlos auf Kling Trading.",39,MUTED)
        rr(d,(84,658,996,1260),32,SUR,LINE)
        tx(d,132,722,"KONSISTENZRECHNER",34,MINT,True)
        for i,(label,value) in enumerate([("Gesamtgewinn","2.500 $"),("Bester Handelstag","1.200 $"),("Beispielgrenze","40 %")]):
            y=802+i*102
            tx(d,132,y,label,36,MUTED)
            tx(d,948,y,value,39,WHITE,True,"rt")
            d.line((132,y+74,948,y+74),fill=LINE,width=2)
        tx(d,132,1130,"Ergebnis: 48 %",50,AMBER,True)
        tx(d,84,1330,"Kostenloser Rechner · Link im Profil",36,MINT,True)
    active=next((c for a,b,c in CUES if a<=t<b),None)
    if active:
        rr(d,(70,1430,1010,1588),26,"#101c2c",LINE)
        ls=active.split("\n"); yy=1509-(len(ls)-1)*27
        for i,s in enumerate(ls):
            tx(d,540,yy+i*54,s,39,WHITE,True,"mm")
    d.line((84,1790,996,1790),fill=LINE,width=5)
    d.line((84,1790,84+int(912*t/dur),1790),fill=MINT,width=5)
    return im
def main():
    a=argparse.ArgumentParser()
    a.add_argument("--audio",type=Path,required=True)
    a.add_argument("--out",type=Path,required=True)
    a.add_argument("--previews",type=Path)
    p=a.parse_args();p.out.parent.mkdir(parents=True,exist_ok=True)
    probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-of","json",str(p.audio)]))
    audio=next(s for s in probe["streams"] if s["codec_type"]=="audio")
    dur=float(audio["duration"])
    if abs(dur-20.487256)>.10:raise ValueError("This episode requires the original timed Albrecht take")
    if p.previews:
        p.previews.mkdir(parents=True,exist_ok=True)
        for i,t in enumerate([2.8,7.2,12.8,18.5]):
            f=frame(t,dur);f.thumbnail((360,640));f.save(p.previews/f"frame-{i}.png")
    cmd=["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",str(p.audio),"-map","0:v","-map","1:a","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-ar","48000","-ac","2","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-movflags","+faststart","-shortest",str(p.out)]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for i in range(math.ceil(dur*FPS)):proc.stdin.write(frame(i/FPS,dur).tobytes())
    proc.stdin.close()
    if proc.wait()!=0:raise RuntimeError("Encoder failed")
    subprocess.run(["ffmpeg","-v","error","-i",str(p.out),"-f","null","-"],check=True)
    print(subprocess.check_output(["ffprobe","-v","error","-show_entries","stream=codec_name,width,height,duration,r_frame_rate,sample_rate,channels","-of","json",str(p.out)],text=True))
if __name__=="__main__":main()
