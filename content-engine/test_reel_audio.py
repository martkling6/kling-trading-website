import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from publisher_v5 import safe_media
from reel_audio import prepare_audio


class ReelTest(unittest.TestCase):
    def test_audio_gate(self):
        def ff(*args):
            subprocess.run(["ffmpeg","-v","error","-y",*args],check=True)
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, KT_ALBRECHT_DIR=tmp):
            folder=Path(tmp)
            video=folder/"reel.mp4"
            draft={"id":"example","hook":"Test","slides":[{"body":"Text"}]}
            ff("-f","lavfi","-i","color=size=1080x1920:rate=5:duration=4","-c:v","libx264",video)
            self.assertEqual(prepare_audio(folder,draft),"missing_narration")
            with self.assertRaises(ValueError):
                safe_media(folder,video.name)
            for audio in ("anullsrc=d=4","sine=duration=5","sine=duration=1"):
                ff("-f","lavfi","-i",audio,folder/"example.wav")
                with self.assertRaises(ValueError):
                    prepare_audio(folder,draft)
            ff("-f","lavfi","-i","sine=duration=3.6",folder/"example.wav")
            self.assertEqual(prepare_audio(folder,draft),"audio_checked_pending_review")
            safe_media(folder,video.name)
