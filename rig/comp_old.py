"""Ancient / historical props."""
import math, random
from lib import INK, RED
from comp import g, O


def stele(x, y, s=1.0, hid="hl"):
    rng = random.Random(3)
    glyphs = ""
    for row in range(14):
        for col in range(6):
            gx, gy = -110 + col * 44, -560 + row * 36
            k = rng.randint(0, 4)
            if k == 0:
                glyphs += f'<path d="M{gx},{gy+20} q8,-18 16,0" fill="none" stroke="#6a5a45" stroke-width="3"/>'
            elif k == 1:
                glyphs += f'<circle cx="{gx+8}" cy="{gy+10}" r="7" fill="none" stroke="#6a5a45" stroke-width="3"/>'
            elif k == 2:
                glyphs += f'<path d="M{gx},{gy+18} l16,0 m-8,0 l0,-16" stroke="#6a5a45" stroke-width="3"/>'
            elif k == 3:
                glyphs += f'<path d="M{gx},{gy+4} l16,14 m0,-14 l-16,14" stroke="#6a5a45" stroke-width="2.5"/>'
            else:
                glyphs += f'<path d="M{gx+2},{gy+18} q6,-26 12,0" fill="#6a5a45" opacity=".6"/>'
    return g(x, y, s, f'<path d="M-160,0 L-160,-560 Q-160,-700 0,-700 Q160,-700 160,-560 L160,0 Z" fill="#9a9488" {O} stroke-width="6"/>'
                      f'<path d="M-140,-570 Q-140,-680 0,-680 Q140,-680 140,-570" fill="none" stroke="#7c766c" stroke-width="4"/>'
                      f'<path d="M-70,-640 Q0,-670 70,-640" fill="none" stroke="#6a5a45" stroke-width="5"/><circle cx="0" cy="-620" r="14" fill="none" stroke="#6a5a45" stroke-width="4"/>{glyphs}'
                      f'<rect id="{hid}" x="-120" y="-150" width="240" height="44" fill="#f2c94c" opacity="0" style="mix-blend-mode:multiply"/>'
                      + "".join(f'<path d="M{rng.uniform(-150,150):.0f},{rng.uniform(-650,-20):.0f} l{rng.uniform(-30,30):.0f},{rng.uniform(10,40):.0f}" stroke="#6f6a60" stroke-width="2"/>' for _ in range(14)))


def obelisk(x, y, s=1.0):
    return g(x, y, s, f'<path d="M-40,0 L-28,-460 L0,-500 L28,-460 L40,0 Z" fill="#d9bf8c" {O} stroke-width="5"/><path d="M0,-500 L28,-460 L40,0 L10,0 Z" fill="#000" opacity=".12"/>'
                      + "".join(f'<rect x="-10" y="{-440 + i*50}" width="20" height="14" fill="#a8884f" opacity=".7"/>' for i in range(8)))


def pylon(x, y, s=1.0):
    """Egyptian temple gate."""
    return g(x, y, s, f'<path d="M-420,0 L-380,-380 L-120,-380 L-90,0 Z M90,0 L120,-380 L380,-380 L420,0 Z" fill="#e0c690" {O} stroke-width="6"/>'
                      f'<rect x="-90" y="-260" width="180" height="260" fill="#d4b67c" {O} stroke-width="5"/><rect x="-50" y="-200" width="100" height="200" fill="#4a3424"/>'
                      + "".join(f'<path d="M{sx*250-60},{-330 + i*60} l120,0" stroke="#a8884f" stroke-width="6" opacity=".6"/>' for sx in (-1, 1) for i in range(5))
                      + f'<path d="M-420,0 L-380,-380 L-370,-380 L-410,0 Z M380,-380 L420,0 L410,0 L370,-380 Z" fill="#000" opacity=".1"/>')


