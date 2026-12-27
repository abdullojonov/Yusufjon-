"""SVG art for the Medusa vs Golem short: characters (400x600) and backgrounds (1080x1920)."""
import re
import random

SHADOW = "<ellipse cx='200' cy='588' rx='{rx}' ry='12' fill='#000' opacity='.3'/>"

# Hebrew letters of "emet" (truth), outlines taken from DejaVu Sans Bold.
# Without the first letter (alef) the word becomes "met" (dead).
LETTERS = {}


def load_letters(font_path):
    from fontTools.ttLib import TTFont
    from fontTools.pens.svgPathPen import SVGPathPen
    font = TTFont(font_path)
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    for key, code in (("alef", 0x5D0), ("mem", 0x5DE), ("tav", 0x5EA)):
        pen = SVGPathPen(glyphs, ntos=lambda v: str(int(round(v))))
        glyphs[cmap[code]].draw(pen)
        LETTERS[key] = (pen.getCommands(), glyphs[cmap[code]].width)


def word(cx, base, size, color, alef=True, opacity=1):
    """The word on the forehead; Hebrew runs right to left, so alef sits on the right."""
    k = size / 2048
    order = ["tav", "mem", "alef"]
    total = sum(LETTERS[n][1] for n in order) * k
    x, out = cx - total / 2, []
    for name in order:
        path, width = LETTERS[name]
        if name != "alef" or alef:
            out.append(f"<path d='{path}' transform='translate({x:.1f} {base}) scale({k:.5f} {-k:.5f})' fill='{color}'/>")
        else:
            out.append(f"<g stroke='#3b2115' stroke-width='3.5' stroke-linecap='round'>"
                       f"<path d='M{x+1:.0f} {base-24} L{x+width*k-2:.0f} {base+1}'/>"
                       f"<path d='M{x+8:.0f} {base-27} L{x+width*k+3:.0f} {base-6}'/>"
                       f"<path d='M{x-2:.0f} {base-15} L{x+width*k-9:.0f} {base+4}'/></g>")
        x += width * k
    return f"<g opacity='{opacity}'>" + "".join(out) + "</g>"


def medusa():
    snakes = [
        ("M168 128 Q110 120 92 160 Q78 196 46 186", "#2f8f66", 46, 186),
        ("M160 142 Q112 160 112 204 Q112 240 82 250", "#257352", 82, 250),
        ("M172 116 Q120 84 94 104 Q66 124 44 100", "#257352", 44, 100),
        ("M182 108 Q150 60 112 66 Q84 68 78 38", "#2f8f66", 78, 38),
        ("M200 104 Q176 58 196 40 Q212 22 190 10", "#257352", 190, 12),
        ("M218 108 Q250 60 288 66 Q316 68 322 38", "#2f8f66", 322, 38),
        ("M228 116 Q280 84 306 104 Q334 124 356 100", "#257352", 356, 100),
        ("M232 128 Q290 120 308 160 Q322 196 354 186", "#2f8f66", 354, 186),
        ("M240 142 Q288 160 288 204 Q288 240 318 250", "#257352", 318, 250),
    ]
    hair = ""
    for d, col, hx, hy in snakes:
        hair += f"<path d='{d}' stroke='{col}' stroke-width='19' fill='none' stroke-linecap='round'/>"
        hair += f"<ellipse cx='{hx}' cy='{hy}' rx='15' ry='12' fill='{col}'/><circle cx='{hx-5}' cy='{hy-3}' r='3.4' fill='#ff4b3a'/><circle cx='{hx+5}' cy='{hy-3}' r='3.4' fill='#ff4b3a'/>"
    return (
        SHADOW.format(rx=140)
        + "<path d='M200 390 Q300 440 262 498 Q220 540 130 520 Q70 530 96 562 Q140 580 290 566' stroke='#236b4d' stroke-width='58' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
        + "<path d='M200 390 Q300 440 262 498 Q220 540 130 520 Q70 530 96 562 Q140 580 290 566' stroke='#3fa37a' stroke-width='22' fill='none' stroke-linecap='round' stroke-dasharray='6 24'/>"
        + "<path d='M290 566 Q356 560 352 508' stroke='#236b4d' stroke-width='30' fill='none' stroke-linecap='round'/><path d='M352 508 Q350 480 366 462' stroke='#236b4d' stroke-width='14' fill='none' stroke-linecap='round'/>"
        + "<path d='M152 262 Q104 312 118 372 L92 412' stroke='#58b08a' stroke-width='25' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
        + "<path d='M248 262 Q300 300 322 262 L336 214' stroke='#58b08a' stroke-width='25' fill='none' stroke-linecap='round' stroke-linejoin='round' transform='translate(0 58)'/>"
        + "<g stroke='#e9f2d8' stroke-width='6' stroke-linecap='round'><path d='M84 416 L70 440'/><path d='M94 420 L88 446'/><path d='M104 416 L108 440'/><path d='M328 262 L318 240'/><path d='M338 260 L340 234'/><path d='M347 264 L360 244'/></g>"
        + "<path d='M146 254 Q200 232 254 254 L270 418 Q200 446 130 418 Z' fill='#efe6d2'/><path d='M172 246 L236 430 L262 422 L200 240 Z' fill='#d8ccb2'/>"
        + "<rect x='134' y='348' width='132' height='22' rx='8' fill='#e3a62c'/><circle cx='200' cy='359' r='16' fill='#f6cf5c'/><circle cx='200' cy='359' r='7' fill='#a3271f'/>"
        + "<rect x='182' y='212' width='36' height='42' rx='10' fill='#4c9f7b'/><path d='M160 250 Q200 276 240 250' stroke='#e3a62c' stroke-width='10' fill='none'/>"
        + hair
        + "<path d='M146 150 Q148 96 200 96 Q252 96 254 150 Q252 206 200 232 Q148 206 146 150 Z' fill='#66bd95'/>"
        + "<path d='M146 150 Q148 96 200 96 Q252 96 254 150 Q230 118 200 122 Q170 118 146 150 Z' fill='#2b7f5b'/>"
        + "<ellipse cx='176' cy='160' rx='19' ry='16' fill='#fff36b'/><ellipse cx='224' cy='160' rx='19' ry='16' fill='#fff36b'/><ellipse cx='177' cy='160' rx='4.5' ry='13' fill='#20110a'/><ellipse cx='223' cy='160' rx='4.5' ry='13' fill='#20110a'/>"
        + "<path d='M152 138 L194 152' stroke='#17482f' stroke-width='9' stroke-linecap='round'/><path d='M248 138 L206 152' stroke='#17482f' stroke-width='9' stroke-linecap='round'/>"
        + "<path d='M178 198 Q200 188 222 198 Q200 216 178 198 Z' fill='#5a1420'/><path d='M186 195 L190 207 L194 194 Z' fill='#fff'/><path d='M206 194 L210 207 L214 195 Z' fill='#fff'/>"
    )


