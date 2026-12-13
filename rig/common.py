from lib import scene as _scene, chars, INK, RED

EXTRA_CSS = """
.big2{position:absolute;left:0;right:0;text-align:center;font-weight:800;font-size:120px;line-height:1;color:#fff;letter-spacing:3px;-webkit-text-stroke:3px #2b2622;paint-order:stroke fill;text-shadow:0 7px 0 #2b2622,0 0 40px rgba(0,0,0,.4);}
.plate{position:absolute;background:#fbf6ea;border:5px solid #2b2622;padding:6px 28px 0;font-weight:800;font-size:46px;letter-spacing:2px;box-shadow:6px 8px 0 rgba(43,38,34,.4);white-space:nowrap;}
.vhs{position:absolute;background:#111;color:#f4f1e8;font-weight:800;font-size:44px;letter-spacing:6px;padding:4px 22px 0;}
"""

EXTRA_JS = """
function rotK(sel,keys){const el=document.querySelector(sel);if(!el)return;const o={v:keys[0][1]};const set=()=>el.setAttribute('transform','rotate('+o.v.toFixed(2)+')');set();for(let i=1;i<keys.length;i++){tl.to(o,{v:keys[i][1],duration:Math.max(0.01,keys[i][0]-keys[i-1][0]),ease:keys[i][2]||'sine.inOut',onUpdate:set},keys[i-1][0]);}}
function waveR(sel,t0,t1,a,b,per){const k=[[t0,a]];let t=t0,s=1;while(t+per/2<=t1+1e-6){t+=per/2;k.push([t,s?b:a]);s=!s;}rotK(sel,k);}
function draw(sel,t,dur,ease){const p=document.querySelector(sel);const L=p.getTotalLength();p.style.strokeDasharray=L+' '+L;p.style.strokeDashoffset=L;tl.fromTo(p,{strokeDashoffset:L},{strokeDashoffset:0,duration:dur,ease:ease||'power2.inOut'},t);}
function countFT(sel,t,dur,from,to,ease,fmt){const o={v:from};const el=document.querySelector(sel);const f=fmt||(v=>Math.round(v).toString());el.textContent=f(from);tl.fromTo(o,{v:from},{v:to,duration:dur,ease:ease||'power2.out',onUpdate:()=>{el.textContent=f(o.v);}},t);}
function flagWave(sel,t0,t1){tl.fromTo(sel,{skewY:0,scaleX:1},{skewY:4,scaleX:0.94,duration:0.35,ease:'sine.inOut',yoyo:true,repeat:Math.max(1,Math.floor((t1-t0)/0.35)),transformOrigin:'0% 50%'},t0);}
function walk(pfx,t0,t1,per){rotK('#'+pfx+'-al',(function(){const k=[[t0,-14]];let t=t0,s=1;while(t+per/2<=t1){t+=per/2;k.push([t,s?14:-14]);s=!s;}return k;})());rotK('#'+pfx+'-ar',(function(){const k=[[t0,14]];let t=t0,s=1;while(t+per/2<=t1){t+=per/2;k.push([t,s?-14:14]);s=!s;}return k;})());}
"""


def scene(sid, css, body, js):
    return _scene(sid, EXTRA_CSS + css, body, EXTRA_JS + js)


def badge(bid, icon, ring, label, x, y, r=78, lab_size=30):
    return (f'<g transform="translate({x},{y})"><g id="{bid}-i"><g id="{bid}">'
            f'<circle r="{r+10}" cy="8" fill="#000" opacity=".22"/><circle r="{r}" fill="#fbf6ea" stroke="{ring}" stroke-width="12"/>'
            f'<circle r="{r}" fill="none" stroke="{INK}" stroke-width="4"/><circle r="{r-16}" fill="none" stroke="{ring}" stroke-width="2" opacity=".5"/>'
            f'<g transform="scale({r/78:.3f})">{icon}</g>'
            f'<g transform="translate(0,{r+38})"><rect x="{-len(label)*lab_size*0.36 - 18:.0f}" y="-26" width="{len(label)*lab_size*0.72 + 36:.0f}" height="50" fill="#fbf6ea" stroke="{INK}" stroke-width="4"/>'
            f'<text y="12" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="{lab_size}" fill="{INK}" letter-spacing="2">{label}</text></g>'
            f'</g></g></g>')


def star_icon(col="#1f4fa0", s=1.0):
    import math
    tri = lambda a: " ".join(f"{46*s*math.cos(math.radians(a + k*120 - 90)):.1f},{46*s*math.sin(math.radians(a + k*120 - 90)):.1f}" for k in range(3))
    return f'<polygon points="{tri(0)}" fill="none" stroke="{col}" stroke-width="{9*s:.0f}" stroke-linejoin="round"/><polygon points="{tri(60)}" fill="none" stroke="{col}" stroke-width="{9*s:.0f}" stroke-linejoin="round"/>'


CROSS_ICON = f'<path d="M-9,-52 L9,-52 L9,-22 L32,-22 L32,-6 L9,-6 L9,52 L-9,52 L-9,-6 L-32,-6 L-32,-22 L-9,-22 Z" fill="#7a3a2a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
CRESCENT_ICON = f'<path d="M14,-48 A50,50 0 1,0 14,48 A38,38 0 1,1 14,-48 Z" fill="#2f7a4a" stroke="{INK}" stroke-width="4"/>'
