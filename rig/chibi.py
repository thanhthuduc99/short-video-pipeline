"""v2 CHIBI RIG (client style): big wide head, tiny body, thin outlines, muted colours.
Same public API and element ids as v1: <p>, <p>-al, <p>-ar, <p>-head, <p>-eyes, <p>-mouth, <p>-legs.
Imported at the bottom of chars_il.py, so it overrides head/person/_arm there."""
import re as _re
import colorsys as _cs
import chars_il as _v1
from lib import INK

CINK = "#3b2d27"
SKINS2 = {"a": "#f3d2b3", "b": "#e9be98", "c": "#d4a37c", "d": "#b9845d"}


def _thin(svg, k=0.55):
    svg = _re.sub(r'stroke-width="([0-9.]+)"', lambda m: f'stroke-width="{max(1.6, float(m.group(1)) * k):.1f}"', svg)
    return svg.replace(INK, CINK)


def mute(c, s=0.8, v=0.95):
    if not isinstance(c, str) or not c.startswith("#") or len(c) != 7:
        return c
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, sat = _cs.rgb_to_hls(r, g, b)
    r, g, b = _cs.hls_to_rgb(h, l * v + (1 - v) * 0.35, sat * s)
    return "#%02x%02x%02x" % (int(r * 255), int(g * 255), int(b * 255))


def _beanie(col, p=None):
    c = col or "#6f747a"
    ribs = "".join(f'<path d="M{x},-60 L{x*1.05:.0f},-98" stroke="#000" stroke-width="2.4" opacity=".25"/>' for x in range(-66, 67, 12))
    return "", (f'<path d="M-82,-40 Q-86,-112 0,-116 Q86,-112 82,-40 Z" fill="{c}" stroke="{CINK}" stroke-width="3"/>{ribs}'
                f'<path d="M-86,-56 Q0,-72 86,-56 L86,-34 Q0,-50 -86,-34 Z" fill="{c}" stroke="{CINK}" stroke-width="3"/>'
                + "".join(f'<path d="M{x},-52 L{x},-40" stroke="#000" stroke-width="2.4" opacity=".3"/>' for x in range(-76, 77, 10)))


def _cap(col, p=None):
    c = col or "#5f6448"
    return "", (f'<path d="M-80,-44 Q-84,-108 0,-110 Q84,-108 80,-44 Z" fill="{c}" stroke="{CINK}" stroke-width="3"/>'
                f'<path d="M-30,-48 Q30,-52 104,-38 Q80,-22 -10,-34 Z" fill="{c}" stroke="{CINK}" stroke-width="3"/>'
                f'<path d="M-80,-50 Q0,-64 80,-50" fill="none" stroke="#000" stroke-width="2.4" opacity=".3"/><circle cx="-6" cy="-84" r="9" fill="#c9a03c" stroke="{CINK}" stroke-width="2"/>')


def _keffiyeh(col, p="k", plain=False):
    """Soft cloth keffiyeh (pre-scale coords, x is stretched 1.22 by head()). Widths are thinned x0.55 by _thin."""
    c = col or "#f1ece1"
    ink = "#3b2d27"
    pid = f"kf{p}"
    pat = (f'<defs><pattern id="{pid}" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="2.5" cy="2.5" r="1.2" fill="#3b2d27" opacity=".42"/>'
           f'<circle cx="7" cy="7" r="1.0" fill="#3b2d27" opacity=".3"/></pattern></defs>')
    drape = ("M-70,-24 Q-82,-104 0,-108 Q82,-104 70,-24 Q82,30 100,68 Q118,94 110,114 Q90,128 64,118 Q40,130 18,118 Q0,126 -18,118 "
             "Q-40,130 -64,118 Q-90,128 -110,114 Q-118,94 -100,68 Q-82,30 -70,-24 Z")
    if plain:
        pat = ""
    back = (pat + f'<path d="{drape}" fill="{c}" stroke="{ink}" stroke-width="5" stroke-linejoin="round"/>'
            + ("" if plain else f'<path d="{drape}" fill="url(#{pid})"/>')
            + (
            '<path d="M30,-90 Q74,-60 76,10 Q90,56 108,90 Q108,110 90,120 Q84,70 60,30 Q50,-40 30,-90 Z" fill="#000" opacity=".13"/>'
            '<path d="M-78,30 Q-96,70 -96,112 M-60,52 Q-70,88 -66,120 M-34,70 Q-38,96 -36,122 M78,30 Q96,70 96,112 M60,52 Q70,88 66,120 M34,70 Q38,96 36,122" fill="none" stroke="#000" stroke-width="3.5" stroke-linecap="round" opacity=".2"/>'))
    cap = "M-76,6 Q-86,-104 0,-108 Q86,-104 76,6 Q86,46 102,84 Q94,98 78,94 Q72,40 64,-6 Q58,-54 0,-58 Q-58,-54 -64,-6 Q-72,40 -78,94 Q-94,98 -102,84 Q-86,46 -76,6 Z"
    front = (f'<path d="{cap}" fill="{c}" stroke="{ink}" stroke-width="5" stroke-linejoin="round"/>' + ("" if plain else f'<path d="{cap}" fill="url(#{pid})"/>')
             + (
             '<path d="M24,-104 Q78,-90 80,-10 Q88,40 102,84 Q94,98 78,94 Q72,40 64,-6 Q60,-40 36,-54 Z" fill="#000" opacity=".12"/>'
             '<path d="M-60,-56 Q-40,-90 0,-96 M-74,14 Q-82,50 -94,84 M74,14 Q82,50 94,84" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".4"/>')
             + ("" if plain else '<path d="M-74,-62 Q0,-92 74,-62" fill="none" stroke="#1d1a1c" stroke-width="10" stroke-linecap="round"/>'
             '<path d="M-72,-46 Q0,-76 72,-46" fill="none" stroke="#1d1a1c" stroke-width="9" stroke-linecap="round"/>'
             '<path d="M-60,-66 Q0,-90 60,-66" fill="none" stroke="#6a6468" stroke-width="2.6" stroke-linecap="round" opacity=".7"/>'))
    return back, front


