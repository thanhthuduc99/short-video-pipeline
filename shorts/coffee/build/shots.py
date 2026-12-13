"""The Entire History of Coffee, 45 s vertical short. World coords are the rig's 1920x1080; each shot is cropped by vb.
Default crop (580,-200,760): world x 580..1340, y -200..1151. Vertical px = (world - x0) * 1080 / w.
Text layout (vertical px): tag top 250, headline 330-560, notes 1440-1560 (clear of platform UI at top and bottom)."""
import comp as C
import comp_r4c  # noqa: F401  registers hw="turban"
from tpl import T, P
from sets import Persp, blur, haze, sky, glow, landscape, compose, room, street, put, stand, rays
from presets import STAFF
import art as A

TAG = "top:250px;left:60px;font-size:36px"
SUB = "-webkit-text-stroke:5px #2b2622;text-shadow:0 5px 0 #2b2622"  # thick outline: the rig's 2 px one gets lost on light backgrounds
NOTE_Y = 580


import json as _json, os as _os, re as _re
_TL = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "vo", "timeline.json")))


def _hits(sid, word):
    return [w for w in _TL["lines"][sid]["words"] if _re.sub(r"\W", "", w[0].lower()) == word]


def at(sid, word, n=1, lead=0.06):
    """Shot-local time when the voice says `word` (nth match, whisper spelling), minus a small lead."""
    L = _TL["lines"][sid]
    return round(L["start"] - L["cut"] + _hits(sid, word)[n - 1][1] - lead, 2)


def end_of(sid, word, n=1):
    L = _TL["lines"][sid]
    return round(L["start"] - L["cut"] + _hits(sid, word)[n - 1][2], 2)


import chibi as _chibi  # noqa: E402
_chibi.MOUTHS2["talk"] = (f'<path d="M-13,40 Q0,37 13,40 Q11,58 0,58 Q-11,58 -13,40 Z" fill="#7a2a24" stroke="{_chibi.CINK}" stroke-width="2.6"/>'
                          '<path d="M-10,41 Q0,39 10,41 L9.5,44 Q0,43 -9.5,44 Z" fill="#fff"/><ellipse cx="0" cy="53" rx="5.5" ry="3.2" fill="#d46a5a"/>')
_MOUTH = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "vo", "mouth.json")))

# who mouths the narration in each shot (s10 has no people)
SPEAKER = {"s01": "h", "s02": "k", "s03": "k", "s04": "m1", "s05": "o1", "s06": "off", "s07": "l1", "s08": "mc", "s09": "pa",
           "s11": "in", "s12": "b", "s13": "w"}


def lip_js(sid, pid, dur):
    """Mouth opening follows the voice loudness frame by frame (closed = thin line)."""
    fps, op = _MOUTH["fps"], _MOUTH["open"]
    cut, sel, out, last = _TL["lines"][sid]["cut"], f"#{sid}-{pid}-mouth", [], None
    for f in range(int(round(cut * fps)), min(len(op), int(round((cut + dur) * fps)))):
        v = round(0.14 + 0.96 * op[f], 2)
        if last is None or abs(v - last) >= 0.06:
            out.append(f"tl.set('{sel}',{{scaleY:{v},transformOrigin:'50% 0%'}},{f / fps - cut:.3f});")
            last = v
    return "".join(out)


def tag(text, t=0.1):
    return T("tag", text, t, style=TAG)


def note(text, t, y=NOTE_Y, x=None, size=None, color="#2b2622", rot=-6):
    size = min(size or 112, 930 / (len(text) * 0.37))
    return T("stamp", text, t, x=x if x is not None else max(40, 540 - len(text) * size * 0.6 * 0.33), y=y, size=size, color=color, rot=rot)


def plate(text, t, y=420, size=50, bg="#fbf6ea", color="#2b2622"):
    return T("plate", text, t, x=540, y=y, size=size, bg=bg, color=color)


def hop_js(gid, t0, dur, h=60, per=0.5):
    n = max(1, int((dur - t0) / per))
    return f"tl.fromTo('#{gid}',{{y:0}},{{y:-{h},duration:{per / 2},ease:'power1.out',yoyo:true,repeat:{n * 2 - 1}}},{t0});"


def pop_js(cls, t0, step=0.06):
    return f"gsap.utils.toArray('.{cls}').forEach((e,i)=>{{tl.fromTo(e,{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.25,ease:'back.out(2.4)',transformOrigin:'50% 50%'}},{t0}+i*{step});}});"


