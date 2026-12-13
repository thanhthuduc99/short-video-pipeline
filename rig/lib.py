"""Shared drawing helpers: characters, paper UI, map projection."""
import json, math, random

INK = "#2b2622"
SKIN = "#f7ecd9"
RED = "#b8322a"
PAPER = "#f1e9d6"
FONT = "'Baloo 2'"

FONT_FACE = "@font-face{font-family:'Baloo 2';src:url('assets/fonts/Baloo2.ttf');font-weight:400 800;}"

BASE_CSS = FONT_FACE + """
#root{position:absolute;inset:0;overflow:hidden;font-family:'Baloo 2',sans-serif;color:#2b2622;}
.full{position:absolute;inset:0;}
.cam{position:absolute;inset:0;}
svg.layer{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible;}
.tag{position:absolute;left:56px;top:44px;background:#f4eddc;border:4px solid #2b2622;padding:2px 18px 0;font-weight:700;font-size:34px;letter-spacing:1px;box-shadow:4px 5px 0 rgba(43,38,34,.35);white-space:nowrap;}
.big{position:absolute;left:0;right:0;text-align:center;font-weight:800;font-size:150px;line-height:1;color:#fff;letter-spacing:2px;text-shadow:0 7px 0 #2b2622,0 0 40px rgba(0,0,0,.45);-webkit-text-stroke:3px #2b2622;paint-order:stroke fill;}
.sub{position:absolute;left:0;right:0;text-align:center;font-weight:800;font-size:46px;color:#fff;letter-spacing:6px;-webkit-text-stroke:2px #2b2622;paint-order:stroke fill;text-shadow:0 4px 0 #2b2622,0 0 24px rgba(0,0,0,.5);}
.label{position:absolute;background:#fbf6ea;border:4px solid #2b2622;padding:4px 22px 0;font-weight:800;font-size:44px;letter-spacing:1px;box-shadow:5px 6px 0 rgba(43,38,34,.4);white-space:nowrap;}
.stamp{position:absolute;white-space:nowrap;filter:drop-shadow(4px 6px 0 rgba(43,38,34,.22)) drop-shadow(0 3px 8px rgba(0,0,0,.28));}
.stamp .pp{display:block;padding:.2em .6em .08em;font-weight:800;letter-spacing:2px;line-height:1;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .42  0 0 0 0 .33  0 0 0 0 .22  0 0 0 .2 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"),radial-gradient(ellipse at 50% 45%,#f8f0dc 0%,#efe3c6 70%,#e3d3ae 100%);}
.stamp .tp{position:absolute;left:50%;top:-.2em;width:1.7em;height:.42em;margin-left:-.85em;background:rgba(236,226,196,.78);box-shadow:0 1px 2px rgba(0,0,0,.15);transform:rotate(-4deg);}
.src{position:absolute;font-family:'EB Garamond',serif;font-style:italic;font-size:30px;color:#efe6d2;background:rgba(30,26,22,.78);padding:3px 16px;white-space:nowrap;}
.ch{display:inline-block;opacity:0;white-space:pre;}
"""

