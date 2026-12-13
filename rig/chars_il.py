"""Character rig for the Israel demo. Origin = bottom centre of the coat, head centre at (0,-240).
Arm groups: <p>-al / <p>-ar rotate around the shoulder via transform attribute (see rotK in scenes)."""
from lib import INK, RED
from chars2 import _eye, MOUTHS as M2

SKINS = {"a": "#f7e6cf", "b": "#ecc9a0", "c": "#d9aa7e", "d": "#c08a5e"}
MOUTHS = dict(M2)
MOUTHS["smile"] = (f'<path d="M-26,36 Q2,40 28,36 Q20,70 0,70 Q-20,70 -26,36 Z" fill="#5e2620" stroke="{INK}" stroke-width="4"/>'
                   f'<path d="M-20,38 Q2,41 22,38 L20,46 Q2,48 -18,46 Z" fill="#fff"/><ellipse cx="2" cy="60" rx="10" ry="5" fill="#d0605a"/>')
MOUTHS["sad"] = f'<path d="M-14,54 Q0,44 14,54" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
MOUTHS["none"] = ""


def _shade(p, skin):
    return (f'<mask id="{p}-hm"><ellipse rx="80" ry="88" fill="#fff"/><ellipse cx="-16" cy="-14" rx="80" ry="88" fill="#000"/></mask>'
            f'<ellipse rx="80" ry="88" fill="{skin}"/><ellipse rx="80" ry="88" fill="#a0704a" opacity=".22" mask="url(#{p}-hm)"/>'
            f'<ellipse rx="80" ry="88" fill="none" stroke="{INK}" stroke-width="6.5"/>')


def _ears(skin):
    return "".join(f'<ellipse cx="{s*80}" cy="6" rx="15" ry="21" fill="{skin}" stroke="{INK}" stroke-width="5"/>'
                   f'<path d="M{s*78},-4 Q{s*86},6 {s*78},16" fill="none" stroke="{INK}" stroke-width="3"/>' for s in (-1, 1))


# ------------------------------------------------------------------ hair / beards
def hair(style, c):
    if style == "short":
        return (f'<path d="M-78,-24 Q-76,-82 -10,-90 Q56,-92 78,-30 Q66,-50 46,-50 Q34,-64 14,-56 Q-4,-70 -22,-56 Q-44,-62 -56,-44 Q-70,-40 -78,-24 Z" fill="{c}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M-40,-70 Q-20,-80 0,-76 M20,-78 Q40,-76 56,-62" fill="none" stroke="#fff" stroke-width="3" opacity=".25"/>')
    if style == "side":
        return (f'<path d="M-80,-16 Q-84,-86 -6,-92 Q70,-94 80,-20 Q72,-48 50,-58 Q10,-60 -20,-48 Q-50,-36 -64,-46 Q-74,-30 -80,-16 Z" fill="{c}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M-30,-82 Q10,-80 40,-66" fill="none" stroke="#fff" stroke-width="3" opacity=".22"/>')
    if style == "curly":
        return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="4"/>'
                       for x, y, r in ((-62, -40, 26), (-40, -70, 28), (-6, -84, 30), (30, -78, 28), (58, -54, 26), (70, -26, 18), (-74, -12, 16)))
    if style == "grey":
        return (f'<path d="M-80,0 Q-86,-56 -60,-62 Q-70,-30 -64,-6 Z M80,0 Q86,-56 60,-62 Q70,-30 64,-6 Z" fill="{c}" stroke="{INK}" stroke-width="4"/>')
    return ""


