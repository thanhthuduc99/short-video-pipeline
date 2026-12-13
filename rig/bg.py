"""Detailed scene backgrounds (SVG, 1920x1080)."""
import math, random
from lib import INK

O = f'stroke="{INK}"'


def pine(x, y, h, col="#4d6a48", dark="#3c5639"):
    w = h * 0.42
    tiers = ""
    for i in range(3):
        ty = y - h * (0.28 + i * 0.26)
        tw = w * (1 - i * 0.24)
        tiers += (f'<path d="M{x - tw},{ty + h*0.3:.0f} L{x},{ty - h*0.18:.0f} L{x + tw},{ty + h*0.3:.0f} Q{x},{ty + h*0.22:.0f} {x - tw},{ty + h*0.3:.0f} Z" fill="{col}" {O} stroke-width="3.5" stroke-linejoin="round"/>'
                  f'<path d="M{x},{ty - h*0.18:.0f} L{x + tw},{ty + h*0.3:.0f} Q{x + tw*0.5},{ty + h*0.27:.0f} {x},{ty + h*0.25:.0f} Z" fill="{dark}"/>')
    return f'<rect x="{x-5}" y="{y - h*0.2:.0f}" width="10" height="{h*0.2:.0f}" fill="#5a3d28" {O} stroke-width="3"/>{tiers}'


def birch(x, y, h):
    marks = "".join(f'<path d="M{x-7},{y - h*k:.0f} l9,-3" stroke="{INK}" stroke-width="3"/>' for k in (0.2, 0.35, 0.55, 0.7))
    leaves = "".join(f'<ellipse cx="{x + dx}" cy="{y - h + dy}" rx="{r}" ry="{r*0.8:.0f}" fill="{c}" {O} stroke-width="3"/>'
                     for dx, dy, r, c in ((-30, 10, 38, "#8fae55"), (28, 0, 42, "#9cbb5e"), (0, -30, 44, "#a9c468"), (-10, 30, 30, "#86a24e")))
    return f'<rect x="{x-8}" y="{y-h}" width="16" height="{h}" rx="4" fill="#f1ede2" {O} stroke-width="4"/>{marks}{leaves}'


_CLOUD_N = [0]


def cloud(x, y, s=1.0, op=0.9):
    """v2 soft painterly cloud: blurred blobs, no outline."""
    _CLOUD_N[0] += 1
    fid = f"cl{_CLOUD_N[0]}"
    blobs = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fdfaf2"/>' for cx, cy, rx, ry in ((-70, 0, 70, 34), (-10, -22, 70, 46), (60, -6, 74, 38), (10, 12, 120, 26)))
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{op}"><filter id="{fid}" x="-50%" y="-80%" width="200%" height="260%"><feGaussianBlur stdDeviation="9"/></filter>'
            f'<g filter="url(#{fid})">{blobs}<ellipse cx="0" cy="22" rx="130" ry="14" fill="#c9d2d8" opacity=".7"/></g></g>')


def grass_tufts(n, y0, y1, seed, col="#6f8a46"):
    rng = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = rng.uniform(0, 1920), rng.uniform(y0, y1)
        h = rng.uniform(14, 30)
        out.append(f'<path d="M{x:.0f},{y:.0f} q-3,{-h*0.6:.0f} -10,{-h:.0f} M{x:.0f},{y:.0f} q1,{-h*0.7:.0f} 2,{-h*1.15:.0f} M{x:.0f},{y:.0f} q4,{-h*0.6:.0f} 11,{-h*0.85:.0f}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>')
    return "".join(out)