def golem(state="full"):
    """state: full (word complete), two (alef scratched off), off (eyes dark)."""
    eye = {"full": "#ffb52e", "two": "#e08a24", "off": "#2a170e"}[state]
    core = {"full": "#fff3c4", "two": "#ffd58a", "off": "#2a170e"}[state]
    glow = {"full": ".32", "two": ".16", "off": "0"}[state]
    letters = {"full": word(200, 87, 46, "#ffd75a"),
               "two": word(200, 87, 46, "#ff9a3c", alef=False),
               "off": word(200, 87, 46, "#4a2a18", alef=False)}[state]
    clay, dark, light = ("#9a6240", "#6b3f28", "#b97d55") if state != "off" else ("#7d6353", "#57443a", "#957a69")
    return (
        SHADOW.format(rx=150)
        + f"<rect x='104' y='430' width='82' height='152' rx='26' fill='{dark}'/><rect x='214' y='430' width='82' height='152' rx='26' fill='{dark}'/>"
        + f"<rect x='94' y='546' width='98' height='40' rx='16' fill='{clay}'/><rect x='208' y='546' width='98' height='40' rx='16' fill='{clay}'/>"
        + f"<path d='M84 214 Q22 270 40 392' stroke='{dark}' stroke-width='66' fill='none' stroke-linecap='round'/><path d='M316 214 Q378 270 360 392' stroke='{dark}' stroke-width='66' fill='none' stroke-linecap='round'/>"
        + f"<circle cx='44' cy='424' r='42' fill='{clay}'/><circle cx='356' cy='424' r='42' fill='{clay}'/>"
        + f"<g stroke='{dark}' stroke-width='7' stroke-linecap='round'><path d='M28 440 L28 460'/><path d='M46 444 L46 464'/><path d='M354 444 L354 464'/><path d='M372 440 L372 460'/></g>"
        + f"<path d='M70 210 Q84 160 200 160 Q316 160 330 210 L304 448 Q200 482 96 448 Z' fill='{clay}'/>"
        + f"<path d='M104 208 Q140 182 196 186 L190 262 Q140 270 112 252 Z' fill='{light}'/><path d='M296 208 Q260 182 204 186 L210 262 Q260 270 288 252 Z' fill='{light}'/>"
        + f"<g stroke='{dark}' stroke-width='6' fill='none' stroke-linecap='round'><path d='M200 270 L188 312 L208 346 L194 392'/><path d='M188 312 L150 330'/><path d='M208 346 L252 362 L262 396'/><path d='M96 300 L124 318 L118 350'/></g>"
        + f"<path d='M106 400 Q200 432 294 400' stroke='{dark}' stroke-width='12' fill='none'/>"
        + f"<ellipse cx='82' cy='204' rx='48' ry='42' fill='{light}'/><ellipse cx='318' cy='204' rx='48' ry='42' fill='{light}'/>"
        + f"<path d='M128 58 Q132 24 200 22 Q268 24 272 58 L276 138 Q262 180 200 182 Q138 180 124 138 Z' fill='{clay}'/>"
        + f"<path d='M134 60 Q140 34 200 32 Q260 34 266 60 L266 96 L134 96 Z' fill='{light}'/>"
        + f"<path d='M126 98 Q200 84 274 98 L274 110 Q200 98 126 110 Z' fill='{dark}'/>"
        + f"<ellipse cx='200' cy='72' rx='72' ry='30' fill='#ffcf4a' opacity='{glow}'/>"
        + letters
        + f"<rect x='146' y='112' width='42' height='22' rx='9' fill='#2a170e'/><rect x='212' y='112' width='42' height='22' rx='9' fill='#2a170e'/>"
        + f"<rect x='151' y='115' width='32' height='16' rx='7' fill='{eye}'/><rect x='217' y='115' width='32' height='16' rx='7' fill='{eye}'/><rect x='160' y='119' width='14' height='8' rx='4' fill='{core}'/><rect x='226' y='119' width='14' height='8' rx='4' fill='{core}'/>"
        + f"<path d='M168 156 L232 156' stroke='{dark}' stroke-width='9' stroke-linecap='round'/>"
    )


