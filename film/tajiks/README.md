# Where Did the Tajiks Come From? (видео)

1. Суратҳоро ба `photos/` гузоред (номҳо дар `photos.py`). Онҳо дар репозиторий нестанд.
2. Ба `geo/` аз natural-earth-vector (`geojson/`): `ne_50m_land`, `ne_50m_lakes`, `ne_10m_rivers_lake_centerlines` бо охири `.json`; папкаи `geo/t/` созед.
3. `python3 tiles.py A; python3 tiles.py B; python3 relief.py A; python3 relief.py B`
4. `python3 photos.py; python3 assets.py; python3 audio.py`
5. `node r.mjs s 3,9,15 3x1` (кадрҳои санҷишӣ) ё `node r.mjs v` (чор қисм `p0..p3.mp4`), баъд бо ffmpeg якҷоя кунед.

6. `node cover.mjs`: ду обложка, `cover_A.jpg` (расм) ва `cover_B.jpg` (бо сурати С1).

Манбаъҳо: овоз ElevenLabs (David); харита Natural Earth ва Terrain Tiles (AWS); парчам flag-icons (MIT); мусиқӣ аслӣ, дар `audio.py`.