def _scarf(col, p="s"):
    b, f = _keffiyeh(col or "#9e3b33", p, plain=True)
    return f'<g transform="translate(0,-8) scale(.84,.86)">{b}</g>', f




def _helmet(col, p=None):
    """Steel helmet (1940s-1970s), round dome with rim, strap and net lines."""
    c = col or "#5e6440"
    dk = _shade_hex(c, .72)
    return "", (f'<path d="M-84,-30 Q-90,-112 0,-116 Q90,-112 84,-30 Z" fill="{c}" stroke="{CINK}" stroke-width="5"/>'
                f'<path d="M-100,-30 Q0,-52 100,-30 Q96,-18 86,-16 Q0,-36 -86,-16 Q-96,-18 -100,-30 Z" fill="{dk}" stroke="{CINK}" stroke-width="4"/>'
                f'<path d="M-60,-96 Q-10,-50 30,-30 M-20,-112 Q20,-70 70,-46 M40,-108 Q50,-80 76,-62 M-80,-66 Q-50,-56 -20,-34" fill="none" stroke="{dk}" stroke-width="3" opacity=".8"/>'
                f'<path d="M-46,-100 Q-16,-112 18,-108" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".22"/>')


def _beret(col, p=None):
    c = col or "#5a6a3a"
    return "", (f'<path d="M-88,-40 Q-96,-104 -10,-110 Q86,-110 92,-64 Q96,-40 80,-36 Q0,-50 -88,-40 Z" fill="{c}" stroke="{CINK}" stroke-width="5"/>'
                f'<path d="M-90,-40 Q0,-56 82,-36" fill="none" stroke="{_shade_hex(c, .65)}" stroke-width="8"/>'
                f'<circle cx="-46" cy="-62" r="10" fill="#c9a03c" stroke="{CINK}" stroke-width="3"/>')