KALDI = dict(coat="#ece4d0", skin="d", robe=True, hair_style="curly", hair_col="#1f1610", sash="#b8322a")
SUFI = dict(coat="#e6dcc6", skin="c", robe=True, hw="turban", hw_col="#f2efe6", beard_style="full", hair_col="#2b1d14", mouth="flat")
SUFI2 = dict(coat="#7a6a52", skin="c", robe=True, hw="turban", hw_col="#e3d6b8", beard_style="short", hair_col="#2b1d14")
OTT1 = dict(coat="#2f5a3c", skin="b", robe=True, hw="ottoman", beard_style="full", hair_col="#2b1d14", sash="#b8322a", mouth="smile")
OTT2 = dict(coat="#7a3a2a", skin="c", robe=True, hw="ottoman", hw_col="#f2ead8", beard_style="mustache", hair_col="#2b1d14", sash="#c9a03c")
OTT3 = dict(coat="#3a4a6a", skin="b", robe=True, hw="turban", hw_col="#efe6d0", beard_style="short", hair_col="#3a2a1e")
MECCA_OFF = dict(coat="#5a3a5a", skin="c", robe=True, hw="turban", hw_col="#f2efe6", beard_style="full", hair_col="#2b1d14", sash="#c9a03c", mood="angry", mouth="shout")
LON1 = dict(coat="#2e2a2a", skin="a", hair_style="curly", hair_col="#5a3a22", beard_style="mustache", collar="#f4f0e6", pants="#2e2a2a", mouth="shout")
LON2 = dict(coat="#5a4a3a", skin="a", hair_style="curly", hair_col="#a8783a", collar="#f4f0e6", pants="#3a3028", mood="angry", mouth="flat")
LON3 = dict(coat="#3a4a3a", skin="a", hair_style="side", hair_col="#2b1d14", beard_style="short", collar="#f4f0e6", pants="#2e2a28", mouth="smile")
MERCHANT = dict(coat="#4a2e2a", skin="a", hair_style="curly", hair_col="#d8d0c0", collar="#f4f0e6", cuff="#f4f0e6", pants="#3a2a24", mouth="smirk")
PALHETA = dict(coat="#2f3f6e", skin="b", hair_style="side", hair_col="#2b1d14", beard_style="mustache", sash="#b8322a", cuff="#c9a03c", pants="#e8e0cc", mouth="smile")
LADY = dict(coat="#c8a06a", skin="a", hair_style="curly", hair_col="#6b4a2a", dress="#a8584a", mouth="smile")
INVENTOR = dict(coat="#5a4a3a", skin="a", hair_style="side", hair_col="#2b1d14", beard_style="mustache", collar="#f4f0e6", tie="#7a2a2a", pants="#3a3430", mouth="smile")
MOD1 = dict(coat="#c0584a", skin="b", hair_style="curly", hair_col="#2b1d14", pants="#3a4a6a")
MOD2 = dict(coat="#4a7a8a", skin="a", hw="beanie", hw_col="#d8a040", hair_style="short", hair_col="#6b4a2a", pants="#2e3440")
MOD3 = dict(coat="#e3b341", skin="d", hair_style="short", hair_col="#1b1410", pants="#3a3a44")
HOST = dict(coat="#2f3a52", skin="b", hair_style="side", hair_col="#4a3426", collar="#e8e2d4", mouth="smile")
WORKER = dict(coat="#6a7a9a", skin="b", hair_style="side", hair_col="#3b2a20", collar="#f4f0e6", mouth="flat", sweat=True)

DAY = lambda pid: sky(pid, "#7aa8cc", "#d2e4ec", "#f2ecdc", sun=(1500, 160, 40))
WARM = lambda pid: sky(pid, "#6a5a6a", "#c08a64", "#eab98a", sun=(1250, 300, 50), glow="#ffc88a", cloud_col="#c8a08a")
NIGHT = lambda pid: sky(pid, "#0f1730", "#2a3460", "#4a4a6e", sun=(1180, 80, 34), glow="#c8d4ff", cloud_col="#3a4466", stars=140)


