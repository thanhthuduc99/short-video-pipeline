"""Data-driven shot templates. Each template returns the HTML of one HyperFrames sub-composition.

Shared shot keys
  id      scene id (unique, used as prefix for every DOM/SVG id)
  dur     seconds
  cam     camera: "push" | "pull" | "panL" | "panR" | "still" | dict(f=(s,x,y), t=(s,x,y), ease=)
  texts   list of T(...) dicts (see T below)
  js      extra JS appended (timeline `tl`, helpers available)
"""
import math, random, html as _h
from lib import chars, INK, RED
from common import scene as _scene, badge, star_icon, CROSS_ICON, CRESCENT_ICON
from chars_il import person, head
import comp as C

SIDE = {"host": None}


# ------------------------------------------------------------------ texts
def T(kind, text, t=0.0, **kw):
    d = dict(kind=kind, text=text, t=t)
    d.update(kw)
    return d


def _esc(s):
    return _h.escape(s, quote=False)


def texts(sid, items, dur):
    hs, js = [], []
    for i, it in enumerate(items or []):
        k, tx, t = it["kind"], _esc(it["text"]), it["t"]
        tid = f"{sid}-x{i}"
        out = it.get("out")
        if k == "big":
            hs.append(f'<div class="big" id="{tid}" style="top:{it.get("y", 130)}px;font-size:{it.get("size", 150)}px;opacity:0;{it.get("style", "")}">{tx}</div>')
            js.append(f"slam('#{tid}',{t});")
        elif k == "sub":
            hs.append(f'<div class="sub" id="{tid}" style="top:{it.get("y", 300)}px;font-size:{it.get("size", 52)}px;opacity:0;{it.get("style", "")}">{tx}</div>')
            js.append(f"tl.fromTo('#{tid}',{{opacity:0,y:24}},{{opacity:1,y:0,duration:0.3,ease:'power3.out'}},{t});")
        elif k == "plate":
            x, y = it.get("x", 960), it.get("y", 930)
            bg = it.get("bg", "#fbf6ea")
            col = it.get("color", INK)
            hs.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:0;height:0"><div class="plate" id="{tid}" style="left:0;top:0;transform:translate(-50%,-50%);opacity:0;background:{bg};color:{col};font-size:{it.get("size", 46)}px;{it.get("style", "")}">{tx}</div></div>')
            js.append(f"tl.fromTo('#{tid}',{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.3,ease:'back.out(2.2)'}},{t});")
        elif k == "label":
            hs.append(f'<div class="label" id="{tid}" style="left:{it.get("x", 200)}px;top:{it.get("y", 200)}px;opacity:0;background:{it.get("bg", "#fbf6ea")};color:{it.get("color", INK)};font-size:{it.get("size", 44)}px;{it.get("style", "")}">{tx}</div>')
            js.append(f"popIn('#{tid}',{t},{it.get('rot', -2)});")
        elif k == "tag":
            hs.append(f'<div class="tag" id="{tid}" style="opacity:0;{it.get("style", "")}">{tx}</div>')
            js.append(f"popIn('#{tid}',{t},-1);")
        elif k == "stamp":
            # paper note with text (no rubber-stamp look): torn edges, tape strip, small tilt
            import random as _rnd
            rg = _rnd.Random(tid)
            top = " ".join(f"{x}% {rg.uniform(0, 5):.1f}%" for x in range(0, 101, 5))
            bot = " ".join(f"{x}% {100 - rg.uniform(0, 6):.1f}%" for x in range(100, -1, -5))
            pts = [p for p in (top + " " + bot).split(" ")]
            clip = "polygon(" + ",".join(f"{pts[i]} {pts[i + 1]}" for i in range(0, len(pts), 2)) + ")"
            hs.append(f'<div class="stamp" id="{tid}" style="left:{it.get("x", 560)}px;top:{it.get("y", 420)}px;font-size:{round(it.get("size", 100) * 0.6)}px;opacity:0">'
                      f'<span class="pp" style="color:{it.get("color", INK)};clip-path:{clip}">{tx}</span><span class="tp"></span></div>')
            js.append(f"noteIn('#{tid}',{t},{round(it.get('rot', -8) * 0.35, 1)});")
        elif k == "src":
            hs.append(f'<div class="src" id="{tid}" style="right:60px;bottom:{it.get("y", 70)}px;opacity:0">{tx}</div>')
            js.append(f"tl.fromTo('#{tid}',{{opacity:0}},{{opacity:1,duration:0.3}},{t});")
        elif k == "type":
            hs.append(f'<div id="{tid}" style="position:absolute;left:{it.get("x0", 0)}px;right:{it.get("x1", 0)}px;top:{it.get("y", 90)}px;text-align:center;font-weight:800;font-size:{it.get("size", 62)}px;letter-spacing:4px;color:{it.get("color", INK)};{it.get("style", "")}">{chars(it["text"])}</div>')
            js.append(f"typeIn('#{tid}',{t},{it.get('d', 0.5)});")
        elif k == "vhs":
            hs.append(f'<div class="vhs" id="{tid}" style="left:{it.get("x", 56)}px;top:{it.get("y", 44)}px;opacity:0">{tx}</div>')
            js.append(f"tl.fromTo('#{tid}',{{opacity:0}},{{opacity:1,duration:0.05}},{t});")
        elif k == "chip":  # section chip, top centre
            hs.append(f'<div id="{tid}" style="position:absolute;left:50%;top:40px;transform:translateX(-50%);background:#2b2622;color:#f4ecd8;font-weight:800;font-size:34px;letter-spacing:6px;padding:6px 26px 2px;opacity:0;white-space:nowrap">{tx}</div>')
            js.append(f"tl.fromTo('#{tid}',{{opacity:0,y:-30}},{{opacity:1,y:0,duration:0.3,ease:'power3.out'}},{t});")
        if out is not None:
            js.append(f"tl.to('#{tid}',{{opacity:0,duration:0.2}},{out});")
    return "\n".join(hs), "\n".join(js)


