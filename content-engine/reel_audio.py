"""Draft only. KT_ALBRECHT_DIR supplies approved <draft-id>.wav files."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile


def streams(path):
    return json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)
    ]))["streams"]


def check_reel(path):
    info = streams(path)
    audio = [s for s in info if s["codec_type"] == "audio"]
    if len(audio) != 1:
        raise ValueError("Reel requires exactly one audio track")
    video = next(s for s in info if s["codec_type"] == "video")
    duration = float(video["duration"])
    if abs(float(audio[0]["duration"]) - duration) > .25:
        raise ValueError("Audio and video duration mismatch")
    log = subprocess.run([
        "ffmpeg", "-nostats", "-xerror", "-i", str(path), "-map", "0:a:0",
        "-af", "silencedetect=n=-42dB:d=0.5,volumedetect", "-f", "null", "-"
    ], check=True, capture_output=True, text=True).stderr
    level = re.search(r"mean_volume: (-?[\d.]+) dB", log)
    quiet = sum(float(x) for x in re.findall(r"silence_duration: ([\d.]+)", log))
    if not level or float(level[1]) < -35 or quiet > duration * .4:
        raise ValueError("Reel is silent, too quiet or mostly silence")


def prepare_audio(folder, draft):
    # Keep the draft filename required by the weekly Actions artifact verifier.
    video = folder / "reel.mp4"
    source = os.environ.get("KT_ALBRECHT_DIR")
    if not re.fullmatch(r"[\w-]+", draft["id"]):
        raise ValueError("Invalid narration id")
    name = draft["id"] + ".wav"
    script = [draft["hook"]] + [s["body"] for s in draft["slides"] if s.get("body")]
    (folder / "voiceover.txt").write_text("\n".join(script), encoding="utf-8")
    if not source or not (Path(source) / name).is_file():
        print("BLOCKED: silent preview only. Missing Albrecht narration", name)
        return "missing_narration"
    wav = Path(source) / name
    length = float(next(s for s in streams(video) if s["codec_type"] == "video")["duration"])
    voice = float(next(s for s in streams(wav) if s["codec_type"] == "audio")["duration"])
    if not .65 * length <= voice <= length:
        raise ValueError("Adjust narration length before assembly")
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        result = Path(tmp) / "review.mp4"
        subprocess.run([
            "ffmpeg", "-v", "error", "-i", str(video), "-i", str(wav),
            "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
            "-af", "loudnorm=I=-16:TP=-1.5:LRA=9,apad", "-ar", "48000",
            "-c:a", "aac", "-b:a", "160k", "-t", str(length),
            "-movflags", "+faststart", str(result)
        ], check=True)
        check_reel(result)
        result.replace(video)
    return "audio_checked_pending_review"