def _back_cover(hw, hw_col, p):
    """Back view of head cloths and helmets (no face details)."""
    if hw in ("keffiyeh", "scarf", "ghutra"):
        col = hw_col or {"keffiyeh": "#f1ece1", "scarf": "#9e3b33", "ghutra": "#f6f4ee"}[hw]
        kb, _ = _keffiyeh(col, p, plain=(hw != "keffiyeh"))
        crown = "M-78,0 Q-86,-104 0,-108 Q86,-104 78,0 Q80,60 72,92 Q0,106 -72,92 Q-80,60 -78,0 Z"
        kb2 = (f'<path d="{crown}" fill="{col}" stroke="#3b2d27" stroke-width="5"/>'
               + (f'<path d="{crown}" fill="url(#kf{p})"/>' if hw == "keffiyeh" else "")
               + '<path d="M30,-96 Q80,-70 76,20 Q76,70 66,94 Q56,40 52,0 Q48,-60 30,-96 Z" fill="#000" opacity=".12"/>'
               + '<path d="M-40,30 Q-44,66 -40,96 M0,40 L0,104 M40,30 Q44,66 40,96" fill="none" stroke="#000" stroke-width="3" opacity=".15"/>'
               + ('<path d="M-78,-58 Q0,-80 78,-58" fill="none" stroke="#1d1a1c" stroke-width="10" stroke-linecap="round"/>'
                  '<path d="M-77,-42 Q0,-64 77,-42" fill="none" stroke="#1d1a1c" stroke-width="9" stroke-linecap="round"/>' if hw in ("keffiyeh", "ghutra") else ""))
        return kb, kb2
    if hw == "crusader":
        return "", ('<path d="M-84,-80 Q-84,-112 0,-116 Q84,-112 84,-80 L84,98 Q0,112 -84,98 Z" fill="#c4cad0" stroke="#3b2d27" stroke-width="6" stroke-linejoin="round"/>'
                    '<path d="M-84,-80 Q0,-100 84,-80 M-84,20 Q0,34 84,20" fill="none" stroke="#8f979e" stroke-width="5"/>'
                    '<path d="M-50,-100 L-50,96" stroke="#fff" stroke-width="7" opacity=".3"/>')
    if hw == "greek":
        return "", ('<g transform="translate(0,-28) scale(.62)"><path d="M-92,-110 Q-40,-230 0,-226 Q40,-230 92,-110 Q40,-150 0,-150 Q-40,-150 -92,-110 Z" fill="#7a2a24" stroke="#3b2d27" stroke-width="5"/></g>'
                    '<path d="M-90,40 Q-100,-104 0,-112 Q100,-104 90,40 Q0,56 -90,40 Z" fill="#c8963c" stroke="#3b2d27" stroke-width="6"/>'
                    '<path d="M-60,-90 Q0,-104 60,-90" fill="none" stroke="#f3d48a" stroke-width="6" opacity=".6"/>')
    if hw == "roman":
        return "", ('<path d="M-104,-124 Q0,-170 104,-124 L96,-104 Q0,-146 -96,-104 Z" fill="#b8322a" stroke="#3b2d27" stroke-width="5"/>'
                    '<path d="M-86,30 Q-94,-110 0,-116 Q94,-110 86,30 Q100,40 110,40 L104,56 Q0,70 -104,56 L-110,40 Q-100,40 -86,30 Z" fill="#b9c0c6" stroke="#3b2d27" stroke-width="6" stroke-linejoin="round"/>'
                    '<path d="M-40,-100 Q0,-110 40,-100" fill="none" stroke="#fff" stroke-width="5" opacity=".5"/>')
    if hw == "nemes":
        stripes = "".join(f'<path d="M-110,{y} L110,{y}" stroke="#2f5fa8" stroke-width="8"/>' for y in range(-110, 120, 18))
        return "", (f'<clipPath id="{p}-nb"><path d="M-80,-60 Q-90,-116 0,-118 Q90,-116 80,-60 L104,96 L-104,96 Z"/></clipPath>'
                    '<path d="M-80,-60 Q-90,-116 0,-118 Q90,-116 80,-60 L104,96 L-104,96 Z" fill="#e0b347"/>'
                    f'<g clip-path="url(#{p}-nb)">{stripes}</g>'
                    '<path d="M-80,-60 Q-90,-116 0,-118 Q90,-116 80,-60 L104,96 L-104,96 Z" fill="none" stroke="#3b2d27" stroke-width="5"/>'
                    '<path d="M-30,96 Q0,140 30,96 Z" fill="#e0b347" stroke="#3b2d27" stroke-width="4"/>')
    return None


EXTRA_WEAR = {"beanie": _beanie, "cap": _cap}
EXTRA_WEAR["keffiyeh"] = _keffiyeh
EXTRA_WEAR["scarf"] = _scarf
EXTRA_WEAR["helmet"] = _helmet
EXTRA_WEAR["beret"] = _beret


HEAD_D = "M-98,-6 C-100,-66 -62,-92 0,-92 C62,-92 100,-66 98,-6 C96,52 62,80 0,80 C-62,80 -96,52 -98,-6 Z"