def silhouette(svg, color="#000"):
    svg = re.sub(r"(fill|stroke)='#[0-9a-fA-F]{3,6}'", lambda m: f"{m.group(1)}='{color}'", svg)
    return re.sub(r" opacity='[^']*'", "", svg)


def floor_shadow():
    body = medusa().split("/>", 1)[1]
    return f"<g transform='translate(92 226) skewX(-20) scale(.8 .63)' opacity='.8'>{silhouette(body, '#020a07')}</g>"


def hero(look="down", stone=False):
    robe, robe2, skin, hood, shoe = ("#2c8a8a", "#1f6b6b", "#d9dde3", "#c3c8d0", "#22303f")
    eyes = {
        "down": "<ellipse cx='165' cy='240' rx='22' ry='24' fill='#fff'/><ellipse cx='235' cy='240' rx='22' ry='24' fill='#fff'/><circle cx='165' cy='254' r='10' fill='#1d2430'/><circle cx='235' cy='254' r='10' fill='#1d2430'/><path d='M141 230 Q165 212 189 230 L189 236 Q165 224 141 236 Z M211 230 Q235 212 259 230 L259 236 Q235 224 211 236 Z' fill='#aab1bc'/><path d='M182 297 Q200 288 218 297' stroke='#5b6573' stroke-width='7' fill='none' stroke-linecap='round'/>",
        "scared": "<ellipse cx='163' cy='232' rx='27' ry='33' fill='#fff'/><ellipse cx='237' cy='232' rx='27' ry='33' fill='#fff'/><circle cx='165' cy='234' r='8' fill='#1d2430'/><circle cx='235' cy='234' r='8' fill='#1d2430'/><ellipse cx='200' cy='296' rx='14' ry='17' fill='#3a4250'/>",
    }[look]
    return (
        "<ellipse cx='200' cy='585' rx='95' ry='14' fill='#000' opacity='.25'/>"
        f"<path d='M120 330 Q200 300 280 330 L300 560 Q200 585 100 560 Z' fill='{robe}'/><path d='M150 335 Q200 360 250 335' stroke='{robe2}' stroke-width='10' fill='none'/>"
        f"<rect x='125' y='555' width='60' height='22' rx='10' fill='{shoe}'/><rect x='215' y='555' width='60' height='22' rx='10' fill='{shoe}'/>"
        f"<circle cx='200' cy='225' r='105' fill='{skin}'/><path d='M105 215 Q200 95 295 215 Q290 150 200 120 Q110 150 105 215Z' fill='{hood}'/>{eyes}"
    )


def statue_hands():
    """Visitor turned to stone, hands on the cheeks."""
    return (
        SHADOW.format(rx=100)
        + "<rect x='96' y='540' width='208' height='46' rx='6' fill='#5d6863'/><rect x='110' y='520' width='180' height='24' rx='4' fill='#78847e'/>"
        + "<path d='M150 270 Q200 250 250 270 L268 522 L132 522 Z' fill='#97a49d'/><path d='M206 262 L250 270 L268 522 L214 522 Z' fill='#7e8b84'/>"
        + "<circle cx='200' cy='170' r='70' fill='#a9b6af'/><path d='M130 160 Q134 92 200 92 Q266 92 270 160 Q240 124 200 126 Q160 124 130 160 Z' fill='#808d86'/>"
        + "<circle cx='176' cy='164' r='15' fill='#3b4541'/><circle cx='224' cy='164' r='15' fill='#3b4541'/><ellipse cx='200' cy='212' rx='15' ry='21' fill='#3b4541'/>"
        + "<path d='M154 290 Q96 300 116 240 L138 196' stroke='#97a49d' stroke-width='27' fill='none' stroke-linecap='round' stroke-linejoin='round'/><path d='M246 290 Q304 300 284 240 L262 196' stroke='#7e8b84' stroke-width='27' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
        + "<g stroke='#5d6863' stroke-width='5' fill='none' stroke-linecap='round'><path d='M180 330 L196 368 L184 402'/><path d='M196 368 L220 380'/><path d='M232 116 L222 140 L238 152'/><path d='M170 450 L186 478'/></g>"
    )