# ------------------------------------------------------------------ s01 hook
def s01(d):
    bg = C.paper("s01p", col="#e8dcc0")
    beans = "".join(f'<g class="s01-bn">{A.bean(x, y, 1.3, r)}</g>' for x, y, r in
                    ((630, -60, 20), (1300, -40, -30), (700, 980, 50), (1240, 1000, -10), (610, 560, 80), (1310, 600, -60), (612, 420, 10), (1310, 420, 40)))
    ppl = [P("h", 960, 880, 1.4, anim=(("idle", 4, .6), ("blink", [1.6])), arms=(14, -38), prop_r=A.cup_prop(-38, "mug"), **HOST)]
    st = A.steam("s01-st", 1062, 690, 1.0)
    return dict(id="s01", raw_bg=True, cam="push", grade="paper", layers=[bg, beans, "{PEOPLE}", st], people=ppl, vb=(580, -170, 760),
                js=pop_js("s01-bn", 0.1) + A.steam_js("s01-st", d),
                texts=[T("type", "THE ENTIRE HISTORY OF", at("s01", "the"), y=300, size=62, d=round(end_of("s01", "of") - at("s01", "the"), 2), color="#fbf6ea", style="letter-spacing:4px;-webkit-text-stroke:3px #2b2622;paint-order:stroke fill;text-shadow:0 5px 0 #2b2622"),
                       T("big", "COFFEE", at("s01", "coffee"), y=380, size=210),
                       note("IN 45 SECONDS", at("s01", "45"), y=640)])


# ------------------------------------------------------------------ s02 Ethiopia, Kaldi and the goats
def eth_bg(pid, vy=560):
    Pp = Persp(960, vy, 520)
    L = landscape(pid, Pp, ground=("#a8b86a", "#7f9a4e"), far_hills="#8a9a7a", mid_hills="#93a868", road="#c8b080", road_w=120,
                  trees=(("olive", -700, 1.6, 1.1), ("olive", 820, 2.4, 1), ("cypress", -260, 5, 1)))
    return Pp, compose(pid, DAY(pid + "s"), L, far_sd=5, mid_sd=2.5, near_sd=1.5, haze_col="#e8eedc", hy=vy)


def s02(d):
    Pp, bg = eth_bg("s02")
    sh = A.shrub(700, 930, 1.1, 2) + A.shrub(1250, 900, 1.0, 5) + A.shrub(1080, 720, .6, 7)
    goats = A.goat(1150, 1010, .9, False, gid="s02-g1") + A.goat(800, 1060, .75, True, col="#e8dcc0", spot="#5a4030", gid="s02-g2")
    ppl = [put(Pp, "k", -40, .55, 1.45, anim=(("idle", 3, .5), ("blink", [2.4])), arms=(-20, 0), prop_l=STAFF, mood="wide", mouth="o", sweat=True, **KALDI)]
    return dict(id="s02", raw_bg=True, cam="push", grade="day", layers=[bg, sh, "{PEOPLE}", goats], people=ppl,
                js=hop_js("s02-g1", at("s02", "goat"), d, 70, .46) + hop_js("s02-g2", at("s02", "goat") + 0.2, d, 55, .4),
                texts=[tag("ETHIOPIA · AROUND 850 CE", at("s02", "ethiopia")), plate("THE LEGEND OF KALDI", at("s02", "herder"), y=430),
                       note("HIS GOATS WOULDN'T SLEEP", at("s02", "goats"))])


# ------------------------------------------------------------------ s03 Kaldi tastes the berries
def s03(d):
    Pp, bg = eth_bg("s03", vy=600)
    sh = A.shrub(760, 960, 1.6, 3) + A.shrub(1210, 1000, 1.5, 9)
    spark = "".join(f'<path class="s03-sp" d="M{x},{y} l0,-34 M{x - 17},{y - 17} l34,0" stroke="#fff6c8" stroke-width="7" stroke-linecap="round"/>' for x, y in ((830, 330), (1100, 300), (1150, 450), (790, 470)))
    ppl = [P("k", 960, 900, 1.55, anim=(("idle", 6, .3),), arms=(0, -70), prop_r=A.cherry_prop(-70), mood="wide", mouth="smile", **KALDI)]
    z = at("s03", "awake")
    return dict(id="s03", raw_bg=True, cam="push", grade="day", layers=[bg, sh, "{PEOPLE}", spark], people=ppl, vb=(600, -150, 720),
                js=pop_js("s03-sp", z, 0.04) + f"tl.to('.s03-sp',{{opacity:0.2,duration:0.12,yoyo:true,repeat:5}},{z + 0.3});"
                   f"tl.fromTo('#s03-shk',{{x:0,y:0}},{{keyframes:[{{x:-14,y:8}},{{x:12,y:-6}},{{x:-8,y:4}},{{x:5,y:-2}},{{x:0,y:0}}],duration:0.35,ease:'none',immediateRender:false}},{z});",
                texts=[note("SO HE TRIED THE BERRIES", at("s03", "so"), y=270), T("big", "WIDE AWAKE!", at("s03", "wide"), y=470, size=124, style="color:#f2c230")])


