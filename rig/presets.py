"""Character presets (kwargs for chars_il.person)."""
from chars_il import BUNDLE, SUITCASE, KEY, LYRE, PAPER, flag_prop

STAFF = '<g transform="translate(0,108)"><path d="M0,-170 L0,120" stroke="#7a5233" stroke-width="10" stroke-linecap="round"/><path d="M0,-170 Q-30,-200 -10,-220" fill="none" stroke="#7a5233" stroke-width="10" stroke-linecap="round"/></g>'
SPEAR = '<g transform="translate(0,108)"><path d="M0,-260 L0,120" stroke="#7a5233" stroke-width="9"/><path d="M-12,-260 L0,-310 L12,-260 Z" fill="#cfd5d8" stroke="#2b2622" stroke-width="3"/></g>'
SWORD = '<g transform="translate(0,108) rotate(-150)"><path d="M-5,0 L5,0 L4,-130 L0,-146 L-4,-130 Z" fill="#dfe4e6" stroke="#2b2622" stroke-width="3"/><rect x="-20" y="-6" width="40" height="10" fill="#c9a03c" stroke="#2b2622" stroke-width="2"/></g>'
TABLETS = ('<g transform="translate(0,96)"><path d="M-70,-90 Q-70,-130 -36,-130 Q-2,-130 -2,-90 L-2,20 L-70,20 Z M2,-90 Q2,-130 36,-130 Q70,-130 70,-90 L70,20 L2,20 Z" fill="#cfc6b0" stroke="#2b2622" stroke-width="4"/>'
           + "".join(f'<line x1="{x0}" y1="{y}" x2="{x0+46}" y2="{y}" stroke="#7c766c" stroke-width="3"/>' for x0 in (-60, 12) for y in range(-90, 10, 18)) + '</g>')
PHONE = '<g transform="translate(0,104)"><rect x="-18" y="-34" width="36" height="62" rx="6" fill="#1c1c22" stroke="#2b2622" stroke-width="3"/><rect x="-13" y="-28" width="26" height="48" fill="#5d84a0"/></g>'
SIGN = lambda txt: f'<g transform="translate(0,108)"><rect x="-6" y="-220" width="12" height="230" fill="#7a5233"/><rect x="-110" y="-300" width="220" height="100" fill="#fbf6ea" stroke="#2b2622" stroke-width="4"/><text x="0" y="-236" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="34" fill="#2b2622">{txt}</text></g>'

ROMAN = dict(coat="#b8322a", skin="b", hw="roman", mood="angry", mouth="flat", legs=True, pants="#8a5a35", belt="#5a3a22")
GREEK = dict(coat="#2f4f8f", skin="b", hw="greek", mood="angry", mouth="flat", belt="#c9a03c")
ASSYR = dict(coat="#7a5a2a", skin="c", hw="assyria", beard_style="curly", hair_col="#2b1d14", mood="angry", belt="#c9a03c")
BABYL = dict(coat="#3a5a8a", skin="c", hw="babylon", beard_style="curly", hair_col="#2b1d14", mood="angry", belt="#c9a03c")
PERSIAN = dict(coat="#8a3a5a", skin="b", hw="persia", beard_style="curly", hair_col="#2b1d14", belt="#c9a03c")
EGYPT = dict(coat="#efe6d0", skin="c", hw="nemes")
ISRAELITE = dict(coat="#a88a5a", skin="c", robe=True, hw="scarf", hw_col="#e9dcc0", beard_style="short", hair_col="#3a2a1e")
ISRAELITE_W = dict(coat="#6a7a9a", skin="c", robe=True, hw="scarf", hw_col="#c9b48a", mouth="flat")
KING = dict(coat="#6a3a8a", skin="b", robe=True, hw="crown", beard_style="full", hair_col="#5a3a22", mouth="smile", sash="#c9a03c")
OTTOMAN = dict(coat="#2f5a3c", skin="b", hw="ottoman", beard_style="mustache", hair_col="#2b1d14", sash="#b8322a")
BRIT = dict(coat="#8a7d52", skin="a", hw="british", beard_style="mustache", hair_col="#6b4a2a", belt="#5e5434")
BRIT_OFFICIAL = dict(coat="#2a2f3a", skin="a", hair_style="side", hair_col="#8a7a6a", collar="#fff", tie="#7a2a2a", beard_style="mustache")
ARAB_M = dict(coat="#6b5a48", skin="c", hw="keffiyeh", beard_style="short", hair_col="#2b1d14")
ARAB_W = dict(coat="#4a6a8a", skin="c", hw="scarf", hw_col="#2b2b44", dress="#5a4a6a")
JEW_M = dict(coat="#3e4a5e", skin="a", hw="hat", beard_style="full", hair_col="#3b2a20")
JEW_KIPPAH = dict(coat="#6a8a5a", skin="b", hw="kippah", hair_style="short")
PIONEER = dict(coat="#e9e3d2", skin="a", hw="flatcap", hw_col="#8a7a5a", pants="#4a5a7a")
PIONEER_W = dict(coat="#c0584a", skin="b", hair_style="curly", hair_col="#5a3a22", dress="#c0584a")
SOLDIER_IL = dict(coat="#6b7048", skin="b", hw="helmet", hw_col="#5e6440", hair_style="short", hair_col="#2b1d14", belt="#3a3a2a", pants="#5a5e3c")
SOLDIER_EG = dict(coat="#b8a070", skin="c", hw="helmet", hw_col="#a89068", hair_style="short", hair_col="#1b1410", belt="#5a4a2a", pants="#9a8458")
SOLDIER_SY = dict(coat="#6a6a52", skin="b", hw="beret", hw_col="#4a5a3a", hair_style="short", hair_col="#1b1410", belt="#3a3a2a", pants="#55553f")
SUIT = dict(coat="#2a2f3a", skin="a", hair_style="side", hair_col="#6b5040", collar="#fff", tie="#1f4fa0")
DIPLOMAT = dict(coat="#3a3f4a", skin="b", hair_style="side", hair_col="#a0a0a0", collar="#fff", tie="#7a2a2a")
CIV_M = dict(coat="#5a7a8a", skin="c", hair_style="short", hair_col="#2b1d14")
CIV_W = dict(coat="#a8584a", skin="c", hw="scarf", hw_col="#e9dcc0", dress="#6a5a7a")
CIV_IL_M = dict(coat="#7a8fb0", skin="a", hair_style="side", hair_col="#6b5040")
CIV_IL_W = dict(coat="#c08a5a", skin="a", hair_style="curly", hair_col="#8a5a35", dress="#3a4a6a")
KID = dict(coat="#e3b341", skin="b", hair_style="curly", hair_col="#2b1d14")