def beard(style, c):
    if style == "full":
        return (f'<path d="M-74,10 Q-78,96 -30,118 Q0,130 30,118 Q78,96 74,10 Q60,34 50,38 Q36,26 0,30 Q-36,26 -50,38 Q-60,34 -74,10 Z" fill="{c}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M-24,46 Q0,38 24,46 Q14,60 0,58 Q-14,60 -24,46 Z" fill="#5e2620" stroke="{INK}" stroke-width="3"/>'
                f'<path d="M-40,80 Q-34,96 -26,104 M0,90 L0,112 M40,80 Q34,96 26,104" fill="none" stroke="#000" stroke-width="3" opacity=".25"/>')
    if style == "curly":  # Assyrian / Babylonian rows of curls
        curls = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" stroke="{INK}" stroke-width="3"/><path d="M{x-4},{y} q4,-6 8,0" fill="none" stroke="#000" stroke-width="2" opacity=".4"/>'
                        for y, xs in ((60, range(-56, 57, 16)), (78, range(-48, 49, 16)), (96, range(-40, 41, 16)), (114, range(-32, 33, 16)), (132, range(-24, 25, 16)), (150, range(-16, 17, 16))) for x in xs)
        return (f'<path d="M-72,14 Q-60,160 0,166 Q60,160 72,14 Q40,46 0,44 Q-40,46 -72,14 Z" fill="{c}" stroke="{INK}" stroke-width="5"/>{curls}'
                f'<path d="M-30,36 Q-10,28 0,36 Q10,28 30,36 Q16,44 0,42 Q-16,44 -30,36 Z" fill="{c}" stroke="{INK}" stroke-width="3"/>')
    if style == "mustache":
        return f'<path d="M-36,34 Q-18,20 0,30 Q18,20 36,34 Q22,44 0,36 Q-22,44 -36,34 Z" fill="{c}" stroke="{INK}" stroke-width="3"/>'
    if style == "short":
        return (f'<path d="M-72,20 Q-66,84 0,98 Q66,84 72,20 Q50,50 30,40 Q0,52 -30,40 Q-50,50 -72,20 Z" fill="{c}" stroke="{INK}" stroke-width="4"/>'
                f'<path d="M-20,46 Q0,40 20,46 Q10,56 0,54 Q-10,56 -20,46 Z" fill="#5e2620"/>')
    return ""