# ------------------------------------------------------------------ s04 Yemen, Sufi night prayers
def s04(d):
    Pp = Persp(960, 640, 460)
    wall = (f'<rect x="-400" y="300" width="2720" height="380" fill="#8a6a50"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="70" height="90" rx="30" fill="#ffd27a" opacity=".85"/>' for x, y in ((640, 400), (1210, 420), (900, 360)))
            + f'<path d="M-400,300 L2320,300" stroke="#5a4030" stroke-width="10"/>'
            + "".join(f'<path d="M{x},300 l30,-40 l30,40" fill="#8a6a50" stroke="#5a4030" stroke-width="5"/>' for x in range(-400, 2320, 60)))
    ground = f'<rect x="-400" y="680" width="2720" height="700" fill="#6a5240"/><ellipse cx="960" cy="900" rx="420" ry="90" fill="#ffcf7a" opacity=".16"/>'
    props = A.low_table(960, 960, 1.0) + A.cezve(900, 896, .9) + A.fincan(1010, 898, .9) + A.steam("s04-st", 900, 830, .8) + A.lantern(960, 300, 1.1, gid="s04-lan")
    ppl = [P("m1", 720, 880, 1.15, anim=(("idle", 3, .7), ("blink", [1.9])), arms=(0, -30), prop_r=A.cup_prop(-30), **SUFI),
           P("m2", 1210, 880, 1.15, anim=(("idle", 3, .65), ("talk", [(0.4, 1.4)])), arms=(30, 0), prop_l=A.cup_prop(30), **SUFI2)]
    return dict(id="s04", raw_bg=True, cam="push", grade="night", layers=[NIGHT("s04s"), wall, ground, glow(960, 600, 500, "#ffb860", .3), "{PEOPLE}", props], people=ppl,
                js=A.steam_js("s04-st", d) + "tl.fromTo('#s04-lan',{rotation:-3},{rotation:3,duration:1.2,yoyo:true,repeat:3,ease:'sine.inOut',svgOrigin:'960 0'},0);",
                texts=[tag("YEMEN · 1400s", at("s04", "1400s")), plate("SUFI MONKS", at("s04", "sufi"), y=430),
                       note("DRANK IT TO PRAY ALL NIGHT", at("s04", "drank"))])


# ------------------------------------------------------------------ s05 Istanbul coffeehouse
def s05(d):
    Pp = Persp(960, 460, 640)
    rm = room("s05r", Pp, wall="#c99a62", floor="#7a4a2e", ceiling="#5a3420", W=1100, H=1200, depth=2.0, wainscot="#8a3a2a", planks=False, furnish=False,
              lamps=((-400, 1000, 1.2), (400, 1000, 1.2)))
    arches = "".join(f'<path d="M{x - 90},640 L{x - 90},380 Q{x},270 {x + 90},380 L{x + 90},640 Z" fill="#e8c890" stroke="#6a3a22" stroke-width="6"/>'
                     f'<path d="M{x - 70},640 L{x - 70},390 Q{x},300 {x + 70},390 L{x + 70},640 Z" fill="#3a6a8a" opacity=".55"/>' for x in (640, 960, 1280))
    rug = Pp.quad([(-700, 1, .1), (700, 1, .1), (700, 1, 1.6), (-700, 1, 1.6)], "#a8302a") + Pp.quad([(-640, 2, .2), (640, 2, .2), (640, 2, 1.5), (-640, 2, 1.5)], "none", "#f2c230", 3)
    back = blur("s05b", rm + arches, 1.6) + rug + A.lantern(760, 0, 1.0) + A.lantern(1160, 30, .9)
    ppl = [P("o1", 700, 830, 1.0, anim=(("idle", 3, .6), ("talk", [(0.2, 1.2)])), arms=(0, -34), prop_r=A.cup_prop(-34), **OTT1),
           P("o2", 1240, 820, 1.0, anim=(("idle", 3, .55), ("blink", [2.0])), arms=(34, 0), prop_l=A.cup_prop(34), **OTT2),
           P("o3", 970, 760, .8, anim=(("idle", 2, .7), ("talk", [(1.4, 2.6)])), arms=(0, -20), prop_r=A.cup_prop(-20), **OTT3)]
    front = A.cushion(700, 900, 1.0) + A.cushion(1240, 890, 1.0, "#2f5a7a") + A.low_table(965, 990, 1.05) + A.cezve(930, 924, .85) + A.fincan(1010, 926, .8) + A.steam("s05-st", 930, 860, .7)
    return dict(id="s05", raw_bg=True, cam="push", grade="warm", layers=[back, "{PEOPLE}", front], people=ppl,
                js=A.steam_js("s05-st", d),
                texts=[tag("ISTANBUL · 1555", at("s05", "istanbul")), plate("THE FIRST COFFEEHOUSES", at("s05", "first"), y=430),
                       note("\"SCHOOLS OF THE WISE\"", at("s05", "schools"))])


