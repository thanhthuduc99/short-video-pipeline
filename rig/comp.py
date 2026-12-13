"""Reusable SVG components for the full Israel film. Every function returns an SVG string.
Positions are the element's ground point (bottom centre) unless noted. `s` = scale.
Ids passed in must be unique inside a scene (prefix them with the scene id)."""
import math, random
from lib import INK
from bg import cloud, grass_tufts, pine
from bg_il import olive, cypress, palm, house, il_flag

O = f'stroke="{INK}"'
STONE = ["#ead7ad", "#e2c998", "#f0e2c0", "#d9bf8c", "#e8d2a2"]


def g(x, y, s, inner, gid=None, extra=""):
    i = f' id="{gid}"' if gid else ""
    return f'<g transform="translate({x},{y}) scale({s})"{extra}><g{i}>{inner}</g></g>'


# ------------------------------------------------------------------ skies / grounds
SKIES = {
    "day": ("#6fa6d0", "#dfeef3"), "warm": ("#7fa3c0", "#f3d3a0"), "dusk": ("#5a5f8a", "#f0a868"),
    "night": ("#0f1730", "#2f3a5e"), "dawn": ("#3f4f7a", "#f2b28a"), "smoke": ("#6b6560", "#c9b9a0"),
    "grey": ("#8c949a", "#d6d8d4"), "desert": ("#8fb8d0", "#f4dcb0"), "storm": ("#3e4450", "#8a8a86"),
}
GROUNDS = {"desert": ("#d9b98a", "#c49e6a"), "grass": ("#9fb07a", "#86995f"), "street": ("#b8b0a0", "#9e9686"),
           "snow": ("#eef1f3", "#d4dbe0"), "sand": ("#e6cc98", "#cfae74"), "dirt": ("#b39468", "#957650"),
           "grey": ("#a9a59c", "#8f8b82"), "dark": ("#3a3a40", "#2a2a30")}


def sky(pid, kind="day", sun=None, clouds=3, stars=0, seed=1):
    a, b = SKIES[kind]
    out = (f'<defs><linearGradient id="{pid}-sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
           f'<radialGradient id="{pid}-sn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff4cf" stop-opacity=".9"/><stop offset="1" stop-color="#ffe3a3" stop-opacity="0"/></radialGradient></defs>'
           f'<rect x="-400" y="-300" width="2720" height="1700" fill="url(#{pid}-sk)"/>')
    rng = random.Random(seed)
    if stars:
        out += "".join(f'<circle cx="{rng.uniform(-300,2200):.0f}" cy="{rng.uniform(-100,600):.0f}" r="{rng.uniform(1,3):.1f}" fill="#fff" opacity="{rng.uniform(.4,.9):.2f}"/>' for _ in range(stars))
    if sun:
        sx, sy, col = sun
        out += f'<circle cx="{sx}" cy="{sy}" r="260" fill="url(#{pid}-sn)"/><circle cx="{sx}" cy="{sy}" r="54" fill="{col}" opacity=".9"/>'
    for i in range(clouds):
        out += cloud(rng.uniform(100, 1800), rng.uniform(80, 260), rng.uniform(.6, 1.1), .8 if kind not in ("night", "storm", "smoke") else .35)
    return out


def ground(pid, kind="desert", y=820, hills=True, seed=2, tufts=30):
    a, b = GROUNDS[kind]
    out = ""
    if hills:
        out += (f'<path d="M-400,{y-200} Q200,{y-300} 700,{y-230} Q1200,{y-320} 1700,{y-240} Q2000,{y-280} 2400,{y-220} L2400,{y+10} L-400,{y+10} Z" fill="{b}" opacity=".45"/>'
                f'<rect x="-400" y="{y-320}" width="2720" height="240" fill="#fff" opacity=".10"/>'
                f'<path d="M-400,{y-110} Q500,{y-190} 1000,{y-130} Q1500,{y-180} 2400,{y-120} L2400,{y+10} L-400,{y+10} Z" fill="{b}" opacity=".75"/>')
    out += f'<rect x="-400" y="{y}" width="2720" height="800" fill="{a}" {O} stroke-width="5"/><rect x="-400" y="{y}" width="2720" height="16" fill="#fff" opacity=".18"/>'
    if tufts and kind in ("desert", "grass", "sand", "dirt"):
        out += grass_tufts(tufts, y + 20, 1070, seed, col="#8a8a52" if kind != "grass" else "#6f8a46")
    return out


