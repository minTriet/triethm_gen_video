"""Drawing and motion helpers for the TMS demo video (tools/build_tms.py).
SVG is drawn in 1920x1080 scene pixels; UI (monitors, phones) is HTML on top."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import C, FONT, REST, TYPE, stick, walk_js, pose_js, pda_svg, font_css
import stage as st
from stage import carton, check, barcode, hand_xy

INK, FY = C["ink"], 900
WMS, TMS = C["blue"], "#0B7A75"          # the two systems keep one colour each, all video long
AMBER, GREEN, RED, ORANGE = "#B45309", "#17803F", C["red"], "#F57C1F"
CARRY = {"armL": (34, -104), "armR": (-34, 104)}
HOLD = {"armR": (-30, -80)}              # phone / scanner held up
PUSH = {"armL": (-52, -22), "armR": (-60, -14)}

CSS = f"""
#root{{position:absolute;inset:0;overflow:hidden;background:{C['ground']};font-family:{FONT};color:{INK}}}
.abs{{position:absolute}}
.chip{{position:absolute;left:96px;top:60px;background:{INK};color:#fff;border-radius:16px;padding:10px 26px;font-size:36px;font-weight:900}}
.mon{{position:absolute;background:#2B3646;border:5px solid {INK};border-radius:22px;box-shadow:0 14px 0 rgba(27,36,48,.12)}}
.mon .scr,.ph .scr{{position:absolute;background:#fff;overflow:hidden}}
.mon .scr{{inset:14px;border-radius:10px}}
.hd{{color:#fff;font-weight:900;font-size:30px;height:60px;padding:0 24px;display:flex;justify-content:space-between;align-items:center;white-space:nowrap}}
.hd span{{font-weight:700;font-size:28px}}
.ph{{position:absolute;background:#2B3646;border:5px solid {INK};border-radius:46px;box-shadow:0 16px 0 rgba(27,36,48,.12)}}
.ph .scr{{left:18px;right:18px;top:44px;bottom:44px;border-radius:16px}}
.ph .bar{{position:absolute;left:50%;top:18px;width:80px;height:10px;margin-left:-40px;border-radius:5px;background:#5A6880}}
.pn{{position:absolute;left:0;right:0;top:60px;bottom:0;padding:22px}}
.row{{position:absolute;left:18px;right:18px;border:3px solid #DDE3EC;border-radius:12px;background:#fff;display:flex;align-items:center;padding:0 18px;font-size:28px;font-weight:700;white-space:nowrap}}
.tag{{position:absolute;right:16px;top:50%;margin-top:-22px;height:44px;line-height:38px;border-radius:22px;padding:0 18px;font-size:28px;font-weight:900;border:3px solid;background:#fff;white-space:nowrap}}
.lbl{{font-size:28px;font-weight:700;color:{C['muted']}}}
.big{{font-size:44px;font-weight:900;line-height:1.2}}
.btn{{border-radius:16px;color:#fff;font-weight:900;font-size:34px;text-align:center;height:76px;line-height:76px;white-space:nowrap}}
.card{{position:absolute;background:#fff;border:4px solid {INK};border-radius:16px;font-weight:900;font-size:32px;display:flex;align-items:center;justify-content:center;white-space:nowrap}}
"""


# ---------------------------------------------------------------- motion (each returns a line of js)
def _sel(s):
    return json.dumps(s)


def fr(s, t, d, a, b, ease="power2.out", **kw):
    b = dict(b, duration=round(d, 3), ease=ease, **kw)
    return f"tl.fromTo({_sel(s)},{json.dumps(a)},{json.dumps(b)},{t:.3f});\n"


def to(s, t, d, ease="power2.inOut", **b):
    return f"tl.to({_sel(s)},{json.dumps(dict(b, duration=round(d, 3), ease=ease))},{t:.3f});\n"


def show(s, t, d=0.3, y=18):
    return fr(s, t, d, {"opacity": 0, "y": y}, {"opacity": 1, "y": 0})


def pop(s, t, d=0.32):
    return fr(s, t, d, {"opacity": 0, "scale": 0.6}, {"opacity": 1, "scale": 1}, "back.out(1.9)", transformOrigin="50% 50%")


def fade(s, t, o=0, d=0.25):
    return to(s, t, d, "none", opacity=o)


def swap(a, b, t):
    """Status tag a -> b (both stacked)."""
    return fade(a, t, 0, 0.12) + pop(b, t + 0.08, 0.28)


def press(s, t):
    return to(s, t, 0.1, scale=0.93) + to(s, t + 0.1, 0.16, scale=1)


# ---------------------------------------------------------------- people
def fig(fid, role, x, y=FY, scale=1.55, pose=None, hand="", flip=False, box=False, op=1, grin=False):
    """Move #{fid}; sway with walk(fid,...). box adds a hidden carton at the chest (#{fid}-box)."""
    b = ""
    if box:
        b = f'<g transform="scale({scale})"><g id="{fid}-box" opacity="0">{carton(-31, -101, 62, 44)}</g></g>'
    if grin:   # open smile laid over the resting one (#{fid}-grin)
        b += (f'<g transform="scale({scale})"><g id="{fid}-grin" opacity="0"><rect x="-8" y="-121" width="16" height="8" fill="#fff"/>'
              f'<path d="M-8,-121 Q0,-119 8,-121 Q6,-111 0,-111 Q-6,-111 -8,-121 Z" fill="#8E2B3A" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/></g></g>')
    o = "" if op else ' opacity="0"'
    return (f'<g transform="translate({x},{y})"><g id="{fid}"{o}><g id="{fid}-sw-body">'
            f'{stick(fid, role, scale, pose=pose, hand_r=hand, flip=flip)}{b}</g></g></g>')


def walk(fid, t0, t1, x0, x1):
    return fr(f"#{fid}", t0, t1 - t0, {"x": x0}, {"x": x1}, "sine.inOut") + walk_js(fid + "-sw", t0, t1)


def walk_on(fid, t0, t1, x1):
    return to(f"#{fid}", t0, t1 - t0, "sine.inOut", x=x1) + walk_js(fid + "-sw", t0, t1)


def pose(fid, t, p, d=0.35):
    return pose_js(fid, round(t, 3), p, dur=d)


def tap(fid, t):
    """Left hand taps the phone held in the right."""
    return pose(fid, t, {"armL": (-34, -78)}, 0.25) + pose(fid, t + 0.55, {"armL": REST["armL"]}, 0.3)


# ---------------------------------------------------------------- places
def ground(y=FY, col=None, line=None):
    return (f'<rect x="-900" y="{y}" width="4600" height="{1080-y}" fill="{col or C["floor"]}"/>'
            f'<rect x="-900" y="{y}" width="4600" height="5" fill="{line or C["floor_line"]}"/>')


def interior(x0=0, w=1920, y=FY, glow="#FFF1CF", win=False):
    s = f'<rect x="{x0}" y="0" width="{w}" height="{y}" fill="#E9EEF5"/><rect x="{x0}" y="0" width="{w}" height="26" fill="#C4CEDB"/>'
    s += f'<rect x="{x0}" y="{y-300}" width="{w}" height="300" fill="#DFE6EF"/>'
    for i in range(int(w // 240) if win else 0):
        x = x0 + 40 + i * 240
        s += f'<rect x="{x}" y="52" width="160" height="66" rx="6" fill="{glow}" stroke="#B4C0D0" stroke-width="5"/><path d="M{x+80},52 v66" stroke="#B4C0D0" stroke-width="5"/>'
        s += f'<path d="M{x},120 h160 l70,{y-120} h-150 Z" fill="{glow}" opacity="0.16"/>'
    return s


def rack(rid, x0, cols=3, levels=3, cw=250, lh=190, y=FY, skip=(), top_gap=40):
    """Tall rack of cartons. Slot group ids {rid}-c{c}-l{l}."""
    by = lambda k: y - 26 - k * lh
    top = by(levels - 1) - lh + top_gap
    s = f'<g id="{rid}"><rect x="{x0}" y="{top}" width="{cols*cw}" height="{y-top}" fill="#DCE4EE"/>'
    for c in range(cols):
        for k in range(levels):
            if (c, k) in skip: continue
            cx, b = x0 + c * cw + cw / 2, by(k)
            v = (c * 2 + k * 3) % 3
            g = f'<g id="{rid}-c{c}-l{k}">'
            wid = [66, 100, 66][v]; n = [3, 2, 3][v]; h = [54, 74, 60][v]
            for i in range(n): g += carton(cx - n * wid / 2 + i * wid, b - h, wid - 2, h)
            if v != 1:
                for i in range(n - 1): g += carton(cx - (n - 1) * wid / 2 + i * wid, b - 2 * h, wid - 2, h)
            s += g + "</g>"
    for k in range(levels):
        s += f'<rect x="{x0-8}" y="{by(k)}" width="{cols*cw+16}" height="18" fill="{ORANGE}" stroke="{INK}" stroke-width="2.5"/>'
    for c in range(cols + 1):
        s += f'<rect x="{x0+c*cw-8}" y="{top-10}" width="16" height="{y-top+10}" fill="#5B7FB5" stroke="{INK}" stroke-width="2.5"/>'
    return s + "</g>"


def sky(top="#BFE1FA", bottom="#FFF3DC", gid="sky", x0=0, w=1920, y=FY):
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient></defs>'
            f'<rect x="{x0}" y="0" width="{w}" height="{y}" fill="url(#{gid})"/>')


def skyline(x0=0, w=1920, y=FY, col="#C9D6E6", win="#E6EEF7"):
    s, x, i = f'<rect x="{x0}" y="{y-150}" width="{w}" height="150" fill="{col}"/>', x0, 0
    while x < x0 + w:
        bw, bh = [130, 170, 110, 200, 150][i % 5], [330, 230, 420, 280, 370][i % 5]
        s += f'<rect x="{x}" y="{y-bh}" width="{bw}" height="{bh}" fill="{col}"/>'
        for a in range(int(bw // 44)):
            for b in range(int(bh // 62) - 1):
                s += f'<rect x="{x+16+a*42}" y="{y-bh+24+b*58}" width="20" height="28" fill="{win}"/>'
        x += bw + 14; i += 1
    return s


def office_bg():
    s = f'<rect width="1920" height="{FY}" fill="#EDF1F6"/>'
    s += f'<rect x="0" y="{FY-24}" width="1920" height="24" fill="#D3DBE6"/>'
    return s


def desk(x, y=FY, w=340, mon=True):
    m = (f'<rect x="{x+w/2-108}" y="{y-186}" width="100" height="70" rx="6" fill="#2B3646" stroke="{INK}" stroke-width="3"/>'
         f'<rect x="{x+w/2-64}" y="{y-116}" width="12" height="14" fill="#2B3646"/>') if mon else ""
    return (m + f'<rect x="{x-w/2}" y="{y-104}" width="{w}" height="20" rx="5" fill="#C9965A" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="{x-w/2+18}" y="{y-84}" width="{w-36}" height="84" fill="#B98A55" stroke="{INK}" stroke-width="3"/>')


def warehouse_wall(x0, w, door_x, door_w=380, door_h=430, top=170, y=FY, sign="WAREHOUSE"):
    s = f'<rect x="{x0}" y="{top}" width="{w}" height="{y-top}" fill="#DDE6F0" stroke="{INK}" stroke-width="4"/>'
    for i in range(int(w // 60)): s += f'<rect x="{x0+30+i*60}" y="{top+30}" width="3" height="{y-top-32}" fill="#CBD6E3"/>'
    s += f'<rect x="{x0-14}" y="{top-26}" width="{w+28}" height="34" fill="{WMS}" stroke="{INK}" stroke-width="4"/>'
    s += (f'<rect x="{door_x}" y="{y-door_h}" width="{door_w}" height="{door_h}" fill="#5F6F86" stroke="{INK}" stroke-width="5"/>'
          f'<rect x="{door_x}" y="{y-door_h}" width="{door_w}" height="46" fill="#AEBBCC" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M{door_x},{y-door_h+16} h{door_w} M{door_x},{y-door_h+31} h{door_w}" stroke="{INK}" stroke-width="2"/>')
    if sign:
        s += (f'<text x="{door_x+door_w/2}" y="{y-door_h-34}" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="42" fill="{INK}">{sign}</text>')
    return s


def shop(x, w, name, awn="#E8618C", y=FY, h=560):
    s = f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#FFF8EC" stroke="{INK}" stroke-width="5"/>'
    s += f'<rect x="{x+40}" y="{y-330}" width="{w*0.5}" height="230" rx="6" fill="#CFE8F7" stroke="{INK}" stroke-width="4"/>'
    for i in range(3):
        for j in range(5):
            s += f'<rect x="{x+58+j*(w*0.5-36)/5}" y="{y-300+i*70}" width="{(w*0.5-36)/5-10}" height="40" rx="4" fill="{["#F4C430","#3FA796","#E5584F","#4FA3E0","#8B5CF6"][(i+j)%5]}" stroke="{INK}" stroke-width="2"/>'
        s += f'<rect x="{x+44}" y="{y-260+i*70}" width="{w*0.5-8}" height="7" fill="#9C7A55"/>'
    dx = x + w * 0.5 + 90
    s += f'<rect x="{dx}" y="{y-350}" width="{w*0.5-140}" height="350" fill="#7A8CA5" stroke="{INK}" stroke-width="4"/>'
    s += f'<rect x="{x+30}" y="{y-h+24}" width="{w-60}" height="84" rx="12" fill="{INK}"/><text x="{x+w/2}" y="{y-h+83}" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="48" fill="#fff">{name}</text>'
    n = 10; sw = (w + 40) / n
    for i in range(n):
        ax = x - 20 + i * sw
        s += f'<path d="M{ax},{y-h+128} h{sw} v62 a{sw/2},{sw/2.6} 0 0 1 -{sw},0 Z" fill="{awn if i%2==0 else "#fff"}" stroke="{INK}" stroke-width="3"/>'
    return s


# ---------------------------------------------------------------- vehicles (face right, origin = ground)
def truck(tid, x, y=FY, scale=1.5, driver=False, flip=False):
    t = st.truck(tid + "-t").replace(f'fill="{C["blue"]}"', 'fill="#F3F6FA"')
    if driver:
        hat = (f'<path d="M-19,-133 Q-19,-152 0,-153 Q19,-152 19,-133 Z" fill="#8C96A3" stroke="{INK}" stroke-width="3"/>'
               f'<line x1="-24" y1="-133" x2="24" y2="-133" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
        t += (f'<g id="{tid}-drv"><g transform="translate(336,-66) scale(.56)"><circle cx="0" cy="-127" r="19" fill="#fff" stroke="{INK}" stroke-width="5"/>'
              f'<circle cx="1" cy="-129" r="2.8" fill="{INK}"/><circle cx="12" cy="-129" r="2.8" fill="{INK}"/><path d="M0,-119 Q6,-114 12,-120" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>{hat}</g></g>')
    door = f'<g id="{tid}-door" transform="scale(0,1)"><path d="M0,-226 L-58,-240 L-58,-30 L0,-40 Z" fill="#DDE4EC" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/></g>'
    f = "-" if flip else ""
    return f'<g transform="translate({x},{y})"><g id="{tid}"><g transform="scale({f}{scale},{scale})">{t}{door}</g></g></g>'


def motorbike(mid, x, y=FY, scale=1.3, rider=True, rider_op=1, parcels=0, parcel_op=1, flip=False):
    """Delivery scooter with rack. Parcels #{mid}-p{i}, rider #{mid}-rider."""
    wheel = lambda cx: (f'<circle cx="{cx}" cy="-26" r="24" fill="{INK}"/><circle cx="{cx}" cy="-26" r="11" fill="#AEBBCC"/>')
    r = ""
    if rider:
        r = (f'<g id="{mid}-rider" opacity="{rider_op}"><g transform="translate(-8,-22)">'
             f'{stick(mid + "-d", "delivery", 0.95, pose={"armL": (-58, -10), "armR": (-62, -8), "legL": (-72, 66), "legR": (-78, 74)})}</g></g>')
    p = ""
    for i, (px, py, w, h) in enumerate([(-108, -122, 58, 42), (-104, -160, 50, 38)][:parcels]):
        p += f'<g id="{mid}-p{i}" opacity="{parcel_op}">{carton(px, py, w, h)}<path d="M{px+w*.3},{py} v{h} M{px+w*.72},{py} v{h}" stroke="{INK}" stroke-width="3"/></g>'
    body = (f'<path d="M-66,-26 L-46,-66 L18,-66 L30,-34 L-20,-30 Z" fill="{ORANGE}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<path d="M24,-38 L52,-40 L64,-104" fill="none" stroke="{ORANGE}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M76,-26 L62,-106 L48,-112" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="-52" y="-78" width="64" height="14" rx="7" fill="{INK}"/><rect x="-114" y="-80" width="66" height="9" rx="3" fill="#5D7290" stroke="{INK}" stroke-width="2.5"/>'
            f'<circle cx="70" cy="-92" r="7" fill="#FFE08A" stroke="{INK}" stroke-width="2.5"/>')
    f = "-" if flip else ""
    return (f'<g transform="translate({x},{y})"><g id="{mid}"><g transform="scale({f}{scale},{scale})"><ellipse cx="0" cy="1" rx="100" ry="6" fill="#000" opacity=".1"/>'
            f'{p}{body}{wheel(-70)}{wheel(76)}{r}</g></g></g>')


# ---------------------------------------------------------------- UI
def mon(mid, x, y, w, h, title, inner="", sys="TMS", op=1):
    col = TMS if sys == "TMS" else WMS
    return (f'<div id="{mid}" class="mon" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:{op}"><div class="scr">'
            f'<div class="hd" style="background:{col}"><b>{sys}</b><span>{title}</span></div>{inner}</div></div>')


def phone(pid, x, y, title, inner="", w=430, h=780, op=1):
    return (f'<div id="{pid}" class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:{op}"><div class="bar"></div><div class="scr">'
            f'<div class="hd" style="background:{TMS}"><b>{title}</b></div>{inner}</div></div>')


def tag(tid, text, col, op=1):
    return f'<div id="{tid}" class="tag" style="color:{col};border-color:{col};opacity:{op}">{text}</div>'


def row(rid, y, html, h=66, op=1, extra=""):
    return f'<div id="{rid}" class="row" style="top:{y}px;height:{h}px;opacity:{op};{extra}">{html}</div>'


def ok(oid, x, y, size=60, op=0):
    return f'<div id="{oid}" class="abs" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px;opacity:{op}">{check(size)}</div>'


def cursor(cid):
    return (f'<svg id="{cid}" class="abs" style="left:0;top:0;opacity:0" width="44" height="64" viewBox="0 0 40 58">'
            f'<path d="M2,2 L2,48 L14,36 L24,56 L33,51 L23,32 L39,32 Z" fill="#fff" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/></svg>')


def link(lid, x0, y0, x1, y1, lift=120):
    """Light trail from one screen to another; animate with link_js."""
    mx = (x0 + x1) / 2
    d = f"M{x0},{y0} Q{mx},{min(y0, y1)-lift} {x1},{y1}"
    return (f'<g id="{lid}"><path id="{lid}-g" d="{d}" pathLength="100" fill="none" stroke="#FFD23F" stroke-width="22" stroke-linecap="round" stroke-dasharray="0 200" opacity="0"/>'
            f'<path id="{lid}-l" d="{d}" pathLength="100" fill="none" stroke="#F5A800" stroke-width="8" stroke-linecap="round" stroke-dasharray="0 200" opacity="0"/></g>')


def link_js(lid, t, d=0.9, hold=0.5):
    """The trail grows from the sender, then drains into the receiver."""
    s = ""
    for p in ("g", "l"):
        s += fr(f"#{lid}-{p}", t, d * .55, {"strokeDasharray": "0 200", "strokeDashoffset": 0},
                {"strokeDasharray": "100 200"}, "power1.inOut")
        s += to(f"#{lid}-{p}", t, .05, "none", opacity=.35 if p == "g" else 1)
        s += to(f"#{lid}-{p}", t + d * .55 + hold, d * .45, "power1.in", strokeDashoffset=-101)
        s += to(f"#{lid}-{p}", t + d + hold, 0.05, "none", opacity=0)
    return s


def svg(inner):
    return f'<svg class="abs" style="left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080">{inner}</svg>'


def scan(lid, x1, y1, x2, y2):
    return st.laser(lid, x1, y1, x2, y2)


scan_js = st.laser_js


def typing(fid, t0, t1):
    """Hands on the keyboard (pose TYPE)."""
    return "".join(to(f"#{fid}-fore{'RL'[k % 2]}", t0 + k * .22, .18, "sine.inOut", rotation=(112 if (k // 2) % 2 else 122) * (1 if k % 2 == 0 else -1), svgOrigin="0 0") for k in range(int((t1 - t0) / .22)))


def seated(fid, role, x, y=FY, scale=1.6, w=340, grin=False):
    """Data entry (xlct) and dispatcher (planner) share this look: blue shirt, no hat, hands on the keyboard."""
    g = fig(fid, role, x, y - 124 + 72 * scale, scale, pose=TYPE, grin=grin)
    for leg in ("legL", "legR"): g = g.replace(f'id="{fid}-{leg}"', f'id="{fid}-{leg}" opacity="0"')
    g = g.replace('<ellipse cx="0" cy="3" rx="30" ry="6" fill="#000" opacity="0.10"/>', "")
    kb = f'<rect x="{x-52}" y="{y-112}" width="104" height="10" rx="4" fill="#E3E8EF" stroke="{INK}" stroke-width="2.5"/>'
    return g + desk(x, y, w) + f'<rect x="{x+w/2-101}" y="{y-179}" width="86" height="56" rx="3" fill="#7FD3FF"/>' + kb
