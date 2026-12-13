"""Detailed character rig v2. Same element ids as v1 (p-al, p-ar, p-head, p-eyes, p-legs)."""
from lib import INK, SKIN, RED

HAIR = {"napoleon": "#3b2a20", "tsar": "#8a5a35", "fr": "#4a3326", "ru": "#5a3d28"}
COAT = {"napoleon": "#2c3c6a", "tsar": "#2f5a3c", "fr": "#2c4a8a", "ru": "#34573a"}
COLLAR = {"napoleon": "#1f2b4f", "tsar": "#b23a2e", "fr": "#b23a2e", "ru": "#b23a2e"}
CUFF = {"napoleon": "#c9a03c", "tsar": "#b23a2e", "fr": "#b23a2e", "ru": "#b23a2e"}
LEG = {"napoleon": "#efe9da", "tsar": "#efe9da", "fr": "#efe9da", "ru": "#2b3f2c"}


def _eye(x, y, mood, hair):
    if mood == "wide":
        return (f'<ellipse cx="{x}" cy="{y}" rx="17" ry="15" fill="#fff" stroke="{INK}" stroke-width="4"/>'
                f'<circle cx="{x}" cy="{y+1}" r="5" fill="{INK}"/>'
                f'<path d="M{x-18},{y-30} Q{x},{y-40} {x+18},{y-30}" fill="none" stroke="{hair}" stroke-width="7" stroke-linecap="round"/>')
    lid = {"calm": 0, "angry": 2, "cold": 4}.get(mood, 0)
    out = (f'<path d="M{x-21},{y} Q{x},{y-13} {x+21},{y} Q{x},{y+10} {x-21},{y} Z" fill="#fff" stroke="{INK}" stroke-width="3"/>'
           f'<circle cx="{x+2}" cy="{y-1}" r="6.5" fill="{INK}"/><circle cx="{x+4}" cy="{y-3}" r="1.8" fill="#fff"/>'
           f'<path d="M{x-23},{y+lid-1} Q{x},{y-15+lid*2} {x+23},{y+lid-1}" fill="none" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/>')
    if mood == "angry":
        s = 1 if x > 0 else -1
        out += f'<path d="M{x-20*s},{y-18} L{x+18*s},{y-34}" stroke="{hair}" stroke-width="9" stroke-linecap="round"/>'
    elif mood == "cold":
        s = 1 if x > 0 else -1
        out += f'<path d="M{x-20*s},{y-22} L{x+18*s},{y-32}" stroke="{hair}" stroke-width="8" stroke-linecap="round"/>'
        out += f'<path d="M{x-16},{y+14} Q{x},{y+20} {x+16},{y+14}" fill="none" stroke="#9fb6c9" stroke-width="3"/>'
    else:
        out += f'<path d="M{x-20},{y-26} Q{x},{y-33} {x+20},{y-25}" fill="none" stroke="{hair}" stroke-width="8" stroke-linecap="round"/>'
    return out


MOUTHS = {
    "smirk": f'<path d="M-18,44 Q2,54 22,40" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M22,40 L25,36" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>',
    "o": f'<ellipse cx="2" cy="48" rx="11" ry="14" fill="#5e2620" stroke="{INK}" stroke-width="4"/><ellipse cx="2" cy="54" rx="6" ry="4" fill="#c4554a"/>',
    "frown": f'<path d="M-18,52 Q0,38 18,52" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>',
    "flat": f'<path d="M-14,46 L14,46" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>',
    "shout": f'<path d="M-22,36 Q2,32 24,36 Q16,70 0,70 Q-16,70 -22,36 Z" fill="#5e2620" stroke="{INK}" stroke-width="4"/><path d="M-16,38 Q2,36 18,38 L16,44 Q2,42 -14,44 Z" fill="#fff"/>',
}