def paper(pid, w=1920, h=1080, x=0, col="#ede4cf", seed=3):
    rng = random.Random(seed)
    return (f'<defs><radialGradient id="{pid}-pg" cx=".5" cy=".45" r=".75"><stop offset="0" stop-color="#f6efde"/><stop offset=".7" stop-color="{col}"/><stop offset="1" stop-color="#c9b993"/></radialGradient></defs>'
            f'<rect x="{x-400}" y="-300" width="{w+800}" height="{h+600}" fill="url(#{pid}-pg)"/>'
            + "".join(f'<circle cx="{rng.uniform(x, x+w):.0f}" cy="{rng.uniform(0,h):.0f}" r="{rng.uniform(40,160):.0f}" fill="#b89b6a" opacity="{rng.uniform(.03,.07):.2f}"/>' for _ in range(int(14 * w / 1920))))


# ------------------------------------------------------------------ buildings
def stone_row(x0, x1, y, seed=1, hmin=70, hmax=150, dome_p=.15, cols=None):
    rng = random.Random(seed)
    out, x = "", x0
    while x < x1:
        w = rng.uniform(70, 150)
        out += house(x, y + rng.uniform(-6, 6), w, rng.uniform(hmin, hmax), rng, col=rng.choice(cols) if cols else None, dome=rng.random() < dome_p)
        x += w - 6
    return out


def wood_house(x, y, s=1.0, col="#7a5a3e", roof="#4a3a30", snow=False, win_lit=False):
    w = 220
    logs = "".join(f'<line x1="{-w/2}" y1="{-i*24}" x2="{w/2}" y2="{-i*24}" stroke="{INK}" stroke-width="2.5" opacity=".4"/>' for i in range(1, 7))
    winc = "#f6d27a" if win_lit else "#4a5a6a"
    inner = (f'<rect x="{-w/2}" y="-160" width="{w}" height="160" fill="{col}" {O} stroke-width="5"/>{logs}'
             f'<path d="M{-w/2-30},-150 L0,-280 L{w/2+30},-150 Z" fill="{roof}" {O} stroke-width="5" stroke-linejoin="round"/>'
             + (f'<path d="M{-w/2-30},-150 L0,-280 L{w/2+30},-150 L{w/2+10},-160 L0,-260 L{-w/2-10},-160 Z" fill="#fff"/>' if snow else "")
             + f'<rect x="-80" y="-120" width="50" height="50" fill="{winc}" {O} stroke-width="4"/><rect x="30" y="-120" width="50" height="50" fill="{winc}" {O} stroke-width="4"/>'
             f'<rect x="-20" y="-80" width="40" height="80" fill="#3a2a20" {O} stroke-width="4"/>')
    return g(x, y, s, inner)


def synagogue(x, y, s=1.0):
    inner = (f'<rect x="-150" y="-260" width="300" height="260" fill="#e8dcc0" {O} stroke-width="5"/>'
             f'<path d="M-170,-260 L0,-360 L170,-260 Z" fill="#b8925c" {O} stroke-width="5"/>'
             f'<circle cx="0" cy="-200" r="40" fill="#6a8aa8" {O} stroke-width="4"/>'
             + "".join(f'<path d="M{x0},-30 L{x0},-120 Q{x0+18},-146 {x0+36},-120 L{x0+36},-30 Z" fill="#4a3a30"/>' for x0 in (-120, -18, 84))
             + f'<g transform="translate(0,-200) scale(.6)"><polygon points="0,-40 35,20 -35,20" fill="none" stroke="#f2e6c0" stroke-width="7"/><polygon points="0,40 35,-20 -35,-20" fill="none" stroke="#f2e6c0" stroke-width="7"/></g>')
    return g(x, y, s, inner)