# ------------------------------------------------------------------ headwear: returns (back, front)
def wear(kind, p, col=None):
    if kind == "flatcap":
        c = col or "#6b5a48"
        return "", (f'<path d="M-84,-34 Q-86,-100 -4,-104 Q78,-102 86,-40 Q30,-58 -84,-34 Z" fill="{c}" stroke="{INK}" stroke-width="5"/>'
                    f'<path d="M-10,-50 Q60,-62 118,-40 Q96,-24 30,-34 Z" fill="{c}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                    f'<path d="M-60,-80 Q0,-96 60,-74" fill="none" stroke="#000" stroke-width="3" opacity=".25"/><circle cx="-2" cy="-100" r="6" fill="{c}" stroke="{INK}" stroke-width="3"/>')
    if kind == "kippah":
        return "", f'<path d="M-36,-82 Q0,-108 36,-82 Q0,-92 -36,-82 Z" fill="{col or "#2f5f9e"}" stroke="{INK}" stroke-width="4"/>'
    if kind == "scarf":  # headscarf framing the face
        c = col or "#9e3b33"
        back = f'<path d="M-96,0 Q-104,-110 0,-112 Q104,-110 96,0 Q100,90 60,128 L-60,128 Q-100,90 -96,0 Z" fill="{c}" stroke="{INK}" stroke-width="5"/>'
        front = (f'<path d="M-92,10 Q-100,-104 0,-108 Q100,-104 92,10 Q86,40 70,60 Q76,10 70,-20 Q56,-78 0,-80 Q-56,-78 -70,-20 Q-76,10 -70,60 Q-86,40 -92,10 Z" fill="{c}" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M-60,-90 Q0,-104 60,-90" fill="none" stroke="#000" stroke-width="3" opacity=".2"/>'
                 f'<path d="M-70,60 Q-40,100 0,104 Q40,100 70,60 L66,96 Q0,124 -66,96 Z" fill="{c}" stroke="{INK}" stroke-width="5"/>')
        return back, front
    if kind == "keffiyeh":
        back = (f'<path d="M-98,-10 Q-106,-116 0,-118 Q106,-116 98,-10 L100,112 L-100,112 Z" fill="#f4f0e6" stroke="{INK}" stroke-width="5"/>'
                + "".join(f'<path d="M{x},{y} l8,8 m0,-8 l-8,8" stroke="#2b2622" stroke-width="2.5" opacity=".7"/>' for x in range(-100, 101, 22) for y in range(40, 101, 22) if abs(x) > 70))
        front = (f'<path d="M-90,0 Q-98,-108 0,-112 Q98,-108 90,0 Q84,-20 72,-30 Q56,-82 0,-84 Q-56,-82 -72,-30 Q-84,-20 -90,0 Z" fill="#f4f0e6" stroke="{INK}" stroke-width="5"/>'
                 + "".join(f'<path d="M{x},{y} l7,7 m0,-7 l-7,7" stroke="#2b2622" stroke-width="2.5" opacity=".7"/>' for x, y in ((-60, -84), (-30, -96), (0, -100), (30, -96), (60, -84), (-80, -50), (80, -50)))
                 + f'<path d="M-84,-58 Q0,-86 84,-58" fill="none" stroke="#17171c" stroke-width="12" stroke-linecap="round"/>'
                 f'<path d="M-82,-44 Q0,-72 82,-44" fill="none" stroke="#17171c" stroke-width="10" stroke-linecap="round"/>')
        return back, front
    if kind == "crown":
        return "", (f'<path d="M-62,-66 L-68,-140 L-38,-104 L-16,-150 L0,-108 L16,-150 L38,-104 L68,-140 L62,-66 Q0,-54 -62,-66 Z" fill="#e3b341" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                    f'<path d="M-62,-80 Q0,-68 62,-80" fill="none" stroke="#b8862a" stroke-width="5"/>'
                    + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="3"/>' for x, y, r, c in ((-68, -142, 7, "#e3b341"), (-16, -152, 7, "#e3b341"), (16, -152, 7, "#e3b341"), (68, -142, 7, "#e3b341"), (0, -84, 10, "#b8322a"), (-36, -82, 7, "#2f6fa8"), (36, -82, 7, "#2f8a5a"))))
    if kind == "nemes":  # Egypt
        stripes = "".join(f'<path d="M-110,{y} L110,{y}" stroke="#2f5fa8" stroke-width="8"/>' for y in range(-110, 120, 18))
        back = (f'<clipPath id="{p}-nc"><path d="M-74,-60 Q-90,-116 0,-118 Q90,-116 74,-60 L108,96 L62,96 L64,-10 L-64,-10 L-62,96 L-108,96 Z"/></clipPath>'
                f'<path d="M-74,-60 Q-90,-116 0,-118 Q90,-116 74,-60 L108,96 L62,96 L64,-10 L-64,-10 L-62,96 L-108,96 Z" fill="#e0b347"/>'
                f'<g clip-path="url(#{p}-nc)">{stripes}</g>'
                f'<path d="M-74,-60 Q-90,-116 0,-118 Q90,-116 74,-60 L108,96 L62,96 L64,-10 L-64,-10 L-62,96 L-108,96 Z" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
        front = (f'<path d="M-80,-40 Q-84,-108 0,-112 Q84,-108 80,-40 Q0,-70 -80,-40 Z" fill="#e0b347" stroke="{INK}" stroke-width="5"/>'
                 + "".join(f'<path d="M{-80 + i*4},{-40 - i*14} Q0,{-70 - i*14} {80 - i*4},{-40 - i*14}" fill="none" stroke="#2f5fa8" stroke-width="7"/>' for i in range(1, 5))
                 + f'<path d="M-82,-40 Q0,-70 82,-40" fill="none" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M0,-74 Q10,-96 0,-110 Q-8,-96 0,-74 Z" fill="#e0b347" stroke="{INK}" stroke-width="3"/>')
        return back, front
    if kind == "assyria":
        return "", (f'<path d="M-78,-46 Q-66,-120 0,-168 Q66,-120 78,-46 Q0,-64 -78,-46 Z" fill="#b98a3c" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                    f'<path d="M0,-168 L0,-58" stroke="#8a6526" stroke-width="5"/><path d="M-40,-120 Q0,-100 40,-120" fill="none" stroke="#8a6526" stroke-width="4"/>'
                    f'<path d="M-80,-46 Q0,-66 80,-46 L80,-30 Q0,-50 -80,-30 Z" fill="#8a6526" stroke="{INK}" stroke-width="4"/>'
                    + "".join(f'<circle cx="{x}" cy="{-42 - abs(x)*0.1:.0f}" r="4" fill="#f0d27a"/>' for x in range(-64, 65, 16))
                    + f'<path d="M-30,-140 Q0,-150 20,-140" fill="none" stroke="#fff" stroke-width="4" opacity=".4"/>')
    if kind == "babylon":
        return "", (f'<path d="M-70,-56 Q-74,-150 0,-156 Q74,-150 70,-56 Q0,-72 -70,-56 Z" fill="#efe2c2" stroke="{INK}" stroke-width="5"/>'
                    f'<path d="M-74,-60 Q0,-78 74,-60 L74,-42 Q0,-60 -74,-42 Z" fill="#8a3a8a" stroke="{INK}" stroke-width="4"/>'
                    + "".join(f'<circle cx="{x}" cy="{-120 + abs(x) * 0.2:.0f}" r="5" fill="#c9a03c" stroke="{INK}" stroke-width="2"/>' for x in range(-40, 41, 20)))
    if kind == "persia":
        flutes = "".join(f'<path d="M{x},-72 L{x*1.06:.0f},-176" stroke="#8a6526" stroke-width="4"/>' for x in range(-48, 49, 16))
        return "", (f'<path d="M-64,-62 L-60,-182 Q0,-196 60,-182 L64,-62 Q0,-74 -64,-62 Z" fill="#e0b347" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>{flutes}'
                    f'<path d="M-60,-182 Q0,-196 60,-182 L56,-196 Q0,-210 -56,-196 Z" fill="#c9962e" stroke="{INK}" stroke-width="4"/>'
                    f'<path d="M-66,-74 Q0,-88 66,-74" fill="none" stroke="#8a3a2a" stroke-width="10"/>')
    if kind == "greek":
        return "", ('<g transform="translate(0,-28) scale(.62)">' + f'<path d="M-92,-110 Q-40,-230 0,-226 Q40,-230 92,-110 Q40,-150 0,-150 Q-40,-150 -92,-110 Z" fill="#7a2a24" stroke="{INK}" stroke-width="5"/>'
                    + "".join(f'<path d="M{x},{-150 - (80 - abs(x)) * 0.8:.0f} L{x*0.9:.0f},-150" stroke="#5a1a16" stroke-width="3"/>' for x in range(-70, 71, 14)) + '</g>'
                    + f'<path d="M-90,30 Q-100,-104 0,-112 Q100,-104 90,30 L84,84 L56,70 L60,-6 Q0,-30 -60,-6 L-56,70 L-84,84 Z" fill="#c8963c" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
                    f'<path d="M-7,-28 L7,-28 L5,4 L-5,4 Z" fill="#c8963c" stroke="{INK}" stroke-width="4"/>'
                    f'<path d="M-40,-90 Q0,-104 40,-90" fill="none" stroke="#f3d48a" stroke-width="6" opacity=".7"/>'
                    f'<path d="M-90,30 Q-96,-60 -60,-90" fill="none" stroke="#8a5f22" stroke-width="5" opacity=".6"/>')
    if kind == "roman":
        return "", (f'<path d="M-104,-124 Q0,-170 104,-124 L96,-104 Q0,-146 -96,-104 Z" fill="#b8322a" stroke="{INK}" stroke-width="5"/>'
                    + "".join(f'<path d="M{x},{-104 - (110 - abs(x)) * 0.32:.0f} l{x*0.06:.0f},-26" stroke="#7a1e18" stroke-width="5"/>' for x in range(-96, 97, 12))
                    + f'<path d="M-84,-10 Q-92,-110 0,-116 Q92,-110 84,-10 Q96,6 110,10 L96,20 Q76,10 70,-20 Q60,-76 0,-80 Q-60,-76 -70,-20 Q-76,10 -96,20 L-110,10 Q-96,6 -84,-10 Z" fill="#b9c0c6" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
                    f'<path d="M-74,-18 Q-90,28 -66,66 Q-54,78 -44,66 Q-56,30 -52,-16 Z M74,-18 Q90,28 66,66 Q54,78 44,66 Q56,30 52,-16 Z" fill="#b9c0c6" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                    f'<path d="M-66,-4 Q-76,30 -62,58 M66,-4 Q76,30 62,58" fill="none" stroke="#fff" stroke-width="4" opacity=".5"/>'
                    f'<circle cx="-62" cy="20" r="4" fill="#8a9098"/><circle cx="62" cy="20" r="4" fill="#8a9098"/>'
                    f'<path d="M-82,-58 Q0,-86 82,-58" fill="none" stroke="#c9a03c" stroke-width="7"/><path d="M-40,-100 Q0,-110 40,-100" fill="none" stroke="#fff" stroke-width="5" opacity=".5"/>')
    if kind == "crusader":
        return "", (f'<path d="M-84,-80 Q-84,-112 0,-116 Q84,-112 84,-80 L84,98 Q0,112 -84,98 Z" fill="#c4cad0" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
                    f'<path d="M-84,-80 Q0,-100 84,-80" fill="none" stroke="#8f979e" stroke-width="5"/>'
                    f'<rect x="-76" y="-14" width="152" height="14" rx="5" fill="#17171c"/>'
                    f'<path d="M-8,4 L8,4 L8,96 L-8,96 Z M-40,40 L40,40 L40,56 L-40,56 Z" fill="#b8322a" stroke="{INK}" stroke-width="3"/>'
                    + "".join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#17171c"/>' for x in (-56, -44, 44, 56) for y in (24, 40, 56, 72))
                    + "".join(f'<circle cx="{x}" cy="-68" r="5" fill="#8f979e" stroke="{INK}" stroke-width="2"/>' for x in (-60, -30, 0, 30, 60))
                    + f'<path d="M-60,-100 L-60,96" stroke="#fff" stroke-width="7" opacity=".35"/>')
    if kind == "ottoman":
        wraps = "".join(f'<path d="M{-112 + i*6},{-96 - i*20} Q0,{-60 - i*28} {112 - i*6},{-96 - i*20}" fill="none" stroke="#c9c2b0" stroke-width="5"/>' for i in range(5))
        return "", ('<g transform="translate(0,34)">' + f'<ellipse cx="0" cy="-196" rx="30" ry="26" fill="#b8322a" stroke="{INK}" stroke-width="5"/>'
                    f'<path d="M-116,-80 Q-128,-200 0,-214 Q128,-200 116,-80 Q0,-48 -116,-80 Z" fill="#f6f1e4" stroke="{INK}" stroke-width="6"/>{wraps}'
                    f'<path d="M-84,-60 Q0,-46 84,-60" fill="none" stroke="{INK}" stroke-width="4" opacity=".4"/>'
                    f'<path d="M60,-110 l8,24 l-16,-8 Z" fill="#c9a03c" stroke="{INK}" stroke-width="3"/>' + '</g>')
    if kind == "british":
        return "", (f'<path d="M-82,-52 Q-88,-116 0,-118 Q88,-116 82,-52 Z" fill="#8a7d52" stroke="{INK}" stroke-width="5"/>'
                    f'<rect x="-82" y="-66" width="164" height="18" fill="#5e5434" stroke="{INK}" stroke-width="4"/>'
                    f'<path d="M-76,-50 Q0,-30 76,-50 Q64,-26 0,-20 Q-64,-26 -76,-50 Z" fill="#1c1a16" stroke="{INK}" stroke-width="4"/>'
                    f'<circle cx="0" cy="-86" r="12" fill="#c9a03c" stroke="{INK}" stroke-width="3"/>')
    if kind == "hat":  # 1940s fedora
        c = col or "#4a4038"
        return "", (f'<path d="M-118,-56 Q0,-84 118,-56 Q100,-40 0,-50 Q-100,-40 -118,-56 Z" fill="{c}" stroke="{INK}" stroke-width="5"/>'
                    f'<path d="M-70,-62 Q-74,-138 0,-140 Q74,-138 70,-62 Q0,-74 -70,-62 Z" fill="{c}" stroke="{INK}" stroke-width="5"/>'
                    f'<path d="M-20,-134 Q0,-118 20,-134" fill="none" stroke="{INK}" stroke-width="4"/><path d="M-70,-74 Q0,-86 70,-74" fill="none" stroke="#17171c" stroke-width="10"/>')
    return "", ""


def head(p, skin="a", hair_style="short", hair_col="#3b2a20", hw=None, hw_col=None, mood="calm", mouth="smirk", beard_style="", beard_col=None, ears=True):
    sk = SKINS.get(skin, skin)
    back, front = wear(hw, p, hw_col) if hw else ("", "")
    covers_ears = hw in ("scarf", "keffiyeh", "nemes", "crusader")
    g = [f'<g id="{p}-head">', back]
    if ears and not covers_ears:
        g.append(_ears(sk))
    g.append(_shade(p, sk))
    if hw != "crusader":
        g.append(f'<ellipse cx="-50" cy="26" rx="17" ry="10" fill="#ef9f90" opacity=".5"/><ellipse cx="50" cy="26" rx="17" ry="10" fill="#ef9f90" opacity=".5"/>')
        g.append(f'<g id="{p}-eyes">{_eye(-32, -2, mood, hair_col)}{_eye(32, -2, mood, hair_col)}</g>')
        g.append(f'<path d="M-2,14 Q8,22 0,28" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>')
        g.append(beard(beard_style, beard_col or hair_col))
        g.append(f'<g id="{p}-mouth">{MOUTHS[mouth] if beard_style not in ("full", "curly") or mouth in ("o", "shout", "smile") else ""}</g>')
        if hw not in ("scarf", "keffiyeh", "nemes", "greek", "roman", "ottoman", "babylon", "persia", "assyria"):
            g.append(hair(hair_style, hair_col))
    g.append(front)
    g.append("</g>")
    return "".join(g)


# ------------------------------------------------------------------ body
def _arm(p, side, x, y, coat, skin, rot=0, prop="", cuff=None, sleeve=104):
    return (f'<g transform="translate({x},{y})"><g id="{p}-a{side}" transform="rotate({rot})">'
            f'<path d="M-15,-6 L15,-6 L13,{sleeve-12} L-13,{sleeve-12} Z" fill="{coat}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            + (f'<rect x="-15" y="{sleeve-24}" width="30" height="14" rx="4" fill="{cuff}" stroke="{INK}" stroke-width="4"/>' if cuff else "")
            + f'{prop}<circle cx="0" cy="108" r="16" fill="{skin}" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="{-13 if side == "r" else 13}" cy="100" rx="7" ry="10" fill="{skin}" stroke="{INK}" stroke-width="4"/></g></g>')


def person(p, coat="#5a6b8a", skin="a", legs=True, pants="#3a3a44", shoes="#1c1a18", robe=False, arms=(0, 0),
           prop_l="", prop_r="", collar=None, tie=None, belt=None, sash=None, cuff=None, shadow=True, dress=None, **hk):
    sk = SKINS.get(skin, skin)
    s = [f'<g id="{p}">']
    if shadow:
        s.append('<ellipse cx="0" cy="66" rx="80" ry="12" fill="#000" opacity=".18"/>' if legs and not robe else '<ellipse cx="0" cy="6" rx="86" ry="12" fill="#000" opacity=".18"/>')
    if legs and not robe:
        s.append(f'<g id="{p}-legs"><path d="M-40,-6 L-10,-6 L-12,44 L-38,44 Z" fill="{pants}" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M10,-6 L40,-6 L38,44 L12,44 Z" fill="{pants}" stroke="{INK}" stroke-width="5"/>'
                 f'<path d="M-40,40 L-12,40 L-10,60 Q-10,68 -20,68 L-52,68 Q-58,60 -42,54 Z" fill="{shoes}" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M12,40 L40,40 L42,54 Q58,60 52,68 L20,68 Q10,68 10,60 Z" fill="{shoes}" stroke="{INK}" stroke-width="4"/></g>')
    s.append(_arm(p, "l", -54, -132, coat, sk, arms[0], prop_l, cuff))
    if robe:
        s.append(f'<path d="M-62,4 L-56,-112 Q-53,-146 -22,-152 L22,-152 Q53,-146 56,-112 L62,4 Q0,14 -62,4 Z" fill="{coat}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M24,-150 Q52,-144 55,-112 L60,2 L34,6 Q38,-80 24,-150 Z" fill="#000" opacity=".14"/>'
                 f'<path d="M-30,-140 Q-34,-60 -40,4 M30,-140 Q34,-60 40,4" fill="none" stroke="#000" stroke-width="3" opacity=".2"/>')
    else:
        s.append(f'<path d="M-60,0 L-56,-112 Q-53,-146 -22,-152 L22,-152 Q53,-146 56,-112 L60,0 Z" fill="{coat}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M24,-150 Q52,-144 55,-112 L59,0 L34,0 Q38,-80 24,-150 Z" fill="#000" opacity=".14"/>')
    if dress:
        s.append(f'<path d="M-58,-60 L-70,10 Q0,22 70,10 L58,-60 Z" fill="{dress}" stroke="{INK}" stroke-width="5"/>')
    if collar:
        s.append(f'<path d="M-26,-152 L0,-112 L26,-152 Z" fill="{collar}" stroke="{INK}" stroke-width="4"/>')
    if tie:
        s.append(f'<path d="M-7,-140 L7,-140 L12,-70 L0,-56 L-12,-70 Z" fill="{tie}" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M-24,-152 L-6,-110 L-30,-120 Z M24,-152 L6,-110 L30,-120 Z" fill="#000" opacity=".25"/>')
    if sash:
        s.append(f'<path d="M-52,-142 L58,-24 L58,4 L-58,-118 Z" fill="{sash}" stroke="{INK}" stroke-width="4"/>')
    if belt:
        s.append(f'<rect x="-60" y="-62" width="120" height="16" fill="{belt}" stroke="{INK}" stroke-width="4"/>')
    s.append(_arm(p, "r", 54, -132, coat, sk, arms[1], prop_r, cuff))
    s.append(f'<g transform="translate(0,-240)">{head(p, skin=skin, **hk)}</g>')
    s.append("</g>")
    return "".join(s)


# ------------------------------------------------------------------ props (hand at 0,108)
def il_flag(w, h, x=0, y=0):
    sw = h * 0.15
    cx, cy, r = x + w / 2, y + h / 2, h * 0.2
    tri = lambda a: " ".join(f"{cx + r * __import__('math').cos(__import__('math').radians(a + k*120 - 90)):.1f},{cy + r * __import__('math').sin(__import__('math').radians(a + k*120 - 90)):.1f}" for k in range(3))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fbfaf5"/>'
            f'<rect x="{x}" y="{y + h*0.1:.1f}" width="{w}" height="{sw:.1f}" fill="#1f4fa0"/><rect x="{x}" y="{y + h*0.75:.1f}" width="{w}" height="{sw:.1f}" fill="#1f4fa0"/>'
            f'<polygon points="{tri(0)}" fill="none" stroke="#1f4fa0" stroke-width="{max(2, h*0.035):.1f}"/><polygon points="{tri(60)}" fill="none" stroke="#1f4fa0" stroke-width="{max(2, h*0.035):.1f}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="3"/>')


def flag_prop(fid, arm_rot=0, tilt=-8):
    return (f'<g transform="translate(0,108) rotate({-arm_rot + tilt})"><rect x="-5" y="-210" width="10" height="250" fill="#7a5233" stroke="{INK}" stroke-width="3"/>'
            f'<g transform="translate(5,-206)"><g id="{fid}">{il_flag(150, 104)}</g></g></g>')


KEY = (f'<g transform="translate(0,110) rotate(-30)"><circle cx="0" cy="-40" r="26" fill="none" stroke="#3a3530" stroke-width="12"/>'
       f'<circle cx="0" cy="-40" r="26" fill="none" stroke="#7c7168" stroke-width="5"/>'
       f'<rect x="-6" y="-14" width="12" height="110" fill="#5c544c" stroke="{INK}" stroke-width="3"/>'
       f'<path d="M6,70 L30,70 L30,82 L18,82 L18,94 L6,94 Z" fill="#5c544c" stroke="{INK}" stroke-width="3"/></g>')

BUNDLE = (f'<g transform="translate(0,96)"><path d="M-10,0 L-10,-190" stroke="#7a5233" stroke-width="10" stroke-linecap="round"/>'
          f'<path d="M-10,-190 Q-80,-200 -86,-150 Q-90,-100 -40,-96 Q0,-110 -10,-150 Z" fill="#c9b48a" stroke="{INK}" stroke-width="5"/>'
          f'<path d="M-30,-190 L-20,-206 L-6,-188" fill="#c9b48a" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M-70,-140 Q-50,-130 -30,-150" fill="none" stroke="#8a7650" stroke-width="3"/></g>')

SUITCASE = (f'<g transform="translate(0,118)"><path d="M-14,0 Q-14,-14 0,-14 Q14,-14 14,0" fill="none" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-46" y="0" width="92" height="66" rx="8" fill="#8a5a35" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-46,20 L46,20" stroke="#5e3e26" stroke-width="4"/><rect x="-30" y="-2" width="10" height="68" fill="#c9a03c" opacity=".6"/></g>')

LYRE = (f'<g transform="translate(-10,96)"><path d="M-40,-110 Q-60,-40 -30,10 L30,10 Q60,-40 40,-110" fill="none" stroke="#a0662f" stroke-width="12" stroke-linecap="round"/>'
        f'<path d="M-40,-110 Q-60,-40 -30,10 L30,10 Q60,-40 40,-110" fill="none" stroke="{INK}" stroke-width="3"/>'
        f'<rect x="-44" y="-98" width="88" height="10" fill="#7a4a22" stroke="{INK}" stroke-width="3"/>'
        + "".join(f'<line x1="{x}" y1="-88" x2="{x*0.7:.0f}" y2="8" stroke="#f2e6c0" stroke-width="2.5"/>' for x in range(-24, 25, 12)) + '</g>')

PAPER = (f'<g transform="translate(0,104) rotate(10)"><rect x="-34" y="-60" width="68" height="86" fill="#fbf6ea" stroke="{INK}" stroke-width="4"/>'
         + "".join(f'<line x1="-24" y1="{y}" x2="22" y2="{y}" stroke="#8a7650" stroke-width="3"/>' for y in range(-46, 16, 12)) + '</g>')


# v2 client style
from chibi import head, person, _arm, mute  # noqa: E402,F811
