import re
"""v2 painterly perspective sets (client style). One-point perspective, 3+ depth layers,
far layers blurred with haze between them, directional light, soft shadow sides, glowing windows.
World -> screen: sx = vx + X/(1+z), sy = vy + (G - Y)/(1+z) where G = ground offset below the horizon at z=0."""
import math, random
from bg_il import jerusalem, olive, cypress, palm

LINE = "#4a3a30"


class Persp:
    def __init__(self, vx=960, vy=520, G=560):
        self.vx, self.vy, self.G = vx, vy, G

    def p(self, X, Y, z):
        k = 1 / (1 + z)
        return self.vx + X * k, self.vy + (self.G - Y) * k

    def quad(self, pts, fill, stroke=None, sw=1.5, op=1):
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in (self.p(*q) for q in pts)) + " Z"
        st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ""
        return f'<path d="{d}" fill="{fill}"{st} opacity="{op}"/>'

    def scale(self, z):
        return 1 / (1 + z)

    def ground_y(self, z):
        return self.vy + self.G / (1 + z)


def blur(pid, svg, sd):
    if sd < 3:  # v3: only far layers stay soft; mid/near stay crisp
        sd = round(sd * .25, 2)
    if sd <= .3:
        return svg
    return f'<filter id="{pid}" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="{sd}"/></filter><g filter="url(#{pid})">{svg}</g>'


def haze(pid, y0, y1, col="#f2e6d0", op=.35):
    return (f'<defs><linearGradient id="{pid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity="0"/>'
            f'<stop offset=".55" stop-color="{col}" stop-opacity="{op}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs>'
            f'<rect x="-400" y="{y0}" width="2720" height="{y1-y0}" fill="url(#{pid})"/>')


def sky(pid, top, mid, bot, sun=None, glow="#ffe2a8", clouds=((300, 160, 1.1), (1250, 110, .9), (1720, 230, .7)), stars=0, cloud_col="#fbf3e6"):
    out = (f'<defs><linearGradient id="{pid}-s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset=".55" stop-color="{mid}"/><stop offset="1" stop-color="{bot}"/></linearGradient>'
           f'<radialGradient id="{pid}-g" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{glow}" stop-opacity=".9"/><stop offset=".3" stop-color="{glow}" stop-opacity=".35"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient>'
           f'<filter id="{pid}-cb" x="-50%" y="-80%" width="200%" height="260%"><feGaussianBlur stdDeviation="14"/></filter></defs>'
           f'<rect x="-400" y="-300" width="2720" height="1700" fill="url(#{pid}-s)"/>')
    rng = random.Random(pid)
    if stars:
        out += "".join(f'<circle cx="{rng.uniform(-200,2100):.0f}" cy="{rng.uniform(-50,520):.0f}" r="{rng.uniform(.8,2.4):.1f}" fill="#fff" opacity="{rng.uniform(.3,.85):.2f}"/>' for _ in range(stars))
    if sun:
        sx, sy, r = sun
        out += f'<circle cx="{sx}" cy="{sy}" r="{r*6}" fill="url(#{pid}-g)"/><circle cx="{sx}" cy="{sy}" r="{r}" fill="#fff6dc" opacity=".95"/>'
    for cx, cy, s in clouds:
        out += (f'<g transform="translate({cx},{cy}) scale({s})" filter="url(#{pid}-cb)">'
                + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{cloud_col}" opacity=".85"/>' for x, y, rx, ry in ((-110, 10, 110, 36), (-20, -24, 110, 52), (90, 0, 120, 40), (0, 20, 190, 26)))
                + '</g>')
    return out


def rays(pid, x, y, col="#fff2cf", op=.14, a0=40, a1=140, n=7, length=1600):
    rng = random.Random(pid)
    out = f'<filter id="{pid}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="18"/></filter><g filter="url(#{pid})" opacity="{op}">'
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * (i + rng.uniform(.1, .9)) / n)
        w = math.radians(rng.uniform(2, 5))
        out += f'<path d="M{x},{y} L{x + length*math.cos(a - w):.0f},{y + length*math.sin(a - w):.0f} L{x + length*math.cos(a + w):.0f},{y + length*math.sin(a + w):.0f} Z" fill="{col}"/>'
    return out + "</g>"


def glow(x, y, r, col="#ffcf7a", op=.55):
    return (f'<radialGradient id="gw{int(x)}_{int(y)}_{int(r)}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#gw{int(x)}_{int(y)}_{int(r)})"/>')


def soft_smoke(pid, x, y, s=1.0, col="#3e3632", lit="#e48a4a", n=7, seed=1, sd=16):
    rng = random.Random(seed)
    puffs = "".join(f'<ellipse cx="{rng.uniform(-40,40) + i*rng.uniform(-6,12):.0f}" cy="{-i*80:.0f}" rx="{60 + i*22}" ry="{48 + i*16}" fill="{col}" opacity="{.7 - i*.07:.2f}"/>' for i in range(n))
    return (f'<filter id="{pid}" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="{sd}"/></filter>'
            f'<g transform="translate({x},{y}) scale({s})"><g id="{pid}-g" filter="url(#{pid})"><ellipse cx="0" cy="0" rx="120" ry="60" fill="{lit}" opacity=".5"/>{puffs}</g></g>')


# ------------------------------------------------------------------ street (one-point perspective)
PAL = {
    "tlv": dict(wall=["#efe9dc", "#e8e0cf", "#f3eee3"], shade="#b9b0a0", win="#6d8aa0", lit="#ffd98a", roof="#d8cfbe", road="#a8a092", walk="#cfc6b4"),
    "gaza": dict(wall=["#d9cdb2", "#cfc2a4", "#e2d6bd"], shade="#a89a7e", win="#4c4a46", lit="#ffcf86", roof="#c4b698", road="#b9a988", walk="#cdbd9c"),
    "stone": dict(wall=["#e6d2a6", "#dcc596", "#ecdcb8"], shade="#b8a070", win="#5a4636", lit="#ffcf7a", roof="#cdb486", road="#c7b083", walk="#d6c194"),
    "wood": dict(wall=["#7a5a3e", "#6b4e36", "#86644a"], shade="#4a3626", win="#2a2a34", lit="#ffbe63", roof="#4a3a30", road="#5a5a5e", walk="#6a665e"),
    "modern": dict(wall=["#c9d6de", "#b8c8d2", "#d6e0e6"], shade="#8fa2ae", win="#5e7d94", lit="#ffe0a0", roof="#a8b8c2", road="#8c8c90", walk="#b4b2aa"),
}


