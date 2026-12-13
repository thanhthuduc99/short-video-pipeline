"""Coffee props in the rig's style (soft fills, thin warm ink outline). Hand props use the rig convention: hand at (0,108)."""
import random

K = "#3a2e28"


def g(x, y, s, inner, gid=None):
    i = f'<g id="{gid}">{inner}</g>' if gid else inner
    return f'<g transform="translate({x},{y}) scale({s})">{i}</g>'


def shrub(x, y, s=1.0, seed=1, gid=None):
    """Coffee shrub: glossy dark leaves on thin stems, clusters of red cherries along the branches."""
    r = random.Random(seed)
    out = [f'<ellipse cx="0" cy="4" rx="150" ry="18" fill="#000" opacity=".16"/>',
           f'<path d="M0,0 L-4,-150 M0,-60 L-70,-170 M0,-90 L80,-200 M-2,-130 L-30,-250 M0,-120 L50,-260" stroke="#6a4a2e" stroke-width="9" stroke-linecap="round" fill="none"/>']
    for _ in range(46):
        lx, ly = r.uniform(-140, 140), r.uniform(-300, -60)
        a = r.uniform(-60, 60)
        c = r.choice(("#3f6b3a", "#4d7a42", "#355e33", "#5a8a4a"))
        out.append(f'<g transform="translate({lx:.0f},{ly:.0f}) rotate({a:.0f})"><path d="M0,0 Q22,-14 46,0 Q22,14 0,0 Z" fill="{c}" stroke="{K}" stroke-width="2"/>'
                   f'<path d="M4,0 L40,0" stroke="#2a4a28" stroke-width="1.5" opacity=".6"/></g>')
    for _ in range(14):
        cx, cy = r.uniform(-110, 110), r.uniform(-250, -90)
        for k in range(r.randint(2, 4)):
            out.append(f'<circle cx="{cx + k * 11 - 14:.0f}" cy="{cy + (k % 2) * 8:.0f}" r="9" fill="{r.choice(("#c0362c", "#d64a3a", "#a82a24", "#e0a03a"))}" stroke="{K}" stroke-width="1.6"/>'
                       f'<circle cx="{cx + k * 11 - 17:.0f}" cy="{cy + (k % 2) * 8 - 3:.0f}" r="2.6" fill="#fff" opacity=".55"/>')
    return g(x, y, s, "".join(out), gid)


def goat(x, y, s=1.0, flip=False, col="#f1ead8", spot="#8a6a4a", gid=None, mood="happy"):
    """Chibi goat standing on (0,0): big head, tiny legs, horns, beard. gid wraps the whole goat (use for hops)."""
    f = -1 if flip else 1
    eye = ('<circle cx="34" cy="-118" r="9" fill="#2b2622"/><circle cx="37" cy="-121" r="3" fill="#fff"/>' if mood == "happy"
           else '<circle cx="34" cy="-118" r="12" fill="#fff" stroke="#2b2622" stroke-width="2.5"/><circle cx="36" cy="-118" r="6" fill="#2b2622"/>')
    inner = (f'<ellipse cx="0" cy="4" rx="70" ry="10" fill="#000" opacity=".18"/>'
             + "".join(f'<rect x="{lx}" y="-34" width="13" height="36" rx="5" fill="{col}" stroke="{K}" stroke-width="2.6"/><rect x="{lx}" y="-6" width="13" height="8" rx="3" fill="#3a2e28"/>' for lx in (-46, -24, 14, 34))
             + f'<ellipse cx="-6" cy="-52" rx="64" ry="38" fill="{col}" stroke="{K}" stroke-width="3"/>'
             + f'<ellipse cx="-24" cy="-58" rx="22" ry="14" fill="{spot}" opacity=".8"/>'
             + f'<path d="M-66,-62 Q-86,-76 -80,-50" fill="{col}" stroke="{K}" stroke-width="2.6"/>'
             + f'<path d="M20,-150 Q4,-196 -30,-196 Q-6,-180 6,-140 Z M42,-152 Q46,-200 20,-214 Q34,-190 28,-146 Z" fill="#b8a07a" stroke="{K}" stroke-width="2.6"/>'
             + f'<ellipse cx="30" cy="-110" rx="44" ry="50" fill="{col}" stroke="{K}" stroke-width="3"/>'
             + f'<path d="M-8,-130 Q-40,-128 -44,-112 Q-24,-110 -6,-118 Z M66,-130 Q98,-128 102,-112 Q82,-110 64,-118 Z" fill="{col}" stroke="{K}" stroke-width="2.6"/>'
             + eye + eye.replace('cx="34"', 'cx="10"').replace('cx="37"', 'cx="13"').replace('cx="36"', 'cx="12"')
             + f'<ellipse cx="28" cy="-84" rx="20" ry="13" fill="#e8c8b0" stroke="{K}" stroke-width="2.2"/><circle cx="22" cy="-86" r="2.6" fill="{K}"/><circle cx="34" cy="-86" r="2.6" fill="{K}"/>'
             + f'<path d="M20,-72 Q28,-40 36,-72 Z" fill="#d8ccb4" stroke="{K}" stroke-width="2.2"/>')
    return f'<g transform="translate({x},{y}) scale({s * f},{s})">' + (f'<g id="{gid}">{inner}</g>' if gid else inner) + '</g>'