def cam_js(sid, cam, dur):
    if cam in (None, "push"):
        f, t, e = (1.0, 0, 0), (1.06, 0, 0), "none"
    elif cam == "pull":
        f, t, e = (1.08, 0, 0), (1.0, 0, 0), "power1.out"
    elif cam == "panL":
        f, t, e = (1.08, 40, 0), (1.08, -40, 0), "none"
    elif cam == "panR":
        f, t, e = (1.08, -40, 0), (1.08, 40, 0), "none"
    elif cam == "still":
        return ""
    elif cam == "slam":
        f, t, e = (1.25, 0, 0), (1.03, 0, 0), "power3.out"
    else:
        f, t, e = cam["f"], cam["t"], cam.get("ease", "power1.inOut")
    return (f"tl.fromTo('#{sid}-cam',{{scale:{f[0]},x:{f[1]},y:{f[2]}}},{{scale:{t[0]},x:{t[1]},y:{t[2]},duration:{dur},ease:'{e}'}},0);")


GRADES = {
    "day": "radial-gradient(ellipse at 22% 8%,rgba(255,246,222,.30),rgba(255,246,222,0) 55%),linear-gradient(180deg,rgba(160,200,215,.10) 0%,rgba(255,250,240,0) 38%,rgba(255,250,240,.04) 58%,rgba(0,0,0,0) 72%,rgba(28,22,18,.26) 100%)",
    "warm": "radial-gradient(ellipse at 70% 30%,rgba(255,170,90,.26),rgba(255,170,90,0) 60%),linear-gradient(180deg,rgba(90,50,30,.18) 0%,rgba(0,0,0,0) 40%,rgba(30,16,8,.34) 100%)",
    "night": "radial-gradient(ellipse at 50% 20%,rgba(150,180,255,.14),rgba(0,0,0,0) 60%),linear-gradient(180deg,rgba(10,16,40,.22) 0%,rgba(0,0,0,0) 45%,rgba(5,8,20,.36) 100%)",
    "paper": "radial-gradient(ellipse at 30% 20%,rgba(255,248,230,.22),rgba(0,0,0,0) 60%),linear-gradient(180deg,rgba(0,0,0,0) 50%,rgba(40,26,14,.22) 100%)",
    "none": "none",
}


def grade_div(kind):
    return f'<div style="position:absolute;inset:0;pointer-events:none;background:{GRADES.get(kind or "day", GRADES["day"])}"></div>'


def paint(sid, svg, blur=1.3, k=0.5):
    """v2 painterly pass for background art: thin outlines, softer ink, slight blur."""
    import re as _re
    svg = _re.sub(r'stroke-width="([0-9.]+)"', lambda m: f'stroke-width="{max(1.2, float(m.group(1)) * k):.1f}"', svg)
    svg = svg.replace('stroke="#2b2622"', 'stroke="#4a3a30"')
    return (f'<defs><filter id="{sid}-soft" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="{blur}"/></filter></defs>'
            f'<g filter="url(#{sid}-soft)">{svg}</g>')


def _infer_grade(svg):
    if 'stop-color="#6b6560"' in svg or 'stop-color="#5a5f8a"' in svg or 'stop-color="#3e4450"' in svg:
        return "warm"
    if 'stop-color="#0f1730"' in svg or 'stop-color="#3f4f7a"' in svg:
        return "night"
    return "day"


def finish(sid, dur, svg, sh, extra_html, js, cam, css=""):
    if not sh.get("grade"):
        sh["grade"] = _infer_grade(svg + extra_html)
    th, tj = texts(sid, sh.get("texts"), dur)
    css = css + f"#{sid}-cam{{filter:saturate(1.16) contrast(1.08);}}"
    body = f'<div class="full" id="{sid}-shk"><div class="cam" id="{sid}-cam"><svg class="layer" viewBox="0 0 1920 1080" style="overflow:visible">{svg}</svg>{extra_html}</div>{grade_div(sh.get("grade"))}</div>{th}'
    return _scene(sid, css, body, cam_js(sid, cam, dur) + "\n" + js + "\n" + tj + "\n" + sh.get("js", ""))


# ------------------------------------------------------------------ people
def P(pid, x, y, s=0.8, anim=(), z=0, **kw):
    """Person placement. anim items: ('idle',amp,per) ('walk',dx,per) ('wave','ar',a,b,per) ('cheer',) ('move',dx,dy,t,d) ('pop',t) ('talk',[(t0,t1),...])"""
    return dict(pid=pid, x=x, y=y, s=s, anim=anim, kw=kw, z=z)


def people_svg_js(sid, plist, dur):
    items, js = people_items(sid, plist, dur)
    return "".join(s for _, s in items), js