JS_HELPERS = """
function blink(sel,t){tl.to(sel,{scaleY:0.08,duration:0.05,transformOrigin:'50% 50%',ease:'none'},t);tl.to(sel,{scaleY:1,duration:0.08,ease:'none'},t+0.05);}
function popSvg(sel,t,o,dur){const el=document.querySelector(sel);const p={v:0};const set=()=>{el.setAttribute('transform','scale('+Math.max(0.0001,p.v)+')');el.setAttribute('opacity',Math.min(1,p.v*3));};set();tl.fromTo(p,{v:0},{v:1,duration:dur||0.32,ease:'back.out(2.4)',onUpdate:set},t);}
function flick(el,t,end,per,dx){const p={v:1};const set=()=>el.setAttribute('transform','translate('+dx+',0) scale(1,'+p.v+') translate('+(-dx)+',0)');tl.fromTo(p,{v:1},{v:1.25,duration:per,yoyo:true,repeat:Math.max(1,Math.floor((end-t)/per)),ease:'sine.inOut',onUpdate:set},t);}
function popIn(sel,t,rot){tl.fromTo(sel,{scale:0,rotation:(rot||0)-8,opacity:0},{scale:1,rotation:rot||0,opacity:1,duration:0.32,ease:'back.out(2.4)',transformOrigin:'50% 50%'},t);}
function noteIn(sel,t,rot){tl.fromTo(sel,{y:-46,scale:1.1,rotation:(rot||0)-7,opacity:0},{y:0,scale:1,rotation:rot||0,opacity:1,duration:0.38,ease:'back.out(1.7)',transformOrigin:'50% 0%'},t);}
function slam(sel,t,rot){tl.fromTo(sel,{scale:2.4,rotation:(rot||0)-6,opacity:0},{scale:1,rotation:rot||0,opacity:1,duration:0.16,ease:'power4.in',transformOrigin:'50% 50%'},t);}
function typeIn(sel,t,dur){tl.to(sel+' .ch',{opacity:1,duration:0.01,stagger:dur/Math.max(1,document.querySelectorAll(sel+' .ch').length)},t);}
function shake(sel,t,amt){tl.fromTo(sel,{x:0,y:0},{keyframes:[{x:amt,y:-amt*0.6},{x:-amt*0.8,y:amt*0.5},{x:amt*0.5,y:amt*0.4},{x:-amt*0.3,y:-amt*0.2},{x:0,y:0}],duration:0.28,ease:'none',immediateRender:false},t);}
function count(sel,t,dur,to,prefix,suffix){const o={v:0};const el=document.querySelector(sel);tl.fromTo(o,{v:0},{v:to,duration:dur,ease:'power2.out',onUpdate:()=>{el.textContent=(prefix||'')+Math.round(o.v).toLocaleString('en-US')+(suffix||'');}},t);}
function idle(sel,t0,t1,amp,per){const n=Math.max(1,Math.floor((t1-t0)/per));tl.fromTo(sel,{y:0},{y:-amp,duration:per/2,ease:'sine.inOut',yoyo:true,repeat:n*2-1},t0);}
"""


def chars(text):
    return "".join(f'<span class="ch">{c}</span>' for c in text)


def scene(sid, css, body, js):
    return f"""<template>
<style>{BASE_CSS}{css}</style>
<div id="root" data-composition-id="{sid}" data-width="1920" data-height="1080">
{body}
</div>
<script>
const tl = gsap.timeline({{paused:true}});
{JS_HELPERS}
{js}
window.__timelines["{sid}"] = tl;
</script>
</template>
"""


# ---------------------------------------------------------------- characters

COATS = {
    "napoleon": "#2f3f6e",
    "tsar": "#3c5a3f",
    "fr": "#2f4f8f",
    "ru": "#3d5c3a",
}