def mosque(x, y, s=1.0, col="#e8dcc0", dome="#8f989e"):
    inner = (f'<rect x="-140" y="-180" width="280" height="180" fill="{col}" {O} stroke-width="5"/>'
             f'<path d="M-90,-180 Q-90,-300 0,-300 Q90,-300 90,-180 Z" fill="{dome}" {O} stroke-width="5"/>'
             f'<path d="M0,-300 L0,-336" stroke="#c9a03c" stroke-width="5"/>'
             f'<rect x="160" y="-360" width="34" height="360" fill="{col}" {O} stroke-width="4"/><rect x="152" y="-290" width="50" height="12" fill="{col}" {O} stroke-width="3"/>'
             f'<path d="M160,-360 L177,-400 L194,-360 Z" fill="{dome}" {O} stroke-width="3"/>'
             + "".join(f'<path d="M{x0},-20 L{x0},-100 Q{x0+16},-124 {x0+32},-100 L{x0+32},-20 Z" fill="#4a3a30"/>' for x0 in (-110, -16, 78)))
    return g(x, y, s, inner)


def church(x, y, s=1.0):
    inner = (f'<rect x="-130" y="-200" width="260" height="200" fill="#e2d2ae" {O} stroke-width="5"/><path d="M-150,-200 L0,-290 L150,-200 Z" fill="#9a5a3a" {O} stroke-width="5"/>'
             f'<rect x="-40" y="-420" width="80" height="220" fill="#e2d2ae" {O} stroke-width="5"/><path d="M-50,-420 L0,-500 L50,-420 Z" fill="#9a5a3a" {O} stroke-width="5"/>'
             f'<path d="M0,-500 L0,-550 M-16,-532 L16,-532" stroke="#c9a03c" stroke-width="6"/><path d="M-30,0 L-30,-90 Q0,-130 30,-90 L30,0 Z" fill="#4a3a30"/>')
    return g(x, y, s, inner)


def tower_block(x, y, w, h, col="url(#gl)", seed=1, lit=False, ruin=0.0):
    """Modern block. ruin 0..1 cuts the top with a jagged line and dark holes."""
    rng = random.Random(seed)
    top = y - h
    if ruin:
        cut = [(x + i * w / 6, top + h * ruin * rng.uniform(.3, 1.0)) for i in range(7)]
        d = f"M{x},{y} L" + " L".join(f"{a:.0f},{b:.0f}" for a, b in cut) + f" L{x+w},{y} Z"
    else:
        d = f"M{x},{y} L{x},{top} L{x+w},{top} L{x+w},{y} Z"
    win = ""
    for wy in range(int(top + 24), int(y - 20), 34):
        for wx in range(int(x + 14), int(x + w - 20), 30):
            if ruin and wy < top + h * ruin * 0.9:
                continue
            c = "#f6d27a" if lit and rng.random() < .45 else ("#2a2a30" if ruin and rng.random() < .3 else "#5d7b94")
            win += f'<rect x="{wx}" y="{wy}" width="16" height="20" fill="{c}"/>'
    return f'<path d="{d}" fill="{col}" {O} stroke-width="4" stroke-linejoin="round"/>{win}<rect x="{x+w-20}" y="{top + (h*ruin if ruin else 0):.0f}" width="20" height="{h - (h*ruin if ruin else 0):.0f}" fill="#000" opacity=".1"/>'


def gaza_block(x, y, w, h, seed=1, ruin=0.0, col=None):
    rng = random.Random(seed)
    c = col or rng.choice(["#d8cbb0", "#e3d7bf", "#cdbf9f", "#d9d2c2"])
    return tower_block(x, y, w, h, col=c, seed=seed, ruin=ruin)


def rubble(x, y, s=1.0, seed=1, col="#a89c88"):
    rng = random.Random(seed)
    inner = ""
    for _ in range(26):
        bx, by = rng.uniform(-200, 200), rng.uniform(-60, 0)
        w, h = rng.uniform(20, 70), rng.uniform(14, 40)
        inner += f'<rect x="{bx:.0f}" y="{by - h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{rng.choice([col, "#bdb2a0", "#8f8576"])}" {O} stroke-width="3" transform="rotate({rng.uniform(-30,30):.0f},{bx:.0f},{by:.0f})"/>'
    inner += "".join(f'<path d="M{rng.uniform(-150,150):.0f},{-rng.uniform(20,80):.0f} l{rng.uniform(-40,40):.0f},-{rng.uniform(30,70):.0f}" stroke="#5a5a60" stroke-width="5" stroke-linecap="round"/>' for _ in range(6))
    return g(x, y, s, f'<path d="M-240,0 Q-120,-90 0,-80 Q140,-100 240,0 Z" fill="#9a8f7c" {O} stroke-width="4"/>{inner}')