# ------------------------------------------------------------------ s06 Mecca 1511, coffee banned
def s06(d):
    bg = C.paper("s06p", col="#e2cfa8") + glow(960, 500, 700, "#fff2d8", .4)
    cup = (f'<g transform="translate(1180,560)"><g id="s06-cup">{A.fincan(0, 60, 3.2)}'
           f'<g id="s06-ban"><circle cx="0" cy="-10" r="130" fill="none" stroke="#c23a30" stroke-width="18"/><path d="M-92,82 L92,-102" stroke="#c23a30" stroke-width="18" stroke-linecap="round"/></g></g></g>')
    b, l = at("s06", "ban"), at("s06", "last")
    ppl = [P("off", 790, 900, 1.25, anim=(("idle", 4, .4), ("talk", [(0.2, 1.6)])), arms=(0, -150), prop_r=A.scroll_prop(-150), **MECCA_OFF)]
    return dict(id="s06", raw_bg=True, cam="slam", grade="paper", layers=[bg, "{PEOPLE}", cup], people=ppl, vb=(560, -170, 780),
                js=(f"popSvg('#s06-cup',{b},0,0.3);"
                    f"tl.to('#s06-ban',{{y:520,rotation:40,opacity:0,duration:0.45,ease:'power2.in',transformOrigin:'50% 50%'}},{l});"
                    f"tl.fromTo('#s06-cup',{{scale:1}},{{scale:1.12,duration:0.18,yoyo:true,repeat:1,ease:'power1.out',transformOrigin:'50% 50%',immediateRender:false}},{l + 0.3});"),
                texts=[tag("MECCA · 1511", at("s06", "mecca")), note("COFFEE: BANNED", b, y=430, color="#c23a30", rot=-8),
                       T("sub", "(THE BAN DIDN'T LAST)", at("s06", "ban", 2), y=1640, size=60, style=SUB)])


# ------------------------------------------------------------------ s07 London 1652, penny universities
def s07(d):
    Pp = Persp(960, 440, 660)
    rm = room("s07r", Pp, wall="#8a6a4a", floor="#5a3a26", ceiling="#3a2a1e", W=1100, H=1200, depth=2.0, wainscot="#4a2e1e", furnish=False,
              windows=((0, 420, 0),), lamps=((-500, 1000, 1.2), (500, 1000, 1.2)))
    back = blur("s07b", rm, 1.8)
    ppl = [P("l1", 690, 820, 1.0, anim=(("idle", 4, .4), ("talk", [(0.1, 1.0), (2.0, 3.0)])), arms=(-120, 0), **LON1),
           P("l2", 1240, 820, 1.0, anim=(("idle", 3, .5), ("blink", [1.1])), arms=(0, -40), prop_r=A.paper_prop(-40), **LON2),
           P("l3", 965, 740, .8, anim=(("idle", 2, .6), ("talk", [(1.1, 1.9)])), arms=(30, 0), prop_l=A.cup_prop(30), **LON3)]
    table = (f'<rect x="560" y="900" width="800" height="30" fill="#6a4228" stroke="#2b2622" stroke-width="4"/><rect x="580" y="930" width="760" height="200" fill="#5a3620" stroke="#2b2622" stroke-width="4"/>'
             + A.fincan(700, 902, .8) + A.fincan(1180, 902, .8) + A.steam("s07-st", 700, 858, .6)
             + "".join(f'<g transform="translate({x},898) rotate({r})"><rect x="-60" y="-14" width="120" height="14" fill="#f4ecd8" stroke="#2b2622" stroke-width="2.4"/></g>' for x, r in ((900, -4), (1010, 6))))
    return dict(id="s07", raw_bg=True, cam="push", grade="warm", layers=[back, "{PEOPLE}", table], people=ppl,
                js=A.steam_js("s07-st", d),
                texts=[tag("LONDON · 1652", at("s07", "london")), plate("\"PENNY UNIVERSITIES\"", at("s07", "penny"), y=430),
                       note("1 PENNY = COFFEE + NEWS + DEBATE", at("s07", "coffee"))])


