#!/usr/bin/env python3
"""Build the Medusa vs Golem short: tighten the voice, mix sound effects, write short.json and film.html.

Usage: python make.py <output folder>       (needs numpy, fonttools and ffmpeg)
Then:  python .claude/skills/savior-vs-nightmare/scripts/render.py <out>/film.html out.mp4 --voice <out>/mix.wav
"""
import json, pathlib, re, subprocess, sys
import numpy as np
import art

HERE = pathlib.Path(__file__).resolve().parent
SKILL = HERE.parents[1] / ".claude/skills/savior-vs-nightmare"
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SR = 44100

# ------------------------------------------------ phrases: start in voice.mp3, caption
P = [
    (0.00, "THIS WHEEL PICKS WHAT *HUNTS* YOU TONIGHT."), (3.40, "LEGENDARY. *MEDUSA.*"),
    (6.18, "THIS ONE PICKS WHO COMES TO *HELP*."), (8.99, "MYTHIC. *THE⠀GOLEM.*"),
    (11.34, "SNAKES, AGAINST *CLAY*."), (13.36, "SURVIVE *SIXTY SECONDS*, UNTIL SUNRISE."),
    (17.70, "YOU WAKE UP LOCKED INSIDE A *MUSEUM*."), (20.96, "SOMETHING *HISSES* IN THE DARK."),
    (23.70, "YOU RUN INTO THE HALL OF *STATUES*."), (26.95, "BUT EVERY STATUE LOOKS *TERRIFIED*."),
    (29.72, "THEY WERE *VISITORS*."), (32.62, "AND THEY LOOKED AT *HER*."),
    (35.08, "IN THE *MYTH*,"), (37.13, "ONE LOOK AT MEDUSA TURNS YOU TO *STONE*."),
    (40.89, "SO YOU STARE AT THE *FLOOR*."), (43.90, "AND YOU WATCH HER *SHADOW* SLIDE CLOSER."),
    (47.28, "YOU FALL DOWN THE *STAIRS*,"), (49.35, "INTO A CLAY *WORKSHOP*."), (52.10, "A GIANT OPENS HIS *GLOWING EYES*."),
    (55.00, "IN THE LEGEND OF *PRAGUE*,"), (57.01, "A RABBI SHAPED HIM FROM *RIVER CLAY*."),
    (60.50, "ONE *WORD* ON HIS FOREHEAD"), (63.22, "KEEPS HIM *ALIVE*."), (65.88, "*TRUTH.*"),
    (68.14, "MEDUSA LOOKS HIM STRAIGHT IN THE *EYES*."), (71.93, "*NOTHING* HAPPENS."),
    (73.88, "SHE TURNS *PEOPLE* TO STONE."), (77.10, "HE WAS NEVER A *PERSON*."),
    (79.23, "HE CARRIES YOU UP TO THE *ROOF*."), (81.77, "BUT ONE SNAKE *SCRATCHED* A LETTER OFF HIS FOREHEAD."),
    (86.45, "THE WORD NO LONGER SAYS *TRUTH*."), (89.75, "NOW IT SAYS *DEAD*."),
    (93.65, "HIS EYES GO *DARK*."), (96.93, "THREE SECONDS TO *SUNRISE*."), (99.96, "SHE WHISPERS YOUR *NAME*."),
    (103.50, "WOULD YOU *LOOK⠀UP*?"),
]
SCRATCH = 83.36  # the word "scratched"
SPLIT = {29: (SCRATCH, "BUT ONE *SNAKE*", "*SCRATCHED* A LETTER OFF HIS FOREHEAD.")}  # captions shown in two parts
# longest pause kept before a phrase (seconds); other pauses inside a phrase keep 0.30
GAP = {1: .30, 3: .34, 6: .6, 10: .5, 14: .6, 23: .75, 25: .7, 31: .7, 32: .8, 33: .7, 34: .5, 35: 1.0}


def sh(*cmd):
    return subprocess.run(cmd, check=True, capture_output=True)