def tent(x, y, s=1.0, col="#efe8d4"):
    return g(x, y, s, f'<path d="M-90,0 L0,-110 L90,0 Z" fill="{col}" {O} stroke-width="5" stroke-linejoin="round"/><path d="M0,-110 L0,0" stroke="{INK}" stroke-width="3"/><path d="M-22,0 L0,-50 L22,0 Z" fill="#5a4a3a"/>')


def water_tower(x, y, s=1.0):
    return g(x, y, s, f'<path d="M-50,0 L-30,-180 M50,0 L30,-180 M-40,-90 L40,-90" stroke="#6b4a2f" stroke-width="10"/><rect x="-60" y="-260" width="120" height="90" fill="#9aa3a8" {O} stroke-width="5"/><path d="M-66,-260 L0,-300 L66,-260 Z" fill="#7c858a" {O} stroke-width="4"/>')


def watchtower(x, y, s=1.0, col="#a9a59c"):
    return g(x, y, s, f'<rect x="-30" y="-300" width="60" height="300" fill="{col}" {O} stroke-width="5"/><rect x="-60" y="-380" width="120" height="80" fill="{col}" {O} stroke-width="5"/>'
                      f'<rect x="-44" y="-362" width="88" height="24" fill="#2a2a30"/><path d="M-70,-380 L70,-380 L50,-410 L-50,-410 Z" fill="#7c787a" {O} stroke-width="4"/>')


def concrete_wall(x0, x1, y, h=300, col="#b5b0a6"):
    out = f'<rect x="{x0}" y="{y-h}" width="{x1-x0}" height="{h}" fill="{col}" {O} stroke-width="5"/>'
    out += "".join(f'<line x1="{x}" y1="{y-h}" x2="{x}" y2="{y}" stroke="{INK}" stroke-width="3" opacity=".5"/>' for x in range(int(x0), int(x1), 120))
    out += f'<rect x="{x0}" y="{y-h}" width="{x1-x0}" height="10" fill="#fff" opacity=".25"/>'
    return out


def fence(x0, x1, y, h=160, barbed=True, col="#5a5a60"):
    out = "".join(f'<rect x="{x-5}" y="{y-h}" width="10" height="{h}" fill="{col}" {O} stroke-width="2"/>' for x in range(int(x0), int(x1) + 1, 140))
    out += "".join(f'<line x1="{x0}" y1="{y - h + k*h/5:.0f}" x2="{x1}" y2="{y - h + k*h/5:.0f}" stroke="{col}" stroke-width="3"/>' for k in range(1, 5))
    if barbed:
        out += f'<path d="M{x0},{y-h-14} ' + " ".join(f"q10,-14 20,0 t20,0" for _ in range(int((x1 - x0) / 40))) + f'" fill="none" stroke="{col}" stroke-width="3"/>'
    return out


# ------------------------------------------------------------------ vehicles / weapons
def tank(x, y, s=1.0, col="#7a7a52", flip=False, gid=None):
    f = -1 if flip else 1
    inner = (f'<g transform="scale({f},1)"><rect x="-150" y="-60" width="300" height="60" rx="30" fill="#3a3a32" {O} stroke-width="5"/>'
             + "".join(f'<circle cx="{cx}" cy="-30" r="20" fill="#5a5a50" {O} stroke-width="4"/>' for cx in range(-110, 121, 55))
             + f'<path d="M-160,-60 L-130,-110 L130,-110 L170,-60 Z" fill="{col}" {O} stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M-70,-110 Q-60,-170 20,-170 Q80,-170 90,-110 Z" fill="{col}" {O} stroke-width="5"/>'
             f'<rect x="80" y="-152" width="190" height="18" rx="6" fill="{col}" {O} stroke-width="4"/><rect x="262" y="-156" width="20" height="26" fill="#3a3a32"/>'
             f'<rect x="-10" y="-186" width="40" height="18" fill="#3a3a32"/></g>')
    return g(x, y, s, inner, gid)