def steam(gid, x, y, s=1.0, n=3):
    """Wisps above a cup; animate with steam_js(gid)."""
    out = "".join(f'<path class="{gid}-w" d="M{(i - (n - 1) / 2) * 16},0 q-12,-22 0,-44 q12,-22 0,-44" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".75"/>' for i in range(n))
    return f'<g transform="translate({x},{y}) scale({s})">{out}</g>'


def steam_js(gid, dur):
    return (f"gsap.utils.toArray('.{gid}-w').forEach((e,i)=>{{tl.fromTo(e,{{y:6,opacity:0}},{{y:-26,opacity:.8,duration:0.7,ease:'sine.out',repeat:{max(1, int(dur / 0.9))},repeatDelay:0.2}},0.25*i);}});")


def fincan(x, y, s=1.0, col="#f4efe4", band="#2f6a8a"):
    """Small handle-less cup (Yemen / Ottoman), bottom at (0,0)."""
    return g(x, y, s, f'<ellipse cx="0" cy="2" rx="26" ry="5" fill="#000" opacity=".2"/><path d="M-22,-40 L22,-40 L16,0 L-16,0 Z" fill="{col}" stroke="{K}" stroke-width="2.6"/>'
                      f'<rect x="-20" y="-30" width="40" height="7" fill="{band}"/><ellipse cx="0" cy="-40" rx="22" ry="5" fill="#4a2a18" stroke="{K}" stroke-width="2"/>')


def mug(x, y, s=1.0, col="#f2ede2", band="#b8322a"):
    return g(x, y, s, f'<ellipse cx="0" cy="2" rx="34" ry="6" fill="#000" opacity=".2"/><path d="M26,-44 Q50,-44 48,-24 Q46,-8 24,-10" fill="none" stroke="{K}" stroke-width="9"/><path d="M26,-44 Q50,-44 48,-24 Q46,-8 24,-10" fill="none" stroke="{col}" stroke-width="5"/>'
                      f'<path d="M-30,-58 L30,-58 L26,0 L-26,0 Z" fill="{col}" stroke="{K}" stroke-width="2.8"/><rect x="-28" y="-40" width="56" height="9" fill="{band}"/>'
                      f'<ellipse cx="0" cy="-58" rx="30" ry="6" fill="#4a2a18" stroke="{K}" stroke-width="2"/>')


def togo(x, y, s=1.0, col="#f2ede2", sleeve="#9a6a44"):
    return g(x, y, s, f'<path d="M-24,-74 L24,-74 L19,0 L-19,0 Z" fill="{col}" stroke="{K}" stroke-width="2.6"/><path d="M-23,-52 L23,-52 L21,-26 L-21,-26 Z" fill="{sleeve}" stroke="{K}" stroke-width="2"/>'
                      f'<rect x="-28" y="-86" width="56" height="13" rx="4" fill="#3a3430" stroke="{K}" stroke-width="2"/>')


def cezve(x, y, s=1.0):
    """Long-handled copper coffee pot."""
    return g(x, y, s, f'<path d="M22,-50 L110,-78" stroke="#6a4a2e" stroke-width="10" stroke-linecap="round"/>'
                      f'<path d="M-28,-62 Q-36,-70 -40,-66 L-30,-56 Q-34,-20 -26,0 L26,0 Q34,-20 30,-56 Q34,-62 28,-62 Z" fill="#c87a3a" stroke="{K}" stroke-width="2.8"/>'
                      f'<path d="M-24,-40 Q0,-34 24,-40" stroke="#e8a868" stroke-width="4" fill="none"/><path d="M10,-54 L14,-8" stroke="#fff" stroke-width="4" opacity=".35"/>')


def cup_prop(rot=0, kind="fincan"):
    """Cup held upright in the hand whatever the arm angle."""
    c = {"fincan": fincan(0, 22, .9), "mug": mug(0, 26, .8), "togo": togo(0, 30, .85)}[kind]
    return f'<g transform="translate(0,108) rotate({-rot})">{c}</g>'