def statue_shield():
    """Visitor turned to stone, one arm thrown up in front of the face."""
    return (
        SHADOW.format(rx=100)
        + "<rect x='96' y='540' width='208' height='46' rx='6' fill='#5d6863'/><rect x='110' y='520' width='180' height='24' rx='4' fill='#78847e'/>"
        + "<rect x='150' y='410' width='40' height='114' rx='12' fill='#7e8b84'/><rect x='208' y='410' width='40' height='114' rx='12' fill='#6f7c75'/>"
        + "<path d='M142 262 Q200 240 254 262 L260 424 L138 424 Z' fill='#97a49d'/><circle cx='196' cy='174' r='66' fill='#a9b6af'/><path d='M132 160 Q140 98 200 100 Q258 102 262 160 Q230 132 200 134 Q160 132 132 160 Z' fill='#808d86'/>"
        + "<circle cx='172' cy='176' r='13' fill='#3b4541'/><ellipse cx='186' cy='214' rx='14' ry='16' fill='#3b4541'/>"
        + "<path d='M250 278 Q318 262 296 196 L214 150' stroke='#8a978f' stroke-width='29' fill='none' stroke-linecap='round' stroke-linejoin='round'/><path d='M146 280 Q112 330 128 384' stroke='#97a49d' stroke-width='27' fill='none' stroke-linecap='round'/>"
        + "<g stroke='#5d6863' stroke-width='5' fill='none' stroke-linecap='round'><path d='M200 300 L186 336 L204 372'/><path d='M160 120 L172 142'/></g>"
    )


def eyes_dark():
    return ("<ellipse cx='200' cy='300' rx='150' ry='90' fill='#d9ff5a' opacity='.10'/>"
            "<path d='M96 290 Q138 250 180 296 Q138 330 96 290 Z' fill='#fff36b'/><path d='M304 290 Q262 250 220 296 Q262 330 304 290 Z' fill='#fff36b'/>"
            "<ellipse cx='139' cy='291' rx='6' ry='25' fill='#20110a'/><ellipse cx='261' cy='291' rx='6' ry='25' fill='#20110a'/>")


def gaze():
    return ("<path d='M58 358 L336 222 L336 278 Z' fill='#e9ff5a' opacity='.28'/><path d='M58 358 L334 239 L334 261 Z' fill='#f7ffb0' opacity='.75'/>"
            "<circle cx='58' cy='358' r='13' fill='#fbffd0'/><circle cx='334' cy='250' r='30' fill='#f2ff8a' opacity='.4'/><circle cx='334' cy='250' r='14' fill='#fff' opacity='.8'/>")