def jet(x, y, s=1.0, col="#9aa3a8", gid=None, rot=0):
    inner = (f'<g transform="rotate({rot})"><path d="M-140,0 Q-60,-22 100,-14 Q150,-8 170,0 Q150,8 100,14 Q-60,22 -140,0 Z" fill="{col}" {O} stroke-width="4"/>'
             f'<path d="M-20,-10 L-90,-90 L-50,-90 L40,-12 Z M-20,10 L-90,90 L-50,90 L40,12 Z" fill="{col}" {O} stroke-width="4" stroke-linejoin="round"/>'
             f'<path d="M-130,-4 L-170,-50 L-140,-50 L-100,-8 Z" fill="{col}" {O} stroke-width="4"/>'
             f'<path d="M80,-12 Q110,-24 140,-6 Z" fill="#3a4a5a" {O} stroke-width="3"/><path d="M-150,0 L-200,0" stroke="#f6c242" stroke-width="8" stroke-linecap="round" opacity=".8"/></g>')
    return g(x, y, s, inner, gid)


def ship(x, y, s=1.0, col="#5a5a60", gid=None):
    inner = (f'<path d="M-300,-40 L300,-40 L250,40 L-260,40 Z" fill="{col}" {O} stroke-width="5"/><rect x="-300" y="-40" width="600" height="14" fill="#b8322a"/>'
             f'<rect x="-160" y="-120" width="260" height="80" fill="#e8e4da" {O} stroke-width="5"/>'
             + "".join(f'<circle cx="{cx}" cy="-80" r="10" fill="#4a5a6a"/>' for cx in range(-130, 81, 40))
             + f'<rect x="-30" y="-200" width="50" height="80" fill="#2a2a30" {O} stroke-width="4"/><rect x="-30" y="-200" width="50" height="14" fill="#b8322a"/>')
    return g(x, y, s, inner, gid)


def missile(gid, col="#d6dbde"):
    """Missile pointing right, origin at nose. Animate along a path with JS."""
    return (f'<g id="{gid}"><path d="M0,0 L-30,-10 L-110,-10 L-110,10 L-30,10 Z" fill="{col}" {O} stroke-width="3"/>'
            f'<path d="M-100,-10 L-125,-26 L-120,-10 Z M-100,10 L-125,26 L-120,10 Z" fill="#8a8f96" {O} stroke-width="2"/>'
            f'<path d="M-112,-6 Q-150,0 -112,6 Z" fill="#f6c242"/></g>')


def jeep(x, y, s=1.0, col="#6b6b48"):
    return g(x, y, s, f'<rect x="-120" y="-90" width="240" height="60" rx="10" fill="{col}" {O} stroke-width="5"/><path d="M-60,-90 L-40,-140 L60,-140 L70,-90 Z" fill="none" {O} stroke-width="6"/>'
                      f'<circle cx="-70" cy="-26" r="28" fill="#2a2a2a" {O} stroke-width="4"/><circle cx="70" cy="-26" r="28" fill="#2a2a2a" {O} stroke-width="4"/>')


def truck(x, y, s=1.0, col="#7a6a4a", cover="#c9b48a"):
    return g(x, y, s, f'<rect x="-200" y="-150" width="280" height="110" fill="{cover}" {O} stroke-width="5"/><rect x="80" y="-120" width="110" height="80" fill="{col}" {O} stroke-width="5"/>'
                      f'<rect x="110" y="-110" width="50" height="34" fill="#5d7b94" {O} stroke-width="3"/><rect x="-200" y="-44" width="390" height="16" fill="#3a3a32"/>'
                      + "".join(f'<circle cx="{cx}" cy="-24" r="26" fill="#2a2a2a" {O} stroke-width="4"/>' for cx in (-150, -60, 140)))


# ------------------------------------------------------------------ fx (animated via ids)
def smoke(gid, x, y, s=1.0, col="#4a4542", n=6, seed=1):
    """v2: soft volumetric smoke (blurred puffs, warm-lit edge)."""
    rng = random.Random(seed)
    puffs = "".join(f'<circle class="{gid}-p" cx="{rng.uniform(-30,30):.0f}" cy="{-i*70:.0f}" r="{44 + i*14}" fill="{col}" opacity="{.62 - i*.07:.2f}"/>' for i in range(n))
    glow = f'<ellipse cx="0" cy="-10" rx="90" ry="50" fill="#e8955a" opacity=".25"/>'
    return (f'<filter id="{gid}-bl" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="14"/></filter>'
            + g(x, y, s, f'<g filter="url(#{gid}-bl)">{glow}{puffs}</g>', gid))


