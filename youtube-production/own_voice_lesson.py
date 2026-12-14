"""Render a first lesson using four recorded takes. Standard library + FFmpeg; Manim runs separately."""
import argparse
from array import array
from fractions import Fraction
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import textwrap
import wave

TAKES = (
    ("01-opening", ("Can you find distance from a speed–time graph?", "Let’s use the area under the line.")),
    ("02-predict", ("The cyclist travels at three metres per second", "for four seconds. How far do they travel?")),
    ("03-explain", ("The area is a rectangle.", "Three metres per second times four seconds is twelve metres.")),
    ("04-practice", ("Now try two metres per second for five seconds.", "Use the area again to find the distance.")),
)
FPS, RATE = 30, 48000
SCENE = r'''
import json
import os
from manim import *

class OwnVoiceLesson(Scene):
    def construct(self):
        durations = json.loads(os.environ["LESSON_FRAMES"])
        self.camera.background_color = "#0E1B33"
        mint, gold = "#72F0CC", "#FFCF75"
        def txt(s, size=40, color=WHITE):
            return Text(s, font="DejaVu Sans", font_size=size, color=color)
        def body(title, subtitle, chapter):
            return VGroup(txt(chapter, 25, mint), txt(title, 58), txt(subtitle, 29)).arrange(DOWN, buff=.23)
        def hold(frames, animated=0):
            if frames > animated:
                self.wait((frames - animated) / 30)

        intro = body("From speed to distance", "Find distance using the area under a speed–time graph.", "PHYSICS  /  MOTION")
        intro[1].set_color(gold)
        self.play(FadeIn(intro, shift=.17*UP), run_time=.4)
        hold(durations[0], 12)

        ax = Axes(x_range=[0,5,1], y_range=[0,4,1], x_length=6, y_length=3.4,
                  axis_config={"include_tip": False, "color": "#A9BCE0"}).shift(.62*DOWN+2.15*LEFT)
        labels = VGroup(txt("Speed (m/s)", 28).next_to(ax, UP, buff=.20).align_to(ax, LEFT),
                        txt("Time (s)", 28).next_to(ax, DOWN, buff=.47).align_to(ax, RIGHT))
        ticks = VGroup(
            *[txt(str(x),23).next_to(ax.c2p(x,0),DOWN,buff=.09) for x in range(1,6)],
            *[txt(str(y),23).next_to(ax.c2p(0,y),LEFT,buff=.12) for y in range(5)]
        )
        line = Line(ax.c2p(0,3), ax.c2p(4,3), color=mint, stroke_width=8)
        edge = DashedLine(ax.c2p(4,0), ax.c2p(4,3), color="#88A6D5")
        area = Polygon(ax.c2p(0,0),ax.c2p(4,0),ax.c2p(4,3),ax.c2p(0,3),
                       color=mint, fill_opacity=.28, stroke_width=0).set_z_index(-1)
        def card(kicker, first, second, result=None):
            seq=[txt(kicker,25,mint),txt(first,35),txt(second,35)]
            if result: seq.append(txt(result,43,gold))
            group=VGroup(*seq).arrange(DOWN,buff=.28,aligned_edge=LEFT).move_to(3.4*RIGHT+.15*UP)
            return group
        pred = card("PREDICT", "Speed = 3 m/s", "Time = 4 s", "Distance = ?")
        self.play(FadeOut(intro), FadeIn(ax), FadeIn(labels), FadeIn(ticks), Create(line), FadeIn(edge), FadeIn(pred), run_time=.6)
        hold(durations[1], 18)

        answer = card("WORKED ANSWER", "Distance = area", "3 m/s × 4 s", "= 12 m")
        self.play(FadeIn(area), ReplacementTransform(pred, answer), run_time=.6)
        hold(durations[2],18)

        prompt=body("Try a new journey", "Use the area again: 2 m/s for 5 s.", "YOUR TURN")
        self.play(FadeOut(VGroup(ax,labels,ticks,line,edge,area,answer)), FadeIn(prompt), run_time=.6)
        hold(durations[3],18)
'''

def call(*args, cwd=None, env=None):
    subprocess.run(args, cwd=cwd, env=env, check=True)


def probe(path):
    return json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)]
    ))


