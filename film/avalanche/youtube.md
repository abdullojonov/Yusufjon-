# What It Feels Like to Be Buried in an Avalanche

**Title options**
1. What It Feels Like to Be Buried in an Avalanche
2. You Have 10 Minutes Under the Snow
3. What Happens to Your Body in an Avalanche?

**Description (paste into YouTube)**

You are upside down, under a meter of snow, and the clock is running. What happens to your body, why spitting to find "up" does not help, and the three habits that change the ending.

Education only. This is not avalanche training: take a course and check your local avalanche forecast.

Sources
- Survival by burial time (91% under 10 min, 76% at 15 min), companion rescue: Rauch et al., JAMA Network Open 2024, https://doi.org/10.1001/jamanetworkopen.2024.35253
- Causes of death (asphyxia about 75%): https://pmc.ncbi.nlm.nih.gov/articles/PMC2645441
- 90% of accidents triggered by the victim or their group, 80 mph, snow that sets like concrete, 60-70% air, the spit myth: Utah Avalanche Center, https://utahavalanchecenter.org/education/faq
- Ice mask and breathing your own CO2: https://pmc.ncbi.nlm.nih.gov/articles/PMC5732296/
- Air pocket and staying near the surface: https://www.nationalgeographic.com/environment/article/avalanche-safety-tips
- The February 2026 rescue at Stevens Pass, Washington: https://gearjunkie.com/winter/wifes-phone-saved-man-survived-avalanche

**Notes for the maker**
- "A quarter of a ton" on the body is an estimate made for this film: 0.7 m2 of body x 1 m of snow x about 400 kg/m3 = about 280 kg.
- The man in the true story is not named on purpose.
- Voice: Kokoro-82M (Apache-2.0), voice bm_george, computer-generated. Font: Caveat Brush (SIL OFL 1.1). Drawings, music and effects are made by the code in this folder.

**Rebuild** (needs g++, Python with numpy/scipy/Pillow, Node with Playwright, ffmpeg; WK is a work folder that holds the `plates` binary, `font.woff2`, `voice.wav` and `env.json`)

    g++ -O3 -march=native -ffast-math -fopenmp plates.cpp -o $WK/plates
    python voice.py <kokoro dir> $WK/voice.wav && python env.py $WK   # narration (say.py is the small Kokoro wrapper)
    python art.py 0 1                      # drawings
    node events.mjs && python audio.py $WK # sound cues, music and mix
    node render.mjs v 0 16 $WK/parts       # one slice of the picture (0..15), then join and mux with ffmpeg
