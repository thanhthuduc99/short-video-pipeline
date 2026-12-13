"""Round-4 props for shots v15..v20 (agent c). Shared files stay untouched: new headwear is registered
into chibi.EXTRA_WEAR at import time (adds keys only)."""
import math, random
import chibi
from chibi import CINK
from sets import glow, _shade, LINE
from bg_il import olive, cypress, palm
import comp as C


# ------------------------------------------------------------------ headwear (pre-scale head coords, x stretched 1.22, strokes thinned)
def _turban(col, p=None):
    """Cleric's amameh: broad, flat, layered wrap sitting above the brows (wider than the skull)."""
    c = col or "#f2efe6"
    dark = c.lower() in ("#1f1d1f", "#1d1b1e", "#222222")
    ln = "#77727a" if dark else "#b8b2a4"
    body = "M-92,-40 Q-100,-70 -96,-104 Q-90,-136 -40,-146 Q0,-152 40,-146 Q90,-136 96,-104 Q100,-70 92,-40 Q0,-60 -92,-40 Z"
    folds = "".join(f'<path d="M{-94 + i*14},{-50 - i*20} Q{-10 + i*6},{-86 - i*22} {94 - i*12},{-62 - i*22}" fill="none" stroke="{ln}" stroke-width="6" stroke-linecap="round"/>' for i in range(4))
    cross = f'<path d="M-30,-56 Q-6,-100 30,-144" fill="none" stroke="{ln}" stroke-width="7" stroke-linecap="round"/><path d="M-24,-58 Q2,-100 36,-142" fill="none" stroke="#000" stroke-width="3" opacity=".15"/>'
    shade = '<path d="M46,-144 Q92,-134 96,-104 Q100,-70 92,-40 Q76,-46 62,-48 Q74,-100 46,-144 Z" fill="#000" opacity=".18"/>'
    rim = '<path d="M-92,-40 Q0,-60 92,-40" fill="none" stroke="#000" stroke-width="5" opacity=".2"/>'
    hi = '<path d="M-70,-128 Q-30,-146 10,-146" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity="' + (".22" if dark else ".5") + '"/>'
    return "", f'<g transform="translate(0,28)"><path d="{body}" fill="{c}" stroke="{CINK}" stroke-width="5" stroke-linejoin="round"/>{folds}{cross}{shade}{rim}{hi}</g>'


def _ghutra(col, p="g"):
    """Plain white Gulf ghutra with black agal."""
    back, front = chibi._keffiyeh(col or "#f6f4ee", p, plain=True)
    front += ('<path d="M-74,-62 Q0,-92 74,-62" fill="none" stroke="#1d1a1c" stroke-width="10" stroke-linecap="round"/>'
              '<path d="M-72,-46 Q0,-76 72,-46" fill="none" stroke="#1d1a1c" stroke-width="9" stroke-linecap="round"/>')
    return back, front


chibi.EXTRA_WEAR.setdefault("turban", _turban)
chibi.EXTRA_WEAR.setdefault("ghutra", _ghutra)

# Tehran 1979 cast (kwargs for chars_il.person)
CLERIC_B = dict(coat="#2e2a28", skin="c", robe=True, hw="turban", hw_col="#1f1d1f", beard_style="full", hair_col="#2b1d14", collar="#cfc6b4", mouth="flat")
CLERIC_W = dict(coat="#5a4e44", skin="c", robe=True, hw="turban", hw_col="#f2efe6", beard_style="full", hair_col="#3a2a20", collar="#e6dfcf", mouth="flat")
CHADOR = dict(coat="#1d1b1e", skin="c", robe=True, hw="scarf", hw_col="#1d1b1e", mouth="flat")
IR_M1 = dict(coat="#6a6458", skin="c", hair_style="short", hair_col="#1f1712", beard_style="short", collar="#e8e2d4")
IR_M2 = dict(coat="#3e4a5c", skin="b", hair_style="side", hair_col="#2b1d14", beard_style="mustache", pants="#4a4640")
IR_M3 = dict(coat="#d8d0be", skin="c", hair_style="curly", hair_col="#1f1712", pants="#3e3a36")
IR_M4 = dict(coat="#7a5a3e", skin="b", hair_style="short", hair_col="#2b1d14", beard_style="short", pants="#3a3a40")
QATARI = dict(coat="#f4f2ec", skin="c", robe=True, hw="ghutra", ears=False, beard_style="short", hair_col="#2b1d14", mouth="flat")


def held(inner, arm_rot, tilt=0):
    """Prop held up in the hand of an arm rotated by arm_rot (counter-rotated so it stays upright)."""
    return f'<g transform="translate(0,108) rotate({-arm_rot + tilt})">{inner}</g>'


def placard(kind, w=170, h=120, seed=1):
    """Hand-drawn placard on a stick; kind: '1979' | 'flag' | 'stripes' | 'peace' | 'shalom'."""
    rng = random.Random(seed)
    stick = f'<path d="M0,40 L0,{-h-60}" stroke="#7a5233" stroke-width="9" stroke-linecap="round"/>'
    x0, y0 = -w / 2, -h - 150
    board = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="4" fill="#f4eedc" stroke="{CINK}" stroke-width="5" transform="rotate({rng.uniform(-4,4):.1f},0,{y0+h/2})"/>'
    if kind == "1979":
        c = '<text x="0" y="{:.0f}" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="{:.0f}" fill="{}">1979</text>'.format(y0 + h * .68, h * .52, rng.choice(["#b8322a", "#2a6a3a", "#2b2622"]))
    elif kind == "flag":
        c = "".join(f'<rect x="{x0+10}" y="{y0+10+k*(h-20)/3:.0f}" width="{w-20}" height="{(h-20)/3:.0f}" fill="{col}"/>' for k, col in enumerate(("#239f40", "#fbfaf5", "#da0000")))
    elif kind == "stripes":
        c = "".join(f'<path d="M{x0+18},{y0+28+k*30} q{w*.2:.0f},{rng.uniform(-8,8):.0f} {w-36},0" fill="none" stroke="{rng.choice(["#2b2622", "#b8322a", "#2a6a3a"])}" stroke-width="10" stroke-linecap="round"/>' for k in range(3))
    elif kind == "peace":
        c = (f'<circle cx="0" cy="{y0+h/2}" r="{h*.34:.0f}" fill="none" stroke="#2f4f8f" stroke-width="8"/>'
             f'<path d="M0,{y0+h/2-h*.34:.0f} L0,{y0+h/2+h*.34:.0f} M0,{y0+h/2:.0f} L{-h*.24:.0f},{y0+h/2+h*.24:.0f} M0,{y0+h/2:.0f} L{h*.24:.0f},{y0+h/2+h*.24:.0f}" stroke="#2f4f8f" stroke-width="8"/>')
    else:
        c = '<text x="0" y="{:.0f}" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="{:.0f}" fill="#2f4f8f">SHALOM</text>'.format(y0 + h * .64, h * .34)
    return stick + board + c


def held_candle():
    return ('<g transform="translate(0,96)"><circle cx="0" cy="-74" r="70" fill="#ffd27a" opacity=".14"/><circle cx="0" cy="-74" r="38" fill="#ffe2a0" opacity=".22"/><rect x="-9" y="-58" width="18" height="58" fill="#f4ecd6" stroke="#3b2d27" stroke-width="4"/>'
            '<path d="M-20,-10 L20,-10 L14,8 L-14,8 Z" fill="#fff" opacity=".7" stroke="#3b2d27" stroke-width="3"/>'
            '<path d="M0,-92 Q12,-72 6,-60 Q0,-54 -6,-60 Q-12,-72 0,-92 Z" fill="#ffd25a" stroke="#e07b2c" stroke-width="3"/></g>')


def ir_flag(w=180, h=120):
    b = lambda y0, y1, c: f'<rect x="0" y="{h*y0:.1f}" width="{w}" height="{h*(y1-y0)+.5:.1f}" fill="{c}"/>'
    return b(0, 1 / 3, "#239f40") + b(1 / 3, 2 / 3, "#fbfaf5") + b(2 / 3, 1, "#da0000") + f'<rect width="{w}" height="{h}" fill="none" stroke="{CINK}" stroke-width="3"/>'


def flag_on_stick(fid, arm_rot, w=170, h=112):
    return held(f'<rect x="-5" y="-230" width="10" height="270" fill="#7a5233" stroke="{CINK}" stroke-width="3"/><g transform="translate(5,-226)"><g id="{fid}">{ir_flag(w, h)}</g></g>', arm_rot, -6)


# ------------------------------------------------------------------ generic perspective helpers
def poly(P, pts, fill, stroke=None, sw=1.2, op=1):
    return P.quad(pts, fill, stroke, sw, op)


def line3(P, a, b, col="#000", w=1.5, op=1):
    p, q = P.p(*a), P.p(*b)
    return f'<path d="M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}" stroke="{col}" stroke-width="{w}" opacity="{op}" stroke-linecap="round"/>'


def at(P, X, z, inner, k=1.0, Y=0):
    x, y = P.p(X, Y, z)
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({P.scale(z)*k:.4f})">{inner}</g>'