def river_bg():
    sky = ('<defs><linearGradient id="r-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fb8cc"/><stop offset=".7" stop-color="#e6e1cd"/></linearGradient>'
           '<linearGradient id="r-wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fb3b9"/><stop offset="1" stop-color="#5f8b97"/></linearGradient></defs>'
           '<rect width="1920" height="1080" fill="url(#r-sky)"/>')
    clouds = cloud(330, 150, 1.2) + cloud(1450, 110, 1.0) + cloud(1780, 260, 0.5, 0.6)
    hills = (f'<path d="M0,380 Q200,300 420,350 Q640,290 900,345 Q1180,280 1460,340 Q1700,300 1920,350 L1920,470 L0,470 Z" fill="#a9b9a6" {O} stroke-width="3" opacity=".8"/>'
             f'<path d="M0,410 Q300,350 600,400 Q900,360 1200,405 Q1550,355 1920,400 L1920,470 L0,470 Z" fill="#87a07f" {O} stroke-width="3"/>')
    rng = random.Random(4)
    trees = "".join(pine(x + rng.uniform(-14, 14), 470, rng.uniform(80, 130)) for x in range(-20, 1960, 46))
    camp = ""
    for i, x in enumerate((250, 380, 1530, 1660)):
        camp += (f'<path d="M{x-46},470 L{x},418 L{x+46},470 Z" fill="#efe8d4" {O} stroke-width="3.5"/><path d="M{x},418 L{x},470" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M{x-12},470 L{x},440 L{x+12},470 Z" fill="#5a4a3a"/>')
    cannon = (f'<g transform="translate(1110,462)"><rect x="-40" y="-20" width="80" height="16" rx="7" fill="#33333a" {O} stroke-width="3" transform="rotate(-10)"/>'
              f'<circle cx="-10" cy="0" r="14" fill="#7a5233" {O} stroke-width="3"/></g>')
    bank = (f'<path d="M0,462 L1920,462 L1920,500 L0,500 Z" fill="#6f8a5a" {O} stroke-width="4"/>'
            f'<path d="M0,496 L1920,496" stroke="#4f6a42" stroke-width="6"/>')
    water = f'<rect x="0" y="500" width="1920" height="420" fill="url(#r-wat)"/>'
    refl = "".join(f'<path d="M{x},{y} l{w},0" stroke="#d8e8ea" stroke-width="4" stroke-linecap="round" opacity=".55"/>'
                   for x, y, w in [(rng.uniform(0, 1880), rng.uniform(690, 900), rng.uniform(20, 70)) for _ in range(40)])
    reflect = f'<path d="M0,500 L1920,500 L1920,540 Q960,560 0,540 Z" fill="#4f6a5a" opacity=".35"/>'
    posts = "".join(f'<rect x="{x-5}" y="566" width="10" height="44" fill="#6b4a2f" {O} stroke-width="3"/>' for x in range(-80, 2100, 120))
    rail = f'<path d="M-100,574 L2100,574" stroke="#6b4a2f" stroke-width="7"/><path d="M-100,574 L2100,574" stroke="{INK}" stroke-width="1.5" opacity=".6"/>'
    boats = "".join(f'<path d="M{x-92},648 Q{x-96},690 {x-60},696 L{x+60},696 Q{x+96},690 {x+92},648 Z" fill="#7a5233" {O} stroke-width="5"/>'
                    f'<path d="M{x-80},664 L{x+80},664" stroke="#5a3a22" stroke-width="3"/>'
                    f'<path d="M{x-120},700 q30,-8 60,0 M{x+60},702 q30,-8 60,0" fill="none" stroke="#d8e8ea" stroke-width="4" stroke-linecap="round"/>' for x in range(-40, 2100, 260))
    deck = (f'<rect x="-100" y="604" width="2200" height="46" fill="#a07a52" {O} stroke-width="5"/>'
            + "".join(f'<line x1="{x}" y1="606" x2="{x+4}" y2="648" stroke="{INK}" stroke-width="2.5" opacity=".45"/>' for x in range(-100, 2100, 38))
            + '<rect x="-100" y="604" width="2200" height="8" fill="#c39b6c"/>')
    near = (f'<path d="M0,905 Q300,872 640,896 Q980,920 1300,886 Q1620,860 1920,890 L1920,1080 L0,1080 Z" fill="#8fa266" {O} stroke-width="5"/>'
            f'<path d="M0,940 Q480,915 960,935 T1920,930 L1920,1080 L0,1080 Z" fill="#7f9459"/>' + grass_tufts(70, 920, 1070, 9))
    reeds = "".join(f'<path d="M{x},{915} q{(i%3)-1}0,-70 {(i%5)-2}0,-{90 + (i*17)%40}" fill="none" stroke="#5f7a3c" stroke-width="6" stroke-linecap="round"/>'
                    f'<ellipse cx="{x + ((i%5)-2)*10}" cy="{915 - 90 - (i*17)%40}" rx="6" ry="16" fill="#7a5233" {O} stroke-width="2"/>' for i, x in enumerate(list(range(40, 260, 26)) + list(range(1640, 1900, 24))))
    rocks = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*0.6:.0f}" fill="#a8a296" {O} stroke-width="4"/>' for x, y, r in ((300, 1000, 40), (360, 1012, 24), (1500, 990, 46), (1560, 1004, 26)))
    sign = (f'<g transform="translate(1720,980)"><rect x="-6" y="-110" width="12" height="110" fill="#6b4a2f" {O} stroke-width="3"/>'
            f'<path d="M-90,-120 L80,-120 L100,-100 L80,-80 L-90,-80 Z" fill="#e8dcc0" {O} stroke-width="4"/>'
            f'<text x="-4" y="-90" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="30" fill="{INK}">NIEMEN</text></g>')
    return dict(back=sky + clouds + hills + trees + camp + cannon + bank + water + reflect + refl + posts + rail + boats + deck,
                front=near + reeds + rocks + sign)