def fire(gid, x, y, s=1.0, seed=1):
    """v2 soft fire: glow blob, soft flame tongues (no outline), hot core, embers (class -em), light spill on the ground."""
    rng = random.Random(seed)
    tongues = ""
    for i in range(6):
        dx = (i - 2.5) * 26 + rng.uniform(-8, 8)
        h = rng.uniform(90, 160) * (1.15 if 1 <= i <= 4 else .8)
        w = rng.uniform(26, 38)
        tongues += f'<path class="{gid}-f" d="M{dx:.0f},{-h:.0f} Q{dx+w:.0f},{-h*0.5:.0f} {dx+w*0.7:.0f},0 L{dx-w*0.7:.0f},0 Q{dx-w:.0f},{-h*0.5:.0f} {dx:.0f},{-h:.0f} Z" fill="url(#{gid}-fg)" opacity=".92"/>'
    core = f'<ellipse class="{gid}-f" cx="0" cy="-26" rx="34" ry="30" fill="#fff0bc" opacity=".75"/>'
    embers = "".join(f'<circle class="{gid}-em" cx="{rng.uniform(-90,90):.0f}" cy="{-rng.uniform(40,120):.0f}" r="{rng.uniform(2,4.5):.1f}" fill="#ffd27a" opacity="0"/>' for _ in range(12))
    inner = (f'<defs><linearGradient id="{gid}-fg" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff5a1e"/><stop offset=".55" stop-color="#ff9a32"/><stop offset="1" stop-color="#ffd86a" stop-opacity=".2"/></linearGradient>'
             f'<radialGradient id="{gid}-gl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffb24a" stop-opacity=".75"/><stop offset=".4" stop-color="#ff7a2a" stop-opacity=".35"/><stop offset="1" stop-color="#ff6a1a" stop-opacity="0"/></radialGradient>'
             f'<filter id="{gid}-b1" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="3.2"/></filter>'
             f'<filter id="{gid}-b2" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="16"/></filter></defs>'
             f'<ellipse cx="0" cy="6" rx="260" ry="46" fill="#ff8a3a" opacity=".35" filter="url(#{gid}-b2)"/>'
             f'<ellipse cx="0" cy="-150" rx="170" ry="120" fill="#5a3a2e" opacity=".45" filter="url(#{gid}-b2)"/>'
             f'<circle cx="0" cy="-70" r="230" fill="url(#{gid}-gl)"/>'
             f'<g filter="url(#{gid}-b1)">{tongues}<ellipse cx="0" cy="-4" rx="96" ry="18" fill="#ff7a2a" opacity=".75"/><ellipse cx="0" cy="0" rx="60" ry="9" fill="#ffd27a" opacity=".45"/></g><g filter="url(#{gid}-b2)">{core}</g>{embers}')
    return g(x, y, s, inner, gid)


def candle(x, y, s=1.0, gid=None):
    return g(x, y, s, f'<circle cx="0" cy="-110" r="70" fill="#ffe7a8" opacity=".25"/><rect x="-12" y="-80" width="24" height="80" fill="#f2ead4" {O} stroke-width="4"/>'
                      f'<path d="M0,-124 Q12,-102 6,-88 Q0,-82 -6,-88 Q-12,-102 0,-124 Z" fill="#f6c242" stroke="#e07b2c" stroke-width="3"/>', gid)


def sun_rays(gid, x, y, col="#fff3c4", op=.25):
    return f'<g id="{gid}" opacity="{op}">' + "".join(f'<path d="M{x},{y} L{x + 1500*math.cos(math.radians(a)):.0f},{y + 1500*math.sin(math.radians(a)):.0f} L{x + 1500*math.cos(math.radians(a+7)):.0f},{y + 1500*math.sin(math.radians(a+7)):.0f} Z" fill="{col}"/>' for a in range(0, 360, 18)) + '</g>'


# ------------------------------------------------------------------ flags
def _star(cx, cy, r, col, pts=5):
    p = []
    for k in range(pts * 2):
        rr = r if k % 2 == 0 else r * 0.42
        a = math.radians(-90 + k * 180 / pts)
        p.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(p)}" fill="{col}"/>'