def eyes(p, mood):
    out = [f'<g id="{p}-eyes">']
    for s in (-1, 1):
        x, y = s * 30, -6
        if mood == "wide":
            out.append(f'<circle cx="{x}" cy="{y}" r="14" fill="#fff" stroke="{INK}" stroke-width="4"/>'
                       f'<circle cx="{x}" cy="{y+1}" r="5.5" fill="{INK}"/>')
        else:
            out.append(f'<ellipse cx="{x}" cy="{y+4}" rx="7" ry="5" fill="{INK}"/>'
                       f'<path d="M{x-17},{y} Q{x},{y-10} {x+17},{y}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
            if mood == "angry":
                out.append(f'<path d="M{x-18*s*-1},{y-22} L{x+16*s*-1},{y-12}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
            if mood == "cold":
                out.append(f'<path d="M{x-14},{y-20} Q{x},{y-26} {x+14},{y-20}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    out.append("</g>")
    return "".join(out)


MOUTHS = {
    "smirk": f'<path d="M-16,40 Q2,50 20,36" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>',
    "o": f'<ellipse cx="2" cy="42" rx="10" ry="13" fill="#6a2b25" stroke="{INK}" stroke-width="4"/>',
    "frown": f'<path d="M-16,46 Q0,34 16,46" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>',
    "flat": f'<path d="M-14,42 L14,42" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>',
    "shout": f'<path d="M-20,32 Q2,30 22,32 Q14,62 0,62 Q-14,62 -20,32 Z" fill="#6a2b25" stroke="{INK}" stroke-width="4"/>',
}


def head(p, kind, mood="calm", mouth="smirk", snow=False):
    g = [f'<g id="{p}-head">']
    back = ""
    if kind == "tsar":
        back = (f'<ellipse cx="-66" cy="-22" rx="22" ry="30" fill="#8a5a35" stroke="{INK}" stroke-width="5"/>'
                f'<ellipse cx="66" cy="-22" rx="22" ry="30" fill="#8a5a35" stroke="{INK}" stroke-width="5"/>')
    g.append(back)
    g.append(f'<circle r="80" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>')
    g.append(f'<ellipse cx="-46" cy="22" rx="16" ry="10" fill="#ef9f90" opacity=".55"/>'
             f'<ellipse cx="46" cy="22" rx="16" ry="10" fill="#ef9f90" opacity=".55"/>')
    g.append(eyes(p, mood))
    g.append(f'<g id="{p}-mouth">{MOUTHS[mouth]}</g>')
    if kind == "napoleon":
        g.append(f'<path d="M-66,-40 Q-40,-22 -22,-50 Q-6,-30 14,-54 Q36,-34 64,-44 Q58,-82 0,-84 Q-58,-82 -66,-40 Z" fill="#3a2b22" stroke="{INK}" stroke-width="5"/>')
        g.append(f'<g transform="translate(0,-62)"><g id="{p}-hat">'
                 f'<path d="M-150,6 Q-100,-26 -66,-72 Q0,-122 66,-72 Q100,-26 150,6 Q0,-28 -150,6 Z" fill="#1c1c22" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M-128,-2 Q0,-30 128,-2" fill="none" stroke="#c9a03c" stroke-width="5"/>'
                 f'<circle cx="58" cy="-44" r="17" fill="#2f4f8f" stroke="{INK}" stroke-width="3"/><circle cx="58" cy="-44" r="11" fill="#fff"/><circle cx="58" cy="-44" r="5" fill="{RED}"/>'
                 + (f'<path d="M-62,-74 Q-30,-104 0,-106 Q30,-104 62,-74 Q40,-62 20,-70 Q0,-60 -20,-70 Q-40,-62 -62,-74 Z" fill="#fff" stroke="{INK}" stroke-width="4"/>'
                    f'<path d="M-140,4 Q-120,-8 -100,0 Q-80,-10 -60,-4" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/>' if snow else '')
                 + '</g></g>')
    elif kind == "tsar":
        g.append(f'<path d="M-50,-62 Q-30,-90 0,-86 Q30,-90 50,-62 Q30,-74 0,-70 Q-30,-74 -50,-62 Z" fill="#8a5a35" stroke="{INK}" stroke-width="5"/>')
        g.append(f'<path d="M-78,-10 Q-84,30 -58,52 Q-62,20 -62,-6 Z" fill="#8a5a35" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M78,-10 Q84,30 58,52 Q62,20 62,-6 Z" fill="#8a5a35" stroke="{INK}" stroke-width="4"/>')
    elif kind in ("fr", "ru"):
        band = "#c9a03c" if kind == "fr" else "#2d4a2b"
        plume = RED if kind == "fr" else "#f4f1e8"
        g.append(f'<path d="M-46,-66 L-52,-150 L52,-150 L46,-66 Z" fill="#1c1c22" stroke="{INK}" stroke-width="5"/>'
                 f'<rect x="-50" y="-150" width="100" height="14" fill="{band}" stroke="{INK}" stroke-width="4"/>'
                 f'<path d="M-62,-62 Q0,-48 62,-62 L56,-72 Q0,-60 -56,-72 Z" fill="#111" stroke="{INK}" stroke-width="4"/>'
                 f'<ellipse cx="0" cy="-174" rx="14" ry="26" fill="{plume}" stroke="{INK}" stroke-width="4"/>')
        g.append(f'<path d="M-24,22 Q-12,14 0,22 Q12,14 24,22 Q12,30 0,26 Q-12,30 -24,22 Z" fill="#3a2b22"/>')
    g.append("</g>")
    return "".join(g)


def arm(p, side, color, x, y, extra=""):
    return (f'<g transform="translate({x},{y})"><g id="{p}-a{side}">'
            f'<rect x="-15" y="-6" width="30" height="104" rx="15" fill="{color}" stroke="{INK}" stroke-width="5"/>'
            f'{extra}<circle cx="0" cy="106" r="16" fill="{SKIN}" stroke="{INK}" stroke-width="5"/></g></g>')


def character(p, kind, mood="calm", mouth="smirk", legs=False, prop="", snow=False):
    """Origin = bottom center of coat. Head center sits at (0,-222)."""
    c = COATS[kind]
    s = [f'<g id="{p}">']
    if legs:
        s.append(f'<g id="{p}-legs"><rect x="-40" y="-6" width="30" height="58" rx="8" fill="#ece6d6" stroke="{INK}" stroke-width="5"/>'
                 f'<rect x="10" y="-6" width="30" height="58" rx="8" fill="#ece6d6" stroke="{INK}" stroke-width="5"/>'
                 f'<rect x="-46" y="40" width="40" height="22" rx="8" fill="#1c1c22"/><rect x="8" y="40" width="40" height="22" rx="8" fill="#1c1c22"/></g>')
    s.append(arm(p, "l", c, -56, -128, prop if prop.startswith("<!--L-->") else ""))
    s.append(f'<path d="M-64,0 L-60,-112 Q-57,-144 -24,-146 L24,-146 Q57,-144 60,-112 L64,0 Z" fill="{c}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    if kind == "napoleon":
        s.append(f'<path d="M-24,-146 L0,-60 L24,-146 Z" fill="#f4f1e8" stroke="{INK}" stroke-width="4"/>'
                 f'<circle cx="0" cy="-40" r="5" fill="#c9a03c"/><circle cx="0" cy="-18" r="5" fill="#c9a03c"/>')
    if kind == "tsar":
        s.append(f'<path d="M-50,-140 L60,-20 L60,6 L-58,-118 Z" fill="#a83a32" stroke="{INK}" stroke-width="4"/>')
    if kind in ("fr", "ru"):
        s.append(f'<path d="M-50,-140 L56,-4 M50,-140 L-56,-4" stroke="#f4f1e8" stroke-width="12"/>'
                 f'<path d="M-50,-140 L56,-4 M50,-140 L-56,-4" stroke="{INK}" stroke-width="2" opacity=".4"/>')
    if kind in ("napoleon", "tsar"):
        s.append(f'<ellipse cx="-58" cy="-136" rx="28" ry="13" fill="#d9a93b" stroke="{INK}" stroke-width="4"/>'
                 f'<ellipse cx="58" cy="-136" rx="28" ry="13" fill="#d9a93b" stroke="{INK}" stroke-width="4"/>')
    s.append(arm(p, "r", c, 56, -128, prop if prop and not prop.startswith("<!--L-->") else ""))
    s.append(f'<g transform="translate(0,-222)">{head(p, kind, mood, mouth, snow)}</g>')
    s.append("</g>")
    return "".join(s)


TORCH = (f'<g transform="translate(0,96) rotate(-20)"><rect x="-6" y="-70" width="12" height="80" fill="#7a4a2a" stroke="{INK}" stroke-width="4"/>'
         f'<path class="flame" d="M0,-120 Q22,-92 12,-70 Q0,-62 -12,-70 Q-22,-92 0,-120 Z" fill="#f39c32" stroke="#c0392b" stroke-width="4"/></g>')
MUSKET = (f'<g transform="translate(-6,100) rotate(-160)"><rect x="-5" y="-10" width="10" height="190" fill="#6b4a2f" stroke="{INK}" stroke-width="3"/>'
          f'<path d="M0,180 L0,230" stroke="#bfc5c9" stroke-width="5"/></g>')


def flag(kind, w, h, x=0, y=0, extra=""):
    if kind == "fr":
        cols = ["#2f4f8f", "#f4f1e8", "#c0392b"]
        bands = "".join(f'<rect x="{x+i*w/3}" y="{y}" width="{w/3+1}" height="{h}" fill="{c}"/>' for i, c in enumerate(cols))
    else:
        cols = ["#f4f1e8", "#2f4f8f", "#c0392b"]
        bands = "".join(f'<rect x="{x}" y="{y+i*h/3}" width="{w}" height="{h/3+1}" fill="{c}"/>' for i, c in enumerate(cols))
    return f'<g {extra}>{bands}<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="3"/></g>'


# ---------------------------------------------------------------- map

LON0, LAT1, K = 2.0, 62.0, 110.0
CK = math.cos(math.radians(54))
MAP_W, MAP_H = int((44 - LON0) * K * CK), int((LAT1 - 44) * K)


def proj(lon, lat):
    return round((lon - LON0) * K * CK, 1), round((LAT1 - lat) * K, 1)


CITIES = {
    "Kovno": (23.9, 54.9), "Vilna": (25.28, 54.69), "Vitebsk": (30.2, 55.19), "Smolensk": (32.04, 54.78),
    "Borodino": (35.82, 55.52), "Moscow": (37.62, 55.75), "St Petersburg": (30.31, 59.94), "Warsaw": (21.01, 52.23),
    "Maloyaroslavets": (36.46, 55.01), "Berezina": (28.5, 54.23), "Minsk": (27.56, 53.9), "Riga": (24.1, 56.95),
}

RU = {"Russia", "Belarus", "Ukraine", "Lithuania", "Latvia", "Estonia", "Finland", "Moldova"}
FR = {"France", "Germany", "Poland", "Italy", "Netherlands", "Belgium", "Luxembourg", "Switzerland", "Austria",
      "Czechia", "Czech Republic", "Slovakia", "Denmark", "Hungary", "Slovenia", "Croatia", "Spain", "Portugal", "Liechtenstein"}


def map_svg(geo_path):
    data = json.load(open(geo_path, encoding="utf-8"))
    groups = {"ru": [], "fr": [], "x": []}
    for f in data["features"]:
        name = f["properties"].get("ADMIN") or f["properties"].get("NAME")
        geom = f["geometry"]
        polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        key = "ru" if name in RU else "fr" if name in FR else "x"
        for poly in polys:
            ring = poly[0]
            if not any(-10 < lo < 60 and 38 < la < 72 for lo, la in ring):
                continue
            pts, last = [], None
            for lo, la in ring:
                x, y = proj(lo, la)
                if last and abs(x - last[0]) + abs(y - last[1]) < 3:
                    continue
                pts.append(f"{x:.0f},{y:.0f}")
                last = (x, y)
            if len(pts) > 3:
                groups[key].append("M" + "L".join(pts) + "Z")
    fills = {"ru": "#c7cfa9", "fr": "#c9d3e4", "x": "#e9e0c9"}
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{MAP_W}" height="{MAP_H}" viewBox="0 0 {MAP_W} {MAP_H}">',
           f'<rect width="{MAP_W}" height="{MAP_H}" fill="#a9c6c2"/>']
    for k in ("x", "fr", "ru"):
        d = "".join(groups[k])
        out.append(f'<path d="{d}" fill="none" stroke="#7f9f9b" stroke-width="10" stroke-linejoin="round"/>')
    for k in ("x", "fr", "ru"):
        d = "".join(groups[k])
        out.append(f'<path d="{d}" fill="{fills[k]}" stroke="{fills[k]}" stroke-width="2" stroke-linejoin="round"/>')
    out.append(f'<path d="{"".join(groups["ru"])}" fill="none" stroke="#fdfaf2" stroke-width="5" stroke-linejoin="round" opacity=".9"/>')
    rivers = [
        [(26.0, 53.6), (25.0, 53.9), (24.0, 54.3), (23.9, 54.9), (22.9, 55.1), (21.3, 55.3)],
        [(32.5, 56.2), (30.2, 55.2), (28.0, 55.5), (26.5, 55.9), (25.0, 56.5), (24.1, 56.95)],
        [(33.5, 55.4), (32.04, 54.78), (30.4, 54.5), (30.3, 53.9), (30.1, 52.0), (30.5, 50.45), (32.0, 49.0), (33.5, 48.0), (35.0, 47.6), (33.0, 46.6)],
        [(28.3, 54.8), (28.5, 54.23), (29.2, 53.1), (30.1, 52.3)],
        [(33.0, 57.2), (35.9, 56.86), (37.6, 56.6), (39.9, 57.6), (42.0, 57.0)],
        [(35.0, 55.6), (37.62, 55.75), (38.8, 55.1), (39.6, 54.6)],
        [(19.0, 49.8), (21.0, 52.23), (19.0, 53.0), (18.6, 54.35)],
        [(31.0, 58.5), (31.3, 59.0), (31.6, 59.6), (30.3, 59.93)],
    ]
    for r in rivers:
        pts = [proj(lo, la) for lo, la in r]
        d = f"M{pts[0][0]},{pts[0][1]}" + "".join(f" Q{(a[0]+b[0])/2 + 10},{(a[1]+b[1])/2 - 8} {b[0]},{b[1]}" for a, b in zip(pts, pts[1:]))
        out.append(f'<path d="{d}" fill="none" stroke="#8fb3b0" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    frng = random.Random(3)
    for _ in range(90):
        lo, la = frng.uniform(25.5, 40), frng.uniform(53.2, 58.2)
        x, y = proj(lo, la)
        out.append(f'<g transform="translate({x:.0f},{y:.0f})" opacity=".45"><path d="M-9,8 L0,-14 L9,8 Z" fill="#8d9b6e"/><path d="M5,10 L13,-6 L21,10 Z" fill="#8d9b6e"/></g>')
    for _ in range(260):
        x, y = frng.uniform(0, MAP_W), frng.uniform(0, MAP_H)
        out.append(f'<path d="M{x:.0f},{y:.0f} l14,0" stroke="#7c8a6a" stroke-width="2" opacity=".18"/>')
    cx, cy = proj(41.0, 51.2)
    out.append(f'<g transform="translate({cx:.0f},{cy:.0f})" opacity=".85"><circle r="70" fill="#efe6cf" stroke="#2b2622" stroke-width="4"/><circle r="54" fill="none" stroke="#2b2622" stroke-width="2"/>'
               f'<path d="M0,-90 L14,0 L0,90 L-14,0 Z" fill="#2b2622"/><path d="M-90,0 L0,14 L90,0 L0,-14 Z" fill="#8a7650"/><path d="M0,-90 L14,0 L-14,0 Z" fill="#b8322a"/>'
               f'<text y="-100" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="30" fill="#2b2622">N</text></g>')
    rng = random.Random(7)
    for _ in range(140):
        x, y = rng.uniform(0, MAP_W), rng.uniform(0, MAP_H)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rng.uniform(1,3):.1f}" fill="#fff" opacity=".25"/>')
    labels = [("BALTIC SEA", 7.0 * 0 + 19.0, 57.6, 34, "#6f8f8b"), ("RUSSIAN EMPIRE", 33.5, 57.2, 46, "#7f8a62"),
              ("DUCHY OF WARSAW", 19.0, 52.9, 26, "#7d88a3"), ("BLACK SEA", 34.0, 44.6, 34, "#6f8f8b")]
    for t, lo, la, sz, c in labels:
        x, y = proj(lo, la)
        out.append(f'<text x="{x}" y="{y}" font-family="Baloo 2, sans-serif" font-weight="800" font-size="{sz}" fill="{c}" letter-spacing="10" text-anchor="middle" font-style="italic">{t}</text>')
    out.append("</svg>")
    return "".join(out)


def city_marks(names, size=30):
    out = []
    for n in names:
        x, y = proj(*CITIES[n])
        if n == "Moscow":
            out.append(f'<g transform="translate({x},{y-14})"><rect x="-26" y="-30" width="52" height="30" fill="#a8443a" stroke="{INK}" stroke-width="3"/>'
                       f'<path d="M-20,-30 Q-24,-50 -10,-60 Q4,-50 0,-30 Z" fill="#d9a93b" stroke="{INK}" stroke-width="3"/><path d="M4,-30 Q0,-56 16,-66 Q30,-56 24,-30 Z" fill="#4f8a5e" stroke="{INK}" stroke-width="3"/></g>')
        out.append(f'<g><circle cx="{x}" cy="{y}" r="9" fill="#fbf6ea" stroke="{INK}" stroke-width="4"/>'
                   f'<text x="{x+16}" y="{y-12}" font-family="Baloo 2" font-weight="700" font-size="{size}" fill="{INK}" '
                   f'paint-order="stroke" stroke="#fbf6ea" stroke-width="6">{n}</text></g>')
    return "".join(out)


def route_d(names, wobble=0.0, seed=1):
    pts = [proj(*CITIES[n]) for n in names]
    d = f"M{pts[0][0]},{pts[0][1]}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - wobble
        d += f" Q{mx},{my} {x1},{y1}"
    return d


def token(p, kind, r=62, ring="#2f4f8f", fl="fr"):
    """Map token: character head in a ring + flag pin. Origin at center."""
    return (f'<g id="{p}"><circle r="{r+8}" fill="rgba(43,38,34,.25)" cy="8"/>'
            f'<circle r="{r}" fill="#fbf6ea" stroke="{ring}" stroke-width="9"/>'
            f'<clipPath id="{p}-clip"><circle r="{r-5}"/></clipPath>'
            f'<g clip-path="url(#{p}-clip)"><g transform="translate(0,{r*1.75}) scale({r/130})">{character(p+"c", kind)}</g></g>'
            f'<g transform="translate({r*0.55},{-r*1.15})"><rect x="-3" y="0" width="6" height="{r*0.9}" fill="{INK}"/>'
            f'{flag(fl, 54, 36, 3, 0)}</g></g>')


def snow_html(pid, n, t0, t1, seed, color="#fff", big=7):
    rng = random.Random(seed)
    els, js = [], []
    for i in range(n):
        x = rng.uniform(0, 1920)
        sz = rng.uniform(2.5, big)
        d = rng.uniform(2.2, 4.5)
        y0 = rng.uniform(-20, 1100)
        d0 = d * (1120 - y0) / 1140
        els.append(f'<div id="{pid}{i}" style="position:absolute;left:{x:.0f}px;top:0;width:{sz:.1f}px;height:{sz:.1f}px;border-radius:50%;background:{color};opacity:{rng.uniform(.5,.95):.2f}"></div>')
        dx = rng.uniform(-90, 90)
        reps = max(0, math.ceil((t1 - t0 - d0) / d))
        js.append(f"tl.fromTo('#{pid}{i}',{{y:{y0:.0f},x:0}},{{y:1120,x:{dx*d0/d:.0f},duration:{d0:.2f},ease:'none'}},{t0:.2f});")
        if reps:
            js.append(f"tl.fromTo('#{pid}{i}',{{y:-20,x:0}},{{y:1120,x:{dx:.0f},duration:{d:.2f},ease:'none',repeat:{reps - 1},immediateRender:false}},{t0 + d0:.2f});")
    return "".join(els), "\n".join(js)


from chars2 import character, head, TORCH, MUSKET  # noqa: E402,F811  detailed rig v2