def flag_bg():
    stops = "".join(f'<stop offset="{i/12:.3f}" stop-color="{"#000" if i % 2 else "#fff"}" stop-opacity="{0.16 if i % 2 else 0.1}"/>' for i in range(13))
    return (f'<defs><linearGradient id="fl-fold" x1="0" y1="0" x2="1" y2="0.15">{stops}</linearGradient>'
            '<radialGradient id="fl-v" cx=".45" cy=".45" r=".8"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient></defs>'
            f'<g id="s02-flag"><rect x="-100" y="-80" width="740" height="1240" fill="#2c4a8a"/><rect x="640" y="-80" width="700" height="1240" fill="#efe9da"/><rect x="1340" y="-80" width="700" height="1240" fill="#b8322a"/>'
            '<rect x="-100" y="-80" width="2140" height="1240" fill="url(#fl-fold)"/>'
            + "".join(f'<path d="M{x},-80 Q{x+40},300 {x-10},560 T{x+20},1160" fill="none" stroke="#000" stroke-width="22" opacity=".06"/>' for x in range(60, 1920, 180))
            + '</g><rect width="1920" height="1080" fill="url(#fl-v)"/>'
            f'<g transform="translate(130,0)"><rect x="-12" y="-20" width="24" height="1120" fill="#7a5233" {O} stroke-width="5"/>'
            f'<rect x="-5" y="-20" width="5" height="1120" fill="#a07a52"/></g>')


def paper_bg(pid, col="#ede4cf"):
    rng = random.Random(len(pid))
    stains = "".join(f'<circle cx="{rng.uniform(0,1920):.0f}" cy="{rng.uniform(0,1080):.0f}" r="{rng.uniform(40,160):.0f}" fill="#b89b6a" opacity="{rng.uniform(.03,.07):.2f}"/>' for _ in range(14))
    return (f'<defs><radialGradient id="{pid}-pg" cx=".5" cy=".45" r=".75"><stop offset="0" stop-color="#f6efde"/><stop offset=".7" stop-color="{col}"/><stop offset="1" stop-color="#c9b993"/></radialGradient></defs>'
            f'<rect width="1920" height="1080" fill="url(#{pid}-pg)"/>{stains}'
            f'<rect x="40" y="36" width="1840" height="1008" fill="none" stroke="#8a7650" stroke-width="3" opacity=".5"/>'
            f'<rect x="54" y="50" width="1812" height="980" fill="none" stroke="#8a7650" stroke-width="1.5" opacity=".4"/>')