# ------------------------------------------------------------------ s08 Lloyd's coffee house, 1688
def s08(d):
    sea = (f'<rect x="-400" y="560" width="2720" height="800" fill="#4a6a7e"/>'
           + "".join(f'<path d="M{x},{y} q20,-8 40,0 t40,0" fill="none" stroke="#a8c4d0" stroke-width="3" opacity=".6"/>' for x in range(560, 1400, 130) for y in (620, 700, 780)))
    ship = A.sail_ship(1240, 600, .5, gid="s08-sh")
    dock = f'<rect x="-400" y="860" width="2720" height="500" fill="#7a5a3a"/>' + "".join(f'<path d="M{x},860 L{x},1360" stroke="#5a3a22" stroke-width="4"/>' for x in range(500, 1500, 90))
    house = (f'<g transform="translate(700,860)"><rect x="-200" y="-470" width="300" height="470" fill="#c8b08a" stroke="#2b2622" stroke-width="5"/>'
             f'<path d="M-220,-470 L-50,-590 L120,-470 Z" fill="#6a3a2a" stroke="#2b2622" stroke-width="5"/>'
             f'<rect x="-150" y="-380" width="80" height="100" fill="#ffd27a" stroke="#2b2622" stroke-width="4"/><rect x="-20" y="-380" width="80" height="100" fill="#ffd27a" stroke="#2b2622" stroke-width="4"/>'
             f'<rect x="-210" y="-250" width="320" height="56" fill="#2b2622"/><text x="-50" y="-212" text-anchor="middle" font-family="EB Garamond, serif" font-weight="700" font-size="34" fill="#f2c230">LLOYD\'S</text>'
             f'<rect x="-90" y="-150" width="80" height="150" fill="#5a3a22" stroke="#2b2622" stroke-width="4"/></g>')
    ppl = [P("mc", 960, 880, 1.15, anim=(("idle", 3, .55), ("talk", [(0.5, 1.6)])), arms=(30, -40), prop_l=A.cup_prop(30), prop_r=A.paper_prop(-40), **MERCHANT)]
    return dict(id="s08", raw_bg=True, cam="push", grade="warm", layers=[WARM("s08s"), sea, ship, dock, house, "{PEOPLE}"], people=ppl,
                js="tl.fromTo('#s08-sh',{x:-30,y:0},{x:30,y:6,duration:" + str(d) + ",ease:'sine.inOut'},0);",
                texts=[tag("LONDON · 1688"), plate("LLOYD'S COFFEE HOUSE", at("s08", "lloyds"), y=430),
                       note("SHIP INSURANCE STARTED HERE", at("s08", "insuring"))])


# ------------------------------------------------------------------ s09 1727, seeds in a bouquet (legend)
def s09(d):
    Pp = Persp(960, 560, 520)
    L = landscape("s09", Pp, ground=("#8ab060", "#6a9448"), far_hills="#7a9a7a", mid_hills="#86a862", road="#d8c08a", road_w=140,
                  trees=(("palm", -640, 1.3, 1.2), ("palm", 700, 1.8, 1.1), ("palm", -300, 4, 1), ("palm", 1200, 3, 1)))
    bg = compose("s09", DAY("s09s"), L, far_sd=5, mid_sd=2.5, near_sd=1.5, haze_col="#e8f2dc", hy=560)
    ppl = [P("pa", 760, 880, 1.15, anim=(("idle", 3, .5), ("blink", [2.2])), arms=(0, -50), **PALHETA),
           P("la", 1160, 880, 1.1, anim=(("idle", 3, .55),), arms=(50, 0), prop_l=A.bouquet_prop(50), **LADY)]
    glint = "".join(f'<g class="s09-gl">{A.bean(x, y, .55, r)}</g>' for x, y, r in ((1000, 760, 20), (1026, 742, -30), (1012, 790, 60)))
    return dict(id="s09", raw_bg=True, cam="push", grade="day", layers=[bg, "{PEOPLE}", glint], people=ppl,
                js=pop_js("s09-gl", at("s09", "seeds"), 0.1),
                texts=[tag("FRENCH GUIANA · 1727"), plate("LEGEND SAYS...", at("s09", "legend"), y=430),
                       note("SEEDS HIDDEN IN A BOUQUET", at("s09", "hidden"))])