def street(pid, P, style="tlv", lit=.2, ruin=0.0, seed=3, X=760, depth=9.0, night=False, flags=False, balcony=True):
    """Two rows of buildings along a road receding to the vanishing point. Returns (far, mid, near) svg layers."""
    rng = random.Random(seed)
    pal = PAL[style]
    layers = {"far": [], "mid": [], "near": []}
    road = P.quad([(-X, 0, 0), (X, 0, 0), (X, 0, 60), (-X, 0, 60)], pal["road"])
    walk_l = P.quad([(-X - 400, 0, 0), (-X, 0, 0), (-X, 0, 60), (-X - 400, 0, 60)], pal["walk"])
    walk_r = P.quad([(X, 0, 0), (X + 400, 0, 0), (X + 400, 0, 60), (X, 0, 60)], pal["walk"])
    lines = "".join(P.quad([(xx - 8, 0, z), (xx + 8, 0, z), (xx + 8, 0, z + .5), (xx - 8, 0, z + .5)], "#e8e2d2", op=.7) for xx in (0,) for z in [i * 1.2 for i in range(30)])
    layers["near"].append(road + walk_l + walk_r + lines)
    for side in (-1, 1):
        z = 0.0
        while z < depth:
            dz = rng.uniform(.6, 1.3)
            H = rng.uniform(380, 760) * (1 if not ruin else rng.uniform(.5, 1))
            W = rng.uniform(260, 420)
            x0 = side * X
            wall = rng.choice(pal["wall"])
            band = "far" if z > 3.5 else ("mid" if z > 1.0 else "near")
            g = []
            # facade facing the street (side wall in perspective)
            g.append(P.quad([(x0, 0, z), (x0, 0, z + dz), (x0, H, z + dz), (x0, H, z)], wall if side > 0 else pal["shade"], LINE if band == "near" else None, 1.6))
            # front face toward camera
            g.append(P.quad([(x0, 0, z), (x0 + side * W, 0, z), (x0 + side * W, H, z), (x0, H, z)], wall, LINE if band == "near" else None, 1.6))
            sq = lambda u0, u1, h0, h1, col, ln=None, w=1.0: P.quad([(x0, h0, z + dz * u0), (x0, h0, z + dz * u1), (x0, h1, z + dz * u1), (x0, h1, z + dz * u0)], col, ln, w)
            fq = lambda a0, a1, h0, h1, col, ln=None, w=1.0: P.quad([(x0 + side * a0, h0, z), (x0 + side * a1, h0, z), (x0 + side * a1, h1, z), (x0 + side * a0, h1, z)], col, ln, w)
            ln = LINE if band != "far" else None
            frame = _shade(wall, .78)
            if style in ("stone", "gaza", "wood") and band != "far":
                for hh in range(36, int(H), 36):
                    a, b = P.p(x0, hh, z), P.p(x0, hh, z + dz)
                    g.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="#000" stroke-width="1" opacity=".13"/>')
                    a, b = P.p(x0, hh, z), P.p(x0 + side * W, hh, z)
                    g.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="#000" stroke-width="1" opacity=".13"/>')
            shut = rng.choice(["#4f7a6a", "#5a7a9a", "#7a5a3e", "#3e5a6e"])
            for f in (.12, .44, .76):
                for wy in range(150, int(H) - 70, 120):
                    c = pal["lit"] if rng.random() < lit else pal["win"]
                    if ruin and wy > H * .55 and rng.random() < .5:
                        c = "#2a2620"
                    g.append(sq(f - .015, f + .175, wy - 8, wy + 66, frame))
                    g.append(sq(f, f + .16, wy, wy + 58, c, ln, .8))
                    g.append(sq(f - .025, f + .185, wy - 14, wy - 6, _shade(wall, .62)))
                    if band != "far":
                        a, b = P.p(x0, wy + 29, z + dz * (f + .08)), P.p(x0, wy + 29, z + dz * (f + .08))
                        m0, m1 = P.p(x0, wy, z + dz * (f + .08)), P.p(x0, wy + 58, z + dz * (f + .08))
                        g.append(f'<path d="M{m0[0]:.1f},{m0[1]:.1f} L{m1[0]:.1f},{m1[1]:.1f}" stroke="{frame}" stroke-width="{max(1, 3*P.scale(z)):.1f}"/>')
                        if style in ("stone", "gaza") and rng.random() < .55:
                            g.append(sq(f - .06, f - .005, wy, wy + 58, shut, ln, .6))
                            g.append(sq(f + .165, f + .22, wy, wy + 58, shut, ln, .6))
                    if c == pal["lit"] and band != "far":
                        sx, sy = P.p(x0, wy + 30, z + dz * (f + .08))
                        g.append(glow(sx, sy, 70 * P.scale(z), pal["lit"], .38))
                    if balcony and style in ("tlv", "modern") and (wy // 120) % 2 == 1:
                        g.append(sq(f - .05, f + .23, wy - 16, wy - 6, "#f6f2ea", ln, .8))
                        rail = "".join((lambda p0, p1: f'<path d="M{p0[0]:.1f},{p0[1]:.1f} L{p1[0]:.1f},{p1[1]:.1f}" stroke="#5a5a5a" stroke-width="1" opacity=".6"/>')(P.p(x0, wy - 6, z + dz * u), P.p(x0, wy + 22, z + dz * u)) for u in [f - .05 + k * .028 for k in range(11)])
                        g.append(rail)
            # ground floor on the street facade: door with arch or shop with awning
            if band != "far":
                if style in ("stone", "gaza", "wood"):
                    pts = [(x0, 0, z + dz * .55), (x0, 120, z + dz * .55)] + [(x0, 120 + 46 * math.sin(math.pi * k / 8), z + dz * (.55 + .2 * k / 8)) for k in range(9)] + [(x0, 0, z + dz * .75)]
                    g.append(P.quad(pts, "#3a2c24", ln, 1))
                    g.append(P.quad([(x0, 0, z + dz * .52), (x0, 0, z + dz * .78), (x0, 10, z + dz * .78), (x0, 10, z + dz * .52)], _shade(wall, .6)))
                else:
                    g.append(sq(.08, .92, 16, 120, "#3a3c40", ln, .8))
                    g.append(sq(.1, .9, 20, 112, "#6d8aa0" if not lit else pal["lit"], None))
                    aw = rng.choice(["#b8584a", "#3a6a8a", "#5a8a5a", "#c9a03c"])
                    g.append(P.quad([(x0, 150, z + dz * .06), (x0, 150, z + dz * .94), (x0 - side * 70, 118, z + dz * .94), (x0 - side * 70, 118, z + dz * .06)], aw, ln, .8))
                    for u in [.06 + k * .11 for k in range(8)]:
                        a, b = P.p(x0, 150, z + dz * u), P.p(x0 - side * 70, 118, z + dz * u)
                        g.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="#fff" stroke-width="{max(1, 4*P.scale(z)):.1f}" opacity=".35"/>')
            # windows on the front face
            for wx in range(40, int(W) - 70, 110):
                for wy in range(150, int(H) - 70, 120):
                    c = pal["lit"] if rng.random() < lit else pal["win"]
                    g.append(fq(wx - 6, wx + 66, wy - 8, wy + 70, frame))
                    g.append(fq(wx, wx + 60, wy, wy + 64, c, ln, .8))
                    g.append(fq(wx - 10, wx + 70, wy - 14, wy - 6, _shade(wall, .62)))
            # roof clutter
            if band != "far" and not ruin:
                if style in ("tlv", "gaza", "modern"):
                    tx = x0 + side * rng.uniform(40, W - 120)
                    g.append(P.quad([(tx, H + 18, z), (tx + side * 70, H + 18, z), (tx + side * 70, H + 80, z), (tx, H + 80, z)], "#c9ccd0" if style != "gaza" else "#2a2a30", ln, .8))
                    a, b = P.p(tx + side * 35, H + 80, z), P.p(tx + side * 35, H + 140, z)
                    g.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} M{b[0]-14*P.scale(z):.1f},{b[1]:.1f} L{b[0]+14*P.scale(z):.1f},{b[1]:.1f}" stroke="#4a4a4a" stroke-width="{max(1, 3*P.scale(z)):.1f}"/>')
            # roof edge highlight
            g.append(P.quad([(x0, H, z), (x0 + side * W, H, z), (x0 + side * W, H + 18, z), (x0, H + 18, z)], pal["roof"]))
            if ruin:
                for _ in range(3):
                    rx = x0 + side * rng.uniform(0, W)
                    sx, sy = P.p(rx, 0, z + rng.uniform(0, dz))
                    g.append(f'<ellipse cx="{sx:.0f}" cy="{sy:.0f}" rx="{90*P.scale(z):.0f}" ry="{26*P.scale(z):.0f}" fill="#9a8c74" opacity=".9"/>')
            layers[band].insert(0, "".join(g))
            z += dz
    for side in (-1, 1):
        for zz in [.6 + k * 1.4 for k in range(6)]:
            band = "near" if zz < 1.0 else ("mid" if zz < 3.5 else "far")
            layers[band].append(lamp_post(P, side * (X - 40), zz, lit=night or lit > .3))
        for zz in (.35, 1.2, 2.2):
            kind = rng.choice(("crate", "barrel", "bin", "plant"))
            layers["near" if zz < 1.0 else "mid"].append(prop(P, kind, side * (X + rng.uniform(60, 220)), zz, seed=int(zz * 10) + side))
    curb = "".join((lambda a, b: f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="#000" stroke-width="2" opacity=".22"/>')(P.p(sd * X, 0, 0), P.p(sd * X, 0, 30)) for sd in (-1, 1))
    layers["near"].insert(1, curb)
    return layers


# ------------------------------------------------------------------ interior room
def room(pid, P, wall="#c9b48e", floor="#7a5236", ceiling="#5a4030", W=1100, H=900, depth=4.0, planks=True, beams=True, wainscot="#6b4a32", lamps=(), windows=(), furnish=True):
    """Box room: back wall at z=depth. Returns (back, near) svg."""
    out = []
    out.append(P.quad([(-W, H, depth), (W, H, depth), (W, 0, depth), (-W, 0, depth)], wall))
    out.append(P.quad([(-W, 0, 0), (-W, 0, depth), (-W, H, depth), (-W, H, 0)], _shade(wall, .82)))
    out.append(P.quad([(W, 0, 0), (W, 0, depth), (W, H, depth), (W, H, 0)], _shade(wall, .9)))
    out.append(P.quad([(-W, H, 0), (W, H, 0), (W, H, depth), (-W, H, depth)], ceiling))
    out.append(P.quad([(-W, 0, 0), (W, 0, 0), (W, 0, depth), (-W, 0, depth)], floor))
    if planks:
        for i in range(-10, 11):
            x = i * W / 10
            a, b = P.p(x, 0, 0), P.p(x, 0, depth)
            out.append(f'<path d="M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f}" stroke="#000" stroke-width="2" opacity=".18"/>')
    if wainscot:
        for side in (-1, 1):
            out.append(P.quad([(side * W, 0, 0), (side * W, 0, depth), (side * W, 260, depth), (side * W, 260, 0)], wainscot, op=.85))
        out.append(P.quad([(-W, 0, depth), (W, 0, depth), (W, 260, depth), (-W, 260, depth)], wainscot, op=.85))
    if beams:
        for z in (0.4, 1.0, 1.8, 2.8):
            out.append(P.quad([(-W, H, z), (W, H, z), (W, H - 40, z), (-W, H - 40, z)], _shade(ceiling, .7)))
    for (x, y, z) in windows:
        out.append(P.quad([(x - 176, y - 16, depth), (x + 176, y - 16, depth), (x + 176, y + 276, depth), (x - 176, y + 276, depth)], "#e8e0cc", LINE, 1.2))
        out.append(P.quad([(x - 160, y, depth), (x + 160, y, depth), (x + 160, y + 260, depth), (x - 160, y + 260, depth)], "#a8c4d8"))
        for bx, bh in ((-130, 60), (-80, 110), (-20, 80), (40, 140), (100, 70)):
            out.append(P.quad([(x + bx, y, depth), (x + bx + 44, y, depth), (x + bx + 44, y + bh, depth), (x + bx, y + bh, depth)], "#8fa8bc"))
        a, b = P.p(x, y, depth), P.p(x, y + 260, depth)
        c0, c1 = P.p(x - 160, y + 130, depth), P.p(x + 160, y + 130, depth)
        out.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} M{c0[0]:.1f},{c0[1]:.1f} L{c1[0]:.1f},{c1[1]:.1f}" stroke="#e8e0cc" stroke-width="{max(1.5, 8*P.scale(depth)):.1f}"/>')
        for sd in (-1, 1):
            out.append(P.quad([(x + sd * 170, y - 40, depth), (x + sd * 250, y - 40, depth), (x + sd * 236, y + 300, depth), (x + sd * 176, y + 300, depth)], "#7a3a32", LINE, 1))
        cx, cy = P.p(x, y + 130, depth)
        out.append(glow(cx, cy, 260 * P.scale(depth), "#e8f2ff", .35))
    if furnish:
        rng = random.Random(pid)
        out.append(P.quad([(-W, 0, depth), (W, 0, depth), (W, 22, depth), (-W, 22, depth)], _shade(wall, .55)))
        for sd in (-1, 1):
            out.append(P.quad([(sd * W, 0, 0), (sd * W, 0, depth), (sd * W, 22, depth), (sd * W, 22, 0)], _shade(wall, .5)))
            for z0 in (depth * .25, depth * .62):
                ph = rng.choice((("#6a8a9a", "#c9b48a"), ("#8a6a4a", "#e0c99a"), ("#4a6a5a", "#d8c8a8")))
                out.append(P.quad([(sd * W, 420, z0), (sd * W, 420, z0 + .28), (sd * W, 640, z0 + .28), (sd * W, 640, z0)], "#8a5a2a", LINE, 1))
                out.append(P.quad([(sd * W, 440, z0 + .03), (sd * W, 440, z0 + .25), (sd * W, 620, z0 + .25), (sd * W, 620, z0 + .03)], ph[0]))
                out.append(P.quad([(sd * W, 440, z0 + .03), (sd * W, 440, z0 + .25), (sd * W, 500, z0 + .25), (sd * W, 500, z0 + .03)], ph[1]))
        out.append(P.quad([(-W, 0, depth * .1), (-W, 0, depth * .3), (-W, 500, depth * .3), (-W, 500, depth * .1)], "#5a3a26", LINE, 1.2))
        out.append(P.quad([(W, 0, depth * .45), (W, 0, depth * .85), (W, 620, depth * .85), (W, 620, depth * .45)], "#5a3a26", LINE, 1.2))
        for k in range(5):
            hh = 60 + k * 112
            out.append(P.quad([(W, hh, depth * .45), (W, hh, depth * .85), (W, hh + 10, depth * .85), (W, hh + 10, depth * .45)], "#3a2618"))
            u = depth * .47
            while u < depth * .83:
                du = rng.uniform(.02, .05)
                out.append(P.quad([(W, hh + 10, u), (W, hh + 10, u + du), (W, hh + rng.uniform(70, 96), u + du), (W, hh + rng.uniform(70, 96), u)], rng.choice(["#8a3a32", "#3a5a7a", "#c9a03c", "#4a6a4a", "#d8ccb0"])))
                u += du + .004
        out.append(P.quad([(-W * .55, 1, depth * .12), (W * .55, 1, depth * .12), (W * .55, 1, depth * .9), (-W * .55, 1, depth * .9)], "#7a2e2a", op=.85))
        out.append(P.quad([(-W * .5, 2, depth * .16), (W * .5, 2, depth * .16), (W * .5, 2, depth * .86), (-W * .5, 2, depth * .86)], "none", "#c9a03c", 2))
    for (x, y, z) in lamps:
        lx, ly = P.p(x, y, z)
        out.append(glow(lx, ly, 260 * P.scale(z), "#ffcf7a", .6) + f'<circle cx="{lx:.0f}" cy="{ly:.0f}" r="{12*P.scale(z):.0f}" fill="#fff0c4"/>')
    return "".join(out)


def _shade(hexc, f):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % (int(r * f), int(g * f), int(b * f))


# ------------------------------------------------------------------ landscape with a road to the horizon
def landscape(pid, P, ground=("#d8bf8e", "#c4a370"), far_hills="#b7a585", mid_hills="#c9ad7c", road="#e6d2a6", road_w=260, trees=(), village=None, far_city=None):
    out = {"far": [], "mid": [], "near": []}
    hy = P.vy
    out["far"].append(f'<path d="M-400,{hy+10} Q100,{hy-90} 600,{hy-30} Q1100,{hy-120} 1500,{hy-40} Q1900,{hy-100} 2400,{hy-20} L2400,{hy+60} L-400,{hy+60} Z" fill="{far_hills}"/>')
    if far_city:
        out["far"].append(far_city)
    out["mid"].append(f'<path d="M-400,{hy+40} Q300,{hy-20} 900,{hy+30} Q1400,{hy-10} 2400,{hy+40} L2400,{hy+200} L-400,{hy+200} Z" fill="{mid_hills}"/>')
    if village:
        out["mid"].append(village)
    out["near"].append(f'<defs><linearGradient id="{pid}-gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ground[0]}"/><stop offset="1" stop-color="{ground[1]}"/></linearGradient></defs>'
                       f'<rect x="-400" y="{hy+40}" width="2720" height="1200" fill="url(#{pid}-gr)"/>')
    out["near"].append(P.quad([(-road_w, 0, 0), (road_w, 0, 0), (road_w * .6, 0, 40), (-road_w * .6, 0, 40)], road))
    out["near"].append(P.quad([(-road_w - 30, 0, 0), (-road_w, 0, 0), (-road_w * .6, 0, 40), (-road_w * .6 - 20, 0, 40)], "#000", op=.08))
    for rx in (-.45, .45):
        a, b = P.p(rx * road_w, 0, 0), P.p(rx * road_w * .6, 0, 40)
        out["near"].append(f'<path d="M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f}" stroke="#000" stroke-width="10" opacity=".07"/>')
    out["mid"].append(scatter(P, ("rock", "bush", "bush"), 16, (road_w + 200, 2200), (1.2, 5), seed=7) + scatter(P, ("rock", "bush"), 16, (-2200, -road_w - 200), (1.2, 5), seed=8))
    out["near"].append(scatter(P, ("rock", "bush", "rock"), 6, (road_w + 150, 1500), (.25, 1.1), seed=9) + scatter(P, ("rock", "bush"), 6, (-1500, -road_w - 150), (.25, 1.1), seed=10))
    rng = random.Random(pid)
    for _ in range(60):
        z = rng.uniform(0, 6)
        x = rng.choice((-1, 1)) * rng.uniform(road_w + 80, 2000)
        sx, sy = P.p(x, 0, z)
        s = P.scale(z)
        out["near" if z < 1.5 else "mid"].append(f'<path d="M{sx:.0f},{sy:.0f} q-3,{-22*s:.0f} -8,{-30*s:.0f} M{sx:.0f},{sy:.0f} q1,{-24*s:.0f} 2,{-36*s:.0f} M{sx:.0f},{sy:.0f} q4,{-20*s:.0f} 10,{-26*s:.0f}" fill="none" stroke="#8a8452" stroke-width="{max(1, 4*s):.1f}" stroke-linecap="round"/>')
    for kind, x, z, sz in trees:
        sx, sy = P.p(x, 0, z)
        s = P.scale(z) * sz
        band = "near" if z < 1.2 else ("mid" if z < 4 else "far")
        if kind == "olive":
            out[band].append(f'<g transform="translate({sx:.0f},{sy:.0f}) scale({s:.3f})">{olive(0, 0, 1.0, int(x) % 9)}</g>')
        elif kind == "palm":
            out[band].append(f'<g transform="translate({sx:.0f},{sy:.0f}) scale({s:.3f})">{palm(0, 0, 320, int(x) % 5)}</g>')
        else:
            out[band].append(f'<g transform="translate({sx:.0f},{sy:.0f}) scale({s:.3f})">{cypress(0, 0, 300)}</g>')
    return out


def far_jerusalem(pid, y=560, s=.55, x=960):
    """Old City skyline without its own sky; (x, y) = centre of the wall base."""
    jr = jerusalem(pid)
    return f'<g transform="translate({x - 960*s:.0f},{y - 900*s:.0f}) scale({s})">{jr["city"]}{jr["wall"]}</g>'


def compose(pid, sky_svg, layers, far_sd=6, mid_sd=2.2, near_sd=0, haze_col="#f2e6d0", haze_far=.45, haze_mid=.25, hy=520):
    """Stack sky + far (blurred, hazed) + mid (light blur, haze) + near."""
    return (sky_svg + blur(f"{pid}-bf", "".join(layers.get("far", [])), far_sd) + haze(f"{pid}-h1", hy - 260, hy + 140, haze_col, haze_far)
            + blur(f"{pid}-bm", "".join(layers.get("mid", [])), min(mid_sd, 1.0)) + haze(f"{pid}-h2", hy - 60, hy + 260, haze_col, haze_mid * .3)
            + blur(f"{pid}-bn", "".join(layers.get("near", [])), near_sd))


# ------------------------------------------------------------------ staging helpers (shared)
def stand(Pp, X, z, base=1.0):
    """Screen x, y (person origin) and scale for a character standing at world X, depth z."""
    k = Pp.scale(z)
    sx, sy = Pp.p(X, 0, z)
    s = base * k
    return sx, sy - 48 * 1.12 * s, s


def put(Pp, pid, X, z, base=1.4, anim=(("idle", 4, .5),), **kw):
    from tpl import P
    x, y, s = stand(Pp, X, z, base)
    return P(pid, round(x), round(y), round(s, 3), anim=anim, z=-z, **kw)


def big(pid, x, y, s, anim=(("idle", 3, .6),), **kw):
    """Large foreground character, usually cropped by the frame edge (x near 300 or 1600, y 1150-1260, s 1.9-2.3)."""
    from tpl import P
    return P(pid, x, y, s, anim=anim, z=10, **kw)


def mud_village(pid, x, y, s):
    import comp_old as O
    return f'<g transform="translate({x},{y}) scale({s})">' + O.mud_houses(-500, 500, 0, 7, 2) + '<rect x="120" y="-200" width="34" height="200" fill="#d9c3a0"/><path d="M100,-90 Q140,-150 180,-90 Z" fill="#d9c3a0"/></g>'



# ------------------------------------------------------------------ Jerusalem Old City in perspective
def jerusalem_view(pid, P=None, sun=(1650, 300), A=(-1630, .095), B=(1100, 6.5), H=520, gate_t=.314):
    """Perspective Old City: paved road to a gate in a wall that recedes from near-left to far-right.
    Returns dict(sky, far, mid, wall, near) svg layers and the Persp used. Light comes from the right."""
    from bg_il import dome_rock, citadel, sepulchre, hurva, grey_dome, cypress, olive
    from comp import stone_row
    P = P or Persp(1240, 520, 560)
    rng = random.Random(pid)
    lerp = lambda t: (A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t)
    out = {}
    out["sky"] = sky(f"{pid}s", "#88a8c4", "#e2d2b0", "#f6dcaa", sun=(sun[0], sun[1], 54), glow="#ffd894",
                     clouds=((300, 150, 1.1), (1050, 90, .8), (1700, 210, .7))) + rays(f"{pid}r", sun[0], sun[1], "#fff0c8", .14, 120, 230)
    hy = P.vy
    far = (f'<path d="M-400,{hy+40} Q200,{hy-70} 700,{hy-20} Q1200,{hy-90} 1700,{hy-30} Q2000,{hy-60} 2400,{hy} L2400,{hy+120} L-400,{hy+120} Z" fill="#c2ad88"/>'
           + "".join(f'<ellipse cx="{rng.uniform(-200,2100):.0f}" cy="{rng.uniform(hy-40,hy+30):.0f}" rx="{rng.uniform(8,16):.0f}" ry="{rng.uniform(6,10):.0f}" fill="#9aa07a" opacity=".6"/>' for _ in range(50)))
    out["far"] = far
    city = f'<g transform="translate(560,{hy+40}) scale(.62)" opacity=".95">' + stone_row(-200, 2600, 0, 5, 60, 140, .2) + '</g>'
    lm = (f'<g transform="translate(1120,{hy+26}) scale(.62)">{dome_rock(0, 0, pid + "-dor")}</g>'
          f'<g transform="translate(1440,{hy+30}) scale(.42)">{grey_dome(0, 0, 70, 50, cross=False, col="#8f989e")}<rect x="-80" y="0" width="160" height="70" fill="#e8dcc0"/></g>'
          f'<g transform="translate(560,{hy+40}) scale(.55)">{sepulchre(0, 0)}</g>'
          f'<g transform="translate(820,{hy+36}) scale(.48)">{hurva(0, 0)}</g>'
          f'<g transform="translate(1660,{hy+30}) scale(.5)"><rect x="-14" y="-260" width="28" height="260" fill="#e8dcc0"/><path d="M-14,-260 L0,-300 L14,-260 Z" fill="#8f989e"/></g>')
    out["mid"] = city + lm
    # wall facade (lit) with stone courses, merlons, towers and a gate
    w = [P.quad([(A[0], 0, A[1]), (B[0], 0, B[1]), (B[0], H, B[1]), (A[0], H, A[1])], "#dcbb84", LINE, 1.6)]
    pa, pb = P.p(A[0], H / 2, A[1]), P.p(B[0], H / 2, B[1])
    w.append(f'<defs><linearGradient id="{pid}-wl" gradientUnits="userSpaceOnUse" x1="{pa[0]:.0f}" y1="0" x2="{pb[0]:.0f}" y2="0"><stop offset="0" stop-color="#5a3a20" stop-opacity=".22"/><stop offset=".7" stop-color="#fff2d0" stop-opacity="0"/><stop offset="1" stop-color="#fff2d0" stop-opacity=".25"/></linearGradient></defs>')
    w.append(P.quad([(A[0], 0, A[1]), (B[0], 0, B[1]), (B[0], H, B[1]), (A[0], H, A[1])], f"url(#{pid}-wl)"))
    w.append(P.quad([(A[0], 0, A[1]), (B[0], 0, B[1]), (B[0], 70, B[1]), (A[0], 70, A[1])], "#000", op=.10))
    for k, h in enumerate(range(44, H, 44)):
        a, b = P.p(A[0], h, A[1]), P.p(B[0], h, B[1])
        w.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="#a8884f" stroke-width="1.6" opacity=".7"/>')
        for u in [i / 34 + (k % 2) / 68 for i in range(34)]:
            X, z = lerp(u)
            p0, p1 = P.p(X, h - 44, z), P.p(X, h, z)
            w.append(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} L{p1[0]:.1f},{p1[1]:.1f}" stroke="#a8884f" stroke-width="1.2" opacity=".55"/>')
    for u in [i / 60 for i in range(60)]:
        X0, z0 = lerp(u)
        X1, z1 = lerp(u + 1 / 120)
        w.append(P.quad([(X0, H, z0), (X1, H, z1), (X1, H + 44, z1), (X0, H + 44, z0)], "#e8cc96", LINE, 1.2))
    for tu in (.12, .64):
        X0, z0 = lerp(tu)
        X1, z1 = lerp(tu + .07)
        th = H + 110
        w.append(P.quad([(X0, 0, z0 - .08), (X0, 0, z0), (X0, th, z0), (X0, th, z0 - .08)], "#b49464", LINE, 1.4))
        w.append(P.quad([(X0, 0, z0 - .08), (X1, 0, z1 - .08), (X1, th, z1 - .08), (X0, th, z0 - .08)], "#e6c993", LINE, 1.6))
        for u in (0, .25, .5, .75):
            Xa, za = X0 + (X1 - X0) * u, z0 + (z1 - z0) * u - .08
            Xb, zb = X0 + (X1 - X0) * (u + .14), z0 + (z1 - z0) * (u + .14) - .08
            w.append(P.quad([(Xa, th, za), (Xb, th, zb), (Xb, th + 46, zb), (Xa, th + 46, za)], "#e8cc96", LINE, 1.2))
        mx, mz = X0 + (X1 - X0) * .5, z0 + (z1 - z0) * .5 - .08
        w.append(P.quad([(mx - 14, th * .55, mz), (mx + 14, th * .55, mz), (mx + 14, th * .55 + 70, mz), (mx - 14, th * .55 + 70, mz)], "#4a3a30"))
    # gate block, protruding, with a pointed arch and inner glow
    g0, g1 = gate_t, gate_t + .1
    X0, z0 = lerp(g0)
    X1, z1 = lerp(g1)
    gh, dz = H + 150, .14
    w.append(P.quad([(X0, 0, z0 - dz), (X0, 0, z0), (X0, gh, z0), (X0, gh, z0 - dz)], "#b49464", LINE, 1.6))
    w.append(P.quad([(X0, 0, z0 - dz), (X1, 0, z1 - dz), (X1, gh, z1 - dz), (X0, gh, z0 - dz)], "#e9cf9a", LINE, 1.8))
    for u in [i / 7 for i in range(7)]:
        Xa, za = X0 + (X1 - X0) * u, z0 + (z1 - z0) * u - dz
        Xb, zb = X0 + (X1 - X0) * (u + .08), z0 + (z1 - z0) * (u + .08) - dz
        w.append(P.quad([(Xa, gh, za), (Xb, gh, zb), (Xb, gh + 50, zb), (Xa, gh + 50, za)], "#ecd2a0", LINE, 1.2))
    arch = []
    for k in range(13):
        ang = math.pi * k / 12
        u = .5 - .22 * math.cos(ang)
        hgt = 230 + 90 * math.sin(ang) ** .8
        arch.append((X0 + (X1 - X0) * u, hgt, z0 + (z1 - z0) * u - dz))
    pts = [(X0 + (X1 - X0) * .28, 0, z0 + (z1 - z0) * .28 - dz)] + arch + [(X0 + (X1 - X0) * .72, 0, z0 + (z1 - z0) * .72 - dz)]
    w.append(P.quad(pts, "#3a2c22", LINE, 1.6))
    gx, gy = P.p(X0 + (X1 - X0) * .5, 120, z0 + (z1 - z0) * .5 - dz)
    w.append(glow(gx, gy, 90 * P.scale(z0), "#ffcf7a", .45))
    ring = [(X0 + (X1 - X0) * (.5 - .3 * math.cos(math.pi * k / 12)), 240 + 120 * math.sin(math.pi * k / 12) ** .8, z0 + (z1 - z0) * (.5 - .3 * math.cos(math.pi * k / 12)) - dz) for k in range(13)]
    rp = [P.p(*q) for q in ring]
    w.append(f'<path d="M{" L".join(f"{x:.1f},{y:.1f}" for x, y in rp)}" fill="none" stroke="#a8884f" stroke-width="5"/>')
    out["wall"] = "".join(w)
    # near: plaza + paved road to the gate, cypress row on the right, olive at left
    near = [f'<defs><linearGradient id="{pid}-gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d4b884"/><stop offset="1" stop-color="#b3966a"/></linearGradient></defs>'
            f'<rect x="-400" y="{hy+30}" width="2720" height="1200" fill="url(#{pid}-gr)"/>']
    gm = X0 + (X1 - X0) * .5, z0 + (z1 - z0) * .5 - dz - .02
    road = [(-420, 0, 0), (520, 0, 0), (gm[0] + 130, 0, gm[1]), (gm[0] - 130, 0, gm[1])]
    near.append(P.quad(road, "#e0c99c"))
    for k in range(1, 9):
        f = k / 9
        a = (-420 + (gm[0] - 130 + 420) * f, f * gm[1])
        b = (520 + (gm[0] + 130 - 520) * f, f * gm[1])
        pa, pb = P.p(a[0], 0, a[1] ** 1.0), P.p(b[0], 0, b[1])
        near.append(f'<path d="M{pa[0]:.1f},{pa[1]:.1f} L{pb[0]:.1f},{pb[1]:.1f}" stroke="#b89c6a" stroke-width="{1 + 2*(1-f):.1f}" opacity=".7"/>')
    for k in range(1, 6):
        f = k / 6
        p0 = P.p(-420 + 940 * f, 0, 0)
        p1 = P.p(gm[0] - 130 + 260 * f, 0, gm[1])
        near.append(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} L{p1[0]:.1f},{p1[1]:.1f}" stroke="#b89c6a" stroke-width="1.6" opacity=".6"/>')
    near.append(P.quad([(520, 0, 0), (900, 0, 0), (gm[0] + 400, 0, gm[1]), (gm[0] + 130, 0, gm[1])], "#000", op=.06))
    out["ground"] = "".join(near)
    near = []
    for X, z, hgt in ((900, .5, 340), (1000, 1.0, 320), (1100, 1.7, 300), (1200, 2.6, 300), (1300, 3.8, 280), (1400, 5.2, 260)):
        x, y = P.p(X, 0, z)
        near.append(f'<g transform="translate({x:.0f},{y:.0f}) scale({P.scale(z)*1.4:.3f})">{cypress(0, 0, hgt, "#3f5a3a")}<ellipse cx="40" cy="4" rx="60" ry="8" fill="#000" opacity=".15"/></g>')
    x, y = P.p(-1300, 0, .15)
    near.append(f'<g transform="translate({x:.0f},{y:.0f}) scale({P.scale(.15)*1.5:.3f})">{olive(0, 0, 1.0, 4)}</g>')
    out["near"] = "".join(near)
    return out, P


def jerusalem_scene(pid, **kw):
    """Composited Jerusalem view (sky, blurred far hills, hazed mid city, sharp wall and near)."""
    L, P = jerusalem_view(pid, **kw)
    bg = (L["sky"] + blur(f"{pid}bf", L["far"], 6) + haze(f"{pid}h1", P.vy - 240, P.vy + 80, "#f6e2c0", .38)
          + blur(f"{pid}bm", L["mid"], .8) + haze(f"{pid}h2", P.vy - 80, P.vy + 120, "#f6e2c0", .08) + L["ground"] + L["wall"] + L["near"])
    return bg, P



# ------------------------------------------------------------------ props (detail pass)
def lamp_post(P, X, z, lit=False):
    x, y = P.p(X, 0, z)
    k = P.scale(z)
    h = 430 * k
    out = (f'<path d="M{x:.1f},{y:.1f} L{x:.1f},{y-h:.1f} Q{x:.1f},{y-h-24*k:.1f} {x+30*k:.1f},{y-h-24*k:.1f}" fill="none" stroke="#2e2b2a" stroke-width="{max(1.2, 7*k):.1f}"/>'
           f'<rect x="{x+18*k:.1f}" y="{y-h-30*k:.1f}" width="{30*k:.1f}" height="{14*k:.1f}" rx="{4*k:.1f}" fill="#2e2b2a"/>'
           f'<rect x="{x-9*k:.1f}" y="{y-20*k:.1f}" width="{18*k:.1f}" height="{20*k:.1f}" fill="#2e2b2a"/>')
    if lit:
        out += glow(x + 33 * k, y - h - 14 * k, 110 * k, "#ffd890", .5) + f'<ellipse cx="{x+33*k:.1f}" cy="{y-h-14*k:.1f}" rx="{10*k:.1f}" ry="{5*k:.1f}" fill="#fff4c8"/>'
    return out


def prop(P, kind, X, z, s=1.0, seed=1):
    rng = random.Random(seed)
    x, y = P.p(X, 0, z)
    k = P.scale(z) * s * 1.4
    if kind == "crate":
        inner = ('<rect x="-40" y="-70" width="80" height="70" fill="#a07a4e" stroke="#4a3a30" stroke-width="3"/><path d="M-40,-70 L40,0 M40,-70 L-40,0" stroke="#7a5a36" stroke-width="5"/>'
                 '<rect x="-40" y="-70" width="80" height="10" fill="#8a6a42"/>')
    elif kind == "barrel":
        inner = ('<path d="M-30,-80 Q-38,-40 -30,0 L30,0 Q38,-40 30,-80 Z" fill="#7a5236" stroke="#4a3a30" stroke-width="3"/>'
                 '<path d="M-34,-60 L34,-60 M-34,-20 L34,-20" stroke="#4a4a4a" stroke-width="5"/><ellipse cx="0" cy="-80" rx="30" ry="8" fill="#5a3a26" stroke="#4a3a30" stroke-width="2"/>')
    elif kind == "bin":
        inner = '<path d="M-26,-70 L26,-70 L22,0 L-22,0 Z" fill="#5a6a5e" stroke="#3a3a3a" stroke-width="3"/><rect x="-30" y="-78" width="60" height="10" rx="3" fill="#4a5a4e"/>'
    elif kind == "plant":
        leaves = "".join(f'<ellipse cx="{rng.uniform(-26,26):.0f}" cy="{-60 - rng.uniform(0,40):.0f}" rx="18" ry="11" fill="{rng.choice(["#5f8a4a", "#6f9a52", "#4f7a3e"])}" stroke="#3a4a2a" stroke-width="2" transform="rotate({rng.uniform(-40,40):.0f})"/>' for _ in range(9))
        inner = f'{leaves}<path d="M-24,-40 L24,-40 L18,0 L-18,0 Z" fill="#b8643a" stroke="#4a3a30" stroke-width="3"/>'
    elif kind == "sack":
        inner = '<path d="M-34,0 Q-44,-40 -20,-60 L-10,-74 L10,-74 L20,-60 Q44,-40 34,0 Z" fill="#c9b48a" stroke="#4a3a30" stroke-width="3"/><path d="M-14,-62 Q0,-56 14,-62" fill="none" stroke="#7a5a36" stroke-width="3"/>'
    elif kind == "suitcase":
        inner = '<rect x="-40" y="-56" width="80" height="56" rx="6" fill="#8a5a35" stroke="#4a3a30" stroke-width="3"/><path d="M-12,-56 Q-12,-70 0,-70 Q12,-70 12,-56" fill="none" stroke="#4a3a30" stroke-width="4"/><rect x="-24" y="-56" width="8" height="56" fill="#c9a03c" opacity=".6"/>'
    elif kind == "cart":
        inner = ('<path d="M-90,-60 L80,-60 L70,-20 L-80,-20 Z" fill="#8a6440" stroke="#4a3a30" stroke-width="3"/><path d="M-90,-60 L-150,-30" stroke="#6a4a2e" stroke-width="6"/>'
                 '<circle cx="-40" cy="-14" r="26" fill="none" stroke="#4a3a30" stroke-width="6"/><path d="M-40,-40 L-40,12 M-66,-14 L-14,-14" stroke="#4a3a30" stroke-width="3"/>'
                 '<path d="M-70,-60 L-60,-84 L-20,-84 L-10,-60 Z M0,-60 L14,-92 L52,-90 L60,-60 Z" fill="#c9b48a" stroke="#4a3a30" stroke-width="3"/>')
    elif kind == "rock":
        w = rng.uniform(40, 80)
        inner = f'<path d="M{-w:.0f},0 Q{-w*0.9:.0f},{-w*0.6:.0f} {-w*0.2:.0f},{-w*0.7:.0f} Q{w*0.6:.0f},{-w*0.8:.0f} {w:.0f},0 Z" fill="#b8ab90" stroke="#5a4a3a" stroke-width="3"/><path d="M{-w*0.1:.0f},{-w*0.65:.0f} Q{w*0.5:.0f},{-w*0.6:.0f} {w*0.8:.0f},{-w*0.05:.0f} L{w:.0f},0 Z" fill="#000" opacity=".12"/>'
    elif kind == "bush":
        inner = "".join(f'<circle cx="{rng.uniform(-40,40):.0f}" cy="{-rng.uniform(16,44):.0f}" r="{rng.uniform(16,26):.0f}" fill="{rng.choice(["#7d8a52", "#6f7c48", "#8a9660"])}" stroke="#4a4a2e" stroke-width="2.5"/>' for _ in range(7))
    elif kind == "car":
        col = rng.choice(["#8a3a32", "#3a5a7a", "#d8d2c4", "#5a6a4a"])
        inner = (f'<path d="M-120,-20 L-110,-60 L-60,-66 L-30,-100 L50,-100 L80,-64 L118,-56 L122,-20 Z" fill="{col}" stroke="#2a2a2a" stroke-width="3"/>'
                 '<path d="M-24,-94 L46,-94 L70,-66 L-50,-66 Z" fill="#9ab4c4" stroke="#2a2a2a" stroke-width="2"/><circle cx="-70" cy="-18" r="22" fill="#222"/><circle cx="74" cy="-18" r="22" fill="#222"/>')
    else:
        inner = ""
    return f'<!--P:{y:.1f}--><g transform="translate({x:.1f},{y:.1f}) scale({k:.3f})"><ellipse cx="6" cy="2" rx="60" ry="9" fill="#000" opacity=".18"/>{inner}</g><!--/P-->'


def scatter(P, kinds, n, xr, zr, seed=1, s=1.0):
    rng = random.Random(seed)
    items = sorted(((rng.uniform(*zr), rng.uniform(*xr), rng.choice(kinds)) for _ in range(n)), reverse=True)
    return "".join(prop(P, k, X, z, s * rng.uniform(.8, 1.2), seed + i) for i, (z, X, k) in enumerate(items))


def terraces(P, y0, y1, n=4, col="#a88a5e", seed=2):
    """Dry-stone terrace walls across a hillside (screen-space bands)."""
    rng = random.Random(seed)
    out = ""
    for i in range(n):
        y = y0 + (y1 - y0) * i / n + rng.uniform(-8, 8)
        d = f"M-200,{y:.0f} " + " ".join(f"Q{x + 120},{y + rng.uniform(-18,18):.0f} {x + 240},{y + rng.uniform(-10,10):.0f}" for x in range(-200, 2100, 240))
        out += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{3 + i*1.5:.1f}" stroke-dasharray="{10 + i*4} {4 + i}" opacity=".7"/>'
    return out


_PM = re.compile(r"<!--P:([0-9.\-]+)-->(.*?)<!--/P-->", re.S)
_TAG = re.compile(r"<(/?)(g|svg)\b[^>]*?(/?)>")


def split_props(it):
    """Depth-sort helper: pull top-level props (sets.prop markers) out of each (y, svg, ...) item so every rock,
    bush or jar is sorted by its own ground line instead of the y of the group it was built in."""
    out = []
    for t in it:
        svg = t[1]
        if "<!--P:" not in svg:
            out.append(t)
            continue
        keep, pos, depth = [], 0, 0
        for m in _PM.finditer(svg):
            for g in _TAG.finditer(svg, pos, m.start()):
                depth += 0 if g.group(3) else (-1 if g.group(1) else 1)
            keep.append(svg[pos:m.start()])
            if depth == 0:
                out.append((float(m.group(1)), m.group(2)) + ("",) * (len(t) - 2))
            else:
                keep.append(m.group(2))
                for g in _TAG.finditer(m.group(2)):
                    depth += 0 if g.group(3) else (-1 if g.group(1) else 1)
            pos = m.end()
        keep.append(svg[pos:])
        out.append((t[0], "".join(keep)) + tuple(t[2:]))
    return out