def people_items(sid, plist, dur):
    """[(ground_y, svg)] per person plus the animation js."""
    svg, js = [], []
    for p in sorted(plist or [], key=lambda q: q["z"]):
        pid = f"{sid}-{p['pid']}"
        kw = dict(p["kw"])
        sc = p["s"] * 1.12
        body = person(pid, **kw)
        if sc > 1.0:  # keep outlines near 3px at 1080p on big foreground characters
            import re as _re
            body = _re.sub(r'stroke-width="([0-9.]+)"', lambda m: f'stroke-width="{float(m.group(1)) / sc * 1.05:.2f}"', body)
        svg.append((p["y"] + 44 * sc if p["z"] < 5 else 1e6 + p["z"] * 1000 + p["y"], f'<g transform="translate({p["x"]},{p["y"]}) scale({sc:.3f})"><g id="{pid}-pp"><g id="{pid}-mv"><g id="{pid}-bob">{body}</g></g></g></g>'))
        for a in p["anim"]:
            n = a[0]
            if n == "idle":
                js.append(f"idle('#{pid}-bob',{random.Random(pid).uniform(0, .2):.2f},{dur},{a[1] if len(a) > 1 else 6},{a[2] if len(a) > 2 else 0.5});")
            elif n == "walk":
                per = a[2] if len(a) > 2 else 0.5
                js.append(f"idle('#{pid}-bob',0,{dur},7,{per});walk('{pid}',0,{dur},{per});tl.fromTo('#{pid}-mv',{{x:0}},{{x:{a[1]},duration:{dur},ease:'none'}},0);")
            elif n == "wave":
                js.append(f"waveR('#{pid}-{a[1]}',{a[5] if len(a) > 5 else 0},{dur},{a[2]},{a[3]},{a[4]});")
            elif n == "cheer":
                js.append(f"idle('#{pid}-bob',0,{dur},14,0.42);waveR('#{pid}-al',0,{dur},150,120,0.42);waveR('#{pid}-ar',0,{dur},-150,-120,0.42);")
            elif n == "move":
                js.append(f"tl.fromTo('#{pid}-mv',{{x:0,y:0}},{{x:{a[1]},y:{a[2]},duration:{a[4]},ease:'power2.inOut'}},{a[3]});")
            elif n == "pop":
                js.append(f"popSvg('#{pid}-pp',{a[1]},0,0.3);")
            elif n == "talk":
                for t0, t1 in a[1]:
                    k = max(1, int((t1 - t0) / 0.14))
                    js.append(f"tl.fromTo('#{pid}-mouth',{{scaleY:1}},{{scaleY:0.35,duration:0.07,yoyo:true,repeat:{k * 2 - 1},ease:'none',transformOrigin:'50% 30%'}},{t0});")
            elif n == "blink":
                for t0 in a[1]:
                    js.append(f"blink('#{pid}-eyes',{t0});")
    return svg, "\n".join(js)


FX_JS = """
function smokeFx(id,t0,t1){gsap.utils.toArray('.'+id+'-p').forEach((p,i)=>{tl.fromTo(p,{y:0,x:0,scale:0.8},{y:-180-i*20,x:(i%2?40:-30),scale:1.35,duration:Math.max(0.5,t1-t0),ease:'none',transformOrigin:'50% 50%'},t0);});}
function fireFx(id,t0,t1){gsap.utils.toArray('.'+id+'-f').forEach((f,i)=>{tl.fromTo(f,{scaleY:1,scaleX:1},{scaleY:1.18,scaleX:0.92,duration:0.13+0.02*i,yoyo:true,repeat:Math.max(1,Math.floor((t1-t0)/(0.13+0.02*i))),ease:'sine.inOut',transformOrigin:'50% 100%'},t0+0.02*i);});gsap.utils.toArray('.'+id+'-em').forEach((e,i)=>{const d=0.9+(i%4)*0.25;const o=(i*0.13)%d;const n=Math.max(0,Math.floor((t1-t0-o)/d)-1);tl.fromTo(e,{y:0,x:0,opacity:0.95},{y:-160-(i%5)*30,x:(i%2?24:-18),opacity:0,duration:d,ease:'power1.out',repeat:n},t0+o);});}
function flyPath(sel,pts,t,d,ease){const el=document.querySelector(sel);const o={v:0};const n=pts.length-1;const set=()=>{const f=o.v*n;const i=Math.min(n-1,Math.floor(f));const u=f-i;const x=pts[i][0]+(pts[i+1][0]-pts[i][0])*u;const y=pts[i][1]+(pts[i+1][1]-pts[i][1])*u;const a=Math.atan2(pts[i+1][1]-pts[i][1],pts[i+1][0]-pts[i][0])*57.3;el.setAttribute('transform','translate('+x.toFixed(1)+','+y.toFixed(1)+') rotate('+a.toFixed(1)+')');el.setAttribute('opacity',o.v>0&&o.v<1?1:(o.v>=1?0:0));};set();tl.fromTo(o,{v:0},{v:1,duration:d,ease:ease||'none',onUpdate:set},t);}
function flash(sel,t){tl.fromTo(sel,{opacity:0,scale:0.3},{opacity:1,scale:1.2,duration:0.12,ease:'power2.out',transformOrigin:'50% 50%'},t);tl.to(sel,{opacity:0,duration:0.4},t+0.15);}
"""