def flag(kind, w=180, h=120):
    b = lambda y0, y1, c: f'<rect x="0" y="{h*y0:.1f}" width="{w}" height="{h*(y1-y0)+.5:.1f}" fill="{c}"/>'
    v = lambda x0, x1, c: f'<rect x="{w*x0:.1f}" y="0" width="{w*(x1-x0)+.5:.1f}" height="{h}" fill="{c}"/>'
    if kind == "israel":
        body = il_flag(w, h)
        return body
    if kind == "uk":
        body = (f'<rect width="{w}" height="{h}" fill="#1f3f8f"/><path d="M0,0 L{w},{h} M{w},0 L0,{h}" stroke="#fff" stroke-width="{h*.2:.0f}"/>'
                f'<path d="M0,0 L{w},{h} M{w},0 L0,{h}" stroke="#c8202f" stroke-width="{h*.07:.0f}"/>'
                f'<path d="M{w/2},0 L{w/2},{h} M0,{h/2} L{w},{h/2}" stroke="#fff" stroke-width="{h*.33:.0f}"/><path d="M{w/2},0 L{w/2},{h} M0,{h/2} L{w},{h/2}" stroke="#c8202f" stroke-width="{h*.2:.0f}"/>')
    elif kind == "ottoman":
        body = (f'<rect width="{w}" height="{h}" fill="#c8202f"/><circle cx="{w*.42}" cy="{h/2}" r="{h*.26}" fill="#fff"/><circle cx="{w*.47}" cy="{h/2}" r="{h*.21}" fill="#c8202f"/>'
                + _star(w * .64, h / 2, h * .13, "#fff"))
    elif kind == "palestine":
        body = b(0, 1/3, "#1a1a1a") + b(1/3, 2/3, "#fbfaf5") + b(2/3, 1, "#1f8a4a") + f'<path d="M0,0 L{w*.4},{h/2} L0,{h} Z" fill="#c8202f"/>'
    elif kind == "jordan":
        body = b(0, 1/3, "#1a1a1a") + b(1/3, 2/3, "#fbfaf5") + b(2/3, 1, "#1f8a4a") + f'<path d="M0,0 L{w*.5},{h/2} L0,{h} Z" fill="#c8202f"/>' + _star(w * .17, h / 2, h * .09, "#fff", 7)
    elif kind == "egypt":
        body = b(0, 1/3, "#c8202f") + b(1/3, 2/3, "#fbfaf5") + b(2/3, 1, "#1a1a1a") + f'<path d="M{w/2-12},{h*.36} L{w/2+12},{h*.36} L{w/2+8},{h*.62} L{w/2-8},{h*.62} Z" fill="#c9a03c"/>'
    elif kind == "syria":
        body = b(0, 1/3, "#c8202f") + b(1/3, 2/3, "#fbfaf5") + b(2/3, 1, "#1a1a1a") + _star(w * .35, h / 2, h * .11, "#1f8a4a") + _star(w * .65, h / 2, h * .11, "#1f8a4a")
    elif kind == "lebanon":
        body = b(0, .25, "#c8202f") + b(.25, .75, "#fbfaf5") + b(.75, 1, "#c8202f") + f'<path d="M{w/2},{h*.3} L{w/2+24},{h*.62} L{w/2-24},{h*.62} Z" fill="#1f8a4a"/>'
    elif kind == "iran":
        body = b(0, 1/3, "#239f40") + b(1/3, 2/3, "#fbfaf5") + b(2/3, 1, "#da0000") + f'<path d="M{w/2},{h*.38} Q{w/2+14},{h*.5} {w/2},{h*.62} Q{w/2-14},{h*.5} {w/2},{h*.38} Z" fill="#da0000"/>'
    elif kind == "usa":
        body = "".join(b(i / 13, (i + 1) / 13, "#b22234" if i % 2 == 0 else "#fff") for i in range(13)) + f'<rect width="{w*.4}" height="{h*7/13:.1f}" fill="#3c3b6e"/>' + "".join(f'<circle cx="{w*.04 + (i%6)*w*.064:.0f}" cy="{h*.05 + (i//6)*h*.1:.0f}" r="{h*.018:.1f}" fill="#fff"/>' for i in range(30))
    elif kind == "un":
        body = f'<rect width="{w}" height="{h}" fill="#4b92db"/><circle cx="{w/2}" cy="{h/2}" r="{h*.28}" fill="none" stroke="#fff" stroke-width="{h*.04:.1f}"/><path d="M{w/2},{h*.22} L{w/2},{h*.78} M{w/2-h*.28},{h/2} L{w/2+h*.28},{h/2}" stroke="#fff" stroke-width="{h*.025:.1f}"/>'
    elif kind == "qatar":
        body = f'<rect width="{w}" height="{h}" fill="#8a1538"/><path d="M0,0 L{w*.3},0 ' + " ".join(f"L{w*.38},{h*(k+.5)/9:.1f} L{w*.3},{h*(k+1)/9:.1f}" for k in range(9)) + f' L0,{h} Z" fill="#fff"/>'
    else:
        body = f'<rect width="{w}" height="{h}" fill="#ccc"/>'
    return body + f'<rect width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="3"/>'