DECOYS = [
    ("MINOTAUR", "EPIC", "<ellipse cx='200' cy='588' rx='110' ry='12' fill='#000' opacity='.3'/><path d='M110 260 Q200 200 290 260 L280 580 L120 580 Z' fill='#5b3422'/><path d='M130 130 Q60 130 54 50 Q100 96 150 90 Z M270 130 Q340 130 346 50 Q300 96 250 90 Z' fill='#e9ddc3'/><path d='M134 110 Q200 60 266 110 L240 226 Q200 252 160 226 Z' fill='#74452d'/><ellipse cx='200' cy='214' rx='38' ry='24' fill='#a87456'/><circle cx='172' cy='146' r='11' fill='#ff5a2a'/><circle cx='228' cy='146' r='11' fill='#ff5a2a'/><circle cx='200' cy='234' r='13' stroke='#f2c230' stroke-width='6' fill='none'/>"),
    ("PHOENIX", "DIVINE", "<path d='M200 330 Q40 300 30 110 Q100 210 190 230 Z M200 330 Q360 300 370 110 Q300 210 210 230 Z' fill='#f0581f'/><path d='M200 340 Q90 300 84 190 Q130 256 196 262 Z M200 340 Q310 300 316 190 Q270 256 204 262 Z' fill='#ffb52e'/><ellipse cx='200' cy='300' rx='56' ry='100' fill='#f0581f'/><path d='M176 380 Q120 480 150 590 Q180 500 200 590 Q220 500 250 590 Q280 480 224 380 Z' fill='#ffb52e'/><circle cx='200' cy='170' r='42' fill='#f0581f'/><path d='M184 134 L176 90 L198 120 L208 82 L216 134 Z' fill='#ffd75a'/><circle cx='186' cy='168' r='9' fill='#fff'/><circle cx='214' cy='168' r='9' fill='#fff'/><path d='M190 184 L200 208 L210 184 Z' fill='#ffd75a'/>"),
    ("BANSHEE", "RARE", "<path d='M130 220 Q200 180 270 220 Q330 430 300 590 Q260 540 240 590 Q200 540 160 590 Q140 540 100 590 Q70 430 130 220 Z' fill='#8fb4c9'/><path d='M124 150 Q120 60 200 56 Q280 60 276 150 Q312 260 286 330 Q262 260 256 180 L144 180 Q138 260 114 330 Q88 260 124 150 Z' fill='#e6eef2'/><ellipse cx='200' cy='150' rx='48' ry='58' fill='#c9dbe4'/><circle cx='180' cy='140' r='12' fill='#122'/><circle cx='220' cy='140' r='12' fill='#122'/><ellipse cx='200' cy='184' rx='14' ry='22' fill='#122'/>"),
    ("VALKYRIE", "LEGENDARY", "<path d='M150 260 Q40 200 30 90 Q110 140 170 220 Z M250 260 Q360 200 370 90 Q290 140 230 220 Z' fill='#f3f1ea'/><path d='M140 260 Q200 230 260 260 L290 585 L110 585 Z' fill='#3d5a8a'/><path d='M150 260 Q200 240 250 260 L246 380 L154 380 Z' fill='#c9d2dc'/><circle cx='200' cy='170' r='52' fill='#f0c9a4'/><path d='M144 166 Q146 104 200 102 Q254 104 256 166 L236 150 L164 150 Z' fill='#e3b23a'/><circle cx='182' cy='172' r='7' fill='#1b2a44'/><circle cx='218' cy='172' r='7' fill='#1b2a44'/><path d='M320 130 L320 580' stroke='#8a5a34' stroke-width='12'/><path d='M320 60 L300 140 L340 140 Z' fill='#e6edf2'/>"),
    ("KRAKEN", "MYTHIC", "<path d='M120 300 Q110 90 200 80 Q290 90 280 300 Z' fill='#7a2f5c'/><g stroke='#7a2f5c' stroke-width='32' fill='none' stroke-linecap='round'><path d='M130 300 Q40 380 70 560'/><path d='M165 310 Q110 440 160 570'/><path d='M200 310 Q210 440 200 575'/><path d='M235 310 Q290 440 240 570'/><path d='M270 300 Q360 380 330 560'/></g><circle cx='165' cy='230' r='26' fill='#ffd75a'/><circle cx='235' cy='230' r='26' fill='#ffd75a'/><rect x='160' y='208' width='10' height='44' rx='5' fill='#1a0a14'/><rect x='230' y='208' width='10' height='44' rx='5' fill='#1a0a14'/>"),
]


# ---------------------------------------------------------------- backgrounds
def rect(x, y, w, h, fill, rx=0, extra=""):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}' {extra}/>"


def tiles(y0, c1, c2, rows=6, cols=8, vx=540, vy=900):
    """Checkerboard floor in one-point perspective."""
    out = [rect(0, y0, 1080, 1920 - y0, c1)]
    ys = [y0 + (1920 - y0) * (i / rows) ** 1.7 for i in range(rows + 1)]
    at = lambda u, y: vx + (u - .5) * 3000 * (y - vy) / (1920 - vy)
    for r in range(rows):
        for c in range(cols):
            if (r + c) % 2:
                a, b = c / cols, (c + 1) / cols
                p = [(at(a, ys[r]), ys[r]), (at(b, ys[r]), ys[r]), (at(b, ys[r + 1]), ys[r + 1]), (at(a, ys[r + 1]), ys[r + 1])]
                out.append("<polygon points='" + " ".join(f"{x:.0f},{y:.0f}" for x, y in p) + f"' fill='{c2}'/>")
    return "".join(out)


def amphora(x, base, k, c, band):
    return (f"<g transform='translate({x} {base}) scale({k})'><path d='M-24 -230 L24 -230 L20 -190 Q84 -150 62 -70 Q46 -20 24 0 L-24 0 Q-46 -20 -62 -70 Q-84 -150 -20 -190 Z' fill='{c}'/>"
            f"<path d='M-22 -216 Q-76 -204 -58 -144 M22 -216 Q76 -204 58 -144' stroke='{c}' stroke-width='11' fill='none'/><path d='M-70 -120 Q0 -100 70 -120 L68 -92 Q0 -72 -68 -92 Z' fill='{band}'/></g>")


def pedestal(x, y, w, h, c, top):
    return rect(x - w / 2, y, w, h, c) + rect(x - w / 2 - 14, y - 22, w + 28, 26, top, 4) + rect(x - w / 2 - 14, y + h - 22, w + 28, 26, top, 4)