def fx_js(fx, dur):
    """fx list items: ('smoke', id, t0) ('fire', id, t0) ('fly', id, pts, t, d) ('flash', id, t) ('pop', id, t) ('fade', id, t, d) ('draw', id, t, d) ('slide', id, dx, dy, t, d)"""
    js = []
    for f in fx or []:
        k = f[0]
        if k == "smoke":
            js.append(f"smokeFx('{f[1]}',{f[2] if len(f) > 2 else 0},{dur});")
        elif k == "fire":
            js.append(f"fireFx('{f[1]}',{f[2] if len(f) > 2 else 0},{dur});")
        elif k == "fly":
            js.append(f"flyPath('#{f[1]}',{f[2]},{f[3]},{f[4]},'{f[5] if len(f) > 5 else 'none'}');")
        elif k == "flash":
            js.append(f"flash('#{f[1]}',{f[2]});")
        elif k == "pop":
            js.append(f"popSvg('#{f[1]}',{f[2]},0,0.3);")
        elif k == "fade":
            js.append(f"tl.fromTo('#{f[1]}',{{opacity:0}},{{opacity:1,duration:{f[3] if len(f) > 3 else 0.3}}},{f[2]});")
        elif k == "fadeout":
            js.append(f"tl.to('#{f[1]}',{{opacity:0,duration:{f[3] if len(f) > 3 else 0.3}}},{f[2]});")
        elif k == "draw":
            js.append(f"draw('#{f[1]}',{f[2]},{f[3]});")
        elif k == "slide":
            js.append(f"tl.fromTo('#{f[1]}',{{x:0,y:0}},{{x:{f[2]},y:{f[3]},duration:{f[5]},ease:'{f[6] if len(f) > 6 else 'none'}'}},{f[4]});")
        elif k == "flagwave":
            js.append(f"flagWave('#{f[1]}',{f[2] if len(f) > 2 else 0},{dur});")
        elif k == "spin":
            js.append(f"rotK('#{f[1]}',[[{f[2]},0],[{f[3]},{f[4]},'none']]);")
        elif k == "blinkop":
            js.append(f"tl.fromTo('#{f[1]}',{{opacity:1}},{{opacity:0.25,duration:{f[3]},yoyo:true,repeat:{int(dur / f[3])},ease:'sine.inOut'}},{f[2]});")
    return FX_JS + "\n".join(js)


# ------------------------------------------------------------------ STAGE: generic layered scene
def stage(sh):
    """layers: list of SVG strings (back to front, may include '{PEOPLE}' marker to place people mid-stack).
    people: list of P(...). fx: see fx_js. overlay_html: extra HTML inside the camera."""
    import re as _re
    sid, dur = sh["id"], sh["dur"]
    items, pj = people_items(sid, sh.get("people"), dur)
    PM = _re.compile(r"<!--P:([0-9.\-]+)-->(.*?)<!--/P-->", _re.S)
    props = []
    TAG = _re.compile(r"<(/?)(g|svg)\b[^>]*?(/?)>")

    def _grab(txt):
        """Move only props that sit at the stage's top level (not inside a transformed, blurred or nested group)."""
        out, pos, depth = [], 0, 0
        for m in PM.finditer(txt):
            for t in TAG.finditer(txt, pos, m.start()):
                depth += 0 if t.group(3) else (-1 if t.group(1) else 1)
            out.append(txt[pos:m.start()])
            if depth == 0:
                props.append((float(m.group(1)), m.group(2)))
            else:
                out.append(m.group(2))
                for t in TAG.finditer(m.group(2)):
                    depth += 0 if t.group(3) else (-1 if t.group(1) else 1)
            pos = m.end()
        out.append(txt[pos:])
        return "".join(out)
    has_people = any(y < 1e6 for y, _ in items)
    layers = [_grab(l) if (l != "{PEOPLE}" and has_people) else l for l in sh.get("layers", [])]
    fronts = [_grab(f) if has_people else PM.sub(r"\2", f) for f in sh.get("front", [])]
    layers = [PM.sub(r"\2", l) for l in layers]
    ps = "".join(t for _, t in sorted(items + props, key=lambda q: q[0]))
    svg = "".join(layers)
    pnt = (lambda i, s, **k: s) if sh.get("raw_bg") else paint
    if "{PEOPLE}" in svg:
        back, fore = svg.split("{PEOPLE}", 1)
        svg = pnt(sid, back) + ps + pnt(sid + "f", fore, blur=0.6, k=0.6)
    else:
        svg = pnt(sid, svg) + ps
    svg += "".join(fronts)
    return finish(sid, dur, svg, sh, sh.get("overlay_html", ""), pj + "\n" + fx_js(sh.get("fx"), dur), sh.get("cam", "push"))