# ------------------------------------------------------------------ s10 Brazil today
def s10(d):
    Pp = Persp(960, 470, 560)
    rows = ""
    for z in (6, 4.4, 3.2, 2.3, 1.6, 1.05, .6):
        for X in range(-2400, 2401, 300):
            x, y = Pp.p(X + (z * 97) % 150, 0, z)
            rows += A.shrub(round(x), round(y), round(Pp.scale(z) * 1.25, 3), seed=int(X + z * 10))
    ground = f'<rect x="-400" y="{Pp.vy}" width="2720" height="1200" fill="#8a5a3a"/>'
    hills = f'<path d="M-400,{Pp.vy + 10} Q300,{Pp.vy - 120} 900,{Pp.vy - 40} Q1500,{Pp.vy - 140} 2320,{Pp.vy} L2320,{Pp.vy + 40} L-400,{Pp.vy + 40} Z" fill="#6a8a5a"/>'
    sacks = A.sack(700, 1080, 1.1, "BRASIL") + A.sack(1240, 1090, 1.0) + A.sack(980, 1120, 1.2)
    return dict(id="s10", raw_bg=True, cam="pull", grade="day", layers=[DAY("s10s"), blur("s10h", hills, 4), ground, rows, sacks], vb=(580, -230, 760),
                texts=[tag("BRAZIL · TODAY", at("s10", "today")), T("big", "1 IN 3", at("s10", "one"), y=340, size=200),
                       plate("COFFEE BEANS ON EARTH", at("s10", "coffee"), y=640, size=52)])


# ------------------------------------------------------------------ s11 Turin 1884, espresso machine
def s11(d):
    Pp = Persp(960, 440, 660)
    rm = room("s11r", Pp, wall="#9a8a6a", floor="#5a4a3a", ceiling="#3a3028", W=1100, H=1200, depth=2.0, wainscot="#5a4a3a", furnish=False,
              windows=((-300, 420, 0),), lamps=((300, 1000, 1.2),))
    bench = f'<rect x="560" y="900" width="800" height="26" fill="#6a4228" stroke="#2b2622" stroke-width="4"/><rect x="580" y="926" width="760" height="220" fill="#4a3020" stroke="#2b2622" stroke-width="4"/>'
    mach = A.espresso(1160, 900, .9, gid="s11-m")
    puffs = "".join(f'<circle class="s11-pf" cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".8"/>' for x, y, r in ((1200, 400, 40), (1240, 340, 50), (1170, 300, 34), (1260, 260, 44)))
    ppl = [P("in", 760, 860, 1.15, anim=(("idle", 3, .5), ("blink", [2.3])), arms=(0, -60), prop_r=A.cup_prop(-60, "fincan"), **INVENTOR)]
    return dict(id="s11", raw_bg=True, cam="push", grade="warm", layers=[blur("s11b", rm, 1.8), bench, "{PEOPLE}", mach, puffs], people=ppl,
                js=("gsap.utils.toArray('.s11-pf').forEach((e,i)=>{tl.fromTo(e,{scale:0.2,y:60,opacity:0},{scale:1.2,y:-40,opacity:.85,duration:0.6,repeat:3,repeatDelay:0.2,ease:'power1.out',transformOrigin:'50% 50%'}," + str(at('s11', 'espresso')) + "+i*0.12);});"
                    "tl.fromTo('#s11-m',{x:0},{keyframes:[{x:-4},{x:4},{x:-3},{x:2},{x:0}],duration:0.3,repeat:2,ease:'none',immediateRender:false}," + str(at('s11', 'espresso')) + ");"),
                texts=[tag("TURIN · 1884", at("s11", "1884")), plate("FIRST ESPRESSO MACHINE", at("s11", "first"), y=430, size=46)])