def _eyes2(mood):
    out = []
    for s in (-1, 1):
        x, y = s * 38, 6
        if mood in ("wide", "shock"):
            out.append(f'<circle cx="{x}" cy="{y}" r="14" fill="#fff" stroke="{CINK}" stroke-width="3"/><circle cx="{x}" cy="{y+1}" r="4.5" fill="{CINK}"/>')
            out.append(f'<path d="M{x-12},{y-28} Q{x},{y-34} {x+12},{y-28}" fill="none" stroke="{CINK}" stroke-width="3.6" stroke-linecap="round"/>')
            continue
        out.append(f'<ellipse cx="{x}" cy="{y+2}" rx="5.2" ry="6.4" fill="{CINK}"/><circle cx="{x+1.8}" cy="{y-0.6}" r="1.5" fill="#fff"/>')
        lid = {"angry": f'M{x-11},{y-6} L{x+11},{y-4}', "cold": f'M{x-11},{y-3} Q{x},{y-8} {x+11},{y-3}'}.get(mood, f'M{x-11},{y-5} Q{x},{y-10} {x+11},{y-5}')
        out.append(f'<path d="{lid}" fill="none" stroke="{CINK}" stroke-width="3" stroke-linecap="round"/>')
        if mood == "angry":
            out.append(f'<path d="M{x - 13*s},{y-27} L{x + 10*s},{y-17}" stroke="{CINK}" stroke-width="4.2" stroke-linecap="round"/>')
        elif mood == "cold":
            out.append(f'<path d="M{x + 12*s},{y-20} L{x - 10*s},{y-27}" stroke="{CINK}" stroke-width="3.8" stroke-linecap="round"/>')
        else:
            out.append(f'<path d="M{x-11},{y-24} Q{x},{y-28} {x+11},{y-24}" fill="none" stroke="{CINK}" stroke-width="3.6" stroke-linecap="round"/>')
    return "".join(out)


def beard2(style, c, p):
    """Symmetric beard in head coords (head oval is x -98..98, y -92..80). Centre axis x=0."""
    dk = _shade_hex(c, .78)
    if style in ("full", "curly"):
        low = 132 if style == "full" else 146
        outer = (f"M-97,0 Q-100,72 -62,{low-26} Q-32,{low} 0,{low+2} Q32,{low} 62,{low-26} Q100,72 97,0 "
                 "Q90,22 72,26 Q54,30 42,46 Q24,64 0,64 Q-24,64 -42,46 Q-54,30 -72,26 Q-90,22 -97,0 Z")
        body = f'<path d="{outer}" fill="{c}" stroke="{CINK}" stroke-width="3.2" stroke-linejoin="round"/>'
        if style == "curly":
            body += "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{c}" stroke="{CINK}" stroke-width="2"/><path d="M{x-4},{y+1} q4,-6 8,0" fill="none" stroke="{dk}" stroke-width="2"/>'
                            for y, xs in ((84, range(-64, 65, 16)), (102, range(-48, 49, 16)), (120, range(-32, 33, 16)), (136, range(-16, 17, 16))) for x in xs)
        else:
            body += "".join(f'<path d="M{sx*x},{y} q{sx*-4},14 {sx*-2},26" fill="none" stroke="{dk}" stroke-width="2.4" stroke-linecap="round"/>' for sx in (-1, 1) for x, y in ((80, 40), (64, 60), (46, 84), (26, 98)))
            body += f'<path d="M0,80 L0,{low-6}" stroke="{dk}" stroke-width="2.4" stroke-linecap="round"/>'
    elif style == "short":
        outer = ("M-97,2 Q-98,60 -66,88 Q-34,108 0,110 Q34,108 66,88 Q98,60 97,2 "
                 "Q90,22 72,26 Q54,32 42,48 Q24,64 0,64 Q-24,64 -42,48 Q-54,32 -72,26 Q-90,22 -97,2 Z")
        body = (f'<path d="{outer}" fill="{c}" stroke="{CINK}" stroke-width="3" stroke-linejoin="round"/>'
                + "".join(f'<path d="M{sx*x},{y} q{sx*-3},10 {sx*-1},18" fill="none" stroke="{dk}" stroke-width="2.2" stroke-linecap="round"/>' for sx in (-1, 1) for x, y in ((78, 44), (56, 66), (30, 84))))
    else:
        body = ""
    must = (f'<path d="M-38,40 Q-20,26 0,34 Q20,26 38,40 Q30,50 16,46 Q6,44 0,40 Q-6,44 -16,46 Q-30,50 -38,40 Z" fill="{c}" stroke="{CINK}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<path d="M0,34 L0,40" stroke="{dk}" stroke-width="2"/>')
    return f'<g id="{p}-beard">{body}', f'{must}</g>'


def _shade_hex(c, f):
    c = c if isinstance(c, str) and c.startswith("#") and len(c) == 7 else "#555555"
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % (int(r * f), int(g * f), int(b * f))