def room_bg(pid, wall="#3e4a63"):
    """Study interior: patterned wallpaper, gold moulding panels, window with curtains, wainscot, desk."""
    pat = (f'<defs><pattern id="{pid}-wp" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="{wall}"/>'
           f'<path d="M30,14 L36,30 L30,46 L24,30 Z" fill="#fff" opacity=".07"/><circle cx="0" cy="0" r="3" fill="#fff" opacity=".08"/><circle cx="60" cy="60" r="3" fill="#fff" opacity=".08"/></pattern>'
           f'<radialGradient id="{pid}-lamp" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe7a8" stop-opacity=".55"/><stop offset="1" stop-color="#ffe7a8" stop-opacity="0"/></radialGradient>'
           f'<linearGradient id="{pid}-win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9db3c6"/><stop offset="1" stop-color="#d7dde2"/></linearGradient></defs>')
    wallr = f'<rect width="1920" height="760" fill="url(#{pid}-wp)"/>'
    panels = "".join(f'<rect x="{x}" y="90" width="300" height="520" fill="none" stroke="#c9a03c" stroke-width="5" opacity=".75"/>'
                     f'<rect x="{x+14}" y="104" width="272" height="492" fill="none" stroke="#c9a03c" stroke-width="2" opacity=".5"/>' for x in (80, 1540))
    cornice = f'<rect x="0" y="0" width="1920" height="40" fill="#2d3548" {O} stroke-width="4"/><rect x="0" y="40" width="1920" height="10" fill="#c9a03c" opacity=".8"/>'
    win = (f'<rect x="690" y="110" width="540" height="470" fill="url(#{pid}-win)" {O} stroke-width="8"/>'
           f'<path d="M960,110 L960,580 M690,345 L1230,345" stroke="#e9e2d0" stroke-width="12"/><path d="M960,110 L960,580 M690,345 L1230,345" stroke="{INK}" stroke-width="3" opacity=".5"/>'
           f'<path d="M760,580 L760,470 M760,500 L720,450 M760,480 L800,430" stroke="#5a4a3e" stroke-width="7" stroke-linecap="round"/>'
           f'<path d="M1100,580 Q1110,500 1150,470" fill="none" stroke="#5a4a3e" stroke-width="7"/>'
           + "".join(f'<circle cx="{700 + (i*97)%520}" cy="{130 + (i*61)%430}" r="4" fill="#fff" opacity=".85"/>' for i in range(30))
           + f'<rect x="672" y="578" width="576" height="20" fill="#e9e2d0" {O} stroke-width="5"/>')
    curt = "".join(f'<path d="M{x},60 Q{x+70},300 {x+20},600 L{x+130},600 Q{x+120},300 {x+150},60 Z" fill="#2f5240" {O} stroke-width="5"/>'
                   f'<path d="M{x+50},70 Q{x+80},300 {x+60},590 M{x+100},70 Q{x+110},300 {x+100},590" fill="none" stroke="#1f3a2c" stroke-width="5"/>' for x in (560, 1210))
    rod = f'<rect x="530" y="52" width="860" height="14" rx="7" fill="#c9a03c" {O} stroke-width="4"/>'
    wains = (f'<rect x="0" y="760" width="1920" height="320" fill="#5a3a2a" {O} stroke-width="5"/>'
             + "".join(f'<rect x="{x}" y="790" width="210" height="150" fill="none" stroke="#3a2418" stroke-width="5"/>' for x in range(30, 1900, 250))
             + '<rect x="0" y="752" width="1920" height="14" fill="#c9a03c" opacity=".85"/>')
    floor = (f'<path d="M0,960 L1920,960 L1920,1080 L0,1080 Z" fill="#7a2f2a" {O} stroke-width="4"/>'
             '<rect x="0" y="980" width="1920" height="6" fill="#c9a03c" opacity=".7"/>')
    return pat + wallr + cornice + panels + rod + win + curt + wains + floor


def desk(x, y, w=900):
    drawers = "".join(f'<rect x="{x+dx}" y="{y+40+i*58}" width="210" height="50" fill="#4a2e20" {O} stroke-width="4"/>'
                      f'<rect x="{x+dx+85}" y="{y+60+i*58}" width="40" height="8" rx="4" fill="#d9a93b"/>' for dx in (30, w - 240) for i in range(3))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="26" fill="#3a2418" {O} stroke-width="5"/>'
            f'<rect x="{x+16}" y="{y+26}" width="{w-32}" height="190" fill="#5a3a2a" {O} stroke-width="5"/>{drawers}'
            f'<rect x="{x+260}" y="{y+40}" width="{w-520}" height="176" fill="#2a1a12"/>')


def lamp(x, y):
    return (f'<circle cx="{x}" cy="{y-60}" r="190" fill="url(#lampglow)"/>'
            f'<rect x="{x-4}" y="{y-70}" width="8" height="70" fill="#c9a03c" {O} stroke-width="3"/>'
            f'<path d="M{x-46},{y-70} L{x-30},{y-118} L{x+30},{y-118} L{x+46},{y-70} Z" fill="#3f6a4c" {O} stroke-width="4"/>'
            f'<rect x="{x-26}" y="{y-6}" width="52" height="10" rx="4" fill="#c9a03c" {O} stroke-width="3"/>')


def candle(cid, x, y):
    return (f'<circle cx="{x}" cy="{y-110}" r="150" fill="url(#lampglow)"/>'
            f'<rect x="{x-14}" y="{y-80}" width="28" height="80" fill="#f2ead4" {O} stroke-width="4"/>'
            f'<path d="M{x-14},{y-80} q8,10 14,2 q6,10 14,-2" fill="#f2ead4" {O} stroke-width="3"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="40" ry="10" fill="#c9a03c" {O} stroke-width="4"/>'
            f'<g id="{cid}"><path d="M{x},{y-128} Q{x+12},{y-104} {x+6},{y-90} Q{x},{y-84} {x-6},{y-90} Q{x-12},{y-104} {x},{y-128} Z" fill="#f6c242" stroke="#e07b2c" stroke-width="3"/></g>')


def lamp_defs():
    return ('<defs><radialGradient id="lampglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe7a8" stop-opacity=".5"/>'
            '<stop offset="1" stop-color="#ffe7a8" stop-opacity="0"/></radialGradient></defs>')