# ------------------------------------------------------------------ DOCUMENT
def document(sh):
    """title lines, body (number of lines) or quote list, signature, stamp. paper on desk/background."""
    sid, dur = sh["id"], sh["dur"]
    sh.setdefault("grade", "paper")
    w, h = sh.get("w", 1000), sh.get("h", 640)
    rot = sh.get("rot", -2)
    cx, cy = sh.get("x", 960), sh.get("y", 600)
    rng = random.Random(sid)
    title = "".join(f'<text x="0" y="{-h/2 + 90 + i*52}" text-anchor="middle" font-family="{sh.get("font", "Baloo 2")}" font-weight="800" font-size="{sh.get("tsize", 44)}" fill="{INK}" letter-spacing="2">{_esc(t)}</text>' for i, t in enumerate(sh.get("title", [])))
    ty = -h / 2 + 90 + len(sh.get("title", [])) * 52
    lines = ""
    quotes = sh.get("quotes", [])
    y = ty + 20
    qjs = []
    for i, q in enumerate(quotes):
        lines += f'<text x="{-w/2 + 70}" y="{y + 40}" font-family="EB Garamond, serif" font-style="italic" font-size="{sh.get("qsize", 40)}" fill="#2b2622">{_esc(q[0])}</text>'
        if len(q) > 1:
            lines += f'<rect id="{sid}-hl{i}" x="{-w/2 + 62}" y="{y + 6}" width="{q[2] if len(q) > 2 else w - 130}" height="46" fill="#f2c94c" opacity=".55" style="mix-blend-mode:multiply"/>'
            qjs.append(f"tl.fromTo('#{sid}-hl{i}',{{scaleX:0}},{{scaleX:1,duration:0.4,ease:'power2.out',transformOrigin:'0% 50%'}},{q[1]});")
        y += 58
    for k in range(sh.get("lines", 0 if quotes else 7)):
        lines += f'<path d="M{-w/2 + 70 + (k % 2) * 20},{y + 30} ' + " ".join("q40,-6 80,0 t80,0" for _ in range(int((w - 160) / 160))) + '" fill="none" stroke="#8a7650" stroke-width="3.5" opacity=".7"/>'
        y += 26
    sig = ""
    for i, sx in enumerate(sh.get("sigs", [])):
        d = f"M{sx[0]},{sx[1]}"
        for _ in range(5):
            d += f" q{rng.uniform(-12,12):.0f},{rng.uniform(-36,-18):.0f} {rng.uniform(8,20):.0f},{rng.uniform(-6,6):.0f} t{rng.uniform(10,20):.0f},{rng.uniform(10,24):.0f}"
        sig += f'<path id="{sid}-sg{i}" d="{d}" fill="none" stroke="#1f2f5a" stroke-width="4" stroke-linecap="round"/>'
        qjs.append(f"draw('#{sid}-sg{i}',{sx[2]},0.35,'none');")
    seal = ""
    if sh.get("seal"):
        sx, sy, st, icon = sh["seal"]
        seal = f'<g transform="translate({sx},{sy})"><g id="{sid}-seal"><circle r="54" fill="#a8302a" stroke="{INK}" stroke-width="4"/><circle r="40" fill="none" stroke="#e08a80" stroke-width="3"/>{icon}</g></g>'
        qjs.append(f"popSvg('#{sid}-seal',{st},0,0.3);")
    head_ = sh.get("letterhead", "")
    doc = (f'<g transform="translate({cx},{cy}) rotate({rot})"><g id="{sid}-doc">'
           f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="#000" opacity=".22" transform="translate(12,16)"/>'
           f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="{sh.get("pcol", "#f6efdc")}" stroke="{INK}" stroke-width="5"/>'
           f'<rect x="{-w/2 + 20}" y="{-h/2 + 20}" width="{w - 40}" height="{h - 40}" fill="none" stroke="#b8a77e" stroke-width="2"/>'
           f'{head_}{title}{lines}{sig}{seal}</g></g>')
    bg = sh.get("bg") or (C.paper(sid, col="#d9ccb0") if not sh.get("desk", True) else
                          (f'<rect x="-400" y="-300" width="2720" height="1700" fill="#4a2e1e"/>' + "".join(f'<path d="M-400,{yy} Q960,{yy + 14} 2320,{yy}" fill="none" stroke="#3a2214" stroke-width="5" opacity=".6"/>' for yy in range(-100, 1300, 52))))
    props = "".join(sh.get("props", []))
    js = (f"tl.fromTo('#{sid}-doc',{{y:{sh.get('enter', 260)},rotation:4,opacity:0}},{{y:0,rotation:0,opacity:1,duration:0.45,ease:'power3.out',transformOrigin:'50% 50%'}},{sh.get('t0', 0)});" + "".join(qjs)
          + fx_js(sh.get("fx"), dur))
    return finish(sid, dur, bg + props + doc, sh, "", js, sh.get("cam", "push"))