def _back_hair(style, col, sk):
    """Back of the head: skin nape + hair mass with strands, crown whorl, highlight."""
    if style == "grey":
        band = "M-99,-18 Q-104,40 -70,70 Q0,96 70,70 Q104,40 99,-18 Q90,-4 80,10 Q60,40 0,46 Q-60,40 -80,10 Q-90,-4 -99,-18 Z"
        return (f'<path d="{band}" fill="{col}" stroke="{CINK}" stroke-width="2.6" stroke-linejoin="round"/>'
                + "".join(f'<path d="M{x},{y0} q{-x*0.04:.0f},14 {-x*0.02:.0f},26" fill="none" stroke="#000" stroke-width="2" opacity=".18"/>' for x, y0 in ((-80, 20), (-50, 42), (-20, 52), (20, 52), (50, 42), (80, 20)))
                + '<path d="M-40,-60 Q0,-80 40,-60" fill="none" stroke="#fff" stroke-width="6" opacity=".22"/>')
    if style == "curly":
        bumps = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{CINK}" stroke-width="2.4"/>' for x, y, r in
                        ((-74, -44, 30), (-40, -76, 32), (0, -84, 34), (40, -76, 32), (74, -44, 30), (-86, 0, 24), (86, 0, 24), (-60, 30, 26), (60, 30, 26), (-22, 36, 28), (22, 36, 28), (0, -20, 40)))
        return bumps + f'<path d="M-30,-50 Q0,-66 30,-50" fill="none" stroke="#fff" stroke-width="5" opacity=".2"/>'
    hair = ("M-100,0 Q-104,-96 0,-100 Q104,-96 100,0 Q98,38 82,54 Q66,44 52,56 Q38,46 24,58 Q12,48 0,60 Q-12,48 -24,58 Q-38,46 -52,56 Q-66,44 -82,54 Q-98,38 -100,0 Z")
    strands = "".join(f'<path d="M{sx*x0},{y0} Q{sx*x1},{y1} {sx*x2},{y2}" fill="none" stroke="#000" stroke-width="2.6" stroke-linecap="round" opacity=".25"/>' for sx in (-1, 1)
                      for x0, y0, x1, y1, x2, y2 in ((6, -58, 40, -60, 70, -30), (8, -50, 30, -20, 50, 30), (4, -46, 14, 0, 18, 44), (10, -62, 60, -84, 86, -40)))
    return (f'<path d="{hair}" fill="{col}" stroke="{CINK}" stroke-width="3"/>{strands}'
            f'<path d="M-4,-60 q6,-8 12,0 q-6,8 -12,0" fill="none" stroke="#000" stroke-width="2.4" opacity=".3"/>'
            f'<path d="M-62,-70 Q-30,-92 10,-90" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".22"/>')


def _hair2(style, col):
    """Hair caps in head coordinates (no x-stretch). The outer edge sits outside HEAD_D so no scalp shows."""
    dk = _shade_hex(col, .72)
    lt = "#ffffff"
    top = "M-101,10 C-105,-70 -64,-99 0,-99 C64,-99 105,-70 101,10 "
    if style == "short":
        d = top + "L94,10 Q92,-26 76,-38 Q62,-32 50,-48 Q34,-36 18,-52 Q0,-40 -18,-52 Q-34,-36 -50,-48 Q-62,-32 -76,-38 Q-92,-26 -94,10 Z"
        tex = ('<path d="M-60,-64 Q-40,-84 -10,-88 M10,-88 Q44,-84 66,-60 M-30,-56 Q-20,-74 0,-80 M24,-56 Q34,-72 50,-70" fill="none" stroke="%s" stroke-width="2.4" stroke-linecap="round" opacity=".7"/>' % dk)
    elif style == "side":
        d = top + "L94,10 Q94,-30 80,-46 Q52,-66 12,-60 Q-30,-54 -60,-32 Q-84,-14 -94,10 Z"
        tex = ('<path d="M-16,-96 Q-24,-80 -28,-60 M-50,-80 Q-64,-56 -76,-30 M20,-88 Q56,-80 80,-50 M0,-70 Q34,-70 62,-52" fill="none" stroke="%s" stroke-width="2.4" stroke-linecap="round" opacity=".7"/>' % dk)
    elif style == "curly":
        d = top + "L95,14 Q90,-22 74,-36 Q60,-28 48,-42 Q34,-30 18,-44 Q0,-32 -18,-44 Q-34,-30 -48,-42 Q-60,-28 -74,-36 Q-90,-22 -95,14 Z"
        bumps = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{CINK}" stroke-width="3"/>'
                        for x, y, r in ((-96, -4, 18), (-90, -40, 22), (-68, -74, 24), (-36, -96, 26), (0, -104, 26), (36, -96, 26), (68, -74, 24), (90, -40, 22), (96, -4, 18)))
        tex = bumps + "".join(f'<path d="M{x-8},{y} q8,-10 16,0" fill="none" stroke="{dk}" stroke-width="2.4" stroke-linecap="round"/>'
                              for x, y in ((-60, -62), (-26, -78), (10, -82), (44, -70), (72, -50), (-80, -30), (-40, -52), (20, -58)))
    elif style == "grey":
        return (f'<path d="M-101,14 Q-108,-40 -84,-62 Q-70,-66 -66,-50 Q-74,-24 -76,10 Q-88,22 -101,14 Z M101,14 Q108,-40 84,-62 Q70,-66 66,-50 Q74,-24 76,10 Q88,22 101,14 Z" fill="{col}" stroke="{CINK}" stroke-width="3" stroke-linejoin="round"/>'
                f'<path d="M-90,-30 Q-86,-48 -78,-56 M90,-30 Q86,-48 78,-56" fill="none" stroke="{dk}" stroke-width="2.2" stroke-linecap="round"/>')
    else:
        return ""
    return (f'<path d="{d}" fill="{col}" stroke="{CINK}" stroke-width="3.2" stroke-linejoin="round"/>{tex}'
            f'<path d="M-62,-80 Q-30,-96 6,-94" fill="none" stroke="{lt}" stroke-width="6" stroke-linecap="round" opacity=".18"/>')


