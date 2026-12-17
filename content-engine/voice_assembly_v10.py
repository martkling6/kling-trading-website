"""V10: assemble arbitrary timed scenes and supplied speech. Draft-only.
The narration must be supplied by the caller; no synthesis or network calls.
"""
import argparse,json,math,subprocess
from pathlib import Path
from PIL import Image,ImageDraw
from voice_video_v9 import BASE,tx,rr,bar,WHITE,MUTED,MINT,AMBER,LINE,SUR,W,H,FPS,font
def check(plan,duration):
    if plan.get("status")!="draft" or plan.get("publication_enabled") is not False:
        raise ValueError("Only blocked internal drafts are accepted")
    scenes=plan["scenes"];cues=plan.get("cues",[])
    if not scenes or abs(scenes[0]["start"])>.001:raise ValueError("Timeline must begin at zero")
    starts=[s["start"] for s in scenes]
    if starts!=sorted(set(starts)) or starts[-1]>=duration:raise ValueError("Invalid scene ordering")
    last=0
    for a,b,t in cues:
        if not (0<=a<b<=duration+.001 and a>=last and t.strip()):raise ValueError("Invalid caption interval")
        last=b
    for scene in scenes:
        for k in ("headline","body","visual"):
            if k not in scene:raise ValueError("Incomplete scene")
        v=scene["visual"]
        if v["type"] not in ("number","ratio","checklist"):raise ValueError("Unknown visual type")
        if v["type"]=="ratio" and not 0<=v["part"]<=v["total"] or v["type"]=="ratio" and v["total"]<=0:raise ValueError("Invalid ratio")
    return plan
def wrapped(d,s,x,y,n,c,b=False,max_width=910):
    f=font(n,b);lines=[]
    for paragraph in s.split("\n"):
        line=""
        for word in paragraph.split():
            test=(line+" "+word).strip()
            if line and d.textlength(test,font=f)>max_width:lines.append(line);line=word
            else:line=test
        lines.append(line)
    for i,line in enumerate(lines):
        if d.textlength(line,font=f)>max_width:raise ValueError("Unbreakable text")
        tx(d,x,y+int(n*1.25)*i,line,n,c,b)
    return y+int(n*1.25)*len(lines)
def draw_scene(plan,t,duration):
    im=BASE.copy();d=ImageDraw.Draw(im)
    s=next(s for s in reversed(plan["scenes"]) if s["start"]<=t)
    y=wrapped(d,s["headline"],84,390,68,WHITE,True)
    y=wrapped(d,s["body"],84,y+32,38,MUTED)
    if y>790:raise ValueError("Scene copy exceeds safe area")
    rr(d,(84,820,996,1350),32,SUR,LINE)
    v=s["visual"]
    if v["type"]=="number":
        end=wrapped(d,v["label"],132,880,34,MUTED,True,810)
        end=wrapped(d,v["value"],132,end+65,95,MINT,True,810)
        if end>1300:raise ValueError("Number overflow")
    elif v["type"]=="ratio":
        wrapped(d,v["label"],132,880,35,MUTED,True,810)
        val=v["part"]/v["total"]
        tx(d,132,980,f"{val*100:.0f} %",100,AMBER,True)
        progress=max(0,min(1,(t-s["start"])/.8))
        bar(d,132,1160,816,50,val*progress,AMBER)
        wrapped(d,v.get("note",""),132,1240,31,WHITE,False,810)
    else:
        if len(v["items"])>4:raise ValueError("Too many items")
        for i,item in enumerate(v["items"]):
            yy=885+i*102
            rr(d,(130,yy,184,yy+54),12,LINE,MINT)
            d.line((142,yy+27,153,yy+39,174,yy+13),fill=MINT,width=5)
            if wrapped(d,item,210,yy+5,37,WHITE,True,730)>yy+95:raise ValueError("Checklist overflow")
    cap=next((t0 for a,b,t0 in plan.get("cues",[]) if a<=t<b),None)
    if cap:
        rr(d,(70,1430,1010,1588),26,SUR,LINE)
        if wrapped(d,cap,110,1460,39,WHITE,True,860)>1570:raise ValueError("Caption overflow")
    d.line((84,1790,996,1790),fill=LINE,width=5);d.line((84,1790,84+int(912*t/duration),1790),fill=MINT,width=5)
    return im
def run(plan,audio,out,preview=None):
    info=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-of","json",str(audio)]))
    stream=next(s for s in info["streams"] if s["codec_type"]=="audio")
    duration=float(stream["duration"]);check(plan,duration)
    # Verify safe layouts and all caption states before encoding.
    for t in sorted(set([0]+[s["start"] for s in plan["scenes"]]+[a for a,b,c in plan.get("cues",[])])):
        draw_scene(plan,t,duration)
    if preview:
        thumb=draw_scene(plan,plan["scenes"][min(1,len(plan["scenes"])-1)]["start"]+.3,duration)
        thumb.thumbnail((360,640));thumb.save(preview)
    cmd=["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",str(audio),"-map","0:v","-map","1:a","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-ar","48000","-ac","2","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-movflags","+faststart","-shortest",str(out)]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    try:
        for i in range(math.ceil(duration*FPS)):p.stdin.write(draw_scene(plan,i/FPS,duration).tobytes())
        p.stdin.close()
        if p.wait()!=0:raise RuntimeError("Encoder failed")
    except BaseException:
        p.kill();p.wait();raise
    subprocess.run(["ffmpeg","-v","error","-i",str(out),"-f","null","-"],check=True)
    data=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-of","json",str(out)]))
    v=next(s for s in data["streams"] if s["codec_type"]=="video");a=next(s for s in data["streams"] if s["codec_type"]=="audio")
    assert (v["width"],v["height"],v["codec_name"],a["codec_name"])==(1080,1920,"h264","aac")
    assert abs(float(v["duration"])-duration)<.10
    print(json.dumps({"duration":duration,"width":1080,"height":1920,"decode":"passed","publication_enabled":False}))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--plan",type=Path,required=True);p.add_argument("--audio",type=Path,required=True);p.add_argument("--out",type=Path,required=True);p.add_argument("--preview",type=Path)
    a=p.parse_args();run(json.loads(a.plan.read_text()),a.audio,a.out,a.preview)