def izba(x, y, s=1.0, seed=0):
    w, h = 250 * s, 170 * s
    logs = "".join(f'<path d="M{x-w/2},{y - i*h/7:.0f} q{w/2},6 {w},0" fill="none" stroke="#5a3a22" stroke-width="3"/>' for i in range(1, 7))
    ends = "".join(f'<circle cx="{x + sx*(w/2+6)}" cy="{y - i*h/7 - h/14:.0f}" r="{8*s:.0f}" fill="#b48a5e" {O} stroke-width="2.5"/>' for sx in (-1, 1) for i in range(7))
    win = (f'<rect x="{x-34*s}" y="{y-h*0.66:.0f}" width="{68*s}" height="{60*s}" fill="#f4dc8c" {O} stroke-width="4"/>'
           f'<path d="M{x},{y-h*0.66:.0f} v{60*s} M{x-34*s},{y-h*0.66+30*s:.0f} h{68*s}" stroke="{INK}" stroke-width="3"/>'
           f'<path d="M{x-48*s},{y-h*0.66-12*s:.0f} L{x},{y-h*0.66-34*s:.0f} L{x+48*s},{y-h*0.66-12*s:.0f}" fill="#e6d3a8" {O} stroke-width="3"/>'
           f'<rect x="{x-58*s}" y="{y-h*0.66:.0f}" width="{22*s}" height="{60*s}" fill="#4f7a5a" {O} stroke-width="3"/><rect x="{x+36*s}" y="{y-h*0.66:.0f}" width="{22*s}" height="{60*s}" fill="#4f7a5a" {O} stroke-width="3"/>')
    roof = (f'<path d="M{x-w/2-36*s},{y-h+6:.0f} L{x},{y-h-150*s:.0f} L{x+w/2+36*s},{y-h+6:.0f} Z" fill="#c9a25a" {O} stroke-width="5" stroke-linejoin="round"/>'
            + "".join(f'<path d="M{x + (k-4)*24*s},{y-h+2:.0f} L{x + (k-4)*8*s},{y-h-120*s:.0f}" stroke="#a88440" stroke-width="3"/>' for k in range(9))
            + f'<rect x="{x+50*s}" y="{y-h-110*s:.0f}" width="{26*s}" height="{60*s}" fill="#8a6a55" {O} stroke-width="3"/>')
    return (f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" fill="#8a5a3a" {O} stroke-width="5"/>{logs}{ends}{win}{roof}'
            f'<ellipse cx="{x}" cy="{y+4}" rx="{w/2+30}" ry="10" fill="#000" opacity=".15"/>')


def village_bg():
    sky = ('<defs><linearGradient id="v-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9cc0cf"/><stop offset="1" stop-color="#efe4c6"/></linearGradient></defs>'
           '<rect width="1920" height="1080" fill="url(#v-sky)"/>')
    rng = random.Random(8)
    far = (f'<path d="M0,560 Q400,500 800,545 Q1200,500 1920,540 L1920,640 L0,640 Z" fill="#9fb092" {O} stroke-width="3"/>'
           + "".join(pine(x + rng.uniform(-10, 10), 600, rng.uniform(60, 90), "#6f8a64", "#5d7754") for x in range(-10, 1950, 38)))
    church = (f'<g transform="translate(1500,560)"><rect x="-40" y="-110" width="80" height="110" fill="#efe9da" {O} stroke-width="4"/>'
              f'<path d="M-44,-110 Q-50,-150 0,-180 Q50,-150 44,-110 Z" fill="#4f8a5e" {O} stroke-width="4"/><path d="M0,-180 v-30 M-10,-198 h20" stroke="#c9a03c" stroke-width="5"/></g>')
    ground = (f'<path d="M0,640 Q600,610 1200,640 T1920,630 L1920,1080 L0,1080 Z" fill="#a3ae6c" {O} stroke-width="5"/>'
              f'<path d="M760,1080 Q880,820 960,650 Q1040,820 1180,1080 Z" fill="#c9b98c" {O} stroke-width="4"/>')
    fence = "".join(f'<rect x="{x}" y="770" width="12" height="70" fill="#8a6a45" {O} stroke-width="3"/>' for x in range(20, 700, 46)) + \
        f'<path d="M10,790 L710,790 M10,815 L710,815" stroke="#8a6a45" stroke-width="7"/>'
    hay = "".join(f'<path d="M{x-60},800 Q{x},680 {x+60},800 Z" fill="#d9b35c" {O} stroke-width="4"/><path d="M{x-30},790 Q{x},720 {x+30},790" fill="none" stroke="#b08a3c" stroke-width="3"/>' for x in (1450, 1590))
    well = (f'<g transform="translate(1780,800)"><rect x="-50" y="-60" width="100" height="60" fill="#8a8478" {O} stroke-width="4"/>'
            f'<path d="M-50,-60 L-50,-150 M50,-60 L50,-150" stroke="#6b4a2f" stroke-width="10"/><path d="M-70,-150 L0,-190 L70,-150 Z" fill="#8a5a3a" {O} stroke-width="4"/></g>')
    birches = birch(90, 700, 260) + birch(1880, 690, 240) + birch(1330, 700, 220)
    wheat = "".join(f'<path d="M{x},1080 L{x+6},{960 + (x*13)%50}" stroke="#c9a74f" stroke-width="7" stroke-linecap="round"/><ellipse cx="{x+6}" cy="{955 + (x*13)%50}" rx="5" ry="12" fill="#d9b35c"/>' for x in range(0, 1920, 22))
    return sky + far + church + ground + fence + hay + well + birches, wheat