# ------------------------------------------------------------------ COUNTER (big number + icon grid)
def counter(sh):
    """n_from,n_to,t,d, label, icon ('person'|'candle'|'house'|'tent'), grid (cols,rows), color"""
    sid, dur = sh["id"], sh["dur"]
    sh.setdefault("grade", "paper")
    cols, rows = sh.get("grid", (14, 5))
    icon = sh.get("icon", "person")
    col = sh.get("color", "#5a5045")
    cells = []
    gw = cols * 86
    x0 = 960 - gw / 2 + 43
    y0 = sh.get("gy", 300)
    for r in range(rows):
        for c in range(cols):
            x, y = x0 + c * 86, y0 + r * 96
            if icon == "person":
                ic = f'<circle cx="0" cy="-48" r="17" fill="{col}"/><path d="M-26,0 Q-26,-30 0,-30 Q26,-30 26,0 Z" fill="{col}"/>'
            elif icon == "candle":
                ic = f'<rect x="-8" y="-40" width="16" height="40" fill="#f2ead4" stroke="{INK}" stroke-width="2"/><path d="M0,-62 Q8,-50 4,-42 Q0,-38 -4,-42 Q-8,-50 0,-62 Z" fill="#f6c242"/>'
            elif icon == "tent":
                ic = f'<path d="M-30,0 L0,-40 L30,0 Z" fill="{col}" stroke="{INK}" stroke-width="2"/>'
            else:
                ic = f'<rect x="-24" y="-40" width="48" height="40" fill="{col}"/><path d="M-30,-40 L0,-62 L30,-40 Z" fill="{col}"/>'
            cells.append(f'<g transform="translate({x:.0f},{y:.0f})"><g class="{sid}-ic">{ic}</g></g>')
    bg = sh.get("bg") or C.paper(sid, col=sh.get("pcol", "#ede4cf"))
    num_col = sh.get("ncolor", "#2b2622")
    extra = (f'<div id="{sid}-num" style="position:absolute;left:0;right:0;top:{sh.get("ny", 760)}px;text-align:center;font-weight:800;font-size:{sh.get("nsize", 170)}px;line-height:1;color:{num_col};-webkit-text-stroke:4px #2b2622;paint-order:stroke fill;text-shadow:0 7px 0 #2b2622">0</div>'
             f'<div id="{sid}-lab" style="position:absolute;left:0;right:0;top:{sh.get("ly", 950)}px;text-align:center;font-weight:800;font-size:46px;letter-spacing:5px;opacity:0">{_esc(sh.get("label", ""))}</div>')
    pre, suf = sh.get("prefix", ""), sh.get("suffix", "")
    js = (f"gsap.utils.toArray('.{sid}-ic').forEach((e,i)=>{{tl.fromTo(e,{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.15,ease:'back.out(2)',transformOrigin:'50% 100%'}},{sh.get('t', 0.1)}+i*{sh.get('stagger', 0.008)});}});"
          f"countFT('#{sid}-num',{sh.get('t', 0.1)},{sh.get('d', 1.0)},{sh.get('n_from', 0)},{sh['n_to']},'power2.out',v=>'{pre}'+Math.round(v).toLocaleString('en-US')+'{suf}');"
          f"tl.fromTo('#{sid}-lab',{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},{sh.get('t', 0.1) + 0.5});"
          + (f"gsap.utils.toArray('.{sid}-ic').forEach((e,i)=>{{if(i%{sh['fade_every']}!==0)tl.to(e,{{opacity:0.15,duration:0.3}},{sh['fade_t']}+(i%9)*0.02);}});" if sh.get("fade_every") else "")
          + fx_js(sh.get("fx"), dur))
    return finish(sid, dur, bg + "".join(cells) + "".join(sh.get("layers", [])), sh, extra, js, sh.get("cam", "push"))


# ------------------------------------------------------------------ BADGES row
ICONS = {"star": star_icon(), "cross": CROSS_ICON, "crescent": CRESCENT_ICON}


def badges(sh):
    """items: list of (label, icon_svg_or_key, ring_color, t)"""
    sid, dur = sh["id"], sh["dur"]
    sh.setdefault("grade", "paper")
    items = sh["items"]
    n = len(items)
    r = sh.get("r", 150 if n <= 3 else 120 if n == 4 else 100)
    gap = 1700 / n
    out, js = [], []
    for i, (lab, icon, ring, t) in enumerate(items):
        x = 110 + gap * (i + 0.5)
        ic = ICONS.get(icon, icon)
        out.append(badge(f"{sid}-b{i}", f'<g transform="scale({r/78*0.75:.2f})">{ic}</g>' if icon in ICONS else ic, ring, lab, x, sh.get("y", 480), r=r, lab_size=sh.get("lab", 34)))
        js.append(f"popSvg('#{sid}-b{i}',{t},0,0.3);idle('#{sid}-b{i}-i',{t + 0.3},{dur},7,0.5);")
    bg = sh.get("bg") or C.paper(sid)
    return finish(sid, dur, bg + "".join(sh.get("layers", [])) + "".join(out), sh, "", "".join(js) + fx_js(sh.get("fx"), dur), sh.get("cam", "push"))


# ------------------------------------------------------------------ SPLIT screen
def split(sh):
    """left/right: dicts with layers (svg strings drawn in a 1920 frame), view (viewBox x,y,w,h), people (960-wide coords), label, tag.
    tR: time the right panel slides in (0 = both at start)."""
    sid, dur = sh["id"], sh["dur"]
    panels, js = [], []
    tR = sh.get("tR", 0)
    wide = tR > 0.3 and not sh.get("tL")
    outer_tags = []
    for side, pos in (("L", 0), ("R", 960)):
        p = sh[side.lower() == "l" and "left" or "right"]
        vb = p.get("view", (480, 0, 960, 1080))
        W = 1920 if (wide and side == "L") else 960
        if W == 1920:
            vb = (vb[0] - vb[2] / 2, vb[1], vb[2] * 2, vb[3])
        ps, pj = people_svg_js(f"{sid}{side}", p.get("people"), dur)
        js.append(pj)
        lab = ""
        if p.get("label"):
            lab = f'<div style="position:absolute;left:{W // 2}px;top:{p.get("ly", 140)}px;width:0;height:0"><div class="plate" id="{sid}-{side}lab" style="left:0;top:0;transform:translate(-50%,-50%);opacity:0;background:{p.get("lbg", "#fbf6ea")};color:{p.get("lcol", INK)}">{_esc(p["label"])}</div></div>'
            js.append(f"tl.fromTo('#{sid}-{side}lab',{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.3,ease:'back.out(2)'}},{p.get('lt', 0.3)});")
        tag = f'<div class="tag" style="{"left:40px" if side == "L" else "left:auto;right:40px"};top:40px">{_esc(p["tag"])}</div>' if p.get("tag") else ""
        if W == 1920 and tag:
            outer_tags.append(tag)
            tag = ""
        panels.append(f'<div id="{sid}-{side}" style="position:absolute;left:{pos}px;top:0;width:{W}px;height:1080px;overflow:hidden">'
                      f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:1080px" viewBox="{" ".join(map(str, vb))}" preserveAspectRatio="xMidYMid slice">{"".join(p.get("layers", [])) if sh.get("raw_bg") else paint(sid + side, "".join(p.get("layers", [])))}</svg>'
                      f'<svg style="position:absolute;left:0;top:0;width:{W}px;height:1080px;overflow:visible" viewBox="{-(W - 960) // 2} 0 {W} 1080">{ps}{"".join(p.get("front", []))}</svg>{tag}{lab}'
                      + ('<div style="position:absolute;left:0;top:0;width:14px;height:1080px;background:#2b2622"></div>' if side == "R" else "") + '</div>')
    if tR:
        js.append(f"tl.fromTo('#{sid}-R',{{x:980}},{{x:0,duration:0.42,ease:'power3.inOut'}},{tR});")
    if wide:
        js.append(f"tl.fromTo('#{sid}-L',{{x:0}},{{x:-480,duration:0.42,ease:'power3.inOut'}},{tR});")
    if sh.get("tL"):
        js.append(f"tl.fromTo('#{sid}-L',{{x:-980}},{{x:0,duration:0.42,ease:'power3.out'}},{sh['tL']});")
    body_svg = C.paper(sid)
    return finish(sid, dur, body_svg, sh, "".join(panels) + "".join(outer_tags), "\n".join(js) + fx_js(sh.get("fx"), dur), sh.get("cam", "push"))