def head(p, kind, mood="calm", mouth="smirk", snow=False):
    hair = HAIR[kind]
    g = [f'<g id="{p}-head">']
    if kind in ("tsar", "fr", "ru"):
        for s in (-1, 1):
            g.append(f'<ellipse cx="{s*80}" cy="6" rx="15" ry="21" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>'
                     f'<path d="M{s*78},-4 Q{s*86},6 {s*78},16" fill="none" stroke="{INK}" stroke-width="3"/>')
    if kind == "tsar":
        g.append(f'<path d="M-84,-30 Q-104,-10 -92,22 Q-80,10 -76,-6 Z" fill="{hair}" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M84,-30 Q104,-10 92,22 Q80,10 76,-6 Z" fill="{hair}" stroke="{INK}" stroke-width="4"/>')
    g.append(f'<mask id="{p}-hm"><ellipse rx="80" ry="88" fill="#fff"/><ellipse cx="-16" cy="-14" rx="80" ry="88" fill="#000"/></mask>')
    g.append(f'<ellipse rx="80" ry="88" fill="{SKIN}"/>'
             f'<ellipse rx="80" ry="88" fill="#b98a62" opacity=".22" mask="url(#{p}-hm)"/>'
             f'<ellipse rx="80" ry="88" fill="none" stroke="{INK}" stroke-width="6.5"/>')
    g.append(f'<ellipse cx="-50" cy="26" rx="17" ry="10" fill="#ef9f90" opacity=".5"/><ellipse cx="50" cy="26" rx="17" ry="10" fill="#ef9f90" opacity=".5"/>')
    g.append(f'<g id="{p}-eyes">{_eye(-32, -2, mood, hair)}{_eye(32, -2, mood, hair)}</g>')
    g.append(f'<path d="M-2,14 Q8,22 0,28" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>')
    g.append(f'<g id="{p}-mouth">{MOUTHS[mouth]}</g>')
    if kind == "napoleon":
        g.append(f'<path d="M-76,-30 Q-70,-80 -10,-88 Q50,-90 74,-40 Q60,-56 40,-54 Q30,-40 12,-58 Q-2,-30 -14,-30 Q-6,-48 -24,-56 Q-40,-36 -76,-30 Z" fill="{hair}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M-6,-34 Q-16,-20 -4,-12" fill="none" stroke="{hair}" stroke-width="7" stroke-linecap="round"/>'
                 f'<path d="M-50,-60 Q-30,-70 -14,-66 M20,-70 Q40,-72 56,-58" fill="none" stroke="#6b5040" stroke-width="3"/>')
        hat = (f'<path d="M-160,8 Q-110,-24 -70,-76 Q0,-128 70,-76 Q110,-24 160,8 Q0,-26 -160,8 Z" fill="#17171c" stroke="{INK}" stroke-width="6.5" stroke-linejoin="round"/>'
               f'<path d="M-70,-76 Q0,-118 70,-76 Q0,-96 -70,-76 Z" fill="#2c2c34"/>'
               f'<path d="M-138,0 Q0,-30 138,0" fill="none" stroke="#c9a03c" stroke-width="6"/>'
               f'<path d="M-120,-14 Q-90,-40 -66,-70" fill="none" stroke="#3a3a44" stroke-width="4"/>'
               f'<circle cx="62" cy="-46" r="19" fill="#2f4f8f" stroke="{INK}" stroke-width="3"/><circle cx="62" cy="-46" r="12" fill="#fff"/><circle cx="62" cy="-46" r="6" fill="{RED}"/>'
               f'<path d="M62,-27 L62,-6" stroke="#c9a03c" stroke-width="5"/>')
        if snow:
            hat += (f'<path d="M-66,-78 Q-30,-110 0,-112 Q30,-110 66,-78 Q44,-64 22,-74 Q0,-62 -22,-74 Q-44,-64 -66,-78 Z" fill="#fff" stroke="{INK}" stroke-width="4"/>'
                    f'<path d="M-150,6 Q-128,-8 -104,0 Q-84,-12 -62,-6" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/>')
        g.append(f'<g transform="translate(0,-62)"><g id="{p}-hat">{hat}</g></g>')
    elif kind == "tsar":
        g.append(f'<path d="M-62,-56 Q-40,-92 0,-90 Q40,-92 62,-56 Q44,-72 22,-66 Q12,-80 0,-70 Q-14,-80 -24,-66 Q-44,-72 -62,-56 Z" fill="{hair}" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M-82,-8 Q-90,34 -60,62 Q-66,26 -66,-4 Z" fill="{hair}" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M82,-8 Q90,34 60,62 Q66,26 66,-4 Z" fill="{hair}" stroke="{INK}" stroke-width="4"/>')
    elif kind in ("fr", "ru"):
        band = "#c9a03c" if kind == "fr" else "#1c1c22"
        plume = RED if kind == "fr" else "#e9e4d6"
        cord = "#f4f1e8" if kind == "fr" else "#c9a03c"
        g.append(f'<path d="M-50,-70 L-56,-158 L56,-158 L50,-70 Z" fill="#17171c" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M-30,-158 L-26,-74" stroke="#2a2a32" stroke-width="10"/>'
                 f'<rect x="-56" y="-162" width="112" height="16" fill="{band}" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M-50,-96 Q0,-80 50,-96" fill="none" stroke="{cord}" stroke-width="5"/>'
                 f'<path d="M-50,-110 Q0,-94 50,-110" fill="none" stroke="{cord}" stroke-width="4" opacity=".8"/>'
                 f'<path d="M0,-140 L16,-122 L0,-104 L-16,-122 Z" fill="#d9a93b" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M-66,-64 Q0,-50 66,-64 L58,-76 Q0,-64 -58,-76 Z" fill="#0f0f13" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M-78,0 Q-70,60 0,82 Q70,60 78,0" fill="none" stroke="#17171c" stroke-width="4"/>'
                 f'<ellipse cx="0" cy="-186" rx="15" ry="28" fill="{plume}" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M-26,30 Q-12,20 0,28 Q12,20 26,30 Q14,38 0,33 Q-14,38 -26,30 Z" fill="#3a2b22"/>')
    g.append("</g>")
    return "".join(g)