MOUTHS2 = {
    "smirk": f'<path d="M-10,44 Q0,49 12,42" fill="none" stroke="{CINK}" stroke-width="3" stroke-linecap="round"/>',
    "flat": f'<path d="M-9,45 L9,45" stroke="{CINK}" stroke-width="3" stroke-linecap="round"/>',
    "frown": f'<path d="M-10,49 Q0,42 10,49" fill="none" stroke="{CINK}" stroke-width="3" stroke-linecap="round"/>',
    "sad": f'<path d="M-8,49 Q0,44 8,49" fill="none" stroke="{CINK}" stroke-width="3" stroke-linecap="round"/>',
    "o": f'<ellipse cx="0" cy="46" rx="8" ry="10" fill="#7a2a24" stroke="{CINK}" stroke-width="2.6"/><ellipse cx="0" cy="51" rx="4.5" ry="3" fill="#d46a5a"/>',
    "shout": f'<path d="M-18,38 Q0,34 18,38 Q15,64 0,64 Q-15,64 -18,38 Z" fill="#7a2a24" stroke="{CINK}" stroke-width="2.6"/><path d="M-14,40 Q0,37 14,40 L13,45 Q0,43 -13,45 Z" fill="#fff"/><ellipse cx="0" cy="57" rx="7" ry="4" fill="#d46a5a"/>',
    "smile": f'<path d="M-14,40 Q0,43 14,40 Q11,56 0,56 Q-11,56 -14,40 Z" fill="#7a2a24" stroke="{CINK}" stroke-width="2.6"/><path d="M-11,41 Q0,43 11,41 L10,45 Q0,46 -10,45 Z" fill="#fff"/>',
    "none": "",
}