# ------------------------------------------------------------------ trees
def eucalyptus(seed=1, h=520):
    rng = random.Random(seed)
    trunk = (f'<path d="M-10,0 Q-18,{-h*.4:.0f} -4,{-h*.7:.0f} M8,0 Q14,{-h*.35:.0f} 30,{-h*.62:.0f} M-4,{-h*.5:.0f} Q-40,{-h*.66:.0f} -60,{-h*.78:.0f}" fill="none" stroke="#d8d0c0" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M-10,0 Q-18,{-h*.4:.0f} -4,{-h*.7:.0f}" fill="none" stroke="#9a8e7a" stroke-width="5" opacity=".6"/>'
             + "".join(f'<path d="M{rng.uniform(-14,10):.0f},{-rng.uniform(20,h*.6):.0f} l{rng.uniform(4,10):.0f},-{rng.uniform(4,10):.0f}" stroke="#8a7a66" stroke-width="3" opacity=".6"/>' for _ in range(8)))
    blobs = ""
    for i in range(14):
        bx, by = rng.uniform(-150, 150), -h * rng.uniform(.62, 1.0)
        r = rng.uniform(46, 76)
        col = rng.choice(["#7d9478", "#8aa284", "#6f866c", "#93a98a"])
        blobs += f'<ellipse cx="{bx:.0f}" cy="{by:.0f}" rx="{r:.0f}" ry="{r*.62:.0f}" fill="{col}" stroke="#4a5a44" stroke-width="2.5"/>'
    drips = "".join(f'<path d="M{rng.uniform(-150,150):.0f},{-h*rng.uniform(.6,.9):.0f} q{rng.uniform(-6,6):.0f},28 0,{rng.uniform(30,60):.0f}" fill="none" stroke="#6f866c" stroke-width="7" stroke-linecap="round"/>' for _ in range(10))
    lit = "".join(f'<ellipse cx="{rng.uniform(-120,40):.0f}" cy="{-h*rng.uniform(.75,1.0):.0f}" rx="{rng.uniform(20,36):.0f}" ry="{rng.uniform(10,18):.0f}" fill="#f6d8a8" opacity=".35"/>' for _ in range(5))
    return f'<ellipse cx="20" cy="4" rx="160" ry="18" fill="#000" opacity=".16"/>{trunk}{drips}{blobs}{lit}'


def bush(seed=1, w=60, cols=("#6f8a4a", "#7d9852", "#5f7a40")):
    rng = random.Random(seed)
    return "".join(f'<circle cx="{rng.uniform(-w,w):.0f}" cy="{-rng.uniform(14,w*.8):.0f}" r="{rng.uniform(w*.3,w*.5):.0f}" fill="{rng.choice(cols)}" stroke="#3e4a2e" stroke-width="2.5"/>' for _ in range(8))


def flowers(seed=1, w=80):
    rng = random.Random(seed)
    return bush(seed, w * .6) + "".join(f'<circle cx="{rng.uniform(-w*.6,w*.6):.0f}" cy="{-rng.uniform(10,w*.5):.0f}" r="{rng.uniform(5,8):.0f}" fill="{rng.choice(["#e8607a", "#f2c94c", "#f4f0e6", "#d84a3a"])}"/>' for _ in range(12))