def _arm(p, side, kind, x, y, prop=""):
    c, cuff = COAT[kind], CUFF[kind]
    return (f'<g transform="translate({x},{y})"><g id="{p}-a{side}">'
            f'<path d="M-15,-6 L15,-6 L13,92 L-13,92 Z" fill="{c}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="-15" y="80" width="30" height="16" rx="4" fill="{cuff}" stroke="{INK}" stroke-width="4"/>{prop}'
            f'<circle cx="0" cy="108" r="16" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="{-13 if side == "r" else 13}" cy="100" rx="7" ry="10" fill="{SKIN}" stroke="{INK}" stroke-width="4"/></g></g>')


def character(p, kind, mood="calm", mouth="smirk", legs=False, prop="", snow=False, shadow=True):
    c = COAT[kind]
    s = [f'<g id="{p}">']
    if legs:
        if shadow:
            s.append('<ellipse cx="0" cy="68" rx="78" ry="12" fill="#000" opacity=".2"/>')
        lc = LEG[kind]
        s.append(f'<g id="{p}-legs">'
                 f'<path d="M-40,-6 L-10,-6 L-12,40 L-38,40 Z" fill="{lc}" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M10,-6 L40,-6 L38,40 L12,40 Z" fill="{lc}" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M-40,26 L-12,26 L-10,60 Q-10,68 -20,68 L-50,68 Q-56,62 -42,56 Z" fill="#141418" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M12,26 L40,26 L42,56 Q56,62 50,68 L20,68 Q10,68 10,60 Z" fill="#141418" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M-34,32 L-32,52 M18,32 L20,52" stroke="#4a4a55" stroke-width="3"/></g>')
        if kind == "napoleon":
            s.append(f'<path d="M-58,-20 L-66,40 L-36,34 Z M58,-20 L66,40 L36,34 Z" fill="{c}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    s.append(_arm(p, "l", kind, -54, -132, prop if prop.startswith("<!--L-->") else ""))
    s.append(f'<path d="M-60,0 L-56,-112 Q-53,-146 -22,-152 L22,-152 Q53,-146 56,-112 L60,0 Z" fill="{c}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M24,-150 Q52,-144 55,-112 L59,0 L34,0 Q38,-80 24,-150 Z" fill="#000" opacity=".14"/>')
    if kind == "napoleon":
        s.append(f'<path d="M-24,-150 L0,-40 L24,-150 Z" fill="#f4f1e8" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M-24,-150 L-6,-90 L-30,-120 Z M24,-150 L6,-90 L30,-120 Z" fill="#c9a03c" stroke="{INK}" stroke-width="3"/>'
                 + "".join(f'<circle cx="0" cy="{y}" r="4" fill="#c9a03c" stroke="{INK}" stroke-width="2"/>' for y in (-112, -92, -72, -54))
                 + f'<rect x="-44" y="-112" width="12" height="20" fill="{RED}" stroke="{INK}" stroke-width="2"/>'
                 f'<path d="M-38,-92 l5,10 l11,1 l-8,7 l3,11 l-11,-6 l-10,6 l3,-11 l-8,-7 l11,-1 Z" fill="#f4f1e8" stroke="{INK}" stroke-width="2"/>')
    if kind == "tsar":
        s.append(f'<path d="M-52,-140 L58,-24 L58,4 L-58,-116 Z" fill="#3b6fb6" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M-30,-96 l4,9 l10,1 l-7,6 l2,10 l-9,-5 l-9,5 l2,-10 l-7,-6 l10,-1 Z" fill="#dfe4e6" stroke="{INK}" stroke-width="2"/>'
                 + "".join(f'<circle cx="18" cy="{y}" r="4" fill="#c9a03c" stroke="{INK}" stroke-width="2"/>' for y in (-120, -98, -76)))
    if kind in ("fr", "ru"):
        s.append(f'<path d="M-50,-144 L56,-6 M50,-144 L-56,-6" stroke="#f4f1e8" stroke-width="13"/>'
                 f'<path d="M-50,-144 L56,-6 M50,-144 L-56,-6" stroke="{INK}" stroke-width="2" opacity=".35"/>'
                 f'<circle cx="0" cy="-75" r="9" fill="#d9a93b" stroke="{INK}" stroke-width="3"/>')
    s.append(f'<path d="M-26,-150 L-26,-166 L26,-166 L26,-150 Z" fill="{COLLAR[kind]}" stroke="{INK}" stroke-width="4"/>')
    if kind in ("napoleon", "tsar", "fr"):
        ep = "#d9a93b" if kind != "fr" else RED
        for sx in (-1, 1):
            s.append(f'<ellipse cx="{sx*56}" cy="-140" rx="30" ry="13" fill="{ep}" stroke="{INK}" stroke-width="4"/>'
                     + "".join(f'<line x1="{sx*56 + dx}" y1="-130" x2="{sx*56 + dx}" y2="-114" stroke="{ep}" stroke-width="4"/>' for dx in (-20, -10, 0, 10, 20)))
    s.append(_arm(p, "r", kind, 54, -132, prop if prop and not prop.startswith("<!--L-->") else ""))
    s.append(f'<g transform="translate(0,-240)">{head(p, kind, mood, mouth, snow)}</g>')
    s.append("</g>")
    return "".join(s)


TORCH = (f'<g transform="translate(0,104) rotate(-20)"><rect x="-6" y="-74" width="12" height="84" fill="#7a4a2a" stroke="{INK}" stroke-width="4"/>'
         f'<path d="M-8,-70 L8,-64 M-8,-60 L8,-54" stroke="#4a2c18" stroke-width="3"/>'
         f'<path class="flame" d="M0,-130 Q24,-98 13,-74 Q0,-64 -13,-74 Q-24,-98 0,-130 Z" fill="#f39c32" stroke="#c0392b" stroke-width="4"/>'
         f'<path d="M0,-112 Q10,-94 5,-80 Q0,-76 -5,-80 Q-10,-94 0,-112 Z" fill="#ffe08a"/></g>')
MUSKET = (f'<g transform="translate(-6,104) rotate(-160)"><path d="M-7,-16 L7,-16 L10,40 L-10,40 Z" fill="#6b4a2f" stroke="{INK}" stroke-width="3"/>'
          f'<rect x="-4" y="-16" width="8" height="190" fill="#8a8f96" stroke="{INK}" stroke-width="3"/>'
          f'<rect x="-6" y="60" width="12" height="80" fill="#7a5233" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M0,174 L0,236" stroke="#d6dbde" stroke-width="5"/><path d="M-3,174 L3,174" stroke="{INK}" stroke-width="3"/></g>')