def onion2(x, y, w, cols, h=1.0, crossc="#c9a03c"):
    bh = 230 * h
    stripes = "".join(f'<path d="M{x - w/2 - 6 + i*(w+12)/5:.0f},{y} Q{x - w/2 + i*(w+12)/5 + 10:.0f},{y-80} {x},{y-150}" fill="none" stroke="{cols[1]}" stroke-width="10"/>' for i in range(1, 5))
    return (f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{bh:.0f}" fill="#efe7d6" {O} stroke-width="6"/>'
            + "".join(f'<path d="M{x - w/2 + 14 + k*(w-28)/3:.0f},{y + 90} v-30 q{(w-28)/6:.0f},-24 {(w-28)/3 - 8:.0f},0 v30 Z" fill="#3f4a5c" opacity=".55"/>' for k in range(3))
            + f'<path d="M{x-w/2},{y+30} L{x+w/2},{y+30}" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="{x-w/2-8}" y="{y-14}" width="{w+16}" height="16" fill="#efe7d6" {O} stroke-width="4"/>'
            f'<clipPath id="oc{x}{y}"><path d="M{x-w/2-10},{y-14} Q{x-w/2-34},{y-80} {x},{y-150} Q{x+w/2+34},{y-80} {x+w/2+10},{y-14} Z"/></clipPath>'
            f'<path d="M{x-w/2-10},{y-14} Q{x-w/2-34},{y-80} {x},{y-150} Q{x+w/2+34},{y-80} {x+w/2+10},{y-14} Z" fill="{cols[0]}"/>'
            f'<g clip-path="url(#oc{x}{y})">{stripes}</g>'
            f'<path d="M{x-w/2-10},{y-14} Q{x-w/2-34},{y-80} {x},{y-150} Q{x+w/2+34},{y-80} {x+w/2+10},{y-14} Z" fill="none" {O} stroke-width="6"/>'
            f'<line x1="{x}" y1="{y-150}" x2="{x}" y2="{y-210}" stroke="{crossc}" stroke-width="7"/><path d="M{x-16},{y-192} L{x+16},{y-192} M{x-10},{y-176} L{x+10},{y-170}" stroke="{crossc}" stroke-width="6"/>')