def flagpole(x, y, kind, s=1.0, gid=None, h=360, w=180, fh=120):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-6" y="{-h}" width="12" height="{h}" fill="#b9c0c6" {O} stroke-width="3"/><circle cx="0" cy="{-h-6}" r="10" fill="#c9a03c" {O} stroke-width="3"/>'
            f'<g transform="translate(6,{-h+4})"><g{" id=" + chr(34) + gid + chr(34) if gid else ""}>{flag(kind, w, fh)}</g></g></g>')


# ------------------------------------------------------------------ crowds / misc
def heads_row(pfx, x0, x1, y, s=.5, seed=1, palette=None, hw_choices=(None,), skin_choices="abcd"):
    from chars_il import head
    rng = random.Random(seed)
    out, i, x = "", 0, x0
    while x < x1:
        hw = rng.choice(hw_choices)
        out += f'<g transform="translate({x:.0f},{y + rng.uniform(-14,14):.0f}) scale({s})"><g id="{pfx}{i}"><path d="M-80,40 Q-80,150 0,150 Q80,150 80,40 Z" fill="{rng.choice(palette or ["#5a6b8a", "#8a6a4a", "#6a7a5a", "#7a5a8a", "#a8584a"])}" {O} stroke-width="5"/>{head(f"{pfx}h{i}", skin=rng.choice(skin_choices), hw=hw, hair_style=rng.choice(["short", "side", "curly"]), hair_col=rng.choice(["#3b2a20", "#5a3a22", "#2b1d14", "#8a5a35"]), mouth=rng.choice(["smirk", "flat"]))}</g></g>'
        x += 150 * s * 1.5 + rng.uniform(-10, 20)
        i += 1
    return out, i


def desk(x, y, w=900, col="#5a3a2a"):
    return (f'<rect x="{x-w/2}" y="{y}" width="{w}" height="26" fill="#3a2418" {O} stroke-width="5"/>'
            f'<rect x="{x-w/2+16}" y="{y+26}" width="{w-32}" height="300" fill="{col}" {O} stroke-width="5"/>')


def podium(x, y, s=1.0, emblem=""):
    return g(x, y, s, f'<path d="M-90,0 L-70,-220 L70,-220 L90,0 Z" fill="#7a4f30" {O} stroke-width="5"/><rect x="-100" y="-240" width="200" height="26" fill="#5a3824" {O} stroke-width="4"/>{emblem}'
                      f'<path d="M30,-240 L60,-300" stroke="#2a2a30" stroke-width="6"/><rect x="52" y="-318" width="20" height="26" rx="8" fill="#3a3a40"/>')


def screen(x, y, w, h, inner=""):
    return (f'<rect x="{x-w/2-14}" y="{y-h/2-14}" width="{w+28}" height="{h+28}" rx="12" fill="#1c1c22" {O} stroke-width="5"/>'
            f'<svg x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#2f4a6a"/>{inner}</svg>')


def frame_portrait(x, y, inner, w=300, h=380):
    return (f'<g transform="translate({x},{y})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="#8a5a2a" {O} stroke-width="6"/>'
            f'<rect x="{-w/2+22}" y="{-h/2+22}" width="{w-44}" height="{h-44}" fill="#e9e1cc" {O} stroke-width="4"/>'
            f'<svg x="{-w/2+22}" y="{-h/2+22}" width="{w-44}" height="{h-44}" viewBox="{-(w-44)/2} {-(h-44)/2} {w-44} {h-44}" overflow="hidden">{inner}</svg></g>')