# real people (caricature, neutral)
BEN_GURION = dict(coat="#e9e3d2", skin="a", hair_style="grey", hair_col="#f4f4f0", collar="#fff", mouth="flat", mood="calm")
RABIN = dict(coat="#45474e", skin="a", hair_style="side", hair_col="#9c978e", collar="#fff", tie="#2a3a5a", mouth="flat")
ARAFAT = dict(coat="#6b7048", skin="c", hw="keffiyeh", beard_style="short", hair_col="#6a6a6a", mouth="smirk")
SADAT = dict(coat="#2a2f3a", skin="d", hair_style="short", hair_col="#3a3a3a", beard_style="mustache", collar="#fff", tie="#3a3a3a")
BEGIN = dict(coat="#3a3f4a", skin="a", hair_style="grey", hair_col="#d0ccc0", collar="#fff", tie="#3a3a3a")
CARTER = dict(coat="#5a6a7a", skin="a", hair_style="side", hair_col="#c9b89a", collar="#fff", tie="#7a2a2a", mouth="smile")
CLINTON = dict(coat="#24304c", skin="a", hair_style="short", hair_col="#ddd6c8", collar="#fff", tie="#c9a03c", mouth="smile")
HUSSEIN = dict(coat="#2a2f3a", skin="b", hair_style="short", hair_col="#6a6a6a", beard_style="short", collar="#fff", tie="#3a3a3a")
HERZL = dict(coat="#2a2a30", skin="a", hair_style="side", hair_col="#2b1d14", beard_style="full", beard_col="#2b1d14", collar="#fff", tie="#2a2a30")
ALEXANDER = dict(coat="#8a3a5a", skin="a", hair_style="curly", hair_col="#a8783a", mouth="smirk", sash="#c9a03c", cuff="#c9a03c")
BALFOUR = dict(coat="#2a2a30", skin="a", hair_style="side", hair_col="#d6d0c4", beard_style="mustache", beard_col="#d6d0c4", collar="#fff", tie="#2a2a30")

# closing dialogue cast (v2)
HOST = dict(coat="#2f3a52", skin="b", hair_style="side", hair_col="#4a3426", collar="#e8e2d4", mouth="smirk")
SIDEKICK = dict(coat="#a8623a", skin="a", hw="beanie", hw_col="#6f747a", hair_style="short", hair_col="#6b4a2a", mood="wide", mouth="o", sweat=True, pants="#3a4250")
VET = dict(coat="#5f6448", skin="c", hw="cap", hw_col="#4f5440", beard_style="mustache", hair_col="#9a948a", beard_col="#b8b2a6", mood="angry", mouth="flat", belt="#3a3628", pants="#4a4838")