def moscow_bg():
    sky = ('<defs><linearGradient id="m-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8c6d4"/><stop offset="1" stop-color="#efe7d3"/></linearGradient>'
           '<pattern id="m-brick" width="44" height="24" patternUnits="userSpaceOnUse"><rect width="44" height="24" fill="#a8443a"/><path d="M0,12 H44 M22,0 V12 M0,12 V24 M44,12 V24" stroke="#7d2f28" stroke-width="2"/></pattern>'
           '<pattern id="m-cob" width="60" height="30" patternUnits="userSpaceOnUse"><rect width="60" height="30" fill="#cfc2a5"/><ellipse cx="15" cy="8" rx="13" ry="6" fill="#bfb090"/><ellipse cx="45" cy="22" rx="13" ry="6" fill="#bfb090"/></pattern></defs>'
           '<rect width="1920" height="1080" fill="url(#m-sky)"/>')
    clouds = cloud(300, 140, 1.0, 0.8) + cloud(1300, 100, 0.8, 0.7)
    town = (onion2(470, 380, 120, ("#d9a93b", "#b8862a")) + onion2(640, 330, 110, ("#4f8a5e", "#3c6d48"), 1.1) + onion2(820, 400, 100, ("#c0392b", "#efe7d6"), 0.8)
            + onion2(1120, 360, 120, ("#2f6f9f", "#e9e2d0"), 0.9) + onion2(1290, 420, 96, ("#d9a93b", "#4f8a5e"), 0.7))
    bell = (f'<rect x="920" y="140" width="120" height="430" fill="#efe7d6" {O} stroke-width="6"/>'
            f'<rect x="910" y="300" width="140" height="16" fill="#efe7d6" {O} stroke-width="4"/><rect x="900" y="140" width="160" height="16" fill="#efe7d6" {O} stroke-width="4"/>'
            + "".join(f'<path d="M{938 + k*30},{230} v-36 q12,-18 24,0 v36 Z" fill="#3f4a5c" opacity=".55"/>' for k in range(3))
            + "".join(f'<path d="M{938 + k*30},{400} v-36 q12,-18 24,0 v36 Z" fill="#3f4a5c" opacity=".55"/>' for k in range(3))
            + f'<path d="M912,140 Q910,60 980,20 Q1050,60 1048,140 Z" fill="#d9a93b" {O} stroke-width="6"/><path d="M980,20 v-50 M966,-14 h28" stroke="#c9a03c" stroke-width="7"/>')
    def tower(x, w, top, roof="#4f8a5e", clock=False, fid=""):
        t = (f'<rect x="{x-w/2}" y="{top}" width="{w}" height="{760-top}" fill="url(#m-brick)" {O} stroke-width="6"/>'
             f'<rect x="{x-w/2-10}" y="{top}" width="{w+20}" height="22" fill="#b65045" {O} stroke-width="4"/>'
             f'<rect x="{x-w/2+10}" y="{top-80}" width="{w-20}" height="80" fill="#efe7d6" {O} stroke-width="5"/>'
             + "".join(f'<path d="M{x-w/2+22 + k*(w-44)/3:.0f},{top-14} v-40 q{(w-44)/8:.0f},-16 {(w-44)/4:.0f},0 v40 Z" fill="#3f4a5c" opacity=".5"/>' for k in range(3))
             + f'<path d="M{x-w/2},{top-80} L{x},{top-260} L{x+w/2},{top-80} Z" fill="{roof}" {O} stroke-width="6"/>'
             + "".join(f'<path d="M{x-w/2 + k*w/6:.0f},{top-80} L{x},{top-260}" stroke="#3c6d48" stroke-width="3"/>' for k in range(1, 6))
             + f'<line x1="{x}" y1="{top-260}" x2="{x}" y2="{top-310}" stroke="{INK}" stroke-width="6"/>')
        if clock:
            t += (f'<circle cx="{x}" cy="{top+70}" r="44" fill="#1f2b4f" stroke="#c9a03c" stroke-width="8"/>'
                  + "".join(f'<circle cx="{x + 32*math.cos(a/57.3):.0f}" cy="{top+70 + 32*math.sin(a/57.3):.0f}" r="3" fill="#c9a03c"/>' for a in range(0, 360, 30))
                  + f'<path d="M{x},{top+70} L{x},{top+42} M{x},{top+70} L{x+20},{top+76}" stroke="#c9a03c" stroke-width="6" stroke-linecap="round"/>'
                  f'<path d="M{x-24},{top+150} v-30 q24,-24 48,0 v30 Z" fill="#2a1a12" {O} stroke-width="3"/>')
        return t
    towers = tower(300, 130, 420) + tower(1560, 150, 400, clock=True)
    wall = (f'<rect x="0" y="560" width="1920" height="200" fill="url(#m-brick)" {O} stroke-width="6"/>'
            + "".join(f'<path d="M{x},560 L{x},522 L{x+10},534 L{x+20},522 L{x+30},534 L{x+30},560 Z" fill="#a8443a" {O} stroke-width="3.5"/>' for x in range(0, 1920, 48))
            + "".join(f'<rect x="{x}" y="600" width="16" height="30" fill="#4a1f1a"/>' for x in range(40, 1920, 160)))
    flagpole = (f'<line x1="1560" y1="92" x2="1560" y2="16" stroke="{INK}" stroke-width="6"/>')
    ground = (f'<rect x="0" y="760" width="1920" height="320" fill="url(#m-cob)" {O} stroke-width="5"/>'
              f'<rect x="0" y="760" width="1920" height="30" fill="#000" opacity=".12"/>')
    stall = (f'<g transform="translate(1500,860)"><rect x="-110" y="-80" width="220" height="80" fill="#8a5a3a" {O} stroke-width="4"/>'
             f'<path d="M-130,-80 L-110,-150 L110,-150 L130,-80 Z" fill="#c0392b" {O} stroke-width="4"/>'
             + "".join(f'<path d="M{-110 + k*44},-150 L{-130 + k*52},-80" stroke="#efe7d6" stroke-width="14" opacity=".9"/>' for k in range(1, 5, 2))
             + f'<rect x="-120" y="-84" width="240" height="10" fill="#6b4a2f"/></g>'
             f'<g transform="translate(250,900)"><circle cx="-60" cy="40" r="46" fill="none" stroke="#6b4a2f" stroke-width="10"/><circle cx="-60" cy="40" r="8" fill="#6b4a2f"/>'
             f'<path d="M-110,0 L110,-20 L120,10 L-100,30 Z" fill="#9b7650" {O} stroke-width="4"/><path d="M110,-6 L220,-50" stroke="#6b4a2f" stroke-width="8"/></g>')
    return dict(back=sky + clouds + town + bell + towers + flagpole + wall, front=ground + stall)


