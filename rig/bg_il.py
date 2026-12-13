"""Backgrounds for the Israel demo (SVG, 1920x1080 frame, drawn a bit wider for camera moves)."""
import math, random
from lib import INK
from bg import cloud, grass_tufts, paper_bg
from chars_il import il_flag

O = f'stroke="{INK}"'
STONE = ["#ead7ad", "#e2c998", "#f0e2c0", "#d9bf8c", "#e8d2a2"]


def olive(x, y, s=1.0, seed=1):
    rng = random.Random(seed)
    trunk = (f'<path d="M{x-14*s},{y} Q{x-24*s},{y-60*s} {x-6*s},{y-110*s} Q{x-30*s},{y-140*s} {x-50*s},{y-150*s} M{x+10*s},{y} Q{x+20*s},{y-70*s} {x+4*s},{y-120*s} Q{x+30*s},{y-150*s} {x+60*s},{y-160*s}" '
             f'fill="none" stroke="#5a4634" stroke-width="{18*s:.0f}" stroke-linecap="round"/>'
             f'<path d="M{x-14*s},{y} Q{x-24*s},{y-60*s} {x-6*s},{y-110*s} M{x+10*s},{y} Q{x+20*s},{y-70*s} {x+4*s},{y-120*s}" fill="none" stroke="{INK}" stroke-width="3" opacity=".5"/>')
    blobs = ""
    for i in range(11):
        bx, by = x + rng.uniform(-120, 120) * s, y - rng.uniform(140, 240) * s
        r = rng.uniform(38, 60) * s
        c = rng.choice(["#8c9a6a", "#9aa877", "#7f8d5f", "#a7b384"])
        blobs += f'<ellipse cx="{bx:.0f}" cy="{by:.0f}" rx="{r:.0f}" ry="{r*0.72:.0f}" fill="{c}" {O} stroke-width="3.5"/>'
    leaves = "".join(f'<path d="M{x + rng.uniform(-130,130)*s:.0f},{y - rng.uniform(140,250)*s:.0f} l{8*s:.0f},-{4*s:.0f}" stroke="#d7dfc0" stroke-width="3" stroke-linecap="round"/>' for _ in range(26))
    return f'<ellipse cx="{x}" cy="{y+4}" rx="{120*s:.0f}" ry="{14*s:.0f}" fill="#000" opacity=".15"/>{trunk}{blobs}{leaves}'


def cypress(x, y, h, col="#3f5a3a"):
    w = h * 0.16
    return (f'<path d="M{x},{y-h} Q{x+w*1.3},{y-h*0.55} {x+w},{y} L{x-w},{y} Q{x-w*1.3},{y-h*0.55} {x},{y-h} Z" fill="{col}" {O} stroke-width="3.5"/>'
            f'<path d="M{x},{y-h} Q{x+w*1.3},{y-h*0.55} {x+w},{y} L{x+w*0.2},{y} Q{x+w*0.4},{y-h*0.5} {x},{y-h} Z" fill="#000" opacity=".15"/>'
            f'<rect x="{x-4}" y="{y}" width="8" height="14" fill="#5a4634"/>')


def palm(x, y, h, seed=1):
    rng = random.Random(seed)
    trunk = (f'<path d="M{x},{y} Q{x+16},{y-h*0.5} {x+6},{y-h}" fill="none" stroke="#8a6a44" stroke-width="16" stroke-linecap="round"/>'
             + "".join(f'<path d="M{x+16*math.sin(k/7*math.pi)*0.7-9:.0f},{y-h*k/8:.0f} l18,-4" stroke="{INK}" stroke-width="2.5" opacity=".5"/>' for k in range(1, 8)))
    fr = ""
    for a in (-160, -125, -90, -55, -20, 200, 160):
        r = math.radians(a)
        ex, ey = x + 6 + math.cos(r) * 110, y - h + math.sin(r) * 60 + 50
        fr += f'<path d="M{x+6},{y-h} Q{(x+6+ex)/2},{y-h-40} {ex:.0f},{ey:.0f} Q{(x+6+ex)/2},{y-h-10} {x+6},{y-h} Z" fill="#5f8a4a" {O} stroke-width="3"/>'
    return trunk + fr + f'<circle cx="{x}" cy="{y-h+8}" r="8" fill="#7a4a22"/><circle cx="{x+14}" cy="{y-h+10}" r="8" fill="#7a4a22"/>'