def head(p, skin="a", hair_style="short", hair_col="#3b2a20", hw=None, hw_col=None, mood="calm", mouth="smirk", beard_style="", beard_col=None, ears=True, sweat=False, turn=0, back=False):
    sk = SKINS2.get(skin, skin)
    if beard_style or hw in ("keffiyeh", "scarf", "nemes", "greek", "roman", "crusader", "ghutra", "turban"):
        turn = 0
    hair_col = mute(hair_col, .7, .95)
    hw_col = mute(hw_col, .7) if hw_col else hw_col
    wback, front = (EXTRA_WEAR[hw](hw_col, p) if hw in EXTRA_WEAR else _v1.wear(hw, p, hw_col)) if hw else ("", "")
    covers = hw in ("scarf", "keffiyeh", "nemes", "crusader")
    S = '<g transform="scale(1.22,1)">'
    g = [f'<g id="{p}-head">', S + _thin(wback) + '</g>' if wback else ""]
    if hair_style in ("short", "side", "curly") and not covers and hw not in ("greek", "roman"):
        g.append(f'<path d="M-98,0 Q-102,34 -88,50 L-84,4 Z M98,0 Q102,34 88,50 L84,4 Z" fill="{hair_col}" stroke="{CINK}" stroke-width="2.4"/>')
    if back:
        hc = hw_col if covers and hw_col else (hair_col if not covers else "#f4f0e6")
        g.append("".join(f'<ellipse cx="{s*98}" cy="14" rx="11" ry="15" fill="{sk}" stroke="{CINK}" stroke-width="2.6"/>' for s in (-1, 1)) if not covers else "")
        bc = _back_cover(hw, hw_col, p)
        if bc is not None:
            kb, kb2 = bc
            g.append(S + _thin(kb) + '</g>' + S + _thin(kb2) + '</g>')
            g.append("</g>")
            return "".join(g)
        g.append(f'<path d="{HEAD_D}" fill="{sk}" stroke="{CINK}" stroke-width="3.4"/>')
        g.append(_back_hair(hair_style if hair_style in ("short", "side", "curly", "grey") else "short", hair_col, sk))
        if hw == "kippah":
            g.append(S + _thin(front) + '</g>')
            front = ""
        if hw in ("ottoman", "british"):  # badges sit on the front of the hat only
            front = _re.sub(r'<path d="M60,-110[^>]*/>|<circle cx="0" cy="-86"[^>]*/>', "", front)
        if front and hw not in ("scarf", "keffiyeh", "ghutra"):
            g.append(S + _thin(front) + '</g>')
        g.append("</g>")
        return "".join(g)
    if ears and not covers:
        sides = (-1, 1) if not turn else ((-1,) if turn > 0 else (1,))
        g.append("".join(f'<ellipse cx="{s*98 - turn*6}" cy="14" rx="11" ry="15" fill="{sk}" stroke="{CINK}" stroke-width="2.6"/>' for s in sides))
    g.append(f'<clipPath id="{p}-hc"><path d="{HEAD_D}"/></clipPath>'
             f'<path id="{p}-face" d="{HEAD_D}" fill="{sk}"/><g clip-path="url(#{p}-hc)"><ellipse cx="80" cy="10" rx="50" ry="110" fill="#8a5a3a" opacity=".11"/><ellipse cx="-50" cy="-58" rx="40" ry="20" fill="#fff" opacity=".12"/></g>'
             f'<path d="{HEAD_D}" fill="none" stroke="{CINK}" stroke-width="3.4"/>')
    if hw != "crusader":
        if turn:
            g.append(f'<clipPath id="{p}-fc"><rect x="-100" y="-200" width="200" height="420"/></clipPath><g clip-path="url(#{p}-fc)">')
        tsh = (9 if covers else 15) * turn
        g.append(f'<g transform="translate({tsh},0)">')
        g.append(f'<g id="{p}-eyes">{_eyes2(mood)}</g>')
        g.append(f'<path d="M{1+4*turn},16 Q{9+5*turn},22 {2+4*turn},28" fill="none" stroke="{CINK}" stroke-width="2.8" stroke-linecap="round"/>')
        b0, b1 = beard2(beard_style, mute(beard_col or hair_col, .7, .95), p) if beard_style else ("", "")
        if beard_style == "mustache":
            b0 = f'<g id="{p}-beard">'
        g.append(b0)
        g.append(f'<g id="{p}-mouth">{MOUTHS2.get(mouth, MOUTHS2["smirk"])}</g>')
        g.append(b1)
        g.append('</g>')
        if turn:
            g.append('</g>')
        if not covers and hw not in ("greek", "roman", "ottoman", "babylon", "persia", "assyria"):
            g.append(_hair2(hair_style, hair_col))
        if sweat:
            g.append(f'<path d="M84,-30 Q96,-8 88,2 Q78,8 74,-4 Q74,-14 84,-30 Z" fill="#9fd0ea" stroke="{CINK}" stroke-width="2.4"/>')
    if front:
        g.append(S + _thin(front) + '</g>')
    g.append("</g>")
    return "".join(g)


def _arm(p, side, x, y, coat, skin, rot=0, prop="", cuff=None, sleeve=104):
    cuffs = f'<rect x="-12" y="40" width="24" height="10" rx="4" fill="{cuff}" stroke="{CINK}" stroke-width="2.4"/>' if cuff else ""
    pr = f'<g transform="translate(0,-46) scale(.85)">{_thin(prop, .7)}</g>' if prop else ""
    return (f'<g transform="translate({x},{y})"><g id="{p}-a{side}" transform="rotate({rot})">'
            f'<path d="M-13,-4 Q0,-10 13,-4 L12,48 Q0,54 -12,48 Z" fill="{coat}" stroke="{CINK}" stroke-width="2.8" stroke-linejoin="round"/>{cuffs}{pr}'
            f'<circle cx="0" cy="60" r="14" fill="{skin}" stroke="{CINK}" stroke-width="2.8"/>'
            f'<ellipse cx="{-9 if side == "r" else 9}" cy="54" rx="5" ry="7" fill="{skin}" stroke="{CINK}" stroke-width="2.2"/></g></g>')