# ------------------------------------------------------------------ PORTRAIT + lower third
def portrait(sh):
    """person kwargs in sh['who'], name, role, years. bg layers optional. Big bust on the left, name plate right."""
    sid, dur = sh["id"], sh["dur"]
    bg = "".join(sh.get("layers", [])) or (C.paper(sid, col="#d9ccb0"))
    who = sh["who"]
    bs = sh.get("bs", 2.1)
    bust = f'<g transform="translate({sh.get("bx", 620)},{sh.get("by", 1380) - 30 * bs:.0f}) scale({bs})"><g id="{sid}-bust">{person(sid + "-p", **who)}</g></g>'
    lt = (f'<div id="{sid}-lt" style="position:absolute;left:{sh.get("lx", 1060)}px;top:{sh.get("ly", 640)}px;opacity:0">'
          f'<div style="background:#fbf6ea;border:5px solid #2b2622;padding:10px 30px 4px;box-shadow:6px 8px 0 rgba(0,0,0,.35)">'
          f'<div style="font-weight:800;font-size:{sh.get("nsize", 60)}px;line-height:1">{_esc(sh["name"])}</div>'
          f'<div style="font-family:\'EB Garamond\',serif;font-style:italic;font-size:36px;color:#5a4f45">{_esc(sh.get("role", ""))}</div></div>'
          f'<div id="{sid}-bar" style="height:10px;background:{sh.get("bar", RED)};margin-top:-5px;margin-left:5px;width:96%"></div></div>')
    js = (f"tl.fromTo('#{sid}-bust',{{y:40}},{{y:0,duration:0.35,ease:'back.out(2)'}},0);"
          f"tl.fromTo('#{sid}-lt',{{opacity:0,x:-60}},{{opacity:1,x:0,duration:0.3,ease:'power3.out'}},{sh.get('lt', 0.25)});"
          f"tl.fromTo('#{sid}-bar',{{scaleX:0}},{{scaleX:1,duration:0.3,ease:'power3.out',transformOrigin:'0% 50%'}},{sh.get('lt', 0.25) + 0.1});"
          f"blink('#{sid}-p-eyes',{dur * 0.6:.2f});" + fx_js(sh.get("fx"), dur))
    if sh.get("talk"):
        for t0, t1 in sh["talk"]:
            k = max(1, int((t1 - t0) / 0.14))
            js += f"tl.fromTo('#{sid}-p-mouth',{{scaleY:1}},{{scaleY:0.35,duration:0.07,yoyo:true,repeat:{k*2-1},ease:'none',transformOrigin:'50% 30%'}},{t0});"
    return finish(sid, dur, paint(sid, bg + "".join(sh.get("mid", []))) + bust + "".join(sh.get("front", [])), sh, lt, js, sh.get("cam", "push"))