def srt_time(seconds):
    ms = round(seconds * 1000)
    return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"


def build(root):
    root = Path(root).resolve()
    files = {}
    allowed = {".wav", ".m4a", ".mp3", ".ogg", ".webm", ".aac"}
    for stem, _ in TAKES:
        options = [p for p in root.iterdir() if p.is_file() and p.stem == stem and p.suffix.lower() in allowed]
        if len(options) != 1:
            raise SystemExit(f"Add exactly one original recording named {stem} (e.g. {stem}.m4a) and run again.")
        files[stem] = options[0]
    frames, cues, start = [], [], 0
    with wave.open(str(root / "joined-voice.wav"), "wb") as voice:
        voice.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        for i, (stem, captions) in enumerate(TAKES):
            path = files[stem]
            raw = root / f"decoded-{i}.wav"
            call("ffmpeg","-v","error","-xerror","-y","-i",str(path),"-map","0:a:0",
                 "-t","31","-ac","1","-ar",str(RATE),"-c:a","pcm_s16le",str(raw))
            with wave.open(str(raw), "rb") as take:
                n = take.getnframes()
                data = take.readframes(n)
            samples = array("h"); samples.frombytes(data)
            if not 1 <= n/RATE <= 30 or max(map(abs, samples), default=0) < 300:
                raise SystemExit(f"{stem}: record 1–30 seconds of audible speech and try again.")
            # Add four silent seconds after the prediction. Starting frames follow the actual takes.
            trail = 4 if i == 1 else (3 if i == 3 else .35)
            count = math.ceil((n/RATE + trail)*FPS)
            frames.append(count)
            voice.writeframes(data + bytes((count*(RATE//FPS) - n)*2))
            first_len = len(captions[0]) / sum(map(len,captions))
            split = start + (n/RATE)*first_len
            cues.extend([(start, split, captions[0]), (split, start+n/RATE, captions[1])])
            start += count/FPS
    # This second channel is a copy of the same original voice, not a second source.
    script = root / "voice_scene.py"
    script.write_text(SCENE, encoding="utf-8")
    env = dict(os.environ, LESSON_FRAMES=json.dumps(frames))
    cli = [sys.executable, "-m", "manim"] if os.environ.get("USE_INSTALLED_MANIM") == "1" else [
        sys.executable,"-m","uv","tool","run","--python","3.12","manim@0.22.1"]
    call(*cli,"-qh","--fps","30","--disable_caching","--media_dir","media",
         "voice_scene.py","OwnVoiceLesson",cwd=root,env=env)
    movie = root / "first-own-voice-lesson.mp4"
    silent = root / "media/videos/voice_scene/1080p30/OwnVoiceLesson.mp4"
    call("ffmpeg","-v","error","-xerror","-y","-i",str(silent),"-i",str(root/"joined-voice.wav"),
         "-map","0:v:0","-map","1:a:0","-map_metadata","-1","-c:v","copy","-c:a","aac",
         "-ac","2","-movflags","+faststart",str(movie))
    info = probe(movie)
    by_type = {s["codec_type"]:s for s in info["streams"]}
    v, a = by_type["video"], by_type["audio"]
    assert len(info["streams"]) == 2
    assert (v["width"],v["height"],Fraction(v["avg_frame_rate"])) == (1920,1080,30)
    assert a["codec_name"] == "aac" and a["channels"] == 2
    assert abs(float(v["duration"])-float(a["duration"])) <= .08, "Audio/video duration mismatch."
    assert abs(float(v["duration"])-sum(frames)/FPS) <= .08, "Scene timing mismatch."
    call("ffmpeg","-v","error","-xerror","-i",str(movie),"-f","null","-")
    captions = root / "first-own-voice-lesson-draft.srt"
    captions.write_text("\n\n".join(
        f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{textwrap.fill(s, 42)}"
        for i,(a,b,s) in enumerate(cues,1)
    )+"\n",encoding="utf-8")
    print(f"Rendered and decoded: 1920 × 1080, 30 fps, stereo AAC, {float(v['duration']):.2f} s.")
    print("Review your voice, scene timing, and draft captions before sharing.")
    return movie, captions


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Private lesson folder containing the four recordings.")
    build(parser.parse_args().folder)