# ------------------------------------------------------------------ 3D house with gable roof (ridge along X)
def gable_house(P, X0, X1, z0, z1, H=230, rh=110, wall="#efe6d4", roof="#b8584a", seed=1, solar=True, light=1):
    rng = random.Random(seed)
    zm = (z0 + z1) / 2
    out = []
    sh = _shade(wall, .78)
    # shadow on ground (sun behind camera-left -> shadow falls away and right)
    out.append(poly(P, [(X0, 0, z1), (X1, 0, z1), (X1 + 120, 0, z1 + (z1 - z0) * .9), (X0 + 120, 0, z1 + (z1 - z0) * .9)], "#000", op=.12))
    # visible side wall + gable (the side facing the centre line)
    if X0 > 0:
        sx = X0
    elif X1 < 0:
        sx = X1
    else:
        sx = None
    if sx is not None:
        out.append(poly(P, [(sx, 0, z0), (sx, 0, z1), (sx, H, z1), (sx, H + rh, zm), (sx, H, z0)], sh, LINE, 1))
        wz = zm - (z1 - z0) * .12
        out.append(poly(P, [(sx, 70, wz - .02), (sx, 70, wz + .05), (sx, 150, wz + .05), (sx, 150, wz - .02)], "#5d7890", LINE, .8))
    # front wall
    out.append(poly(P, [(X0, 0, z0), (X1, 0, z0), (X1, H, z0), (X0, H, z0)], wall, LINE, 1.2))
    out.append(poly(P, [(X0, 0, z0), (X1, 0, z0), (X1, 28, z0), (X0, 28, z0)], _shade(wall, .86)))
    W = X1 - X0
    nwin = max(2, int(W // 170))
    door_k = rng.randrange(nwin)
    for k in range(nwin):
        cx = X0 + W * (k + .5) / nwin
        if k == door_k:
            out.append(poly(P, [(cx - 34, 0, z0), (cx + 34, 0, z0), (cx + 34, 150, z0), (cx - 34, 150, z0)], rng.choice(["#5a7a9a", "#7a5a3e", "#4f7a6a"]), LINE, 1))
            out.append(poly(P, [(cx - 52, 160, z0), (cx + 52, 160, z0), (cx + 52, 174, z0), (cx - 52, 174, z0)], _shade(wall, .7)))
        else:
            out.append(poly(P, [(cx - 44, 64, z0), (cx + 44, 64, z0), (cx + 44, 150, z0), (cx - 44, 150, z0)], "#f4efe4", LINE, 1))
            out.append(poly(P, [(cx - 36, 70, z0), (cx + 36, 70, z0), (cx + 36, 144, z0), (cx - 36, 144, z0)], rng.choice(["#6d8aa0", "#7d98aa", "#5e7a90"])))
            out.append(line3(P, (cx, 70, z0), (cx, 144, z0), "#f4efe4", max(1, 4 * P.scale(z0))))
            out.append(poly(P, [(cx - 56, 64, z0), (cx - 44, 64, z0), (cx - 44, 150, z0), (cx - 56, 150, z0)], "#4f7a6a", op=.9))
            out.append(poly(P, [(cx + 44, 64, z0), (cx + 56, 64, z0), (cx + 56, 150, z0), (cx + 44, 150, z0)], "#4f7a6a", op=.9))
    # roof: front slope from eave to ridge, with overhang and tile rows
    ov = 30
    out.append(poly(P, [(X0 - ov, H - 6, z0 - .02), (X1 + ov, H - 6, z0 - .02), (X1 + ov, H + rh, zm), (X0 - ov, H + rh, zm)], roof, LINE, 1.2))
    for k in range(1, 5):
        f = k / 5
        a = (X0 - ov, H - 6 + (rh + 6) * f, z0 - .02 + (zm - z0 + .02) * f)
        b = (X1 + ov, a[1], a[2])
        out.append(line3(P, a, b, _shade(roof, .72), max(.8, 3 * P.scale(z0)), .8))
    for k in range(1, int(W // 60)):
        x = X0 - ov + (W + 2 * ov) * k / int(W // 60)
        out.append(line3(P, (x, H - 6, z0 - .02), (x, H + rh, zm), _shade(roof, .8), max(.6, 1.6 * P.scale(z0)), .5))
    out.append(poly(P, [(X0 - ov, H - 6, z0 - .02), (X1 + ov, H - 6, z0 - .02), (X1 + ov, H + 6, z0 - .01), (X0 - ov, H + 6, z0 - .01)], _shade(roof, .6)))
    out.append(line3(P, (X0 - ov, H + rh, zm), (X1 + ov, H + rh, zm), "#fff", max(1, 3 * P.scale(zm)), .35))
    if solar:
        sxp = X0 + W * rng.uniform(.25, .7)
        zz = z0 + (zm - z0) * .5
        yy = H + rh * .5
        out.append(poly(P, [(sxp - 70, yy, zz), (sxp + 70, yy, zz), (sxp + 70, yy + 90, zz + .01), (sxp - 70, yy + 90, zz + .01)], "#3a4a62", "#2a2a30", 1))
        out.append(line3(P, (sxp, yy, zz), (sxp, yy + 90, zz), "#8aa0bc", max(.6, 2 * P.scale(zz)), .7))
        tx, ty = P.p(sxp, yy + 110, zz + .01)
        k = P.scale(zz)
        out.append(f'<rect x="{tx-60*k:.1f}" y="{ty-14*k:.1f}" width="{120*k:.1f}" height="{30*k:.1f}" rx="{14*k:.1f}" fill="#d8dcdf" stroke="#3a3a3a" stroke-width="{max(.6,2*k):.1f}"/>')
    return "".join(out)


def flat_box(P, X0, X1, z0, z1, H, wall="#e8e0d0", top="#cfc6b6", win_rows=1, seed=2, big_windows=True):
    """Low flat-roofed building (dining hall) with long glazing."""
    rng = random.Random(seed)
    out = [poly(P, [(X0, 0, z1), (X1, 0, z1), (X1 + 140, 0, z1 + (z1 - z0) * .6), (X0 + 140, 0, z1 + (z1 - z0) * .6)], "#000", op=.12)]
    sx = X0 if X0 > 0 else (X1 if X1 < 0 else None)
    if sx is not None:
        out.append(poly(P, [(sx, 0, z0), (sx, 0, z1), (sx, H, z1), (sx, H, z0)], _shade(wall, .78), LINE, 1))
    out.append(poly(P, [(X0 - 30, H, z0 - .02), (X1 + 30, H, z0 - .02), (X1 + 30, H, z1), (X0 - 30, H, z1)], top, LINE, 1))
    out.append(poly(P, [(X0, 0, z0), (X1, 0, z0), (X1, H, z0), (X0, H, z0)], wall, LINE, 1.2))
    out.append(poly(P, [(X0 - 30, H - 26, z0 - .02), (X1 + 30, H - 26, z0 - .02), (X1 + 30, H + 4, z0 - .02), (X0 - 30, H + 4, z0 - .02)], _shade(wall, .9), LINE, 1))
    W = X1 - X0
    n = int(W // 110)
    for k in range(n):
        x = X0 + 30 + (W - 60) * k / n
        w = (W - 60) / n - 16
        out.append(poly(P, [(x, 40, z0), (x + w, 40, z0), (x + w, H - 50, z0), (x, H - 50, z0)], rng.choice(["#7d98aa", "#6d8aa0"]), LINE, .8))
        out.append(poly(P, [(x + w * .55, 46, z0), (x + w * .8, 46, z0), (x + w * .45, H - 56, z0), (x + w * .2, H - 56, z0)], "#fff", op=.18))
    return "".join(out)


def water_tower_k(s=1.0):
    """Concrete mushroom water tower (kibbutz landmark). Ground point at 0,0."""
    return (f'<g transform="scale({s})"><ellipse cx="30" cy="4" rx="110" ry="14" fill="#000" opacity=".16"/>'
            '<path d="M-34,0 L-22,-520 L22,-520 L34,0 Z" fill="#d6d0c4" stroke="#4a3a30" stroke-width="3"/><path d="M6,0 L8,-520 L22,-520 L34,0 Z" fill="#000" opacity=".14"/>'
            + "".join(f'<path d="M{-30+k*0.4},{-k*60} L{30-k*0.4},{-k*60}" stroke="#a8a294" stroke-width="2"/>' for k in range(1, 9))
            + '<path d="M-150,-620 Q-160,-700 -110,-720 L110,-720 Q160,-700 150,-620 L24,-520 L-24,-520 Z" fill="#e2dccf" stroke="#4a3a30" stroke-width="3"/>'
            '<path d="M40,-720 L110,-720 Q160,-700 150,-620 L24,-520 Z" fill="#000" opacity=".14"/>'
            '<path d="M-150,-640 L150,-640" stroke="#a8a294" stroke-width="3"/><rect x="-14" y="-760" width="28" height="40" fill="#a8a294" stroke="#4a3a30" stroke-width="2"/>'
            '<path d="M-6,-520 L-6,-200 M6,-520 L6,-200" stroke="#7a746a" stroke-width="2" stroke-dasharray="6 10"/></g>')


def siren_pole(s=1.0):
    """Civil-defence siren: tall pole with a cluster of horn loudspeakers."""
    horn = lambda a: (f'<g transform="rotate({a})"><path d="M0,-8 L70,-26 L70,26 L0,8 Z" fill="#c9ced2" stroke="#2e2b2a" stroke-width="3"/>'
                      f'<ellipse cx="70" cy="0" rx="8" ry="26" fill="#5a6066" stroke="#2e2b2a" stroke-width="3"/></g>')
    return (f'<g transform="scale({s})"><ellipse cx="10" cy="4" rx="60" ry="10" fill="#000" opacity=".2"/>'
            '<rect x="-9" y="-760" width="18" height="760" fill="#6a6a70" stroke="#2e2b2a" stroke-width="3"/><rect x="2" y="-760" width="7" height="760" fill="#000" opacity=".18"/>'
            '<rect x="-30" y="-120" width="60" height="80" rx="4" fill="#8a9096" stroke="#2e2b2a" stroke-width="3"/><path d="M-20,-100 L20,-100 M-20,-84 L20,-84" stroke="#2e2b2a" stroke-width="2"/>'
            '<g transform="translate(0,-790)">' + horn(-20) + horn(20) + '<g transform="scale(-1,1)">' + horn(-20) + horn(20) + '</g>'
            '<rect x="-16" y="-44" width="32" height="88" rx="6" fill="#9aa0a6" stroke="#2e2b2a" stroke-width="3"/></g>'
            '<path d="M-9,-700 L-60,-600" stroke="#2e2b2a" stroke-width="2"/></g>')


def playground(s=1.0):
    return (f'<g transform="scale({s})"><ellipse cx="0" cy="0" rx="300" ry="40" fill="#e6d2a0" stroke="#b8a070" stroke-width="2"/>'
            # swing frame
            '<path d="M-260,0 L-220,-200 L-180,0 M-80,0 L-120,-200 L-160,0 M-220,-200 L-120,-200" fill="none" stroke="#c0503a" stroke-width="9" stroke-linecap="round"/>'
            '<path d="M-200,-200 L-200,-70 M-176,-200 L-176,-70 M-150,-200 L-150,-80 M-128,-200 L-128,-80" stroke="#4a4a4a" stroke-width="2.5"/>'
            '<rect x="-208" y="-74" width="40" height="9" fill="#3a6a9a"/><rect x="-156" y="-84" width="36" height="9" fill="#e3b341"/>'
            # slide
            '<path d="M60,0 L60,-170 M110,0 L110,-170" stroke="#3a6a9a" stroke-width="8"/><rect x="50" y="-176" width="70" height="12" fill="#3a6a9a"/>'
            '<path d="M70,-150 L70,0 M100,-150 L100,0" stroke="#3a6a9a" stroke-width="3"/>' + "".join(f'<path d="M62,{-y} L108,{-y}" stroke="#3a6a9a" stroke-width="4"/>' for y in (30, 70, 110, 150))
            + '<path d="M118,-168 Q190,-120 230,-20 L262,-6 L262,8 L222,0 Q182,-96 118,-148 Z" fill="#e3b341" stroke="#4a3a30" stroke-width="3"/>'
            # sandbox
            '<rect x="-60" y="-26" width="90" height="26" fill="#a07a4e" stroke="#4a3a30" stroke-width="2.5"/><ellipse cx="-15" cy="-26" rx="40" ry="6" fill="#ead6a4"/>'
            '<circle cx="190" cy="-14" r="14" fill="#d84a3a" stroke="#4a3a30" stroke-width="2"/></g>')


def bench(s=1.0):
    return (f'<g transform="scale({s})"><rect x="-80" y="-44" width="160" height="12" fill="#8a5a35" stroke="#4a3a30" stroke-width="2"/><rect x="-80" y="-80" width="160" height="12" fill="#8a5a35" stroke="#4a3a30" stroke-width="2"/>'
            '<path d="M-66,-30 L-66,0 M66,-30 L66,0 M-66,-90 L-66,-30 M66,-90 L66,-30" stroke="#3a3a3a" stroke-width="6"/></g>')


# ------------------------------------------------------------------ Tehran: Azadi (Shahyad) Tower, front view
def azadi(pid, s=1.0):
    """Front elevation, ground point at (0,0), height ~ 900 units. White marble, turquoise tiles,
    inverted-Y opening: wide pointed main arch rising into a narrow slot, curved saddle top."""
    W, H = 360, 900          # half-width at base, height
    tw = 120                 # half-width at top
    body = (f"M{-W},0 Q{-W+150},{-H*.25:.0f} {-tw-60},{-H*.6:.0f} Q{-tw},{-H*.82:.0f} {-tw-6},{-H+40} "
            f"Q{-tw+10},{-H-6} {-tw+50},{-H} Q0,{-H+40} {tw-50},{-H} Q{tw-10},{-H-6} {tw+6},{-H+40} "
            f"Q{tw},{-H*.82:.0f} {tw+60},{-H*.6:.0f} Q{W-150},{-H*.25:.0f} {W},0 Z")
    arch = f"M-190,0 Q-190,-300 0,-470 Q190,-300 190,0 Z"
    slot = f"M-34,-430 Q-38,-600 -20,-700 Q0,-760 20,-700 Q38,-600 34,-430 Q0,-468 -34,-430 Z"
    ribs = ""
    for k in range(1, 6):
        f = k / 6
        # ribs follow the outer flare, between the outline and the arch
        xa = -W + (W - 190) * f
        ribs += f'<path d="M{xa:.0f},0 Q{xa + 120*(1-f):.0f},{-H*.28:.0f} {-tw - 60 + 150*f:.0f},{-H*.62:.0f}" fill="none" stroke="#b8b0a0" stroke-width="2.2"/>'
        ribs += f'<path d="M{-xa:.0f},0 Q{-xa - 120*(1-f):.0f},{-H*.28:.0f} {tw + 60 - 150*f:.0f},{-H*.62:.0f}" fill="none" stroke="#b8b0a0" stroke-width="2.2"/>'
    lattice = (f'<pattern id="{pid}-lt" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
               f'<rect width="22" height="22" fill="#3a8aa0"/><path d="M0,0 L22,0 L22,22" fill="none" stroke="#bfe0e4" stroke-width="3"/></pattern>')
    tiles = (f'<pattern id="{pid}-tl" width="26" height="26" patternUnits="userSpaceOnUse">'
             f'<rect width="26" height="26" fill="#ece6d8"/><path d="M13,0 L26,13 L13,26 L0,13 Z" fill="none" stroke="#6ab0bc" stroke-width="2.2"/><circle cx="13" cy="13" r="2.4" fill="#3a8aa0"/></pattern>')
    out = (f'<g transform="scale({s})"><defs>{lattice}{tiles}'
           f'<linearGradient id="{pid}-sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#5a4a3a" stop-opacity=".22"/></linearGradient></defs>'
           f'<ellipse cx="40" cy="6" rx="{W+80}" ry="30" fill="#000" opacity=".18"/>'
           f'<path d="{body}" fill="#f1ece0" stroke="#4a3a30" stroke-width="3"/>'
           f'{ribs}'
           # upper tiled band around the slot (turquoise lattice field)
           f'<path d="M{-tw-20},{-H*.62:.0f} Q-60,-520 -34,-430 L34,-430 Q60,-520 {tw+20},{-H*.62:.0f} Q{tw-10},{-H*.85:.0f} {tw-50},{-H+6} Q0,{-H+46} {-tw+50},{-H+6} Q{-tw+10},{-H*.85:.0f} {-tw-20},{-H*.62:.0f} Z" fill="url(#{pid}-tl)" stroke="#4a3a30" stroke-width="2"/>'
           f'<path d="{slot}" fill="url(#{pid}-lt)" stroke="#4a3a30" stroke-width="2.5"/>'
           # main arch: tiled soffit and dark opening
           f'<path d="M-214,0 Q-214,-320 0,-500 Q214,-320 214,0 L190,0 Q190,-300 0,-470 Q-190,-300 -190,0 Z" fill="#3a8aa0" stroke="#4a3a30" stroke-width="2.5"/>'
           + "".join(f'<path d="M{-214+k*2},{-k*60} L{-190+k*2},{-k*58}" stroke="#bfe0e4" stroke-width="2"/>' for k in range(1, 6))
           + f'<path d="{arch}" fill="#7f9db0" stroke="#4a3a30" stroke-width="2.5"/>'
           f'<path d="M-190,0 Q-190,-300 0,-470 Q-60,-300 -80,0 Z" fill="#000" opacity=".12"/>'
           # small side openings at the base of each leg
           + "".join(f'<path d="M{sx*270-30},0 Q{sx*270-30},-80 {sx*270},-110 Q{sx*270+30},-80 {sx*270+30},0 Z" fill="#6f8a9a" stroke="#4a3a30" stroke-width="2"/>' for sx in (-1, 1))
           + f'<path d="{body}" fill="url(#{pid}-sh)"/>'
           f'<path d="M{-tw+50},{-H} Q0,{-H+40} {tw-50},{-H}" fill="none" stroke="#fff" stroke-width="5" opacity=".5"/>'
           '</g>')
    return out


def tehran_block(x, y, w, h, seed=1, col=None):
    """Low 1970s Tehran building (brick/plaster), frontal, with shop signs (no text) and awnings."""
    rng = random.Random(seed)
    c = col or rng.choice(["#d8c4a4", "#c9a888", "#e2d4bc", "#b89a7a"])
    out = f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{c}" stroke="#4a3a30" stroke-width="2"/><rect x="{x+w*.75:.0f}" y="{y-h}" width="{w*.25:.0f}" height="{h}" fill="#000" opacity=".1"/>'
    out += f'<rect x="{x-4}" y="{y-h-10}" width="{w+8}" height="12" fill="{_shade(c, .8)}" stroke="#4a3a30" stroke-width="1.5"/>'
    for wy in range(int(y - h + 24), int(y - 70), 52):
        for wx in range(int(x + 14), int(x + w - 30), 40):
            out += f'<rect x="{wx}" y="{wy}" width="22" height="30" fill="#5d7488" stroke="#f0e6d4" stroke-width="2"/>'
    out += f'<rect x="{x+6}" y="{y-52}" width="{w-12}" height="52" fill="#4a4440"/><rect x="{x+4}" y="{y-62}" width="{w-8}" height="12" fill="{rng.choice(["#2a6a3a", "#3a5a8a", "#b8584a", "#c9a03c"])}"/>'
    return out


# ------------------------------------------------------------------ Tel Aviv City Hall (frontal, 1960s modernist slab)
def city_hall(pid, x, y, w=1500, floors=12, fh=34, lit_seed=3):
    rng = random.Random(lit_seed)
    H = floors * fh
    top = y - H - 80
    out = [f'<defs><linearGradient id="{pid}-fl" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ffd9a0" stop-opacity=".55"/><stop offset=".5" stop-color="#ffd9a0" stop-opacity=".12"/><stop offset="1" stop-color="#ffd9a0" stop-opacity="0"/></linearGradient></defs>']
    x0 = x - w / 2
    # pilotis podium
    out.append(f'<rect x="{x0-40}" y="{y-80}" width="{w+80}" height="80" fill="#3a3a48"/>')
    out.append("".join(f'<rect x="{px:.0f}" y="{y-80}" width="16" height="80" fill="#8a8a94" stroke="#2a2a32" stroke-width="1.5"/>' for px in [x0 + k * w / 18 for k in range(19)]))
    out.append(f'<rect x="{x0-40}" y="{y-96}" width="{w+80}" height="18" fill="#b8b4ac" stroke="#2a2a32" stroke-width="1.5"/>')
    # slab
    out.append(f'<rect x="{x0}" y="{top}" width="{w}" height="{H}" fill="#9a9aa2" stroke="#2a2a32" stroke-width="2"/>')
    for f_ in range(floors):
        fy = top + f_ * fh
        out.append(f'<rect x="{x0}" y="{fy}" width="{w}" height="8" fill="#c4c2bc"/>')
        xx = x0 + 6
        while xx < x0 + w - 20:
            ww = 26
            r = rng.random()
            c = "#ffd890" if r < .22 else ("#f6c070" if r < .3 else "#3e4a62")
            out.append(f'<rect x="{xx:.0f}" y="{fy+11}" width="{ww}" height="{fh-14}" fill="{c}"/>')
            xx += ww + 6
    # vertical fins every 6 bays
    out.append("".join(f'<rect x="{x0 + k*w/12 - 3:.0f}" y="{top}" width="6" height="{H}" fill="#c4c2bc" opacity=".8"/>' for k in range(1, 12)))
    out.append(f'<rect x="{x0-10}" y="{top-14}" width="{w+20}" height="16" fill="#b8b4ac" stroke="#2a2a32" stroke-width="1.5"/>')
    # roof structures + antenna
    out.append(f'<rect x="{x-170}" y="{top-60}" width="340" height="48" fill="#8a8a94" stroke="#2a2a32" stroke-width="1.5"/><path d="M{x+120},{top-60} L{x+120},{top-150}" stroke="#2a2a32" stroke-width="3"/>')
    out.append(f'<circle cx="{x+120}" cy="{top-150}" r="4" fill="#ff5a4a"/>')
    # floodlight wash from below
    out.append(f'<rect x="{x0}" y="{top}" width="{w}" height="{H}" fill="url(#{pid}-fl)"/>')
    return "".join(out), top


def banner(text, w=760, h=110, col="#2f4f8f"):
    """Long cloth banner hanging from its top corners (origin = top centre)."""
    return (f'<path d="M{-w/2},0 L{w/2},0 L{w/2-6},{h} Q0,{h+8} {-w/2+6},{h} Z" fill="#f6f2e8" stroke="#2a2a32" stroke-width="2.5"/>'
            f'<path d="M{-w/2},0 L{w/2},0 L{w/2},10 L{-w/2},10 Z" fill="#2f4f8f"/><path d="M{-w/2+6},{h-10} Q0,{h-2} {w/2-6},{h-10} L{w/2-6},{h} Q0,{h+8} {-w/2+6},{h} Z" fill="#2f4f8f"/>'
            + "".join(f'<path d="M{x},14 Q{x+6},{h/2} {x-2},{h-12}" fill="none" stroke="#000" stroke-width="2" opacity=".08"/>' for x in range(int(-w / 2 + 60), int(w / 2), 90))
            + f'<text x="0" y="{h*.68:.0f}" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="{h*.56:.0f}" fill="{col}" letter-spacing="3">{text}</text>'
            f'<path d="M{-w/2},0 L{-w/2-20},-40 M{w/2},0 L{w/2+20},-40" stroke="#2a2a32" stroke-width="2"/>')


def stage_rig(pid, x, y, w=620):
    """Rally stage: deck, front skirt, podium, light truss with lamps, speaker stacks. Origin = deck front centre."""
    out = (f'<rect x="{x-w/2-30}" y="{y-150}" width="{w+60}" height="12" fill="#3a3a42"/>'
           f'<rect x="{x-w/2}" y="{y-40}" width="{w}" height="40" fill="#22222a" stroke="#111" stroke-width="2"/>'
           f'<rect x="{x-w/2}" y="{y-46}" width="{w}" height="8" fill="#5a5a66"/>'
           + "".join(f'<path d="M{x-w/2+k*24},{y-38} q4,18 0,36" fill="none" stroke="#000" stroke-width="2" opacity=".3"/>' for k in range(int(w // 24)))
           # truss posts and top
           + f'<rect x="{x-w/2-20}" y="{y-330}" width="14" height="290" fill="#6a6a74"/><rect x="{x+w/2+6}" y="{y-330}" width="14" height="290" fill="#6a6a74"/>'
           f'<rect x="{x-w/2-20}" y="{y-336}" width="{w+40}" height="16" fill="#6a6a74"/>'
           + "".join(f'<path d="M{x-w/2-20+k*30},{y-336} l15,16 l15,-16" fill="none" stroke="#3a3a42" stroke-width="2"/>' for k in range(int((w + 40) // 30))))
    lamps = ""
    for k in range(7):
        lx = x - w / 2 + 30 + k * (w - 60) / 6
        lamps += f'<rect x="{lx-11:.0f}" y="{y-320}" width="22" height="26" rx="4" fill="#2a2a30"/><ellipse cx="{lx:.0f}" cy="{y-292}" rx="10" ry="5" fill="#fff4cf"/>'
        lamps += glow(lx, y - 290, 60, "#ffe2a8", .55)
    spk = "".join(f'<rect x="{sx-34}" y="{y-200}" width="68" height="160" fill="#1c1c22" stroke="#111" stroke-width="2"/><circle cx="{sx}" cy="{y-160}" r="20" fill="#33333c"/><circle cx="{sx}" cy="{y-90}" r="26" fill="#33333c"/>' for sx in (x - w / 2 - 70, x + w / 2 + 70))
    pod = (f'<path d="M{x-40},{y-46} L{x-32},{y-150} L{x+32},{y-150} L{x+40},{y-46} Z" fill="#6a4a32" stroke="#2a1a12" stroke-width="2"/>'
           f'<rect x="{x-46}" y="{y-160}" width="92" height="14" fill="#4a3424"/><path d="M{x+20},{y-160} L{x+38},{y-196}" stroke="#222" stroke-width="3"/><rect x="{x+33}" y="{y-206}" width="10" height="14" rx="4" fill="#333"/>')
    wash = glow(x, y - 140, 360, "#ffd9a0", .35)
    return out + spk + wash + lamps, pod


def beam(pid, x, y, ang, length=1100, w0=14, w1=120, op=.18, col="#e8f0ff"):
    a = math.radians(ang)
    dx, dy = math.cos(a), math.sin(a)
    nx, ny = -dy, dx
    ex, ey = x + dx * length, y + dy * length
    pts = f"{x+nx*w0:.0f},{y+ny*w0:.0f} {ex+nx*w1:.0f},{ey+ny*w1:.0f} {ex-nx*w1:.0f},{ey-ny*w1:.0f} {x-nx*w0:.0f},{y-ny*w0:.0f}"
    return (f'<defs><linearGradient id="{pid}" gradientUnits="userSpaceOnUse" x1="{x}" y1="{y}" x2="{ex:.0f}" y2="{ey:.0f}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient>'
            f'<filter id="{pid}-b" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter></defs><polygon points="{pts}" fill="url(#{pid})" filter="url(#{pid}-b)"/>')


# ------------------------------------------------------------------ Gaza: damaged concrete facade (frontal)
def gaza_facade(pid, x, y, w, floors, fh=96, seed=1, dmg=.5, col=None, top_broken=True, side=None):
    """Multi-storey concrete block seen from the front. x,y = bottom-left. Holes show the dark interior with
    floor slabs, balconies (some broken and hanging), exposed rebar, shutters on the ground floor."""
    rng = random.Random(seed)
    c = col or rng.choice(["#d8cdb6", "#cfc3a8", "#e0d6c2", "#c9bda4"])
    H = floors * fh
    top = y - H
    out = [f'<clipPath id="{pid}-c">']
    # jagged broken roofline
    if top_broken:
        pts = [(x, top + rng.uniform(0, fh * .4))]
        for k in range(1, 9):
            pts.append((x + w * k / 9, top + rng.uniform(0, fh * (1.6 if k in (3, 4, 5) else .7)) * dmg * 1.4))
        pts.append((x + w, top + rng.uniform(0, fh * .4)))
    else:
        pts = [(x, top), (x + w, top)]
    outline = f"M{x},{y} " + " ".join(f"L{a:.0f},{b:.0f}" for a, b in pts) + f" L{x+w},{y} Z"
    out.append(f'<path d="{outline}"/></clipPath>')
    if side:  # side wall in shade (receding toward the vanishing point)
        sw = side
        out.append(f'<path d="M{x+w},{y} L{x+w},{pts[-1][1]:.0f} L{x+w+sw},{pts[-1][1]+abs(sw)*.18:.0f} L{x+w+sw},{y} Z" fill="{_shade(c,.72)}" stroke="#4a3a30" stroke-width="1.6"/>'
                   if sw > 0 else f'<path d="M{x},{y} L{x},{pts[0][1]:.0f} L{x+sw},{pts[0][1]+abs(sw)*.18:.0f} L{x+sw},{y} Z" fill="{_shade(c,.72)}" stroke="#4a3a30" stroke-width="1.6"/>')
    g = [f'<rect x="{x}" y="{top-200}" width="{w}" height="{H+200}" fill="{c}"/>']
    # concrete texture: slab bands, stains, block lines
    for f_ in range(floors + 1):
        fy = y - f_ * fh
        g.append(f'<rect x="{x}" y="{fy-10}" width="{w}" height="12" fill="{_shade(c,.86)}"/>')
        g.append(f'<path d="M{x},{fy-10} L{x+w},{fy-10}" stroke="#4a3a30" stroke-width="1" opacity=".5"/>')
    for _ in range(int(w * floors / 220)):
        sx, sy = rng.uniform(x, x + w), rng.uniform(top, y)
        g.append(f'<path d="M{sx:.0f},{sy:.0f} q{rng.uniform(-4,4):.0f},{rng.uniform(20,60):.0f} {rng.uniform(-6,6):.0f},{rng.uniform(40,90):.0f}" stroke="#6a5e4c" stroke-width="{rng.uniform(2,6):.1f}" opacity=".12" fill="none"/>')
    for f_ in range(floors):
        for k in range(int(w // 18)):
            pass
    # windows + balconies
    nb = max(2, int(w // 120))
    holes = []
    for f_ in range(1, floors):
        fy = y - f_ * fh
        for b in range(nb):
            cx = x + w * (b + .5) / nb
            ww, wh = min(58, w / nb * .5), fh * .52
            if rng.random() < dmg * .22:
                holes.append((cx, fy - fh * .5, rng.uniform(.8, 1.5)))
                continue
            wc = rng.choice(["#3a3632", "#4a4c50", "#2e2a28", "#5a6a74"])
            g.append(f'<rect x="{cx-ww/2-5:.0f}" y="{fy-fh+18:.0f}" width="{ww+10:.0f}" height="{wh+10:.0f}" fill="{_shade(c,.8)}"/>')
            g.append(f'<rect x="{cx-ww/2:.0f}" y="{fy-fh+23:.0f}" width="{ww:.0f}" height="{wh:.0f}" fill="{wc}" stroke="#3a3028" stroke-width="1.2"/>')
            if rng.random() < .5:
                g.append(f'<path d="M{cx:.0f},{fy-fh+23:.0f} L{cx:.0f},{fy-fh+23+wh:.0f}" stroke="{_shade(c,.8)}" stroke-width="3"/>')
            if rng.random() < .45:
                # balcony: slab + railing; some broken and tilted
                bw = ww + 40
                if rng.random() < dmg * .6:
                    ang = rng.uniform(12, 26) * rng.choice((-1, 1))
                    piv = cx - bw / 2 if ang > 0 else cx + bw / 2
                    g.append(f'<g transform="rotate({ang:.0f},{piv:.0f},{fy-14:.0f})"><rect x="{cx-bw/2:.0f}" y="{fy-20:.0f}" width="{bw:.0f}" height="10" fill="{_shade(c,.9)}" stroke="#3a3028" stroke-width="1.4"/>'
                             + "".join(f'<path d="M{cx-bw/2+k*8:.0f},{fy-20:.0f} l0,-26" stroke="#5a5a5a" stroke-width="1.6"/>' for k in range(int(bw // 8) + 1))
                             + f'<path d="M{cx-bw/2:.0f},{fy-46:.0f} L{cx+bw/2:.0f},{fy-46:.0f}" stroke="#5a5a5a" stroke-width="2.2"/></g>')
                    g.append("".join(f'<path d="M{piv + (k-2)*5:.0f},{fy-12:.0f} q{rng.uniform(-10,10):.0f},{rng.uniform(10,20):.0f} {rng.uniform(-14,14):.0f},{rng.uniform(24,40):.0f}" fill="none" stroke="#5a4a40" stroke-width="1.6"/>' for k in range(5)))
                else:
                    g.append(f'<rect x="{cx-bw/2:.0f}" y="{fy-20:.0f}" width="{bw:.0f}" height="10" fill="{_shade(c,.92)}" stroke="#3a3028" stroke-width="1.4"/>'
                             f'<rect x="{cx-bw/2:.0f}" y="{fy-48:.0f}" width="{bw:.0f}" height="28" fill="{_shade(c,.94)}" stroke="#3a3028" stroke-width="1.2"/>'
                             f'<rect x="{cx-bw/2:.0f}" y="{fy-10:.0f}" width="{bw:.0f}" height="6" fill="#000" opacity=".15"/>')
                    if rng.random() < .4:
                        g.append(f'<path d="M{cx-bw/2+6:.0f},{fy-46:.0f} Q{cx:.0f},{fy-40:.0f} {cx+bw/2-6:.0f},{fy-46:.0f}" fill="none" stroke="#5a5a5a" stroke-width="1"/>'
                                 + "".join(f'<rect x="{cx-bw/2+10+k*14:.0f}" y="{fy-44:.0f}" width="9" height="13" fill="{rng.choice(["#b8584a", "#5a7a9a", "#e3b341", "#f4f0e6"])}"/>' for k in range(int((bw - 20) // 14))))
            if rng.random() < .25:
                g.append(f'<rect x="{cx+ww/2+8:.0f}" y="{fy-fh+30:.0f}" width="24" height="18" fill="#e8e6e0" stroke="#3a3028" stroke-width="1.2"/>')
    # ground floor shutters
    for b in range(nb):
        cx = x + w * (b + .5) / nb
        sw_ = w / nb * .72
        bent = rng.random() < dmg * .7
        g.append(f'<rect x="{cx-sw_/2:.0f}" y="{y-fh*.78:.0f}" width="{sw_:.0f}" height="{fh*.78:.0f}" fill="#2a2622"/>')
        if bent:
            g.append(f'<path d="M{cx-sw_/2:.0f},{y-fh*.78:.0f} L{cx+sw_/2:.0f},{y-fh*.78:.0f} L{cx+sw_/2:.0f},{y-fh*.3:.0f} Q{cx:.0f},{y-fh*.05:.0f} {cx-sw_/2:.0f},{y-fh*.42:.0f} Z" fill="#8a8a86" stroke="#3a3028" stroke-width="1.4"/>')
        else:
            g.append(f'<rect x="{cx-sw_/2:.0f}" y="{y-fh*.78:.0f}" width="{sw_:.0f}" height="{fh*.78:.0f}" fill="#8f8e88" stroke="#3a3028" stroke-width="1.4"/>')
        g.append("".join(f'<path d="M{cx-sw_/2:.0f},{y-fh*.78+k*7:.0f} L{cx+sw_/2:.0f},{y-fh*.78+k*7:.0f}" stroke="#5a5a56" stroke-width="1" opacity=".5"/>' for k in range(1, int(fh * .78 // 7) - (5 if bent else 0))))
    # blast holes: ragged dark openings showing slabs, with rebar fringes
    for hx, hy, k in holes[:3] + [(rng.uniform(x + w * .25, x + w * .75), top + fh * rng.uniform(.8, 1.6), 1.2 * dmg)] * (1 if dmg > .5 else 0):
        r = fh * .62 * k
        pts_ = []
        for i in range(18):
            a = 2 * math.pi * i / 18
            rr = r * rng.uniform(.55, 1.2) * (1.25 if i % 4 == 0 else 1)
            pts_.append((hx + math.cos(a) * rr * 1.25, hy + math.sin(a) * rr * .85))
        d = "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in pts_) + " Z"
        g.append(f'<path d="{d}" fill="#2a2420" stroke="#4a3a30" stroke-width="1.6"/>')
        hid = f"{pid}-h{len(g)}"
        g.append(f'<clipPath id="{hid}"><path d="{d}"/></clipPath><g clip-path="url(#{hid})">'
                 f'<rect x="{hx-r*1.4:.0f}" y="{hy-r:.0f}" width="{r*2.8:.0f}" height="{r*2:.0f}" fill="#3a322c"/>'
                 + "".join(f'<rect x="{hx-r*1.4:.0f}" y="{yy:.0f}" width="{r*2.8:.0f}" height="9" fill="{_shade(c,.62)}"/>' for yy in range(int(y - floors * fh), int(y), int(fh)) if abs(yy - hy) < r)
                 + f'<rect x="{hx-r*.2:.0f}" y="{hy-r:.0f}" width="12" height="{r*2:.0f}" fill="{_shade(c,.55)}"/>'
                 + f'<ellipse cx="{hx+r*.3:.0f}" cy="{hy+r*.6:.0f}" rx="{r*.7:.0f}" ry="{r*.3:.0f}" fill="#7a6e60"/></g>')
        g.append(f'<path d="{d}" fill="none" stroke="{_shade(c,.6)}" stroke-width="4" opacity=".6"/>')
        g.append("".join(f'<path d="M{a:.0f},{b:.0f} q{(a-hx)*.15:.0f},{rng.uniform(-6,10):.0f} {(a-hx)*.28 + rng.uniform(-6,6):.0f},{rng.uniform(4,18):.0f}" fill="none" stroke="#4a3c34" stroke-width="1.6"/>' for a, b in pts_[::2]))
    # soot streaks above the holes
    out.append(f'<g clip-path="url(#{pid}-c)">' + "".join(g) + f'<rect x="{x+w*.78:.0f}" y="{top-200}" width="{w*.22:.0f}" height="{H+200}" fill="#000" opacity=".08"/></g>')
    out.append(f'<path d="{outline}" fill="none" stroke="#4a3a30" stroke-width="1.8"/>')
    # rebar sticking out of the broken top, exposed column stubs
    if top_broken:
        for a, b in pts[1:-1]:
            if rng.random() < .6:
                out.append("".join(f'<path d="M{a + k*7 - 7:.0f},{b + 4:.0f} l{rng.uniform(-6,6):.0f},{-rng.uniform(16,30):.0f} l{rng.uniform(-8,8):.0f},{-rng.uniform(4,10):.0f}" fill="none" stroke="#4a3c34" stroke-width="1.6"/>' for k in range(3)))
    # roof water tank / dish on the intact part
    out.append(f'<rect x="{pts[0][0]+14:.0f}" y="{pts[0][1]-30:.0f}" width="34" height="30" rx="5" fill="#2a2a2e" stroke="#4a3a30" stroke-width="1.4"/>')
    return "".join(out)


def rubble_pile(x, y, s=1.0, seed=1, col="#b8ad98"):
    """Concrete rubble heap with slab chunks, rebar and a few household items (non-graphic)."""
    rng = random.Random(seed)
    out = f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="6" rx="270" ry="26" fill="#000" opacity=".16"/>'
    out += f'<path d="M-260,0 Q-200,-70 -120,-90 Q-40,-140 30,-120 Q110,-130 170,-80 Q230,-50 260,0 Z" fill="#a89c86" stroke="#4a3a30" stroke-width="2.5"/>'
    for _ in range(34):
        bx, by = rng.uniform(-230, 230), -rng.uniform(0, 100) * (1 - abs(rng.uniform(-1, 1)) * .3)
        if by < -120 + abs(bx) * .4:
            by = -120 + abs(bx) * .4
        w, h = rng.uniform(22, 70), rng.uniform(14, 34)
        out += f'<rect x="{bx:.0f}" y="{by-h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{rng.choice([col, "#c9bfaa", "#9a8f7c", "#d6ccb6"])}" stroke="#4a3a30" stroke-width="2" transform="rotate({rng.uniform(-35,35):.0f},{bx:.0f},{by:.0f})"/>'
    out += f'<path d="M-90,-90 L60,-120 L70,-104 L-84,-74 Z" fill="#cfc4ae" stroke="#4a3a30" stroke-width="2.5"/>'
    out += "".join(f'<path d="M{rng.uniform(-180,180):.0f},{-rng.uniform(30,100):.0f} q{rng.uniform(-20,20):.0f},-{rng.uniform(20,40):.0f} {rng.uniform(-40,40):.0f},-{rng.uniform(40,70):.0f}" fill="none" stroke="#4a3c34" stroke-width="3"/>' for _ in range(7))
    out += f'<rect x="120" y="-60" width="40" height="30" fill="#4a6a8a" stroke="#4a3a30" stroke-width="2" transform="rotate(18,140,-45)"/>'
    out += f'<path d="M-170,-40 l30,-34 l8,6 l-30,34 Z" fill="#8a5a35" stroke="#4a3a30" stroke-width="2"/>'
    return out + '</g>'


def jerrycan(col="#e3b341", s=1.0):
    return (f'<g transform="scale({s})"><ellipse cx="4" cy="2" rx="34" ry="6" fill="#000" opacity=".2"/><rect x="-26" y="-70" width="52" height="70" rx="6" fill="{col}" stroke="#3b2d27" stroke-width="3"/>'
            f'<rect x="-14" y="-82" width="18" height="14" fill="{_shade(col,.8)}" stroke="#3b2d27" stroke-width="2.5"/><path d="M8,-70 L8,-84 L22,-84 L22,-70" fill="none" stroke="#3b2d27" stroke-width="4"/>'
            f'<path d="M-18,-56 L18,-20 M18,-56 L-18,-20" stroke="{_shade(col,.75)}" stroke-width="3"/></g>')


def donkey_cart(s=1.0, seed=2, flip=False):
    """Donkey pulling a flat cart piled with mattresses, bundles and water containers. Faces right."""
    f = -1 if flip else 1
    d = ('<g>'
         # cart
         '<path d="M-420,-110 L-110,-110 L-110,-90 L-420,-90 Z" fill="#8a6440" stroke="#3b2d27" stroke-width="3"/>'
         '<path d="M-110,-100 L40,-120" stroke="#6a4a2e" stroke-width="8" stroke-linecap="round"/>'
         '<circle cx="-280" cy="-56" r="54" fill="none" stroke="#3b2d27" stroke-width="9"/><circle cx="-280" cy="-56" r="54" fill="none" stroke="#7a5a3a" stroke-width="4"/>'
         + "".join(f'<path d="M-280,-56 L{-280+54*math.cos(math.radians(a)):.0f},{-56+54*math.sin(math.radians(a)):.0f}" stroke="#7a5a3a" stroke-width="4"/>' for a in range(0, 360, 45))
         + '<circle cx="-280" cy="-56" r="8" fill="#3b2d27"/>'
         # load
         '<path d="M-416,-110 L-120,-110 L-126,-150 L-410,-150 Z" fill="#c0584a" stroke="#3b2d27" stroke-width="3"/>'
         '<path d="M-406,-150 L-130,-150 L-138,-186 L-398,-186 Z" fill="#5a7a9a" stroke="#3b2d27" stroke-width="3"/>'
         + "".join(f'<path d="M{x},-112 L{x+2},-184" stroke="#000" stroke-width="2" opacity=".2"/>' for x in range(-380, -140, 40))
         + '<path d="M-390,-186 Q-400,-240 -340,-246 Q-290,-246 -296,-190 Z" fill="#c9b48a" stroke="#3b2d27" stroke-width="3"/>'
         '<path d="M-290,-186 Q-300,-226 -246,-232 Q-200,-228 -210,-186 Z" fill="#e8e0cc" stroke="#3b2d27" stroke-width="3"/>'
         + f'<g transform="translate(-170,-186)">{jerrycan("#3a7ac0", .8)}</g><g transform="translate(-128,-186)">{jerrycan("#e3b341", .7)}</g>'
         + '<path d="M-260,-232 L-236,-280 L-226,-276 L-248,-230 Z" fill="#7a5a3a" stroke="#3b2d27" stroke-width="2"/>'
         '<path d="M-400,-200 Q-420,-170 -408,-140" fill="none" stroke="#3b2d27" stroke-width="3"/>'
         # donkey
         '<path d="M20,-150 Q30,-200 110,-196 Q190,-196 196,-150 Q200,-110 180,-104 L60,-104 Q22,-110 20,-150 Z" fill="#8f877e" stroke="#3b2d27" stroke-width="3"/>'
         '<path d="M60,-104 L56,-20 L72,-20 L80,-104 M100,-104 L100,-20 L116,-20 L118,-104 M150,-104 L150,-20 L166,-20 L168,-104 M176,-110 L188,-20 L202,-20 L194,-112" fill="#8f877e" stroke="#3b2d27" stroke-width="3"/>'
         '<rect x="54" y="-28" width="20" height="10" fill="#3b2d27"/><rect x="98" y="-28" width="20" height="10" fill="#3b2d27"/><rect x="148" y="-28" width="20" height="10" fill="#3b2d27"/><rect x="186" y="-28" width="20" height="10" fill="#3b2d27"/>'
         '<path d="M180,-176 Q210,-230 240,-236 Q280,-232 286,-200 Q290,-176 268,-170 Q236,-170 214,-150 Z" fill="#8f877e" stroke="#3b2d27" stroke-width="3"/>'
         '<path d="M236,-232 L228,-290 L246,-240 M252,-234 L262,-292 L264,-236" fill="#8f877e" stroke="#3b2d27" stroke-width="3"/>'
         '<ellipse cx="278" cy="-190" rx="14" ry="12" fill="#d8d0c4" stroke="#3b2d27" stroke-width="2"/><circle cx="252" cy="-212" r="4" fill="#3b2d27"/>'
         '<path d="M196,-190 Q200,-214 220,-226" fill="none" stroke="#5a524a" stroke-width="8"/>'
         '<path d="M20,-150 Q0,-130 6,-96" fill="none" stroke="#3b2d27" stroke-width="4"/>'
         '<path d="M40,-130 L180,-130" stroke="#5a3a26" stroke-width="5"/><path d="M60,-196 Q100,-170 150,-196" fill="none" stroke="#5a3a26" stroke-width="5"/>'
         '<path d="M90,-150 Q120,-100 170,-104" fill="none" stroke="#000" stroke-width="2" opacity=".2"/>'
         '<ellipse cx="-120" cy="0" rx="340" ry="16" fill="#000" opacity=".18"/></g>')
    return f'<g transform="scale({f*s},{s})">{d}</g>'


def tent_r(col="#efe8d4", s=1.0, seed=1):
    rng = random.Random(seed)
    return (f'<g transform="scale({s})"><ellipse cx="10" cy="4" rx="170" ry="16" fill="#000" opacity=".18"/>'
            f'<path d="M-150,0 L-110,-130 Q0,-170 110,-130 L150,0 Z" fill="{col}" stroke="#3b2d27" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M30,-150 L110,-130 L150,0 L70,0 Z" fill="#000" opacity=".12"/>'
            f'<path d="M-20,0 L-14,-96 Q10,-104 30,-96 L36,0 Z" fill="#3a3028"/>'
            f'<path d="M-110,-130 L-150,0 M110,-130 L150,0 M-60,-148 L-80,0 M60,-148 L80,0" stroke="#000" stroke-width="2" opacity=".15"/>'
            f'<path d="M-150,-30 L150,-30" stroke="{rng.choice(["#3a7ac0", "#2a5a8a"])}" stroke-width="8" opacity=".7"/>'
            f'<path d="M-110,-130 L-190,0 M110,-130 L190,0" stroke="#7a6a5a" stroke-width="2"/></g>')


# ------------------------------------------------------------------ Knesset (Jerusalem), frontal
def knesset(pid, w=900):
    """Long flat-roofed box ringed by slender square pillars; heavy roof slab. Origin = base centre."""
    h = 230
    x0 = -w / 2
    out = [f'<ellipse cx="0" cy="6" rx="{w*.6:.0f}" ry="22" fill="#000" opacity=".14"/>',
           f'<rect x="{x0-30}" y="-20" width="{w+60}" height="24" fill="#d8ccb2" stroke="#4a3a30" stroke-width="2"/>',
           f'<rect x="{x0+20}" y="{-h}" width="{w-40}" height="{h-20}" fill="#5a6a72"/>']
    # glazing between pillars (two storeys) + inner floor line
    out.append(f'<rect x="{x0+20}" y="{-h*.52:.0f}" width="{w-40}" height="8" fill="#3a464e"/>')
    out.append("".join(f'<rect x="{x0+30+k*22}" y="{-h+10}" width="14" height="{h-40}" fill="#8aa4b4" opacity=".35"/>' for k in range(int((w - 60) // 22))))
    n = 26
    for k in range(n + 1):
        px = x0 + k * w / n
        out.append(f'<rect x="{px-9:.0f}" y="{-h}" width="18" height="{h-20}" fill="#efe6d2" stroke="#4a3a30" stroke-width="1.6"/><rect x="{px+3:.0f}" y="{-h}" width="6" height="{h-20}" fill="#000" opacity=".12"/>')
    # roof slab, thick with a recessed band
    out.append(f'<rect x="{x0-24}" y="{-h-64}" width="{w+48}" height="64" fill="#f1e9d8" stroke="#4a3a30" stroke-width="2"/>')
    out.append(f'<rect x="{x0-24}" y="{-h-14}" width="{w+48}" height="14" fill="#000" opacity=".14"/>')
    out.append(f'<rect x="{x0-24}" y="{-h-64}" width="{w+48}" height="8" fill="#fff" opacity=".45"/>')
    out.append("".join(f'<path d="M{x0-24+k*44},{-h-56} L{x0-24+k*44},{-h-16}" stroke="#d8ccb2" stroke-width="1.5"/>' for k in range(int((w + 48) // 44) + 1)))
    # entrance canopy + steps
    out.append(f'<rect x="-120" y="-70" width="240" height="12" fill="#d8ccb2" stroke="#4a3a30" stroke-width="1.5"/><rect x="-100" y="-58" width="200" height="38" fill="#3a464e"/>')
    out.append("".join(f'<rect x="{-150-k*20}" y="{-20+k*8}" width="{300+k*40}" height="8" fill="{"#e6dcc6" if k % 2 else "#d4c8ae"}" stroke="#4a3a30" stroke-width="1"/>' for k in range(4)))
    return "".join(out)


def knesset_menorah(pid):
    """Large bronze menorah with relief panels on the branches, on a stone plinth. Origin = plinth base."""
    br = "#4d5a4a"
    hi = "#7d8a6a"
    out = [f'<ellipse cx="20" cy="6" rx="260" ry="26" fill="#000" opacity=".18"/>',
           f'<rect x="-170" y="-110" width="340" height="110" fill="#d8ccb2" stroke="#4a3a30" stroke-width="3"/>',
           "".join(f'<path d="M-170,{-110+k*28} L170,{-110+k*28}" stroke="#a89878" stroke-width="2"/>' for k in range(1, 4)),
           "".join(f'<path d="M{x},{-110+k*28} l0,28" stroke="#a89878" stroke-width="2"/>' for k in range(4) for x in range(-150 + (k % 2) * 40, 170, 80)),
           f'<rect x="-190" y="-126" width="380" height="18" fill="#e6dcc6" stroke="#4a3a30" stroke-width="3"/>',
           f'<path d="M-70,-126 L-40,-200 L40,-200 L70,-126 Z" fill="{br}" stroke="#2a2a24" stroke-width="3"/>',
           f'<rect x="-22" y="-560" width="44" height="370" fill="{br}" stroke="#2a2a24" stroke-width="3"/>']
    for i, r in enumerate((300, 200, 100)):
        out.append(f'<path d="M{-r},-560 L{-r},{-560 + r*0.55:.0f} Q{-r},-200 0,-200 Q{r},-200 {r},{-560 + r*0.55:.0f} L{r},-560" fill="none" stroke="#2a2a24" stroke-width="{44 + 6}"/>')
        out.append(f'<path d="M{-r},-560 L{-r},{-560 + r*0.55:.0f} Q{-r},-200 0,-200 Q{r},-200 {r},{-560 + r*0.55:.0f} L{r},-560" fill="none" stroke="{br}" stroke-width="40"/>')
    # relief panels: little figures/blocks on each branch
    rng = random.Random(pid)
    for x in (-300, -200, -100, 0, 100, 200, 300):
        for y in (-540, -480, -420):
            if x == 0 and y > -500:
                continue
            out.append(f'<rect x="{x-16}" y="{y}" width="32" height="44" fill="{hi}" stroke="#2a2a24" stroke-width="1.6"/>'
                       f'<path d="M{x-8},{y+38} q{rng.uniform(-4,4):.0f},-16 0,-26 M{x+6},{y+38} q{rng.uniform(-4,4):.0f},-14 0,-20" stroke="#2a2a24" stroke-width="2" fill="none" opacity=".55"/>'
                       f'<circle cx="{x-8}" cy="{y+9}" r="4" fill="#2a2a24" opacity=".5"/>')
    for x in (-300, -200, -100, 0, 100, 200, 300):
        out.append(f'<rect x="{x-28}" y="-580" width="56" height="22" fill="{br}" stroke="#2a2a24" stroke-width="3"/>')
    out.append('<path d="M-290,-560 L-290,-300 M-190,-560 L-190,-330" stroke="#a8b490" stroke-width="5" opacity=".5"/>')
    return "".join(out)


def guard_booth(s=1.0):
    return (f'<g transform="scale({s})"><ellipse cx="10" cy="4" rx="100" ry="12" fill="#000" opacity=".2"/><rect x="-70" y="-230" width="140" height="230" fill="#e6dcc6" stroke="#4a3a30" stroke-width="3"/>'
            '<rect x="-56" y="-200" width="112" height="90" fill="#7d98aa" stroke="#4a3a30" stroke-width="2"/><path d="M0,-200 L0,-110" stroke="#e6dcc6" stroke-width="4"/>'
            '<rect x="-86" y="-252" width="172" height="26" fill="#b8ad98" stroke="#4a3a30" stroke-width="3"/><rect x="-40" y="-90" width="80" height="90" fill="#5a5a60"/></g>')


def iron_fence(x0, x1, y, h=90, col="#2e2e34", step=16):
    out = f'<rect x="{x0}" y="{y-14}" width="{x1-x0}" height="14" fill="#d8ccb2" stroke="#4a3a30" stroke-width="1.5"/>'
    out += f'<path d="M{x0},{y-h} L{x1},{y-h} M{x0},{y-26} L{x1},{y-26}" stroke="{col}" stroke-width="3"/>'
    out += "".join(f'<path d="M{x},{y-14} L{x},{y-h-10}" stroke="{col}" stroke-width="2.2"/><path d="M{x-3},{y-h-8} L{x},{y-h-16} L{x+3},{y-h-8} Z" fill="{col}"/>' for x in range(int(x0) + 6, int(x1), step))
    out += "".join(f'<rect x="{x-7}" y="{y-h-24}" width="14" height="{h+24}" fill="#d8ccb2" stroke="#4a3a30" stroke-width="1.5"/>' for x in range(int(x0), int(x1) + 1, 160))
    return out


# ------------------------------------------------------------------ negotiation room props (frontal)
def chandelier(s=1.0):
    arms = ""
    for k, (x, y) in enumerate(((-150, 0), (-90, 18), (-30, 26), (30, 26), (90, 18), (150, 0))):
        arms += (f'<path d="M0,-40 Q{x*.6:.0f},{y+30} {x},{y}" fill="none" stroke="#b8902a" stroke-width="5"/>'
                 f'<rect x="{x-5}" y="{y-26}" width="10" height="26" fill="#f6f0e0"/><path d="M{x},{y-40} q6,8 0,14 q-6,-6 0,-14 Z" fill="#ffe7a0"/>'
                 )
    crystals = "".join(f'<path d="M{x},{y} l-5,14 l5,8 l5,-8 Z" fill="#e8f2ff" stroke="#b8c8d8" stroke-width="1" opacity=".9"/>' for x, y in ((-120, 14), (-60, 34), (0, 40), (60, 34), (120, 14), (-90, 40), (90, 40), (-30, 50), (30, 50)))
    return (f'<g transform="scale({s})"><path d="M0,-260 L0,-60" stroke="#6a5a3a" stroke-width="4"/>'
            '<ellipse cx="0" cy="-50" rx="40" ry="16" fill="#c9a03c" stroke="#6a4a1a" stroke-width="2"/>'
            '<path d="M-24,-40 Q0,40 24,-40 Z" fill="#c9a03c" stroke="#6a4a1a" stroke-width="2"/>'
            f'{arms}{crystals}<circle cx="0" cy="20" r="10" fill="#c9a03c" stroke="#6a4a1a" stroke-width="2"/></g>')


def nameplate(text, w=200):
    return (f'<g><path d="M{-w/2},0 L{w/2},0 L{w/2-8},-50 L{-w/2+8},-50 Z" fill="#f6f2e8" stroke="#3b2d27" stroke-width="2.4"/>'
            f'<path d="M{-w/2},0 L{w/2},0 L{w/2},6 L{-w/2},6 Z" fill="#c9c2b0"/>'
            f'<text x="0" y="-15" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="{min(26, 300/len(text)):.0f}" fill="#2b2622" letter-spacing="1">{text}</text></g>')


def desk_flag(kind, s=1.0):
    return (f'<g transform="scale({s})"><ellipse cx="0" cy="0" rx="18" ry="5" fill="#8a8a8a" stroke="#3b2d27" stroke-width="2"/>'
            f'<path d="M0,0 L0,-120" stroke="#c9c2b0" stroke-width="4"/><g transform="translate(2,-118) scale(.36)">{C.flag(kind, 180, 120) if kind != "iran" else C.flag("iran", 180, 120)}</g></g>')


def microphone(s=1.0, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="scale({f*s},{s})"><ellipse cx="0" cy="0" rx="22" ry="6" fill="#2a2a30"/><rect x="-16" y="-10" width="32" height="10" rx="3" fill="#33333a"/>'
            '<path d="M0,-10 Q4,-60 34,-84" fill="none" stroke="#2a2a30" stroke-width="5"/><rect x="28" y="-96" width="22" height="12" rx="5" fill="#2a2a30" transform="rotate(-40,39,-90)"/>'
            '<circle cx="8" cy="-6" r="3" fill="#e84a3a"/></g>')


def folder(col="#2a4a6a", s=1.0, rot=0):
    return (f'<g transform="scale({s}) rotate({rot})"><path d="M-70,0 L70,0 L60,-26 L-60,-26 Z" fill="{col}" stroke="#3b2d27" stroke-width="2"/>'
            '<path d="M-56,-22 L56,-22 L52,-28 L-52,-28 Z" fill="#f6f2e8"/><path d="M-50,-14 L40,-14" stroke="#c9a03c" stroke-width="2"/></g>')


def water_set(s=1.0):
    return (f'<g transform="scale({s})"><rect x="-12" y="-74" width="24" height="74" rx="6" fill="#bcdcec" stroke="#3e5a6a" stroke-width="2" opacity=".95"/>'
            '<rect x="-7" y="-88" width="14" height="16" rx="3" fill="#2a6aa0" stroke="#3e5a6a" stroke-width="2"/><rect x="-12" y="-52" width="24" height="18" fill="#2a6aa0" opacity=".8"/>'
            '<path d="M22,-40 L46,-40 L43,0 L25,0 Z" fill="#e8f4fa" stroke="#6a8a9a" stroke-width="2" opacity=".9"/><path d="M24,-24 L44,-24" stroke="#9ac4d8" stroke-width="3"/></g>')


def plume(pid, x, y, h=420, w=70, lean=80, seed=1, dark="#4a3e42", lit="#f2a878", fire=True):
    """Smoke column rising from beyond the horizon, bending with the wind and spreading at the top;
    lit on its left side by the low morning sun."""
    rng = random.Random(seed)
    body, light = "", ""
    n = 16
    for i in range(n):
        f = i / (n - 1)
        cx = x + lean * f ** 2 + rng.uniform(-8, 8)
        cy = y - h * (1 - (1 - f) ** 1.4)
        r = w * (.4 + 2.0 * f ** 1.5) * rng.uniform(.85, 1.1)
        body += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{r*1.25:.0f}" ry="{r*.7:.0f}" fill="{dark}" opacity="{.8 - .45*f:.2f}"/>'
        light += f'<ellipse cx="{cx - r*.45:.0f}" cy="{cy - r*.15:.0f}" rx="{r*.6:.0f}" ry="{r*.45:.0f}" fill="{lit}" opacity="{.45 - .25*f:.2f}"/>'
    base = (f'<ellipse cx="{x}" cy="{y}" rx="{w*1.6:.0f}" ry="{w*.4:.0f}" fill="#ff9a4a" opacity=".6"/>' if fire else "")
    return (f'<filter id="{pid}" x="-80%" y="-40%" width="260%" height="180%"><feGaussianBlur stdDeviation="12"/></filter>'
            f'<g filter="url(#{pid})">{body}{light}{base}</g>')


def greenhouse(s=1.0):
    return (f'<g transform="scale({s})"><path d="M-160,0 L-160,-60 Q-160,-120 0,-120 Q160,-120 160,-60 L160,0 Z" fill="#eef2f0" stroke="#7a8a8a" stroke-width="2.5" opacity=".95"/>'
            + "".join(f'<path d="M{x},0 L{x},-60 Q{x},-{116 - abs(x)*0.2:.0f} {x*0.2:.0f},-{120 - abs(x)*0.05:.0f}" fill="none" stroke="#a8b4b4" stroke-width="2"/>' for x in (-120, -60, 0, 60, 120))
            + '<path d="M60,-118 Q160,-120 160,-60 L160,0 L100,0 Q110,-80 60,-118 Z" fill="#000" opacity=".08"/></g>')


def tree_line(seed=1, n=30, w=3000, cols=("#4f6a3a", "#5f7a44", "#46603a")):
    rng = random.Random(seed)
    return "".join(f'<ellipse cx="{rng.uniform(-w/2, w/2):.0f}" cy="{-rng.uniform(20,60):.0f}" rx="{rng.uniform(40,80):.0f}" ry="{rng.uniform(30,60):.0f}" fill="{rng.choice(cols)}"/>' for _ in range(n))