def cherry_prop(rot=0):
    return (f'<g transform="translate(0,108) rotate({-rot})"><circle cx="-6" cy="-14" r="11" fill="#c0362c" stroke="{K}" stroke-width="2"/>'
            f'<circle cx="10" cy="-18" r="11" fill="#d64a3a" stroke="{K}" stroke-width="2"/><path d="M2,-28 Q6,-42 18,-46" stroke="#4d7a42" stroke-width="4" fill="none"/></g>')


def paper_prop(rot=0, w=70, h=90):
    return (f'<g transform="translate(0,108) rotate({-rot})"><rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" fill="#f4ecd8" stroke="{K}" stroke-width="2.6"/>'
            + "".join(f'<path d="M{-w/2 + 8},{-h + 14 + k * 12} L{w/2 - 8},{-h + 14 + k * 12}" stroke="#7a6a58" stroke-width="2.4"/>' for k in range(int(h / 12) - 1))
            + '</g>')


def scroll_prop(rot=0):
    return (f'<g transform="translate(0,108) rotate({-rot})"><rect x="-40" y="-120" width="80" height="110" fill="#efe2c2" stroke="{K}" stroke-width="2.6"/>'
            f'<rect x="-48" y="-128" width="96" height="14" rx="7" fill="#b89a6a" stroke="{K}" stroke-width="2.2"/><rect x="-48" y="-16" width="96" height="14" rx="7" fill="#b89a6a" stroke="{K}" stroke-width="2.2"/>'
            + "".join(f'<path d="M-30,{-100 + k * 14} L30,{-100 + k * 14}" stroke="#6a5038" stroke-width="2.4"/>' for k in range(5)) + '</g>')


def bouquet_prop(rot=0):
    fl = "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="{c}" stroke="{K}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="5" fill="#f2c230"/>'
                 for x, y, c in ((-24, -96, "#e86a8a"), (2, -112, "#f2f0e6"), (26, -94, "#e8a03a"), (-8, -76, "#c8507a"), (18, -70, "#f2f0e6"), (-30, -66, "#f2c230")))
    return (f'<g transform="translate(0,108) rotate({-rot})"><path d="M-6,-10 L-20,-80 M0,-10 L2,-100 M6,-10 L22,-80" stroke="#4d7a42" stroke-width="4"/>'
            f'<path d="M-22,-50 L22,-50 L8,4 L-8,4 Z" fill="#e8dcc0" stroke="{K}" stroke-width="2.4"/>{fl}</g>')


def bean(x, y, s=1.0, rot=0, col="#5a3420"):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><ellipse rx="18" ry="24" fill="{col}" stroke="{K}" stroke-width="2.4"/>'
            f'<path d="M0,-20 Q-7,0 0,20" fill="none" stroke="#2a160c" stroke-width="3.5"/><ellipse cx="-7" cy="-9" rx="4" ry="7" fill="#fff" opacity=".18"/></g>')


def sack(x, y, s=1.0, label=""):
    return g(x, y, s, f'<ellipse cx="0" cy="4" rx="70" ry="10" fill="#000" opacity=".2"/><path d="M-60,0 Q-70,-80 -46,-120 L46,-120 Q70,-80 60,0 Z" fill="#c9ad7c" stroke="{K}" stroke-width="3"/>'
                      f'<path d="M-46,-120 Q0,-140 46,-120 Q30,-150 0,-148 Q-30,-150 -46,-120 Z" fill="#b89a68" stroke="{K}" stroke-width="2.6"/>'
                      f'<path d="M-50,-70 L50,-70 M-54,-40 L54,-40" stroke="#8a6a48" stroke-width="2" opacity=".6"/>'
                      + (f'<text x="0" y="-54" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="30" fill="#5a3420">{label}</text>' if label else "")
                      + bean(-30, -136, .7, 30) + bean(-4, -142, .7, -20) + bean(24, -136, .7, 60))


def low_table(x, y, s=1.0):
    return g(x, y, s, f'<ellipse cx="0" cy="6" rx="150" ry="16" fill="#000" opacity=".2"/><path d="M-90,0 L-80,-60 M90,0 L80,-60 M0,0 L0,-60" stroke="#6a4228" stroke-width="12"/>'
                      f'<ellipse cx="0" cy="-64" rx="140" ry="30" fill="#c8a050" stroke="{K}" stroke-width="3"/><ellipse cx="0" cy="-68" rx="116" ry="22" fill="none" stroke="#8a6a30" stroke-width="3"/>')