def scroll_open(x, y, s=1.0, title="", lines=8, gid=None):
    body = (f'<rect x="-300" y="-200" width="600" height="400" fill="#f4e8c8" {O} stroke-width="5"/>'
            f'<rect x="-340" y="-224" width="44" height="448" rx="20" fill="#c9a46c" {O} stroke-width="5"/><rect x="296" y="-224" width="44" height="448" rx="20" fill="#c9a46c" {O} stroke-width="5"/>'
            f'<rect x="-330" y="-250" width="24" height="30" rx="6" fill="#8a5a2a"/><rect x="306" y="-250" width="24" height="30" rx="6" fill="#8a5a2a"/>'
            + (f'<text x="0" y="-130" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="56" fill="{INK}" letter-spacing="6">{title}</text>' if title else "")
            + "".join(f'<path d="M-250,{-70 + i*34} q40,-6 80,0 t80,0 t80,0 t80,0 t80,0 t80,0" fill="none" stroke="#8a7650" stroke-width="3.5"/>' for i in range(lines)))
    return g(x, y, s, body, gid)


def temple(x, y, s=1.0, gid=None, col="#e8d5a8"):
    """First/Second Temple, stylised front: tall facade with two pillars and gold trim."""
    return g(x, y, s, f'<rect x="-260" y="-60" width="520" height="60" fill="#d6c094" {O} stroke-width="5"/><rect x="-300" y="-20" width="600" height="20" fill="#c9ad78" {O} stroke-width="4"/>'
                      f'<rect x="-170" y="-420" width="340" height="360" fill="{col}" {O} stroke-width="6"/><rect x="-190" y="-440" width="380" height="30" fill="#d9bf8c" {O} stroke-width="5"/>'
                      f'<rect x="-60" y="-300" width="120" height="240" fill="#4a3424" {O} stroke-width="5"/><path d="M-60,-300 Q0,-340 60,-300" fill="#c9a03c" {O} stroke-width="4"/>'
                      f'<rect x="-140" y="-380" width="34" height="320" fill="#c9a03c" {O} stroke-width="4"/><rect x="106" y="-380" width="34" height="320" fill="#c9a03c" {O} stroke-width="4"/>'
                      f'<circle cx="-123" cy="-390" r="22" fill="#e3b341" {O} stroke-width="3"/><circle cx="123" cy="-390" r="22" fill="#e3b341" {O} stroke-width="3"/>'
                      + "".join(f'<rect x="{x0}" y="-450" width="24" height="16" fill="#e3b341" {O} stroke-width="2"/>' for x0 in range(-180, 181, 40))
                      + f'<rect x="100" y="-420" width="70" height="360" fill="#000" opacity=".1"/>', gid)


def menorah(x, y, s=1.0):
    arms = "".join(f'<path d="M0,-60 Q{dx},-60 {dx},-160" fill="none" stroke="#c9a03c" stroke-width="10" stroke-linecap="round"/>' for dx in (-90, -60, -30, 30, 60, 90))
    flames = "".join(f'<path d="M{dx},-190 Q{dx+8},-176 {dx+4},-166 Q{dx},-162 {dx-4},-166 Q{dx-8},-176 {dx},-190 Z" fill="#f6c242"/>' for dx in (-90, -60, -30, 0, 30, 60, 90))
    return g(x, y, s, f'<rect x="-50" y="-16" width="100" height="16" fill="#c9a03c" {O} stroke-width="3"/><path d="M0,-16 L0,-160" stroke="#c9a03c" stroke-width="12"/>{arms}{flames}')


def ladder(x, y, s=1.0, rot=-18):
    return g(x, y, s, f'<g transform="rotate({rot})"><path d="M-30,0 L-30,-420 M30,0 L30,-420" stroke="#7a5233" stroke-width="10"/>' + "".join(f'<path d="M-30,{-i*50} L30,{-i*50}" stroke="#7a5233" stroke-width="8"/>' for i in range(1, 9)) + '</g>')