def tighten():
    """Shorten the silences; return the audio and a map from old to new time."""
    raw = np.frombuffer(sh("ffmpeg", "-v", "error", "-i", str(HERE / "voice.mp3"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-").stdout, np.float32)
    log = sh("ffmpeg", "-hide_banner", "-i", str(HERE / "voice.mp3"), "-af", "silencedetect=noise=-38dB:d=0.28", "-f", "null", "-").stderr.decode()
    sil = list(zip(map(float, re.findall(r"silence_start: ([\d.]+)", log)), map(float, re.findall(r"silence_end: ([\d.]+)", log))))
    keep, pos = [], 0.0
    for a, b in sil:
        idx = next((i for i, (t, _) in enumerate(P) if abs(t - b) < .16), None)
        want = GAP.get(idx, .44) if idx is not None else .30
        if b - a > want:
            keep.append((pos, a + want * .6)); pos = b - want * .4
    keep.append((pos, len(raw) / SR))
    parts, marks, new, f = [], [], 0.0, int(.008 * SR)
    for a, b in keep:
        seg = raw[int(a * SR):int(b * SR)].copy()
        seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        marks.append((a, b, new)); parts.append(seg); new += len(seg) / SR

    def tmap(t):
        for a, b, n in marks:
            if t <= b:
                return n + max(0, t - a)
        return new
    return np.concatenate(parts), tmap


voice, T = tighten()
at = [T(t) for t, _ in P]
speech_end = len(voice) / SR
END = speech_end + 2.4
LEAD = .10

# ------------------------------------------------ scenes: phrases covered + picture
S = lambda first, last, **k: dict(first=first, last=last, **k)
SCENES = [
    S(0, 1, type="reel", which="nightmare"),
    S(2, 3, type="reel", which="savior"),
    S(4, 4, type="versus"),
    S(5, 5, type="title", text="1:00", sub="UNTIL SUNRISE", bg="lobby", fx=["dust"]),
    S(6, 7, type="scene", bg="lobby", pan="right", fx=["dust", "vignette"], count=(58, 51), actors=[
        dict(who="hero_scared", x=.48, y=.79, h=.24, enter="up"),
        dict(who="eyes", x=.80, y=.60, h=.30, enter="fade", at=7, inDur=.5, bob=False)]),
    S(8, 9, type="scene", bg="statues", pan="left", fx=["fog"], count=(50, 44), actors=[
        dict(who="statue2", x=.84, y=.82, h=.36, enter="none", bob=False, flip=True),
        dict(who="hero", x=.36, y=.80, h=.23, enter="left", move=[.12, -.015]),
        dict(who="statue1", x=.13, y=.89, h=.46, enter="none", bob=False)]),
    S(10, 11, type="scene", bg="statues", zoom=.16, fx=["flicker", "vignette"], count=(43, 39), actors=[
        dict(who="statue2", x=.83, y=.90, h=.60, enter="none", bob=False, flip=True),
        dict(who="statue1", x=.38, y=.98, h=.84, enter="none", bob=False)]),
    S(12, 13, type="intro", who="nightmare", fx=["embers"], h=1240),
    S(14, 15, type="scene", bg="statues", pan="up", count=(34, 28), actors=[
        dict(who="shadow", x=.63, y=.775, h=.56, enter="right", at=15, inDur=2.6, bob=False),
        dict(who="hero_down", x=.24, y=.78, h=.30, enter="fade")]),
    S(16, 18, type="scene", bg="workshop", shake=.18, fx=["embers"], count=(27, 21), actors=[
        dict(who="golem_dark", x=.62, y=.78, h=.54, enter="none", bob=False),
        dict(who="savior", x=.62, y=.78, h=.54, enter="fade", at=18, late=.55, inDur=.5, bob=False),
        dict(who="hero_scared", x=.22, y=.80, h=.23, enter="left")]),
    S(19, 20, type="intro", who="savior", fx=["embers"], h=1240),
    S(21, 23, type="scene", bg="workshop", zoom=.10, dark=0, fx=["embers", "vignette"], count=(19, 16), actors=[
        dict(who="savior", x=.5, y=1.667, h=1.5, enter="none", bob=False)]),
    S(24, 27, type="scene", bg="workshop", flash=True, fx=["embers"], count=(15, 10), actors=[
        dict(who="nightmare", x=.25, y=.77, h=.42, enter="left", bob=False),
        dict(who="savior", x=.72, y=.77, h=.50, enter="right", inDur=.5, bob=False),
        dict(who="gaze", x=.4907, y=.6635, h=.5, enter="fade", inDur=.3, at=24, late=.7, until=25, bob=False)]),
    S(28, 28, type="scene", bg="roof", pan="up", fx=["dust"], count=(9, 8), actors=[
        dict(who="savior", x=.5, y=.78, h=.55, enter="up", bob=False),
        dict(who="hero", x=.31, y=.40, h=.17, enter="up", bob=False)]),
    S(29, 29, type="scene", bg="sky", zoom=.06, fx=["vignette"], count=(7, 6), actors=[
        dict(who="savior", x=.5, y=1.667, h=1.5, enter="none", bob=False),
        dict(who="golem_two", x=.5, y=1.667, h=1.5, enter="fade", inDur=.15, old=SCRATCH, bob=False)]),
    S(30, 31, type="scene", bg="sky", zoom=.10, fx=["vignette", "red"], count=(5, 4), actors=[
        dict(who="golem_two", x=.5, y=2.731, h=2.6, enter="none", bob=False)]),
    S(32, 32, type="scene", bg="dawn", pan="down", fx=["dust"], count=(4, 4), actors=[
        dict(who="golem_two", x=.60, y=.78, h=.54, enter="none", bob=False),
        dict(who="golem_off", x=.60, y=.78, h=.54, enter="fade", at=32, late=.45, inDur=.6, bob=False),
        dict(who="hero_scared", x=.21, y=.79, h=.22, enter="none")]),
    S(33, 34, type="scene", bg="dawn", zoom=.14, fx=["fog", "vignette"], count=(3, 1), actors=[
        dict(who="golem_off", x=.86, y=.76, h=.44, enter="none", bob=False),
        dict(who="nightmare", x=.30, y=.80, h=.52, enter="fade", at=34, inDur=.9),
        dict(who="hero_down", x=.58, y=.83, h=.30, enter="none", bob=False)]),
    S(35, 35, type="end", bg="sunrise", fx=["dust"], cta="WHO SHOULD I SPIN NEXT?"),
]
starts = [0.0 if i == 0 else at[s["first"]] - LEAD for i, s in enumerate(SCENES)] + [END + .6]
scenes = []
for s, a, b in zip(SCENES, starts, starts[1:]):
    s = dict(s); first, last = s.pop("first"), s.pop("last")
    s["dur"] = round(b - a, 4)
    s["caption"] = [P[i][1] for i in range(first, last + 1)]
    s["capT"] = [round(max(0, at[i] - a - .04), 3) for i in range(first, last + 1)]
    s["capT"][0] = 0
    for i in SPLIT:
        if first <= i <= last:
            t, one, two = SPLIT[i]; j = i - first
            s["caption"][j:j+1] = [one, two]; s["capT"].insert(j + 1, round(T(t) - a - .04, 3))
    if s["type"] == "reel":
        s["spinEnd"] = round((at[last] - a) / (b - a), 4)
    if "count" in s:
        s["timer"], s["timerFrom"], s["timerTo"] = "0:00", *s.pop("count")
    acts = []
    for x in s.get("actors", []):
        x = dict(x); late = x.pop("late", 0)
        if "at" in x: x["delay"] = round(at[x.pop("at")] - a + late, 3)
        if "old" in x: x["delay"] = round(T(x.pop("old")) - a, 3)
        if "until" in x: x["until"] = round(at[x["until"]] - a, 3)
        acts.append(x)
    if acts: s["actors"] = acts
    scenes.append(s)

art.load_letters("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
dark = art.silhouette(art.golem("off"), "#150a05")
short = {
    "title": "Medusa vs Golem - 60 Seconds",
    "nightmare": {"name": "MEDUSA", "rarity": "LEGENDARY", "tag": "THE GORGON", "color": "#3fbf86", "svg": art.medusa()},
    "savior": {"name": "GOLEM", "rarity": "MYTHIC", "tag": "THE CLAY GUARDIAN", "color": "#ff9a3c", "svg": art.golem()},
    "decoys": [{"name": n, "rarity": r, "svg": v} for n, r, v in art.DECOYS],
    "extras": [{"id": k, "name": k.upper(), "svg": v} for k, v in {
        "hero_down": art.hero("down"), "hero_scared": art.hero("scared"), "statue1": art.statue_hands(), "statue2": art.statue_shield(),
        "shadow": art.floor_shadow(), "eyes": art.eyes_dark(), "gaze": art.gaze(), "golem_two": art.golem("two"),
        "golem_off": art.golem("off"), "golem_dark": dark}.items()],
    "backgrounds": art.BACKGROUNDS(),
    "scenes": scenes,
}
(OUT / "short.json").write_text(json.dumps(short, ensure_ascii=False, indent=1), encoding="utf-8")
sh(sys.executable, str(SKILL / "scripts/build.py"), str(OUT / "short.json"), str(OUT / "film.html"))

# ------------------------------------------------ engine tweaks for this film only: exact caption times, live countdown
html = (OUT / "film.html").read_text(encoding="utf-8")
def swap(old, new):
    global html
    assert html.count(old) == 1, (html.count(old), old)
    html = html.replace(old, new)
swap("const seg=s.len/caps.length, i=Math.min(caps.length-1,Math.floor(lt/seg));",
     "const ct=s.capT.map(v=>v*SCALE); let i=0; while(i+1<ct.length&&lt>=ct[i+1]) i++; const seg=1.6;")
swap("caption(caps[i], (lt-i*seg)/seg,", "caption(caps[i], (lt-ct[i])/seg,")
swap("spinEnd=.62;", "spinEnd=s.spinEnd||.62;")
swap("if(s.timer) pill(s.timer,W/2,250,'#d63a2f','#fff',40);",
     "if(s.timer){ const v=Math.ceil(s.timerFrom+(s.timerTo-s.timerFrom)*(lt/s.len)-.001); pill('0:'+String(v).padStart(2,'0'),W/2,250,'#d63a2f','#fff',64); }")
swap("if(lt<(a.delay||0)) continue;", "if(lt<(a.delay||0)||(a.until&&lt>a.until)) continue;")
(OUT / "film.html").write_text(html, encoding="utf-8")

# ------------------------------------------------ sound effects (synthesised)
N = int(END * SR); fx = np.zeros((N, 2), np.float32); rng = np.random.default_rng(7)
tt = lambda d: np.arange(int(d * SR)) / SR
def put(sig, t, g=1.0, pan=0.0):
    i = int(t * SR)
    if i < 0 or i >= N: return
    n = min(len(sig), N - i)
    fx[i:i+n, 0] += sig[:n] * g * (1 - max(0, pan)); fx[i:i+n, 1] += sig[:n] * g * (1 + min(0, pan))
def band(x, lo, hi):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); F[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(F, len(x))
noise = lambda d, lo, hi: (lambda x: x / (np.abs(x).max() + 1e-9))(band(rng.standard_normal(int(d * SR)), lo, hi))
def tick(f=2100): t = tt(.035); return np.sin(2*np.pi*f*t) * np.exp(-t*190)
def boom(f0=130, f1=38, d=1.1):
    t = tt(d); f = f1 + (f0 - f1) * np.exp(-t * 9); return np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t*4.2) + .25 * noise(d, 60, 900) * np.exp(-t*16)
def chime(base):
    t = tt(1.6); return sum(np.sin(2*np.pi*base*m*t) * np.exp(-t*(2.6+m)) / m for m in (1, 1.5, 2, 3)) * .5
def hiss(d): t = tt(d); return noise(d, 3800, 11000) * np.sin(np.pi * t / d) ** 1.4 * (.75 + .25 * np.sin(2*np.pi*23*t))
def heart(): t = tt(.5); b = lambda s: np.where(t >= s, np.sin(2*np.pi*52*(t-s)) * np.exp(-np.maximum(t-s, 0)*20), 0); return b(0) + .7 * b(.2)

t = np.arange(N) / SR
drone = (np.sin(2*np.pi*55*t) + .8*np.sin(2*np.pi*55.35*t) + .45*np.sin(2*np.pi*82.6*t) + .25*np.sin(2*np.pi*110.5*t)) * (.7 + .3*np.sin(2*np.pi*.07*t))
drone *= np.clip(t / 1.5, 0, 1) * np.clip((END - t) / 1.8, 0, 1)
fx += (drone * .034)[:, None]
wind = noise(END, 200, 700) * (.5 + .5*np.sin(2*np.pi*.11*t + 1)); wind = wind[:N] if len(wind) >= N else np.pad(wind, (0, N-len(wind)))
fx += (wind * .02 * np.clip((END - t) / 1.8, 0, 1))[:, None]

ease = lambda v: 4*v**3 if v < .5 else 1 - (-2*v + 2)**3 / 2
for k in (0, 1):
    a, d = starts[k], (starts[k+1] - starts[k]) * scenes[k]["spinEnd"]; prev = 0
    for q in np.arange(0, d, .004):
        c = int(ease(q / d) * 18 + .5)
        if c != prev: put(tick(), a + q, .20); prev = c
    put(boom(), a + d, .50); put(chime(233 if k == 0 else 349), a + d, .16)
put(noise(.35, 500, 6000) * np.linspace(0, 1, int(.35*SR))**2, starts[2] - .30, .16); put(boom(170, 34, 1.4), starts[2] + .05, .75)
put(boom(90, 45, 1.2), starts[3] + .05, .5)
clock_a, clock_b = starts[4], starts[17]
for i, q in enumerate(np.arange(clock_a, clock_b, 1.0)): put(tick(1500 if i % 2 else 1150), q, .085, .3 if i % 2 else -.3)
put(hiss(1.5), at[7] + .1, .13, .5); put(hiss(1.3), at[13] + .6, .07); put(hiss(2.0), at[15] + .5, .11, .5)
for i, q in enumerate((0, .22, .40, .62)): put(boom(110 - 10*i, 50, .4), at[16] + .15 + q, .34, (-1)**i * .3)
put(noise(1.8, 30, 140) * np.sin(np.pi*tt(1.8)/1.8), at[18] + .3, .34); put(chime(147), at[18] + .55, .14)
put(chime(294), at[23], .18)
d = max(.4, at[25] - at[24] - .65); q = tt(d); put(np.sin(2*np.pi*np.cumsum(500 + 900*q/d)/SR) * (.6 + .4*np.sin(2*np.pi*31*q)) * (q/d), at[24] + .65, .055)
put(boom(80, 40, .7), at[25] + .02, .35)
for i in range(3): put(boom(95, 42, .5), at[28] + .1 + i*.45, .30)
for i in range(3): put(noise(.14, 1800, 7000) * np.linspace(1, .1, int(.14*SR)), T(SCRATCH) + i*.13, .20, .2)
put(boom(120, 30, 1.6), at[31] + .05, .5)
q = tt(1.7); put(np.sin(2*np.pi*np.cumsum(210*np.exp(-q*1.5) + 32)/SR) * np.exp(-q*1.3), at[32] + .4, .26)
b = at[33] - .1
while b < at[35] - .2: put(heart(), b, .50); b += .78
put(hiss(1.4), at[34] + .1, .08, -.4)
q = tt(END - at[35] + .2); pad = sum(np.sin(2*np.pi*f*q) for f in (110, 164.8, 220, 261.6, 329.6)) * np.clip(q/1.0, 0, 1) * np.clip((q[-1]-q)/1.4, 0, 1)
put(pad, at[35] - .2, .030); put(boom(100, 36, 1.5), speech_end + .1, .4)

v = np.zeros(N, np.float32); v[:len(voice)] = voice[:N]
mix = v[:, None] + fx * .6
(OUT / "mix.f32").write_bytes(mix.astype(np.float32).tobytes())
sh("ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", str(OUT / "mix.f32"), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), str(OUT / "mix.wav"))
(OUT / "mix.f32").unlink()
rms = lambda x: 20*np.log10(np.sqrt(np.mean(x**2)) + 1e-9)
print(f"speech {speech_end:.1f}s  film {END:.1f}s  voice {rms(voice):.1f} dB  fx {rms(fx * .6):.1f} dB")
for s, a in zip(scenes, starts): print(f"{a:6.2f} {s['dur']:5.2f} {s['type']:7} {s.get('bg','')}")