def person(p, coat="#5a6b8a", skin="a", legs=True, pants="#3a3a44", shoes="#1c1a18", robe=False, arms=(0, 0),
           prop_l="", prop_r="", collar=None, tie=None, belt=None, sash=None, cuff=None, shadow=True, dress=None, back=False, **hk):
    sk = SKINS2.get(skin, skin)
    if back:
        collar = tie = None
    coat, pants, dress, sash, belt, tie = (mute(c) if c else c for c in (coat, pants, dress, sash, belt, tie))
    shoes = mute(shoes)
    s = [f'<g id="{p}">']
    if shadow:
        s.append(f'<ellipse cx="0" cy="{48 if legs and not robe else 6}" rx="70" ry="11" fill="#000" opacity=".2"/>')
    if legs and not robe:
        s.append(f'<g id="{p}-legs"><path d="M-30,-6 L-6,-6 L-7,34 L-29,34 Z" fill="{pants}" stroke="{CINK}" stroke-width="2.8"/>'
                 f'<path d="M6,-6 L30,-6 L29,34 L7,34 Z" fill="{pants}" stroke="{CINK}" stroke-width="2.8"/>'
                 f'<path d="M-32,30 L-6,30 L-5,42 Q-5,48 -12,48 L-38,48 Q-42,40 -32,36 Z" fill="{shoes}" stroke="{CINK}" stroke-width="2.6"/>'
                 f'<path d="M6,30 L32,30 L32,36 Q42,40 38,48 L12,48 Q5,48 5,42 Z" fill="{shoes}" stroke="{CINK}" stroke-width="2.6"/></g>')
    s.append(_arm(p, "l", -44, -100, coat, sk, arms[0], prop_l, cuff))
    if robe:
        body = "M-54,8 L-48,-92 Q-46,-118 -18,-122 L18,-122 Q46,-118 48,-92 L54,8 Q0,16 -54,8 Z"
    else:
        body = "M-48,2 L-46,-92 Q-44,-118 -18,-122 L18,-122 Q44,-118 46,-92 L48,2 Q0,8 -48,2 Z"
    s.append(f'<clipPath id="{p}-bc"><path d="{body}"/></clipPath><path d="{body}" fill="{coat}"/>'
             f'<g clip-path="url(#{p}-bc)"><rect x="18" y="-130" width="50" height="150" fill="#000" opacity=".16"/>'
             + (f'<path d="M-60,-40 L60,-40 L60,20 L-60,20 Z" fill="{dress}"/>' if dress else "")
             + (f'<path d="M-44,-116 L50,-14 L50,6 L-50,-96 Z" fill="{sash}"/>' if sash else "")
             + (f'<rect x="-60" y="-52" width="120" height="12" fill="{belt}"/><rect x="-8" y="-54" width="16" height="16" rx="2" fill="#c9a03c"/>' if belt else "")
             + f'</g><path d="{body}" fill="none" stroke="{CINK}" stroke-width="3" stroke-linejoin="round"/>')
    if collar:
        s.append(f'<path d="M-18,-122 L0,-92 L18,-122 Z" fill="{collar}" stroke="{CINK}" stroke-width="2.4"/>')
    if tie:
        s.append(f'<path d="M-5,-112 L5,-112 L8,-62 L0,-52 L-8,-62 Z" fill="{tie}" stroke="{CINK}" stroke-width="2"/>')
    s.append('<path d="M-30,-60 Q-24,-40 -30,-18 M28,-84 Q22,-66 26,-46" fill="none" stroke="#000" stroke-width="2" opacity=".18" stroke-linecap="round"/>')
    if back:
        s.append(f'<path d="M-30,-126 Q0,-112 30,-126 L28,-108 Q0,-96 -28,-108 Z" fill="{_shade_hex(coat, .82)}" stroke="{CINK}" stroke-width="2.4"/>'
                 '<path d="M0,-100 L0,0 M-40,-86 Q-20,-80 -8,-88 M40,-86 Q20,-80 8,-88" fill="none" stroke="#000" stroke-width="2" opacity=".22"/>')
    if not robe and not dress and not tie and not sash and not back:
        s.append(f'<path d="M0,-118 L0,-4" stroke="{CINK}" stroke-width="2" opacity=".5"/>' + "".join(f'<circle cx="7" cy="{y}" r="2.6" fill="{CINK}" opacity=".55"/>' for y in (-96, -70, -44)))
    s.append(_arm(p, "r", 44, -100, coat, sk, arms[1], prop_r, cuff))
    s.append(f'<g transform="translate(0,-196)">{head(p, skin=skin, back=back, **hk)}</g>')
    s.append("</g>")
    return "".join(s)