def scaffold(x, y, s=1.0):
    return g(x, y, s, "".join(f'<path d="M{x0},0 L{x0},-460" stroke="#8a6a44" stroke-width="10"/>' for x0 in (-220, -60, 100, 260))
             + "".join(f'<path d="M-230,{-y0} L270,{-y0}" stroke="#8a6a44" stroke-width="8"/>' for y0 in (120, 240, 360))
             + '<path d="M-220,-120 L-60,-240 M100,-240 L260,-360" stroke="#8a6a44" stroke-width="6"/>')


def dig_site(x, y, s=1.0):
    rng = random.Random(5)
    grid = "".join(f'<line x1="{-500 + i*125}" y1="-60" x2="{-500 + i*125}" y2="200" stroke="#f4f0e0" stroke-width="3"/>' for i in range(9)) + "".join(f'<line x1="-500" y1="{yy}" x2="500" y2="{yy}" stroke="#f4f0e0" stroke-width="3"/>' for yy in (-60, 70, 200))
    shards = "".join(f'<path d="M{a:.0f},{b:.0f} l{rng.uniform(20,40):.0f},-{rng.uniform(5,15):.0f} l{rng.uniform(-6,10):.0f},{rng.uniform(15,25):.0f} Z" fill="#b8643a" {O} stroke-width="2.5"/>' for a, b in ((-380, 40), (-130, 150), (60, 20), (240, 130), (380, 60)))
    wall = "".join(f'<rect x="{-300 + i*60}" y="{90 - (i%2)*20}" width="56" height="34" fill="#b9a888" {O} stroke-width="3"/>' for i in range(8))
    return g(x, y, s, f'<path d="M-560,-80 L560,-80 L520,230 L-520,230 Z" fill="#a8845a" {O} stroke-width="6"/><path d="M-560,-80 L560,-80 L540,-40 L-540,-40 Z" fill="#8a6a44"/>{wall}{shards}{grid}'
                      f'<g transform="translate(330,-140) rotate(25)"><rect x="-8" y="-120" width="16" height="140" fill="#7a5233" {O} stroke-width="3"/><path d="M-30,20 L30,20 L20,80 L-20,80 Z" fill="#9aa3a8" {O} stroke-width="3"/></g>'
                      f'<g transform="translate(-420,-120)"><rect x="-50" y="-40" width="100" height="70" fill="#7a6a4a" {O} stroke-width="3"/><path d="M-40,-40 Q0,-70 40,-40" fill="none" stroke="{INK}" stroke-width="4"/></g>')


def shabbat_table(x, y, s=1.0):
    return g(x, y, s, f'<rect x="-500" y="-20" width="1000" height="40" fill="#f4f0e6" {O} stroke-width="5"/><path d="M-500,20 L-460,220 M500,20 L460,220" stroke="#5a3a2a" stroke-width="16"/>'
                      f'<path d="M-500,20 L500,20 L470,90 L-470,90 Z" fill="#fbfaf5" {O} stroke-width="4"/>'
                      + "".join(f'<g transform="translate({cx},-20)"><rect x="-10" y="-90" width="20" height="90" fill="#f2ead4" {O} stroke-width="3"/><rect x="-26" y="-6" width="52" height="10" fill="#c9a03c" {O} stroke-width="2"/>'
                                f'<path d="M0,-120 Q10,-104 5,-94 Q0,-90 -5,-94 Q-10,-104 0,-120 Z" fill="#f6c242" stroke="#e07b2c" stroke-width="2"/><circle cx="0" cy="-104" r="40" fill="#ffe7a8" opacity=".25"/></g>' for cx in (-60, 60))
                      + f'<g transform="translate(250,-34)"><ellipse rx="110" ry="40" fill="#d99a4e" {O} stroke-width="4"/>' + "".join(f'<path d="M{k*40-50},-30 q20,30 40,0" fill="none" stroke="#a8682e" stroke-width="4"/>' for k in range(3)) + '</g>'
                      f'<g transform="translate(-260,-26)"><path d="M-30,0 L-24,-70 L24,-70 L30,0 Z" fill="#c9a03c" {O} stroke-width="3"/><rect x="-6" y="-40" width="12" height="40" fill="#7a2a3a"/></g>')


