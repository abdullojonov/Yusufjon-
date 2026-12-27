#!/usr/bin/env python3
"""Render a built short (HTML) to MP4 frame by frame — for Claude Code / computers with Python.

Usage: python render.py short.html out.mp4 [--voice voice.mp3] [--fps 30]
Needs: pip install playwright && playwright install chromium ; ffmpeg in PATH.
With --voice the video is stretched to the voice length and the voice is muxed in.
"""
import argparse, base64, pathlib, subprocess, tempfile

ap = argparse.ArgumentParser()
ap.add_argument("html"); ap.add_argument("out")
ap.add_argument("--voice"); ap.add_argument("--fps", type=int, default=30)
a = ap.parse_args()

fit = 0.0
if a.voice:
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", a.voice], capture_output=True, text=True).stdout
    fit = float(dur.strip()) + 0.6

from playwright.sync_api import sync_playwright
url = pathlib.Path(a.html).resolve().as_uri() + f"?clean=1&fit={fit}"
with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(url)
    pg.wait_for_function("window.__ready === true", timeout=30000)
    total = pg.evaluate("window.__duration")
    n = int(total * a.fps)
    for i in range(n):
        data = pg.evaluate(f"(()=>{{window.__seek({i / a.fps}); return document.getElementById('stage').toDataURL('image/jpeg',0.92);}})()")
        pathlib.Path(tmp, f"{i:05d}.jpg").write_bytes(base64.b64decode(data.split(",", 1)[1]))
    b.close()
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(a.fps), "-i", f"{tmp}/%05d.jpg"]
    if a.voice:
        cmd += ["-i", a.voice, "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-shortest" if a.voice else "-an", a.out]
    subprocess.run([c for c in cmd if c], check=True)
print(a.out)