# ------------------------------------------------------------------ TIMELINE (horizontal, camera follows a playhead)
def timeline(sh):
    """events: list of (year, label, art_svg_or_None, t). years -> x by linear map over [y0,y1] onto [400, W-400].
    Camera follows events in order. Optional 'era' bands: (y_from, y_to, label, color)."""
    sid, dur = sh["id"], sh["dur"]
    ev = sh["events"]
    y0, y1 = sh["span"]
    ys = sorted(e[0] for e in ev)
    gap = min([b - a for a, b in zip(ys, ys[1:]) if b > a] or [y1 - y0])
    W = sh.get("W", int(max(2400, 800 + (y1 - y0) * 470 / gap)))
    yx = lambda y: 400 + (y - y0) / (y1 - y0) * (W - 800)
    rng = random.Random(sid)
    paper = (f'<defs><linearGradient id="{sid}-pg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1e8d2"/><stop offset="1" stop-color="#dccca6"/></linearGradient></defs>'
             f'<rect x="-2000" y="-200" width="{W+4000}" height="1500" fill="url(#{sid}-pg)"/>'
             + "".join(f'<circle cx="{rng.uniform(0,W):.0f}" cy="{rng.uniform(0,1080):.0f}" r="{rng.uniform(40,160):.0f}" fill="#b89b6a" opacity=".05"/>' for _ in range(int(W / 150))))
    eras = "".join(f'<rect x="{yx(a):.0f}" y="760" width="{yx(b)-yx(a):.0f}" height="46" fill="{c}" opacity=".85" stroke="{INK}" stroke-width="3"/><text x="{(yx(a)+yx(b))/2:.0f}" y="794" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="28" fill="#fff">{_esc(l)}</text>' for a, b, l, c in sh.get("eras", []))
    step = sh.get("tick", 100)
    ticks = "".join(f'<line x1="{yx(y):.0f}" y1="690" x2="{yx(y):.0f}" y2="730" stroke="{INK}" stroke-width="4"/><text x="{yx(y):.0f}" y="745" dy="0" text-anchor="middle" font-family="Baloo 2" font-weight="700" font-size="26" fill="#6a5a45">{sh.get("fmt", lambda v: str(v))(y)}</text>'
                    for y in range(int(math.ceil(y0 / step) * step), y1 + 1, step))
    ribbon = f'<path d="M100,710 L{W-100},710" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M{W-110},684 L{W-60},710 L{W-110},736 Z" fill="{INK}"/>'
    cards, js = [], []
    for i, (yr, lab, art, t) in enumerate(ev):
        x = yx(yr)
        up = i % 2 == 0 or not sh.get("alt")
        cy = 380 if up else 380
        a = art or ""
        cards.append(f'<g transform="translate({x:.0f},0)"><g id="{sid}-e{i}"><line x1="0" y1="{cy+170}" x2="0" y2="700" stroke="{RED}" stroke-width="5" stroke-dasharray="10 8"/>'
                     f'<circle cx="0" cy="710" r="16" fill="{RED}" stroke="{INK}" stroke-width="4"/>'
                     f'<g transform="translate(0,{cy}) rotate({rng.uniform(-3,3):.1f})"><rect x="-200" y="-190" width="400" height="360" fill="#000" opacity=".2" transform="translate(8,10)"/>'
                     f'<rect x="-200" y="-190" width="400" height="360" fill="#fbf8ef" stroke="{INK}" stroke-width="5"/>'
                     f'<svg x="-180" y="-170" width="360" height="230" viewBox="0 0 360 230"><rect width="360" height="230" fill="#e9dfc8"/>{a}</svg><rect x="-180" y="-170" width="360" height="230" fill="none" stroke="{INK}" stroke-width="4"/>'
                     f'<text x="0" y="105" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="48" fill="{RED}">{_esc(sh.get("fmt", lambda v: str(v))(yr))}</text>'
                     f'<text x="0" y="148" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="{28 if len(lab) < 22 else 23}" fill="{INK}">{_esc(lab)}</text>'
                     f'<circle cx="0" cy="-190" r="15" fill="{RED}" stroke="{INK}" stroke-width="4"/></g></g></g>')
        js.append(f"tl.fromTo('#{sid}-e{i}',{{opacity:0,y:-40}},{{opacity:1,y:0,duration:0.3,ease:'back.out(2)'}},{t});")
    # camera keyframes: centre on each event at its time
    keys = [(0, yx(ev[0][0]) - sh.get("lead", 0))] + [(max(0.01, t - 0.25), yx(yr)) for yr, _, _, t in ev]
    jk = []
    for (ta, xa), (tb, xb) in zip(keys, keys[1:]):
        if tb > ta:
            jk.append(f"tl.to(o,{{v:{xb:.0f},duration:{tb-ta:.2f},ease:'power2.inOut',onUpdate:set}},{ta:.2f});")
    js.append(f"const wd=document.querySelector('#{sid}-world');const o={{v:{keys[0][1]:.0f}}};const set=()=>gsap.set(wd,{{x:Math.round(960-o.v)}});set();" + "".join(jk))
    world = f'<div id="{sid}-world" style="position:absolute;left:0;top:0;width:{W}px;height:1080px"><svg style="position:absolute;left:0;top:0;overflow:visible" width="{W}" height="1080" viewBox="0 0 {W} 1080">{paper}{eras}{ribbon}{ticks}{"".join(cards)}</svg></div>'
    th, tj = texts(sid, sh.get("texts"), dur)
    body = f'<div class="full" id="{sid}-shk"><div class="cam" id="{sid}-cam">{world}</div></div>{th}'
    return _scene(sid, "", body, cam_js(sid, sh.get("cam", "still"), dur) + "\n".join(js) + tj + sh.get("js", ""))


TEMPLATES = {"stage": stage, "document": document, "counter": counter, "badges": badges, "split": split, "portrait": portrait, "timeline": timeline}


def build_shot(sh):
    if sh.get("kind") == "map":
        import maps
        return maps.map_shot(sh)
    if sh.get("kind") == "raw":
        return sh["fn"]()
    return TEMPLATES[sh.get("kind", "stage")](sh)


def overlay_html(total):
    from lib import snow_html
    dust, djs = snow_html("ov-d", 30, 0, total, 9, color="#fff3d6", big=5)
    body = (f'<img src="assets/grain.png" style="position:absolute;inset:0;width:1920px;height:1080px;mix-blend-mode:overlay;opacity:.05"/>'
            f'<div class="full" style="background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 60%,rgba(20,12,6,.26) 100%)"></div>'
            f'<div id="ov-dust" style="position:absolute;inset:0;opacity:.3">{dust}</div>')
    return _scene("overlay", "#root{pointer-events:none;}", body, djs)