def eagle_standard(x, y, s=1.0):
    return g(x, y, s, f'<rect x="-6" y="-420" width="12" height="420" fill="#7a5233" {O} stroke-width="3"/>'
                      f'<path d="M-60,-460 Q-30,-500 0,-470 Q30,-500 60,-460 Q30,-468 0,-440 Q-30,-468 -60,-460 Z" fill="#e3b341" {O} stroke-width="4"/>'
                      f'<rect x="-50" y="-420" width="100" height="70" fill="#b8322a" {O} stroke-width="4"/><text x="0" y="-375" text-anchor="middle" font-family="Georgia" font-weight="700" font-size="26" fill="#e3b341">SPQR</text>')


def shield(x, y, s=1.0, col="#b8322a"):
    return g(x, y, s, f'<rect x="-50" y="-130" width="100" height="140" rx="10" fill="{col}" {O} stroke-width="4"/><circle cx="0" cy="-60" r="14" fill="#e3b341" {O} stroke-width="3"/><path d="M-36,-60 L36,-60" stroke="#e3b341" stroke-width="5"/>')


def city_wall_ancient(x0, x1, y, h=220, col="#c9a46c", gate=None):
    out = f'<rect x="{x0}" y="{y-h}" width="{x1-x0}" height="{h}" fill="{col}" {O} stroke-width="5"/>'
    out += "".join(f'<rect x="{xx}" y="{y-h-30}" width="34" height="32" fill="{col}" {O} stroke-width="4"/>' for xx in range(int(x0), int(x1), 58))
    out += "".join(f'<line x1="{x0}" y1="{yy}" x2="{x1}" y2="{yy}" stroke="#a88050" stroke-width="2"/>' for yy in range(int(y - h + 30), int(y), 30))
    if gate:
        out += f'<rect x="{gate-90}" y="{y-h-60}" width="180" height="{h+60}" fill="#c09a62" {O} stroke-width="5"/><path d="M{gate-50},{y} L{gate-50},{y-110} Q{gate},{y-170} {gate+50},{y-110} L{gate+50},{y} Z" fill="#3a2a1e"/>'
    return out


def mud_houses(x0, x1, y, seed=1, rows=2):
    rng = random.Random(seed)
    out = ""
    for r in range(rows):
        x = x0
        while x < x1:
            w = rng.uniform(70, 110)
            yy = y - r * 60
            out += (f'<rect x="{x:.0f}" y="{yy-64:.0f}" width="{w:.0f}" height="64" fill="{rng.choice(["#d9b98a", "#cfae7c", "#e2c597"])}" {O} stroke-width="3"/>'
                    f'<rect x="{x + w/2 - 8:.0f}" y="{yy-34:.0f}" width="16" height="34" fill="#4a3424"/><rect x="{x-4:.0f}" y="{yy-70:.0f}" width="{w+8:.0f}" height="8" fill="#8a6a44"/>')
            x += w + rng.uniform(-4, 10)
    return out


def ruins(x, y, s=1.0, seed=2):
    rng = random.Random(seed)
    cols = "".join(f'<rect x="{-300 + i*120}" y="{-rng.uniform(60, 260):.0f}" width="44" height="300" fill="#d6c4a0" {O} stroke-width="4"/>' for i in range(6))
    blocks = "".join(f'<rect x="{rng.uniform(-350,330):.0f}" y="{-rng.uniform(10,40):.0f}" width="{rng.uniform(40,90):.0f}" height="{rng.uniform(26,44):.0f}" fill="#c9b48a" {O} stroke-width="3" transform="rotate({rng.uniform(-25,25):.0f})"/>' for _ in range(14))
    return g(x, y, s, f'<clipPath id="rc{seed}"><rect x="-400" y="-400" width="800" height="400"/></clipPath><g clip-path="url(#rc{seed})">{cols}</g>{blocks}')