def cushion(x, y, s=1.0, col="#a8302a"):
    return g(x, y, s, f'<path d="M-90,0 Q-96,-40 -70,-44 L70,-44 Q96,-40 90,0 Z" fill="{col}" stroke="{K}" stroke-width="2.6"/><path d="M-70,-30 L70,-30" stroke="#f2c230" stroke-width="5" stroke-dasharray="10 8"/>')


def lantern(x, y, s=1.0, gid=None):
    return g(x, y, s, f'<path d="M0,-300 L0,-70" stroke="#3a2e28" stroke-width="3"/><path d="M-26,-70 L26,-70 L36,-20 L0,10 L-36,-20 Z" fill="#c8963a" stroke="{K}" stroke-width="2.6"/>'
                      f'<path d="M-18,-58 L18,-58 L24,-22 L0,-2 L-24,-22 Z" fill="#ffe08a" opacity=".9"/><circle cx="0" cy="-30" r="70" fill="#ffcf7a" opacity=".18"/>', gid)


def sail_ship(x, y, s=1.0, gid=None):
    """17th-century merchant ship (three masts, square sails)."""
    sails = ""
    for mx, h in ((-120, 300), (20, 380), (150, 280)):
        sails += f'<path d="M{mx},0 L{mx},-{h}" stroke="#5a3a22" stroke-width="9"/>'
        for k, (w, yy) in enumerate(((90, h - 40), (74, h - 150), (54, h - 240))):
            if yy < 40:
                continue
            sails += f'<path d="M{mx - w},-{yy} Q{mx},-{yy + 16} {mx + w},-{yy} L{mx + w - 8},-{yy - 90} Q{mx},-{yy - 70} {mx - w + 8},-{yy - 90} Z" fill="#f2ead6" stroke="{K}" stroke-width="3"/>'
        sails += f'<path d="M{mx},-{h} L{mx + 40},-{h - 10} L{mx},-{h - 22} Z" fill="#b8322a" stroke="{K}" stroke-width="2"/>'
    hull = (f'<path d="M-260,-40 L230,-40 L280,-90 L300,-80 L250,30 Q0,60 -230,30 L-280,-70 L-250,-80 Z" fill="#7a4a2a" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-250,-10 L250,-10" stroke="#c8a050" stroke-width="6"/>' + "".join(f'<rect x="{cx}" y="-30" width="18" height="14" fill="#3a2214"/>' for cx in range(-200, 220, 50)))
    return g(x, y, s, sails + hull, gid)


def espresso(x, y, s=1.0, gid=None):
    """1880s-style upright brass boiler with a dome, gauge and spouts (generic, not a specific maker)."""
    return g(x, y, s, f'<ellipse cx="0" cy="6" rx="170" ry="18" fill="#000" opacity=".2"/><rect x="-150" y="-60" width="300" height="60" fill="#5a3a22" stroke="{K}" stroke-width="3"/>'
                      f'<path d="M-110,-60 L-110,-380 Q-110,-420 0,-420 Q110,-420 110,-380 L110,-60 Z" fill="#d8a848" stroke="{K}" stroke-width="3.5"/>'
                      f'<rect x="-110" y="-360" width="220" height="16" fill="#b8822a"/><rect x="-110" y="-130" width="220" height="16" fill="#b8822a"/>'
                      f'<path d="M-30,-420 Q0,-500 30,-420 Z" fill="#c8963a" stroke="{K}" stroke-width="3"/><circle cx="0" cy="-506" r="14" fill="#c8963a" stroke="{K}" stroke-width="3"/>'
                      f'<path d="M-80,-380 L-80,-140" stroke="#fff3c8" stroke-width="12" opacity=".45"/>'
                      f'<circle cx="0" cy="-260" r="40" fill="#f4efe4" stroke="{K}" stroke-width="3"/><path d="M0,-260 L22,-280" stroke="#b8322a" stroke-width="4"/>'
                      + "".join(f'<path d="M{sx},-150 L{sx + d * 40},-150 L{sx + d * 40},-110" fill="none" stroke="#8a8478" stroke-width="12"/>' for sx, d in ((-110, -1), (110, 1)))
                      + "".join(f'<circle cx="{cx}" cy="-60" r="9" fill="#2b2622"/>' for cx in (-60, 60)), gid)


def window_goat(x, y, s=1.0, gid=None):
    return g(x, y, s, f'<rect x="-120" y="-160" width="240" height="200" fill="#bfe0ee" stroke="{K}" stroke-width="5"/><path d="M0,-160 L0,40 M-120,-60 L120,-60" stroke="{K}" stroke-width="5"/>', gid)