def winter_bg():
    rng = random.Random(12)
    sky = ('<defs><linearGradient id="w-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f8499"/><stop offset="1" stop-color="#c3cfd8"/></linearGradient></defs>'
           '<rect width="1920" height="1080" fill="url(#w-sky)"/>')
    trees = "".join(f'<path d="M{x},760 L{x},{560 + rng.uniform(-40,40):.0f} M{x},680 L{x-40},620 M{x},650 L{x+36},600" stroke="#4a4f58" stroke-width="7" stroke-linecap="round" opacity=".7"/>' for x in (160, 420, 1500, 1760))
    drifts = (f'<path d="M0,760 Q300,700 640,740 Q980,780 1300,730 Q1620,690 1920,740 L1920,1080 L0,1080 Z" fill="#e9eef2" {O} stroke-width="4"/>'
              f'<path d="M0,820 Q400,790 900,810 Q1400,830 1920,800" fill="none" stroke="#c9d6df" stroke-width="10"/>')
    walkers = ""
    for i in range(9):
        x = 120 + i * 210 + rng.uniform(-30, 30)
        s = rng.uniform(0.5, 0.7)
        walkers += (f'<g transform="translate({x:.0f},{745 + rng.uniform(-6,6):.0f}) scale({s:.2f})" opacity=".55">'
                    f'<path d="M-30,0 L-22,-110 Q0,-130 22,-110 L30,0 Z" fill="#3a4250"/><circle cx="0" cy="-140" r="28" fill="#3a4250"/>'
                    f'<path d="M-24,-160 L-30,-210 L30,-210 L24,-160 Z" fill="#2a3040"/><path d="M14,-100 L60,-200" stroke="#3a4250" stroke-width="8"/></g>')
    cart = (f'<g transform="translate(1600,820)" opacity=".85"><circle cx="-60" cy="30" r="50" fill="none" stroke="#5a4a3e" stroke-width="10"/>'
            + "".join(f'<line x1="-60" y1="30" x2="{-60 + 46*math.cos(a/57.3):.0f}" y2="{30 + 46*math.sin(a/57.3):.0f}" stroke="#5a4a3e" stroke-width="5"/>' for a in range(0, 360, 45))
            + f'<path d="M-120,-10 L130,-60 L140,-30 L-110,20 Z" fill="#7a6555" {O} stroke-width="4"/><path d="M-120,-10 Q0,-40 130,-60" fill="none" stroke="#fff" stroke-width="10"/></g>')
    return sky + trees + walkers + drifts + cart


def snowfield_bg():
    rng = random.Random(21)
    stars = "".join(f'<circle cx="{rng.uniform(0,1920):.0f}" cy="{rng.uniform(0,600):.0f}" r="{rng.uniform(1,2.4):.1f}" fill="#fff" opacity="{rng.uniform(.3,.8):.2f}"/>' for _ in range(80))
    return ('<defs><linearGradient id="sf-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151a26"/><stop offset="1" stop-color="#3a4357"/></linearGradient></defs>'
            f'<rect width="1920" height="1080" fill="url(#sf-sky)"/>{stars}'
            f'<path d="M0,900 Q480,860 960,890 T1920,880 L1920,1080 L0,1080 Z" fill="#c9d3dc" opacity=".9"/>'
            f'<path d="M0,940 Q600,915 1200,935 T1920,925 L1920,1080 L0,1080 Z" fill="#aab6c2"/>'
            + "".join(f'<path d="M{x},{905 - 4*((x//10)%3)} l-6,-60 l6,-30 l6,30 Z" fill="#2a3040" opacity=".6"/>' for x in range(60, 1900, 140)))