def bg_lobby():
    win = ("<path d='M330 980 L330 470 Q330 260 540 260 Q750 260 750 470 L750 980 Z' fill='url(#lobSky)'/>"
           "<circle cx='628' cy='440' r='62' fill='#eef3ff'/><circle cx='606' cy='426' r='11' fill='#cfd9f0'/><circle cx='646' cy='462' r='15' fill='#cfd9f0'/>"
           "<g fill='#fff' opacity='.8'><circle cx='420' cy='420' r='4'/><circle cx='470' cy='560' r='3'/><circle cx='390' cy='620' r='4'/><circle cx='700' cy='640' r='3'/><circle cx='520' cy='350' r='3'/></g>"
           "<path d='M330 860 L400 820 L400 780 L450 780 L450 840 L540 800 L560 720 L580 800 L650 840 L650 760 L700 760 L700 850 L750 870 L750 980 L330 980 Z' fill='#0b1228'/>"
           "<g stroke='#33457a' stroke-width='16' fill='none'><path d='M330 980 L330 470 Q330 260 540 260 Q750 260 750 470 L750 980 Z'/><path d='M540 260 L540 980 M330 520 L750 520 M330 750 L750 750'/></g>")
    cols = "".join(rect(x, 120, 130, 1210, "#223261") + rect(x + 22, 150, 18, 1150, "#2f4279") + rect(x + 58, 150, 18, 1150, "#2f4279") + rect(x + 94, 150, 14, 1150, "#1a2850")
                   + rect(x - 24, 80, 178, 60, "#2f4279", 6) + rect(x - 24, 1300, 178, 60, "#2f4279", 6) for x in (60, 890))
    return ("<defs><linearGradient id='lobSky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#1b2c66'/><stop offset='1' stop-color='#5470b8'/></linearGradient></defs>"
            + rect(0, 0, 1080, 1920, "#141e40") + rect(0, 0, 1080, 90, "#0d1530") + win
            + tiles(1330, "#111a38", "#1b2850")
            + "<polygon points='330,1330 750,1330 960,1920 90,1920' fill='#8fb0ff' opacity='.13'/>" + cols
            + pedestal(270, 1130, 120, 220, "#2b3b6e", "#3b4e8a") + amphora(270, 1110, .95, "#a65a34", "#1d1420")
            + pedestal(812, 1170, 110, 180, "#2b3b6e", "#3b4e8a") + amphora(812, 1150, .8, "#7a3f5a", "#e3a62c")
            + "<g stroke='#d1a33c' stroke-width='12' stroke-linecap='round'><path d='M150 1560 L150 1420'/><path d='M930 1560 L930 1420'/></g><circle cx='150' cy='1412' r='14' fill='#f6cf5c'/><circle cx='930' cy='1412' r='14' fill='#f6cf5c'/>"
            + "<path d='M-40 1470 Q60 1530 150 1430 M930 1430 Q1020 1530 1120 1470' stroke='#8c1f36' stroke-width='17' fill='none'/>"
            + "<path d='M0 0 L0 1920 L34 1920 L34 0 Z M1046 0 L1046 1920 L1080 1920 L1080 0 Z' fill='#080d1e'/>")


def tiny_statue(x, base, k, c1, c2, flip=1):
    return (f"<g transform='translate({x} {base}) scale({k * flip} {k})'><rect x='-60' y='-70' width='120' height='70' fill='{c2}'/><rect x='-70' y='-84' width='140' height='18' fill='{c1}'/>"
            f"<path d='M-36 -300 Q0 -320 36 -300 L46 -84 L-46 -84 Z' fill='{c1}'/><circle cx='0' cy='-350' r='38' fill='{c1}'/><path d='M34 -290 Q96 -310 74 -372 L54 -404' stroke='{c1}' stroke-width='19' fill='none' stroke-linecap='round'/>"
            f"<path d='M-34 -290 Q-72 -240 -44 -200' stroke='{c1}' stroke-width='19' fill='none' stroke-linecap='round'/><ellipse cx='4' cy='-334' rx='8' ry='11' fill='{c2}'/><circle cx='-10' cy='-358' r='6' fill='{c2}'/><circle cx='16' cy='-358' r='6' fill='{c2}'/></g>")


def bg_statues():
    ribs = "".join(f"<path d='M{x} 0 L{540 + (x - 540) * .28:.0f} 760' stroke='#14332c' stroke-width='14'/>" for x in (-200, 120, 380, 700, 960, 1280))
    return ("<defs><linearGradient id='staWall' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#0c211d'/><stop offset='1' stop-color='#2a5a4c'/></linearGradient></defs>"
            + rect(0, 0, 1080, 1920, "url(#staWall)")
            + "<polygon points='330,0 750,0 640,760 440,760' fill='#8fe0c0' opacity='.22'/>" + ribs
            + rect(400, 760, 280, 520, "#0a1a17") + "<path d='M440 1280 L440 900 Q440 820 540 820 Q640 820 640 900 L640 1280 Z' fill='#3f8a74'/><path d='M470 1280 L470 910 Q470 850 540 850 Q610 850 610 910 L610 1280 Z' fill='#b6f2da' opacity='.55'/>"
            + "<polygon points='0,240 400,760 400,1280 0,1500' fill='#16382f'/><polygon points='1080,240 680,760 680,1280 1080,1500' fill='#122f28'/>"
            + "<g fill='#0c231e'><polygon points='60,520 170,640 170,1330 60,1390'/><polygon points='240,700 310,776 310,1262 240,1300'/><polygon points='1020,520 910,640 910,1330 1020,1390'/><polygon points='840,700 770,776 770,1262 840,1300'/></g>"
            + "<polygon points='0,1500 400,1280 680,1280 1080,1500 1080,1920 0,1920' fill='#1b4037'/>"
            + "<polygon points='440,1280 640,1280 860,1920 220,1920' fill='#8fe0c0' opacity='.20'/>"
            + "<g stroke='#12302a' stroke-width='6'><path d='M250 1362 L830 1362 M130 1450 L950 1450 M0 1580 L1080 1580 M0 1750 L1080 1750'/><path d='M470 1280 L330 1920 M610 1280 L750 1920'/></g>"
            + tiny_statue(345, 1330, .62, "#6f8f84", "#3d5a51") + tiny_statue(735, 1330, .62, "#6f8f84", "#3d5a51", -1)
            + tiny_statue(118, 1475, 1.0, "#87a398", "#48665c") + tiny_statue(962, 1475, 1.0, "#7b978c", "#40594f", -1))