# ------------------------------------------------------------------ s12 today, billions of cups
def s12(d):
    Pp = Persp(960, 520, 560)
    L = street("s12", Pp, "tlv", lit=.2, seed=5, X=760, depth=9, balcony=True)
    bg = compose("s12", DAY("s12s"), L, far_sd=5, mid_sd=1.6, hy=520)
    ppl = [put(Pp, "a", -230, .35, 1.5, anim=(("walk", 40, .5),), arms=(0, -40), prop_r=A.cup_prop(-40, "togo"), **MOD1),
           put(Pp, "b", 200, .5, 1.5, anim=(("idle", 3, .5),), arms=(40, -40), prop_l=A.cup_prop(40, "togo"), **MOD2),
           put(Pp, "c", -20, 1.4, 1.5, anim=(("walk", -30, .55),), arms=(0, -30), prop_r=A.cup_prop(-30, "togo"), **MOD3)]
    num = ('<div id="s12-num" style="position:absolute;left:0;right:0;top:340px;text-align:center;font-weight:800;font-size:132px;line-height:1;color:#fff;'
           '-webkit-text-stroke:4px #2b2622;paint-order:stroke fill;text-shadow:0 7px 0 #2b2622">0</div>')
    return dict(id="s12", raw_bg=True, cam="push", grade="day", layers=[bg, "{PEOPLE}"], people=ppl, overlay_html=num,
                js=f"countFT('#s12-num',{at('s12', 'drink')},{round(end_of('s12', 'billion') - at('s12', 'drink'), 2)},0,2000000000,'power2.out',v=>Math.round(v).toLocaleString('en-US')+'+');",
                texts=[tag("TODAY", at("s12", "now")), T("sub", "CUPS OF COFFEE A DAY", at("s12", "cups"), y=500, size=54, style=SUB)])


# ------------------------------------------------------------------ s13 ending: thank the goats
def s13(d):
    Pp = Persp(960, 440, 660)
    rm = room("s13r", Pp, wall="#c8c0a8", floor="#7a6a58", ceiling="#e8e2d4", W=1100, H=1200, depth=2.0, wainscot=None, planks=False, beams=False, furnish=False)
    win = A.window_goat(1180, 520, 1.3)
    goat = f'<g transform="translate(0,0)"><g id="s13-gt">{A.goat(1200, 640, 1.0, True)}</g></g>'
    wclip = '<defs><clipPath id="s13-wc"><rect x="1024" y="312" width="312" height="260"/></clipPath></defs>'
    desk = f'<rect x="540" y="880" width="840" height="26" fill="#a8804a" stroke="#2b2622" stroke-width="4"/><rect x="560" y="906" width="800" height="240" fill="#8a6a3a" stroke="#2b2622" stroke-width="4"/>'
    laptop = '<g transform="translate(1060,880)"><path d="M-110,0 L110,0 L96,-150 L-96,-150 Z" fill="#c8ccd0" stroke="#2b2622" stroke-width="4"/><rect x="-130" y="-8" width="260" height="10" fill="#9aa0a6" stroke="#2b2622" stroke-width="3"/></g>'
    ppl = [P("w", 780, 860, 1.15, anim=(("idle", 3, .6), ("blink", [0.8, 2.6])), arms=(0, -50), prop_r=A.cup_prop(-50, "mug"), **WORKER)]
    st = A.steam("s13-st", 862, 700, .9)
    return dict(id="s13", raw_bg=True, cam="push", grade="day",
                layers=[blur("s13b", rm, 1.2), win, wclip + f'<g clip-path="url(#s13-wc)">{goat}</g>', A.window_goat(1180, 520, 1.3).replace('fill="#bfe0ee"', 'fill="none"'), desk, laptop, "{PEOPLE}", st], people=ppl,
                js=A.steam_js("s13-st", d) + f"tl.fromTo('#s13-gt',{{y:260}},{{y:0,duration:0.45,ease:'back.out(1.8)'}},{at('s13', 'goat')});",
                texts=[T("sub", "SO NEXT TIME YOU SIP ONE...", at("s13", "so"), y=330, size=54, style=SUB),
                       note("THANK A GOAT", at("s13", "thank"), y=450, size=130, color="#b8322a")])


SHOTS = [(_TL["lines"][f.__name__]["shot_dur"], f) for f in (s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13)]
