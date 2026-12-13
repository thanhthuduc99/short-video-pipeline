"""The Entire History of Tea, 10 s vertical test short. Same rig, crop and text system as coffee-short/build/shots.py."""
import json as _json, os as _os, random, re as _re
import comp as C
from tpl import T, P
from sets import Persp, sky, glow, landscape, compose, street, put
import art as A
import chibi as _chibi

TAG = "top:250px;left:60px;font-size:36px"
SUB = "-webkit-text-stroke:5px #2b2622;text-shadow:0 5px 0 #2b2622"
NOTE_Y = 580
K = "#3a2e28"

_TL = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "vo", "timeline.json")))
_MOUTH = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "vo", "mouth.json")))
_chibi.MOUTHS2["talk"] = (f'<path d="M-13,40 Q0,37 13,40 Q11,58 0,58 Q-11,58 -13,40 Z" fill="#7a2a24" stroke="{_chibi.CINK}" stroke-width="2.6"/>'
                          '<path d="M-10,41 Q0,39 10,41 L9.5,44 Q0,43 -9.5,44 Z" fill="#fff"/><ellipse cx="0" cy="53" rx="5.5" ry="3.2" fill="#d46a5a"/>')
SPEAKER = {"s01": "h", "s02": "e", "s03": "b"}


def _hits(sid, word):
    return [w for w in _TL["lines"][sid]["words"] if _re.sub(r"\W", "", w[0].lower()) == word]


def at(sid, word, n=1, lead=0.06):
    L = _TL["lines"][sid]
    return round(L["start"] - L["cut"] + _hits(sid, word)[n - 1][1] - lead, 2)


def end_of(sid, word, n=1):
    L = _TL["lines"][sid]
    return round(L["start"] - L["cut"] + _hits(sid, word)[n - 1][2], 2)


def lip_js(sid, pid, dur):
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


def note(text, t, y=NOTE_Y, size=None, color="#2b2622", rot=-6):
    size = min(size or 112, 930 / (len(text) * 0.37))
    return T("stamp", text, t, x=max(40, 540 - len(text) * size * 0.6 * 0.33), y=y, size=size, color=color, rot=rot)


def plate(text, t, y=420, size=50):
    return T("plate", text, t, x=540, y=y, size=size, bg="#fbf6ea", color="#2b2622")


def pop_js(cls, t0, step=0.06):
    return f"gsap.utils.toArray('.{cls}').forEach((e,i)=>{{tl.fromTo(e,{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.25,ease:'back.out(2.4)',transformOrigin:'50% 50%'}},{t0}+i*{step});}});"


def leaf(x, y, s=1.0, rot=0, col="#5a8a4a"):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M0,0 Q26,-22 56,0 Q26,22 0,0 Z" fill="{col}" stroke="{K}" stroke-width="2.4"/>'
            f'<path d="M5,0 L50,0" stroke="#2a4a28" stroke-width="1.8" opacity=".6"/></g>')


def tea_bush(x, y, s=1.0, seed=1):
    """Low rounded tea bush: dense small glossy leaves, no fruit."""
    r = random.Random(seed)
    out = [f'<ellipse cx="0" cy="4" rx="170" ry="18" fill="#000" opacity=".16"/>',
           f'<ellipse cx="0" cy="-90" rx="170" ry="100" fill="#3f6b3a" stroke="{K}" stroke-width="3"/>']
    for _ in range(60):
        out.append(leaf(r.uniform(-150, 110), r.uniform(-170, -20), .6, r.uniform(-50, 50), r.choice(("#4d7a42", "#5a8a4a", "#6a9a52", "#355e33"))))
    return f'<g transform="translate({x},{y}) scale({s})">{"".join(out)}</g>'


HOST = dict(coat="#2f3a52", skin="b", hair_style="side", hair_col="#4a3426", collar="#e8e2d4", mouth="smile")
EMPEROR = dict(coat="#e0b23a", skin="b", robe=True, hair_style="side", hair_col="#1b1410", beard_style="mustache", sash="#b8322a", cuff="#b8322a", mouth="smile")
MOD1 = dict(coat="#c0584a", skin="b", hair_style="curly", hair_col="#2b1d14", pants="#3a4a6a")
MOD2 = dict(coat="#4a7a8a", skin="a", hw="beanie", hw_col="#d8a040", hair_style="short", hair_col="#6b4a2a", pants="#2e3440")
MOD3 = dict(coat="#e3b341", skin="d", hair_style="short", hair_col="#1b1410", pants="#3a3a44")
DAY = lambda pid: sky(pid, "#7aa8cc", "#d2e4ec", "#f2ecdc", sun=(1500, 160, 40))