def bg_workshop():
    rnd = random.Random(4)
    bricks = ""
    for r in range(17):
        for c in range(7):
            x = c * 180 - (90 if r % 2 else 0)
            col = rnd.choice(["#4a2718", "#54301e", "#5f3823", "#4f2b1a"])
            bricks += rect(x, r * 78, 172, 70, col, 5)
    shelf = lambda y, x, w: rect(x, y, w, 24, "#8a5a34", 4) + rect(x + 26, y + 24, 16, 46, "#5e3a1f") + rect(x + w - 42, y + 24, 16, 46, "#5e3a1f")
    pots = (amphora(120, 560, .62, "#c9764a", "#f2d6a2") + amphora(230, 560, .5, "#b0613a", "#3a1c10") + rect(300, 486, 80, 74, "#d98e5c", 16) + rect(290, 474, 100, 20, "#b0613a", 6)
            + rect(84, 760, 92, 90, "#b0613a", 20) + rect(76, 746, 108, 20, "#d98e5c", 6) + amphora(262, 850, .6, "#d98e5c", "#7a3a22") + rect(340, 792, 60, 58, "#8a4a2c", 14))
    kiln = ("<path d='M640 1340 L640 900 Q640 700 830 700 Q1020 700 1020 900 L1020 1340 Z' fill='#6e4029'/><path d='M640 1340 L640 900 Q640 700 830 700 Q1020 700 1020 900 L1020 1340 Z' fill='none' stroke='#3c2014' stroke-width='14'/>"
            + rect(780, 60, 100, 660, "#5d3522") + rect(764, 640, 132, 40, "#3c2014", 6)
            + "<circle cx='830' cy='1080' r='300' fill='#ff8a2a' opacity='.16'/><path d='M720 1270 L720 1050 Q720 930 830 930 Q940 930 940 1050 L940 1270 Z' fill='#2a0f06'/>"
            + "<path d='M736 1268 Q720 1150 772 1090 Q776 1140 800 1150 Q796 1040 846 980 Q850 1070 884 1110 Q900 1090 898 1066 Q944 1160 924 1268 Z' fill='#ff6a1a'/><path d='M770 1268 Q764 1190 806 1160 Q812 1190 828 1196 Q830 1130 858 1096 Q872 1160 892 1190 Q904 1230 892 1268 Z' fill='#ffc23a'/><path d='M806 1268 Q806 1226 834 1204 Q862 1230 860 1268 Z' fill='#fff1b0'/>")
    stairs = ""
    wheel = ("<ellipse cx='210' cy='1590' rx='120' ry='20' fill='#000' opacity='.3'/>" + rect(196, 1430, 28, 160, "#5e3a1f") + "<ellipse cx='210' cy='1590' rx='90' ry='24' fill='#7a4c2a'/><ellipse cx='210' cy='1432' rx='110' ry='28' fill='#a06a3c'/><ellipse cx='210' cy='1424' rx='104' ry='24' fill='#c08a54'/><path d='M160 1420 Q150 1360 180 1330 L240 1330 Q270 1360 260 1420 Z' fill='#d98e5c'/><ellipse cx='210' cy='1330' rx='31' ry='10' fill='#7a3a22'/>")
    return (rect(0, 0, 1080, 1920, "#2c150c") + bricks + rect(0, 0, 1080, 1340, "#1a0a05", 0, "opacity='.38'")
            + kiln + shelf(560, 50, 400) + shelf(850, 50, 400) + pots + stairs
            + rect(0, 1330, 1080, 590, "#3a2013") + "".join(rect(0, y, 1080, 7, "#28140b") for y in (1400, 1500, 1640, 1810))
            + "<polygon points='720,1335 940,1335 1080,1920 420,1920' fill='#ff9a3a' opacity='.17'/>"
            + "<path d='M520 0 L520 250' stroke='#1a0a05' stroke-width='8'/><circle cx='520' cy='300' r='150' fill='#ffd27a' opacity='.14'/><path d='M470 270 Q520 210 570 270 Z' fill='#22120a'/><circle cx='520' cy='288' r='27' fill='#ffe6a6'/>"
            + wheel + "<g fill='#8a4a2c'><ellipse cx='560' cy='1392' rx='74' ry='24'/><ellipse cx='600' cy='1370' rx='46' ry='22'/></g>")