def house(x, y, w, h, rng, col=None, dome=False):
    c = col or rng.choice(STONE)
    out = f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{c}" {O} stroke-width="3"/><rect x="{x}" y="{y-h}" width="{w}" height="6" fill="#fff" opacity=".35"/>'
    out += f'<rect x="{x+w*0.68:.0f}" y="{y-h}" width="{w*0.32:.0f}" height="{h}" fill="#000" opacity=".08"/>'
    nwin = max(1, int(w // 34))
    for i in range(nwin):
        wx = x + (i + 0.5) * w / nwin - 7
        for wy in range(int(y - h + 18), int(y - 18), 34):
            if rng.random() < 0.7:
                out += f'<path d="M{wx:.0f},{wy+18} L{wx:.0f},{wy+6} Q{wx+7:.0f},{wy-2} {wx+14:.0f},{wy+6} L{wx+14:.0f},{wy+18} Z" fill="#4a3a30" opacity=".85"/>'
    if dome:
        out += f'<path d="M{x+w*0.3:.0f},{y-h} Q{x+w*0.5:.0f},{y-h-w*0.42:.0f} {x+w*0.7:.0f},{y-h} Z" fill="{c}" {O} stroke-width="3"/>'
    elif rng.random() < 0.35:
        out += f'<rect x="{x+w*0.2:.0f}" y="{y-h-14}" width="16" height="14" fill="#d8dcdf" {O} stroke-width="2"/>'
        out += f'<path d="M{x+w*0.7:.0f},{y-h} l0,-26 m-8,6 l16,0" stroke="{INK}" stroke-width="2"/>'
    return out


def wall(y0, y1, x0=-120, x1=2040, col="#dcc08c", towers=(), gate=None):
    out = f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{col}" {O} stroke-width="5"/>'
    rng = random.Random(5)
    for r, yy in enumerate(range(y0 + 22, y1, 22)):
        out += f'<line x1="{x0}" y1="{yy}" x2="{x1}" y2="{yy}" stroke="#a8884f" stroke-width="2"/>'
        off = 0 if r % 2 else 30
        out += "".join(f'<line x1="{xx}" y1="{yy-22}" x2="{xx}" y2="{yy}" stroke="#a8884f" stroke-width="2"/>' for xx in range(x0 + off, x1, 60))
    for _ in range(40):
        bx, by = rng.uniform(x0, x1), rng.uniform(y0 + 10, y1 - 10)
        out += f'<rect x="{bx:.0f}" y="{by:.0f}" width="58" height="20" fill="#000" opacity="{rng.uniform(.03,.08):.2f}"/>'
    out += "".join(f'<rect x="{xx}" y="{y0-26}" width="26" height="28" fill="{col}" {O} stroke-width="4"/>' for xx in range(x0, x1, 46))
    for tx in towers:
        out += (f'<rect x="{tx-70}" y="{y0-50}" width="140" height="{y1-y0+50}" fill="#d4b47c" {O} stroke-width="5"/>'
                + "".join(f'<rect x="{xx}" y="{y0-74}" width="24" height="26" fill="#d4b47c" {O} stroke-width="4"/>' for xx in range(tx - 70, tx + 70, 40))
                + f'<rect x="{tx-8}" y="{y0-10}" width="16" height="40" rx="8" fill="#4a3a30"/><rect x="{tx+30}" y="{y0-50}" width="40" height="{y1-y0+50}" fill="#000" opacity=".1"/>')
    if gate:
        gx = gate
        out += (f'<rect x="{gx-130}" y="{y0-70}" width="260" height="{y1-y0+70}" fill="#d9bc84" {O} stroke-width="5"/>'
                + "".join(f'<path d="M{xx},{y0-70} l0,-24 l12,-10 l12,10 l0,24 Z" fill="#d9bc84" {O} stroke-width="3"/>' for xx in range(gx - 130, gx + 130, 37))
                + f'<path d="M{gx-60},{y1} L{gx-60},{y0+40} Q{gx},{y0-30} {gx+60},{y0+40} L{gx+60},{y1} Z" fill="#3a2c22" {O} stroke-width="5"/>'
                f'<path d="M{gx-80},{y0+40} Q{gx},{y0-58} {gx+80},{y0+40}" fill="none" stroke="#a8884f" stroke-width="10"/>'
                f'<path d="M{gx-60},{y1} L{gx-60},{y0+40} Q{gx},{y0-30} {gx+60},{y0+40} L{gx+60},{y1}" fill="none" {O} stroke-width="5"/>')
    return out


def dome_rock(cx, by, pid="dor"):
    """Dome of the Rock, front view. by = base line."""
    out = []
    oh = 120
    top = by - oh
    out.append(f'<path d="M{cx-170},{by} L{cx-150},{top} L{cx+150},{top} L{cx+170},{by} Z" fill="#f3efe4" {O} stroke-width="5"/>')
    out.append(f'<path d="M{cx-158},{top+58} L{cx-150},{top} L{cx+150},{top} L{cx+158},{top+58} Z" fill="#2f6fa8" {O} stroke-width="4"/>')
    tiles = "".join(f'<path d="M{x},{top+8} l10,10 l-10,10 l-10,-10 Z" fill="#f0d27a" opacity=".8"/>' for x in range(cx - 140, cx + 141, 28))
    tiles += "".join(f'<rect x="{x-8}" y="{top+34}" width="16" height="18" rx="8" fill="#1d4e7e"/>' for x in range(cx - 126, cx + 127, 36))
    out.append(tiles)
    out.append(f'<line x1="{cx-60}" y1="{top}" x2="{cx-66}" y2="{by}" stroke="{INK}" stroke-width="3"/><line x1="{cx+60}" y1="{top}" x2="{cx+66}" y2="{by}" stroke="{INK}" stroke-width="3"/>')
    out.append("".join(f'<path d="M{x-12},{by-6} L{x-12},{by-40} Q{x},{by-56} {x+12},{by-40} L{x+12},{by-6} Z" fill="#cfc6b0" {O} stroke-width="3"/>' for x in range(cx - 130, cx + 131, 32)))
    out.append(f'<path d="M{cx+66},{by} L{cx+60},{top} L{cx+150},{top} L{cx+170},{by} Z" fill="#000" opacity=".12"/>')
    dt = top - 54
    out.append(f'<rect x="{cx-96}" y="{dt}" width="192" height="56" fill="#2f6fa8" {O} stroke-width="4"/>'
               + "".join(f'<rect x="{x-7}" y="{dt+12}" width="14" height="30" rx="7" fill="#f3efe4" {O} stroke-width="2"/>' for x in range(cx - 76, cx + 77, 30))
               + f'<rect x="{cx-96}" y="{dt}" width="192" height="8" fill="#f0d27a"/>')
    out.append(f'<defs><linearGradient id="{pid}-g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b8862a"/><stop offset=".35" stop-color="#f6d36a"/><stop offset=".55" stop-color="#fff2b0"/><stop offset="1" stop-color="#a87822"/></linearGradient></defs>')
    out.append(f'<path d="M{cx-104},{dt+2} Q{cx-112},{dt-110} {cx},{dt-146} Q{cx+112},{dt-110} {cx+104},{dt+2} Z" fill="url(#{pid}-g)" {O} stroke-width="5"/>')
    out.append("".join(f'<path d="M{cx + k*26},{dt} Q{cx + k*30},{dt-90} {cx},{dt-144}" fill="none" stroke="#a87822" stroke-width="2.5" opacity=".7"/>' for k in (-3, -2, -1, 1, 2, 3)))
    out.append(f'<path d="M{cx-60},{dt-60} Q{cx-40},{dt-110} {cx-10},{dt-126}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".6"/>')
    out.append(f'<path d="M{cx},{dt-146} L{cx},{dt-186}" stroke="#c9a03c" stroke-width="5"/><circle cx="{cx}" cy="{dt-160}" r="7" fill="#e3b341" {O} stroke-width="2"/>'
               f'<path d="M{cx-10},{dt-196} A12,12 0 1,0 {cx+8},{dt-182} A9,9 0 1,1 {cx-10},{dt-196} Z" fill="#e3b341" {O} stroke-width="2"/>')
    return "".join(out)


def grey_dome(cx, by, w, h, cross=True, col="#9aa3a8"):
    out = (f'<path d="M{cx-w},{by} Q{cx-w},{by-h*1.3} {cx},{by-h*1.3} Q{cx+w},{by-h*1.3} {cx+w},{by} Z" fill="{col}" {O} stroke-width="4"/>'
           f'<path d="M{cx-w*0.6},{by-h*0.4} Q{cx-w*0.5},{by-h*1.0} {cx-w*0.1},{by-h*1.15}" fill="none" stroke="#fff" stroke-width="5" opacity=".45"/>'
           + "".join(f'<path d="M{cx + k*w*0.3:.0f},{by} Q{cx + k*w*0.32:.0f},{by-h} {cx},{by-h*1.28:.0f}" fill="none" stroke="#6f777c" stroke-width="2"/>' for k in (-2, -1, 1, 2)))
    if cross:
        t = by - h * 1.3
        out += f'<path d="M{cx},{t} L{cx},{t-44} M{cx-14},{t-30} L{cx+14},{t-30}" stroke="#c9a03c" stroke-width="6" stroke-linecap="round"/>'
    return out


def sepulchre(cx, by):
    out = (f'<rect x="{cx-170}" y="{by-170}" width="340" height="170" fill="#d6c094" {O} stroke-width="5"/>'
           + "".join(f'<path d="M{x-16},{by-20} L{x-16},{by-80} Q{x},{by-104} {x+16},{by-80} L{x+16},{by-20} Z" fill="#4a3a30" {O} stroke-width="3"/>' for x in (cx - 110, cx - 60))
           + f'<rect x="{cx-170}" y="{by-170}" width="340" height="10" fill="#fff" opacity=".3"/>')
    out += f'<rect x="{cx-260}" y="{by-300}" width="90" height="300" fill="#ceb588" {O} stroke-width="5"/>'
    out += "".join(f'<path d="M{cx-232},{y} L{cx-232},{y-34} Q{cx-215},{y-52} {cx-198},{y-34} L{cx-198},{y} Z" fill="#4a3a30"/>' for y in (by - 200, by - 120))
    out += f'<rect x="{cx-266}" y="{by-310}" width="102" height="16" fill="#ceb588" {O} stroke-width="4"/>'
    out += grey_dome(cx + 70, by - 170, 110, 80) + grey_dome(cx - 70, by - 170, 60, 46)
    return out


def hurva(cx, by):
    return (f'<rect x="{cx-90}" y="{by-200}" width="180" height="200" fill="#efe4c8" {O} stroke-width="5"/>'
            + "".join(f'<path d="M{x-14},{by-30} L{x-14},{by-110} Q{x},{by-132} {x+14},{by-110} L{x+14},{by-30} Z" fill="#4a3a30" {O} stroke-width="3"/>' for x in (cx - 45, cx, cx + 45))
            + f'<rect x="{cx-80}" y="{by-290}" width="160" height="92" fill="#efe4c8" {O} stroke-width="5"/>'
            + "".join(f'<path d="M{x-11},{by-210} L{x-11},{by-266} Q{x},{by-282} {x+11},{by-266} L{x+11},{by-210} Z" fill="#7a8a96" {O} stroke-width="2"/>' for x in range(cx - 54, cx + 55, 36))
            + f'<path d="M{cx-92},{by-290} Q{cx-96},{by-420} {cx},{by-430} Q{cx+96},{by-420} {cx+92},{by-290} Z" fill="#f6f0de" {O} stroke-width="5"/>'
            f'<path d="M{cx-40},{by-330} Q{cx-36},{by-400} {cx},{by-416}" fill="none" stroke="#c9bfa3" stroke-width="4"/>'
            f'<rect x="{cx+40}" y="{by-200}" width="50" height="200" fill="#000" opacity=".08"/>'
            f'<path d="M{cx-4},{by-430} L{cx-4},{by-450} L{cx+4},{by-450} L{cx+4},{by-430} Z" fill="#c9a03c"/>')


def citadel(cx, by):
    return (f'<rect x="{cx-80}" y="{by-200}" width="160" height="200" fill="#d4b47c" {O} stroke-width="5"/>'
            + "".join(f'<rect x="{x}" y="{by-222}" width="24" height="24" fill="#d4b47c" {O} stroke-width="3"/>' for x in range(cx - 80, cx + 80, 34))
            + f'<rect x="{cx+60}" y="{by-370}" width="54" height="370" fill="#dcc08c" {O} stroke-width="5"/>'
            f'<rect x="{cx+52}" y="{by-300}" width="70" height="14" fill="#cdb07a" {O} stroke-width="3"/>'
            f'<rect x="{cx+52}" y="{by-380}" width="70" height="14" fill="#cdb07a" {O} stroke-width="3"/>'
            f'<path d="M{cx+62},{by-380} Q{cx+87},{by-440} {cx+112},{by-380} Z" fill="#cdb07a" {O} stroke-width="4"/>'
            + "".join(f'<rect x="{cx+80}" y="{y}" width="14" height="22" rx="7" fill="#4a3a30"/>' for y in (by - 260, by - 200, by - 140))
            + f'<rect x="{cx-50}" y="{by-120}" width="20" height="36" rx="10" fill="#4a3a30"/><rect x="{cx+10}" y="{by-120}" width="20" height="36" rx="10" fill="#4a3a30"/>')


def birds(pid, n, x0, y0, seed):
    rng = random.Random(seed)
    return "".join(f'<g id="{pid}{i}" transform="translate({x0 + rng.uniform(-160,160):.0f},{y0 + rng.uniform(-60,60):.0f})"><path d="M-14,0 Q-7,-8 0,0 Q7,-8 14,0" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/></g>' for i in range(n))


def jerusalem(pid="jr"):
    rng = random.Random(11)
    sky = (f'<defs><linearGradient id="{pid}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fa3c0"/><stop offset=".45" stop-color="#d9c8a2"/><stop offset=".7" stop-color="#f3d3a0"/></linearGradient>'
           f'<radialGradient id="{pid}-sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff4cf" stop-opacity=".95"/><stop offset=".25" stop-color="#ffe3a3" stop-opacity=".6"/><stop offset="1" stop-color="#ffe3a3" stop-opacity="0"/></radialGradient>'
           f'<linearGradient id="{pid}-gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9ad78"/><stop offset="1" stop-color="#a78c5c"/></linearGradient></defs>'
           f'<rect x="-200" y="-100" width="2320" height="1300" fill="url(#{pid}-sky)"/>'
           f'<circle cx="1560" cy="380" r="300" fill="url(#{pid}-sun)"/><circle cx="1560" cy="380" r="56" fill="#fff1c4" opacity=".9"/>')
    clouds = cloud(260, 150, 1.1, .85) + cloud(980, 90, .8, .7) + cloud(1780, 190, .9, .8)
    hills = (f'<path d="M-200,560 Q100,470 420,520 Q700,450 1000,505 Q1300,440 1620,500 Q1850,470 2120,520 L2120,700 L-200,700 Z" fill="#c4b392" {O} stroke-width="3" opacity=".75"/>'
             + "".join(f'<circle cx="{rng.uniform(-150,2080):.0f}" cy="{rng.uniform(520,600):.0f}" r="{rng.uniform(5,10):.0f}" fill="#9aa07a" opacity=".6"/>' for _ in range(60)))
    far = ""
    x = -160
    while x < 2080:
        w = rng.uniform(50, 110)
        far += f'<rect x="{x:.0f}" y="{rng.uniform(560,610):.0f}" width="{w:.0f}" height="120" fill="#e3cfa6" stroke="#b49a6c" stroke-width="2" opacity=".85"/>'
        x += w + rng.uniform(-10, 10)
    city = ""
    x = -150
    while x < 2080:
        w = rng.uniform(70, 150)
        h = rng.uniform(70, 150)
        city += house(x, 710 + rng.uniform(-6, 6), w, h, rng, dome=rng.random() < 0.18)
        x += w - 6
    landmarks = citadel(240, 715) + sepulchre(560, 712) + hurva(860, 715)
    mount = (f'<path d="M980,712 L1000,640 L1640,640 L1660,712 Z" fill="#d6ba86" {O} stroke-width="5"/>'
             + "".join(f'<line x1="{xx}" y1="640" x2="{xx+4}" y2="712" stroke="#a8884f" stroke-width="2"/>' for xx in range(1010, 1640, 40))
             + f'<path d="M1000,640 L1640,640" stroke="#efe2c0" stroke-width="6"/>')
    aqsa = (f'<rect x="1460" y="560" width="160" height="80" fill="#e8dcc0" {O} stroke-width="4"/>'
            + "".join(f'<path d="M{xx-10},{636} L{xx-10},{600} Q{xx},{588} {xx+10},{600} L{xx+10},636 Z" fill="#4a3a30"/>' for xx in range(1480, 1610, 28))
            + grey_dome(1540, 560, 46, 34, cross=False, col="#8f989e"))
    minaret = (f'<rect x="1690" y="470" width="30" height="240" fill="#e8dcc0" {O} stroke-width="4"/><rect x="1682" y="520" width="46" height="12" fill="#d6c79f" {O} stroke-width="3"/>'
               f'<path d="M1690,470 L1705,436 L1720,470 Z" fill="#8f989e" {O} stroke-width="3"/>')
    cyp = "".join(cypress(xx, 715, rng.uniform(150, 220)) for xx in (110, 395, 700, 1015, 1650, 1880))
    walls = wall(745, 900, towers=(150, 760, 1450, 1900), gate=1150)
    ground = (f'<path d="M-200,890 L2120,890 L2120,1200 L-200,1200 Z" fill="url(#{pid}-gr)" {O} stroke-width="5"/>'
              f'<path d="M760,1200 Q900,1000 1080,900 L1220,900 Q1180,1000 1300,1200 Z" fill="#d8c193" {O} stroke-width="4"/>'
              f'<path d="M1100,940 l30,0 M1060,1000 l40,0 M1010,1080 l50,0" stroke="#a58b5c" stroke-width="5" stroke-linecap="round"/>'
              + grass_tufts(60, 905, 1080, 3, col="#8a8a52")
              + "".join(f'<ellipse cx="{xx}" cy="{yy}" rx="{r}" ry="{r*0.55:.0f}" fill="#bfae8c" {O} stroke-width="3.5"/>' for xx, yy, r in ((420, 1010, 34), (470, 1022, 20), (1500, 1000, 40), (1560, 1016, 22), (1780, 960, 26))))
    front = olive(110, 1080, 1.35, 3) + olive(1830, 1090, 1.5, 8) + cypress(330, 1000, 260, "#36502f") + cypress(1610, 1010, 300, "#36502f")
    back = sky + clouds + hills + far + city + mount + dome_rock(1320, 640, pid + "-dor") + aqsa + minaret + landmarks + cyp
    return dict(back=back, wall=walls, front=ground + front, sky=sky + clouds, far=hills + far,
                city=city + mount + dome_rock(1320, 640, pid + "-dor") + aqsa + minaret + landmarks + cyp, ground=ground, trees=front)


def tlv_street(pid="tv"):
    """Tel Aviv 1948 street: white Bauhaus buildings with rounded balconies."""
    rng = random.Random(21)
    sky = (f'<defs><linearGradient id="{pid}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb3d6"/><stop offset="1" stop-color="#e6eef0"/></linearGradient></defs>'
           f'<rect x="-100" y="-100" width="2200" height="1300" fill="url(#{pid}-sky)"/>' + cloud(300, 140, 1.0) + cloud(1300, 100, .8) + cloud(1800, 200, .7))
    blds = ""
    for i, (x, w, h) in enumerate(((-80, 420, 560), (360, 380, 640), (760, 460, 520), (1240, 400, 600), (1660, 420, 540))):
        y = 820
        c = ["#f4f1e8", "#ece6d6", "#f6efe0"][i % 3]
        blds += f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{c}" {O} stroke-width="5"/><rect x="{x+w-60}" y="{y-h}" width="60" height="{h}" fill="#000" opacity=".07"/>'
        for fy in range(y - h + 90, y - 80, 120):
            blds += (f'<path d="M{x-14},{fy} L{x+w-80},{fy} Q{x+w-20},{fy} {x+w-20},{fy+30} Q{x+w-20},{fy+60} {x+w-80},{fy+60} L{x-14},{fy+60} Z" fill="{c}" {O} stroke-width="4"/>'
                     f'<path d="M{x-14},{fy+8} L{x+w-80},{fy+8}" stroke="#000" stroke-width="3" opacity=".12"/>')
            for wx in range(x + 30, x + w - 90, 70):
                blds += f'<rect x="{wx}" y="{fy-56}" width="44" height="46" fill="#5d7b94" {O} stroke-width="3"/><line x1="{wx+22}" y1="{fy-56}" x2="{wx+22}" y2="{fy-10}" stroke="{INK}" stroke-width="2"/>'
        blds += f'<rect x="{x+40}" y="{y-h+20}" width="22" height="{h-120}" fill="#e3dccb" {O} stroke-width="3"/>'
    flags = ""
    for k, (x, y) in enumerate(((210, 330), (590, 250), (1000, 360), (1460, 290), (1850, 350))):
        flags += f'<g transform="translate({x},{y})"><line x1="0" y1="0" x2="60" y2="-40" stroke="{INK}" stroke-width="4"/><g transform="translate(60,-40)"><g id="{pid}-bf{k}">{il_flag(110, 76)}</g></g></g>'
    bunting = "".join(f'<path d="M{x},{h} l18,30 l18,-30 Z" fill="{["#1f4fa0", "#fbfaf5"][j % 2]}" {O} stroke-width="2"/>' for j, (x, h) in enumerate((xx, 180 + 26 * math.sin(xx / 300)) for xx in range(-60, 2000, 40)))
    bunting = f'<path d="M-60,180 Q960,240 2000,180" fill="none" stroke="{INK}" stroke-width="3"/>' + bunting
    street = (f'<rect x="-100" y="815" width="2200" height="400" fill="#b8b0a0" {O} stroke-width="5"/><rect x="-100" y="815" width="2200" height="40" fill="#d6cfbf" {O} stroke-width="4"/>'
              + "".join(f'<line x1="{x}" y1="815" x2="{x}" y2="855" stroke="#a69e8e" stroke-width="3"/>' for x in range(-100, 2100, 80)))
    trees = "".join(f'<rect x="{x-7}" y="700" width="14" height="120" fill="#6a5040" {O} stroke-width="3"/><circle cx="{x}" cy="680" r="70" fill="#6f9a52" {O} stroke-width="4"/><circle cx="{x-30}" cy="660" r="40" fill="#82ad62" {O} stroke-width="3"/>' for x in (330, 1150, 1610))
    return sky + blds + bunting + trees + flags + street


def dusty_road(pid="dr"):
    rng = random.Random(31)
    sky = (f'<defs><linearGradient id="{pid}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8c8a86"/><stop offset=".6" stop-color="#d9b991"/><stop offset="1" stop-color="#e6c79a"/></linearGradient></defs>'
           f'<rect x="-100" y="-100" width="2200" height="1300" fill="url(#{pid}-sky)"/>'
           f'<circle cx="1400" cy="300" r="60" fill="#f3d9a6" opacity=".7"/>')
    smoke = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#6b625a" opacity=".35"/>' for x, y, r in ((300, 380, 70), (360, 330, 90), (430, 280, 80), (500, 230, 70)))
    hills = (f'<path d="M-100,560 Q300,470 700,540 Q1100,460 1500,530 Q1800,490 2100,540 L2100,760 L-100,760 Z" fill="#c2a57a" {O} stroke-width="4"/>'
             f'<path d="M-100,640 Q400,580 900,630 Q1400,580 2100,640 L2100,800 L-100,800 Z" fill="#b39468" {O} stroke-width="4"/>')
    village = ""
    for i in range(9):
        x = 160 + i * 52 + rng.uniform(-10, 10)
        y = 520 + abs(i - 4) * 6
        village += f'<rect x="{x:.0f}" y="{y:.0f}" width="48" height="40" fill="#d8c3a0" {O} stroke-width="3"/><rect x="{x+16:.0f}" y="{y+16:.0f}" width="12" height="24" fill="#4a3a30"/>'
    village += f'<path d="M370,{512} Q395,{470} 420,512 Z" fill="#d8c3a0" {O} stroke-width="3"/><rect x="430" y="440" width="18" height="80" fill="#d8c3a0" {O} stroke-width="3"/>'
    olives = "".join(olive(x, y, s, k) for k, (x, y, s) in enumerate(((900, 640, .45), (1050, 630, .4), (1700, 620, .5), (1850, 650, .4))))
    road = (f'<path d="M-100,1200 L-100,860 Q600,780 1100,760 Q1600,740 2100,770 L2100,1200 Z" fill="#c9a877" {O} stroke-width="5"/>'
            f'<path d="M-100,900 Q600,820 1100,800 Q1600,780 2100,810" fill="none" stroke="#b08e5e" stroke-width="6" stroke-dasharray="30 26"/>'
            + "".join(f'<ellipse cx="{rng.uniform(-80,2080):.0f}" cy="{rng.uniform(880,1060):.0f}" rx="{rng.uniform(8,22):.0f}" ry="5" fill="#a88a5a" opacity=".6"/>' for _ in range(40))
            + grass_tufts(30, 880, 1060, 4, col="#8a7a4a"))
    return sky + smoke + hills + village + olives + road


def hall_1948():
    pat = ('<defs><pattern id="h48-wp" width="70" height="70" patternUnits="userSpaceOnUse"><rect width="70" height="70" fill="#d9ccb0"/>'
           '<path d="M35,10 L60,35 L35,60 L10,35 Z" fill="none" stroke="#c4b591" stroke-width="2"/></pattern>'
           '<linearGradient id="h48-wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4f30"/><stop offset="1" stop-color="#5a3824"/></linearGradient></defs>')
    wallr = f'<rect x="-100" y="-100" width="2200" height="900" fill="url(#h48-wp)"/>'
    flag = lambda x: (f'<g transform="translate({x},40)"><rect x="-8" y="-60" width="16" height="70" fill="#c9a03c" {O} stroke-width="3"/>'
                      f'<g transform="rotate(90) translate(0,-150)">{il_flag(560, 300)}</g>'
                      + "".join(f'<path d="M{dx},10 L{dx},570" stroke="#000" stroke-width="16" opacity=".05"/>' for dx in (-110, -40, 30, 100)) + '</g>')
    portrait = (f'<g transform="translate(960,330)"><rect x="-150" y="-200" width="300" height="380" fill="#8a5a2a" {O} stroke-width="6"/><rect x="-126" y="-176" width="252" height="332" fill="#e9e1cc" {O} stroke-width="4"/>'
                f'<ellipse cx="0" cy="-30" rx="70" ry="82" fill="#d9c8a8" {O} stroke-width="4"/>'
                f'<path d="M-62,-40 Q-70,60 0,110 Q70,60 62,-40 Q40,10 0,6 Q-40,10 -62,-40 Z" fill="#3a2a20" {O} stroke-width="4"/>'
                f'<path d="M-66,-60 Q-60,-120 0,-118 Q60,-120 66,-60 Q40,-90 0,-86 Q-40,-90 -66,-60 Z" fill="#3a2a20"/>'
                f'<path d="M-110,156 Q-110,110 -60,96 L60,96 Q110,110 110,156 Z" fill="#2a2a30"/>'
                f'<circle cx="-24" cy="-36" r="5" fill="#2b2622"/><circle cx="24" cy="-36" r="5" fill="#2b2622"/></g>')
    return pat + wallr + flag(560) + flag(1360) + portrait


def ancient_city(pid="ac"):
    rng = random.Random(41)
    sky = (f'<defs><linearGradient id="{pid}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9b77a"/><stop offset="1" stop-color="#f6e0b0"/></linearGradient></defs>'
           f'<rect x="-100" y="-100" width="2200" height="1300" fill="url(#{pid}-sky)"/><circle cx="300" cy="260" r="70" fill="#fff0c4" opacity=".85"/>')
    hill = (f'<path d="M-100,1200 L-100,640 Q300,430 700,470 Q1100,420 1400,600 Q1700,700 2100,700 L2100,1200 Z" fill="#c9a46c" {O} stroke-width="5"/>'
            f'<path d="M-100,760 Q400,640 900,680 Q1500,720 2100,780" fill="none" stroke="#a88050" stroke-width="5" opacity=".6"/>')
    city = ""
    for i in range(26):
        x = 120 + (i % 13) * 82 + rng.uniform(-8, 8)
        y = 560 - (abs((i % 13) - 6)) * -8 + (i // 13) * 70
        w = rng.uniform(64, 90)
        city += (f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="64" fill="{rng.choice(["#d9b98a", "#cfae7c", "#e2c597"])}" {O} stroke-width="3"/>'
                 f'<rect x="{x+w/2-8:.0f}" y="{y+30:.0f}" width="16" height="34" fill="#4a3424"/><rect x="{x-4:.0f}" y="{y-6:.0f}" width="{w+8:.0f}" height="8" fill="#8a6a44"/>')
    walls = (f'<path d="M60,720 L60,560 L1280,560 L1280,720" fill="none" stroke="#a88050" stroke-width="0"/>'
             f'<rect x="60" y="690" width="1220" height="90" fill="#c9a46c" {O} stroke-width="5"/>'
             + "".join(f'<rect x="{x}" y="668" width="30" height="26" fill="#c9a46c" {O} stroke-width="4"/>' for x in range(60, 1280, 52))
             + "".join(f'<line x1="60" y1="{y}" x2="1280" y2="{y}" stroke="#a88050" stroke-width="2"/>' for y in (712, 734, 756))
             + f'<rect x="600" y="640" width="140" height="140" fill="#c09a62" {O} stroke-width="5"/><path d="M630,780 L630,710 Q670,670 710,710 L710,780 Z" fill="#3a2a1e"/>')
    palace = (f'<rect x="760" y="420" width="260" height="140" fill="#e6cfa0" {O} stroke-width="5"/>'
              + "".join(f'<rect x="{x}" y="450" width="18" height="110" fill="#d0b480" {O} stroke-width="3"/>' for x in range(780, 1010, 40))
              + f'<path d="M740,420 L1040,420 L1020,396 L760,396 Z" fill="#b8925c" {O} stroke-width="4"/>')
    tents = "".join(f'<path d="M{x-60},900 L{x},830 L{x+60},900 Z" fill="#8a5a3a" {O} stroke-width="4"/><path d="M{x},830 L{x},900" stroke="{INK}" stroke-width="3"/>' for x in (1500, 1660))
    palms = palm(1420, 880, 280, 1) + palm(1820, 900, 320, 2) + palm(110, 900, 260, 3)
    return sky + hill + city + palace + walls + tents + palms


def modern_city(pid="mc"):
    rng = random.Random(51)
    sky = (f'<defs><linearGradient id="{pid}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5f9fd0"/><stop offset="1" stop-color="#d8ebf2"/></linearGradient>'
           f'<linearGradient id="{pid}-gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9cc3dc"/><stop offset=".5" stop-color="#cfe4ee"/><stop offset="1" stop-color="#7aa6c2"/></linearGradient></defs>'
           f'<rect x="-100" y="-100" width="2200" height="1300" fill="url(#{pid}-sky)"/>' + cloud(1500, 160, .9) + cloud(500, 120, .7))
    towers = ""
    for x, w, h in ((60, 150, 520), (240, 120, 640), (380, 170, 470), (1300, 140, 600), (1470, 180, 700), (1680, 150, 520), (1850, 140, 430)):
        towers += f'<rect x="{x}" y="{760-h}" width="{w}" height="{h}" fill="url(#{pid}-gl)" {O} stroke-width="5"/>'
        towers += "".join(f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y}" stroke="#5d84a0" stroke-width="2"/>' for y in range(760 - h + 30, 760, 30))
        towers += "".join(f'<line x1="{xx}" y1="{760-h}" x2="{xx}" y2="760" stroke="#5d84a0" stroke-width="2"/>' for xx in range(x + 30, x + w, 30))
        towers += f'<path d="M{x+10},{760-h+20} L{x+w*0.5:.0f},{760-h+20} L{x+10},{760-h+h*0.4:.0f} Z" fill="#fff" opacity=".3"/>'
    knesset = (f'<rect x="580" y="560" width="660" height="200" fill="#efe9da" {O} stroke-width="6"/>'
               f'<rect x="560" y="540" width="700" height="30" fill="#e2dac6" {O} stroke-width="5"/>'
               + "".join(f'<rect x="{x}" y="570" width="34" height="190" fill="#e2dac6" {O} stroke-width="4"/><rect x="{x+34}" y="590" width="26" height="170" fill="#7c8a8f" opacity=".55"/>' for x in range(590, 1230, 60))
               + f'<path d="M520,760 L1300,760 L1340,800 L480,800 Z" fill="#d6cdb6" {O} stroke-width="5"/>')
    pole = f'<rect x="900" y="300" width="10" height="250" fill="#b9c0c6" {O} stroke-width="3"/><g transform="translate(910,304)"><g id="{pid}-flag">{il_flag(180, 124)}</g></g>'
    ground = (f'<rect x="-100" y="790" width="2200" height="400" fill="#9fb07a" {O} stroke-width="5"/>'
              f'<path d="M-100,860 L2100,860" stroke="#8a9a66" stroke-width="6"/>' + grass_tufts(40, 820, 1060, 7, col="#7a9050")
              + "".join(cypress(x, 800, 150, "#4f7a46") for x in (520, 1330, 1420)))
    return sky + towers + knesset + pole + ground


def clock(cid, x, y, r=230):
    nums = ["XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
    face = "".join(f'<text x="{x + math.sin(math.radians(i*30))*(r-52):.0f}" y="{y - math.cos(math.radians(i*30))*(r-52) + 14:.0f}" text-anchor="middle" font-family="EB Garamond, serif" font-weight="700" font-size="40" fill="{INK}">{n}</text>' for i, n in enumerate(nums))
    ticks = "".join(f'<line x1="{x + math.sin(math.radians(i*6))*(r-16):.1f}" y1="{y - math.cos(math.radians(i*6))*(r-16):.1f}" x2="{x + math.sin(math.radians(i*6))*(r-(30 if i % 5 == 0 else 22)):.1f}" y2="{y - math.cos(math.radians(i*6))*(r-(30 if i % 5 == 0 else 22)):.1f}" stroke="{INK}" stroke-width="{5 if i % 5 == 0 else 2}"/>' for i in range(60))
    return (f'<rect x="{x-r-40}" y="{y-r-60}" width="{2*r+80}" height="{2*r+480}" rx="30" fill="#6b4226" {O} stroke-width="6"/>'
            f'<rect x="{x-r-24}" y="{y-r-44}" width="{2*r+48}" height="{2*r+448}" rx="22" fill="none" stroke="#c9a03c" stroke-width="4"/>'
            f'<rect x="{x-90}" y="{y+r+40}" width="180" height="340" rx="14" fill="#2a1a12" {O} stroke-width="5"/>'
            f'<g transform="translate({x},{y+r+50})"><g id="{cid}-pend"><line x1="0" y1="0" x2="0" y2="250" stroke="#c9a03c" stroke-width="6"/><circle cx="0" cy="270" r="40" fill="#e3b341" {O} stroke-width="5"/><circle cx="-10" cy="260" r="12" fill="#fff4c4" opacity=".7"/></g></g>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f4ecd8" {O} stroke-width="8"/><circle cx="{x}" cy="{y}" r="{r-8}" fill="none" stroke="#c9a03c" stroke-width="5"/>{ticks}{face}'
            f'<g transform="translate({x},{y})"><g id="{cid}-h"><path d="M-8,20 L0,-120 L8,20 Z" fill="{INK}"/></g><g id="{cid}-m"><path d="M-6,24 L0,-185 L6,24 Z" fill="{INK}"/></g>'
            f'<circle r="14" fill="#c9a03c" {O} stroke-width="4"/></g>')