# ------------------------------------------------------------------ s01 hook
def s01(d):
    bg = C.paper("s01p", col="#e8dcc0")
    leaves = "".join(f'<g class="s01-lf">{leaf(x, y, 1.5, r)}</g>' for x, y, r in
                     ((630, -60, 20), (1270, -40, 150), (700, 980, 50), (1240, 1000, -30), (600, 560, 80), (1300, 600, -120), (612, 420, 10), (1290, 420, 200)))
    ppl = [P("h", 960, 880, 1.4, anim=(("idle", 4, .6), ("blink", [1.6])), arms=(14, -38), prop_r=A.cup_prop(-38, "mug"), **HOST)]
    st = A.steam("s01-st", 1062, 690, 1.0)
    return dict(id="s01", raw_bg=True, cam="push", grade="paper", layers=[bg, leaves, "{PEOPLE}", st], people=ppl, vb=(580, -170, 760),
                js=pop_js("s01-lf", 0.1) + A.steam_js("s01-st", d),
                texts=[T("type", "THE ENTIRE HISTORY OF", at("s01", "the"), y=300, size=62, d=round(end_of("s01", "of") - at("s01", "the"), 2), color="#fbf6ea",
                         style="letter-spacing:4px;-webkit-text-stroke:3px #2b2622;paint-order:stroke fill;text-shadow:0 5px 0 #2b2622"),
                       T("big", "TEA", at("s01", "tea"), y=380, size=210),
                       note("IN 10 SECONDS", at("s01", "10"), y=640)])


# ------------------------------------------------------------------ s02 China, the leaf falls into the emperor's bowl
def s02(d):
    Pp = Persp(960, 580, 520)
    L = landscape("s02", Pp, ground=("#a8b86a", "#7f9a4e"), far_hills="#8a9a7a", mid_hills="#93a868", road="#c8b080", road_w=120,
                  trees=(("olive", -700, 1.6, 1.1), ("cypress", 820, 2.4, 1)))
    bg = compose("s02", DAY("s02s"), L, far_sd=5, mid_sd=2.5, near_sd=1.5, haze_col="#e8eedc", hy=580)
    bush = tea_bush(700, 900, 1.0, 2) + tea_bush(1260, 880, .9, 5)
    ppl = [P("e", 820, 900, 1.35, anim=(("idle", 3, .5), ("blink", [1.2])), arms=(0, 0), **EMPEROR)]
    bowl = A.low_table(1150, 1010, 1.3) + A.fincan(1150, 928, 2.4, band="#2f6a8a") + A.steam("s02-st", 1150, 800, 1.2)
    lf = f'<g id="s02-lf">{leaf(-28, 0, 1.2, 0, "#6a9a52")}</g>'
    splash = "".join(f'<circle class="s02-sp" cx="{1150 + dx}" cy="{884 + dy}" r="7" fill="#d8b070" stroke="{K}" stroke-width="2"/>' for dx, dy in ((-34, -20), (0, -34), (34, -20)))
    t0, t1 = at("s02", "leaf"), at("s02", "hot")
    js = (A.steam_js("s02-st", d)
          + f"tl.fromTo('#s02-lf',{{x:1250,y:420,rotation:-40}},{{keyframes:[{{x:1100,y:560,rotation:30}},{{x:1210,y:720,rotation:-25}},{{x:1150,y:880,rotation:10}}],duration:{round(t1 - t0, 2)},ease:'sine.inOut',immediateRender:true}},{t0});"
          + f"tl.to('#s02-lf',{{opacity:0,duration:0.15}},{t1});" + pop_js("s02-sp", t1, 0.03)
          + f"tl.to('.s02-sp',{{y:-30,opacity:0,duration:0.4}},{t1 + 0.3});")
    return dict(id="s02", raw_bg=True, cam="push", grade="day", layers=[bg, bush, "{PEOPLE}", bowl, lf, splash], people=ppl,
                js=js, texts=[tag("CHINA · 2737 BCE", at("s02", "china")), plate("LEGEND SAYS...", at("s02", "legend"), y=430),
                              note("A LEAF FELL IN HOT WATER", at("s02", "leaf"))])


# ------------------------------------------------------------------ s03 today, #1 drink after water
def s03(d):
    Pp = Persp(960, 520, 560)
    L = street("s03", Pp, "tlv", lit=.2, seed=5, X=760, depth=9, balcony=True)
    bg = compose("s03", DAY("s03s"), L, far_sd=5, mid_sd=1.6, hy=520)
    ppl = [put(Pp, "a", -230, .35, 1.5, anim=(("walk", 40, .5),), arms=(0, -40), prop_r=A.cup_prop(-40, "togo"), **MOD1),
           put(Pp, "b", 200, .5, 1.5, anim=(("idle", 3, .5),), arms=(40, -40), prop_l=A.cup_prop(40, "mug"), **MOD2),
           put(Pp, "c", -20, 1.4, 1.5, anim=(("walk", -30, .55),), arms=(0, -30), prop_r=A.cup_prop(-30, "mug"), **MOD3)]
    return dict(id="s03", raw_bg=True, cam="push", grade="day", layers=[bg, "{PEOPLE}"], people=ppl,
                texts=[tag("TODAY", at("s03", "today")), T("big", "#1 DRINK", at("s03", "popular"), y=360, size=150),
                       T("sub", "(AFTER WATER)", at("s03", "after"), y=1640, size=60, style=SUB)])


SHOTS = [(_TL["lines"][f.__name__]["shot_dur"], f) for f in (s01, s02, s03)]