def skyline(base, seed, color, lit, hmin, hmax):
    rnd = random.Random(seed)
    out, x = "", -20
    while x < 1080:
        w, h = rnd.randint(80, 170), rnd.randint(hmin, hmax)
        out += rect(x, base - h, w, h + 30, color)
        if rnd.random() < .35:
            out += f"<polygon points='{x},{base-h} {x+w/2},{base-h-70} {x+w},{base-h}' fill='{color}'/>"
        for i in range(3):
            if lit and rnd.random() < .5:
                out += rect(x + 18 + rnd.randint(0, max(1, w - 50)), base - h + 26 + i * 48, 14, 20, lit)
        x += w + rnd.randint(-6, 14)
    return out


def bg_roof(tag, stops, sun=None, stars=.8, build=("#3b2a5c", "#241a40", "#140f28")):
    grad = "".join(f"<stop offset='{o}' stop-color='{c}'/>" for o, c in stops)
    rnd = random.Random(9)
    st = "".join(f"<circle cx='{rnd.randint(20,1060)}' cy='{rnd.randint(40,640)}' r='{rnd.choice([2,3,4])}'/>" for _ in range(34))
    glow = ""
    if sun:
        y, r = sun
        glow = f"<circle cx='540' cy='{y}' r='{r*4}' fill='#ffd27a' opacity='.18'/><circle cx='540' cy='{y}' r='{r*2.3:.0f}' fill='#ffd98a' opacity='.28'/><circle cx='540' cy='{y}' r='{r}' fill='#fff2c2'/>"
    posts = "".join(f"<path d='M{x-20} 1330 Q{x-30} 1270 {x-10} 1236 L{x+10} 1236 Q{x+30} 1270 {x+20} 1330 Z' fill='{build[1]}'/>" for x in range(30, 1080, 78))
    return (f"<defs><linearGradient id='roof{tag}' x1='0' y1='0' x2='0' y2='1'>{grad}</linearGradient></defs>" + rect(0, 0, 1080, 1920, f"url(#roof{tag})")
            + f"<g fill='#fff' opacity='{stars}'>{st}</g>" + glow
            + "<g fill='#fff' opacity='.12'><ellipse cx='250' cy='720' rx='260' ry='26'/><ellipse cx='330' cy='690' rx='160' ry='24'/><ellipse cx='860' cy='600' rx='240' ry='24'/><ellipse cx='780' cy='630' rx='170' ry='20'/></g>"
            + skyline(1180, 3, build[0], None, 120, 330) + skyline(1230, 12, build[1], "#ffcf6a", 80, 220)
            + rect(0, 1330, 1080, 590, build[2]) + rect(0, 1212, 1080, 30, build[1]) + posts + rect(0, 1322, 1080, 34, build[1])
            + "".join(rect(0, y, 1080, 6, build[1]) for y in (1440, 1560, 1720))
            + rect(40, 1040, 130, 320, build[2]) + rect(26, 1020, 158, 34, build[1], 4) + rect(66, 960, 30, 64, build[1]) + rect(116, 960, 30, 64, build[1])
            + f"<path d='M980 1330 L980 880 M940 940 L1020 940 M950 1000 L1010 1000' stroke='{build[2]}' stroke-width='12'/>")


def bg_sky():
    return ("<defs><linearGradient id='skyOnly' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#120d2b'/><stop offset='1' stop-color='#6a3a6e'/></linearGradient></defs>"
            + rect(0, 0, 1080, 1920, "url(#skyOnly)")
            + "<g fill='#2c1f4d'><ellipse cx='160' cy='420' rx='340' ry='70'/><ellipse cx='900' cy='700' rx='380' ry='80'/><ellipse cx='220' cy='1100' rx='420' ry='90'/><ellipse cx='880' cy='1400' rx='420' ry='90'/></g>")


BACKGROUNDS = lambda: [
    {"id": "lobby", "svg": bg_lobby()},
    {"id": "statues", "svg": bg_statues()},
    {"id": "workshop", "svg": bg_workshop()},
    {"id": "roof", "svg": bg_roof("A", [(0, "#15102f"), (.45, "#4a2a63"), (.66, "#b4547a")])},
    {"id": "sky", "svg": bg_sky()},
    {"id": "dawn", "svg": bg_roof("B", [(0, "#2a1d52"), (.4, "#a8466e"), (.64, "#ffab5e")], stars=.35)},
    {"id": "sunrise", "svg": bg_roof("C", [(0, "#4a3a86"), (.4, "#ef7d63"), (.64, "#ffd98a")], sun=(1050, 110), stars=0, build=("#a4506a", "#6a3357", "#33183a"))},
]
