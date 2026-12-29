# Where Did the Turks Come From? (видео)

1. Суратҳои `c3.jpg` ... `c9.jpg`-ро ба `photos/` гузоред. Онҳо дар репозиторий нестанд. Ба ҷои С1 (нишони сомона дошт) ва С2 (ҳайвон койот буд) расмҳои худкашида ҳастанд.
2. Ба `geo/` аз natural-earth-vector (`geojson/`): `ne_50m_land`, `ne_50m_lakes`, `ne_10m_rivers_lake_centerlines` бо охири `.json`; папкаи `geo/t/` созед.
3. Шрифт: `mkdir font && cd font && npm pack @fontsource/noto-sans-old-turkic && tar xzf *.tgz`.
4. `python3 tiles.py T; python3 tiles.py U; python3 relief.py T; python3 relief.py U`
5. `python3 photos.py; python3 assets.py; python3 audio.py; python3 build.py` (`build.py` функсияҳои умумиро аз `../tajiks/film.html` ва саҳнаҳоро аз `scenes.js` мегирад).
6. `node r.mjs s 3,9,15 3x1` (кадрҳои санҷишӣ) ё `node r.mjs v` (чор қисм `p0..p3.mp4`), баъд бо ffmpeg якҷоя кунед.

7. `node cover.mjs`: ду обложка, `cover_A.jpg` (расм) ва `cover_B.jpg` (бо сурати С3).

`align.py МАТН OVOZ.wav` (pocketsphinx, 16 кГц моно) вақти ҳар ибораро аз овоз мегирад.

Ҳарфҳои санг калимаҳои маълуми туркии қадиманд (Türk, Tengri, Kültigin, Bilge, Qaghan), ки такрор мешаванд. Ин матни аслии санг нест.

## Нусхаи дуюм: пурра кашидашуда, бе сурат

Саҳнаҳо дар `drawn.js`. Суратҳо лозим нестанд, танҳо харитаҳо, шрифт ва овоз.

`python3 assets.py; python3 audio.py drawn; python3 build.py drawn; FILM=film_drawn.html node r.mjs v` (қисмҳо: `dp0..dp3.mp4`, овоз: `mix_drawn.wav`).
