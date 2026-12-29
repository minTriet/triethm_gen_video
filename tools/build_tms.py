"""TMS demo video (English, 15 scenes) -> ./video-tms
Run: python3 tools/tms_audio.py voice && python3 tools/build_tms.py && python3 tools/tms_audio.py music <TOTAL>
Script: source/TMS_demo_script.md. Timing comes from the recorded sentences (tools/tms_timing.json)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tms_kit import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "video-tms")
LEN = json.load(open(os.path.join(HERE, "tms_timing.json")))
WIPE = 0.45
GAP = 0.32

ORDERS = [("DO-2041", "Lan's Mini Mart", "12 Tran Phu St.", "Mar 12"), ("DO-2042", "Hoa Grocery", "85 Le Loi St.", "Mar 12"),
          ("DO-2043", "Minh Store", "40 Hai Ba Trung St.", "Mar 12"), ("DO-2044", "An Phu Mart", "7 Nguyen Hue St.", "Mar 13"),
          ("DO-2045", "Bao Cafe", "221 Vo Van Tan St.", "Mar 13")]


class Scene:
    def __init__(self, n, title, build, lead=0.7, gaps=None, tail=0.8):
        self.n, self.title, self.build, self.cid = n, title, build, f"s{n:02d}"
        self.T, self.E, t = [], [], lead
        for i, L in enumerate(LEN[n - 1]):
            t += (gaps or {}).get(i, 0)
            self.T.append(round(t, 2)); self.E.append(round(t + L, 2)); t += L + GAP
        self.D = round(self.E[-1] + tail, 2)

    def at(self, i, f):
        """Moment a fraction f of the way through sentence i."""
        return round(self.T[i] + f * (self.E[i] - self.T[i]), 2)


# ================================================================ 1. A new day
def s1(S):
    T, D = S.T, S.D
    w = sky(x0=1500, w=1700, gid="s1sky") + f'<g id="s1-sun"><circle cx="2560" cy="330" r="74" fill="#FFD66B"/><circle cx="2560" cy="330" r="110" fill="#FFD66B" opacity=".3"/></g>'
    w += skyline(1900, 1300) + ground()
    w += interior(-100, 1800, win=True)
    w += rack("s1-ra", 40, 3, 4, 230, 178) + rack("s1-rb", 860, 3, 4, 230, 178)
    # end wall with an open loading door, seen from inside
    w += (f'<rect x="1640" y="0" width="60" height="{FY-430}" fill="#B9C6D6" stroke="{INK}" stroke-width="4"/>'
          f'<rect x="1560" y="{FY-470}" width="190" height="44" rx="8" fill="{WMS}" stroke="{INK}" stroke-width="4"/>'
          f'<text x="1655" y="{FY-437}" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="30" fill="#fff">LOADING</text>')
    w += truck("s1-tr", 2440, scale=1.45)
    w += motorbike("s1-m1", 1950, scale=1.2, rider=False) + motorbike("s1-m2", 2230, scale=1.2, rider=False)
    path = f'M1150,{FY+30} H3260'
    w += (f'<path id="s1-flow" d="{path}" pathLength="100" fill="none" stroke="{TMS}" stroke-width="16" stroke-dasharray="0 200"/>')
    w += fig("s1-a", "wh_m", 200, box=True, pose=CARRY) + fig("s1-b", "wh_f", 1500, flip=True) + fig("s1-c", "wh_m", 900)
    body = svg(f'<g id="s1-w">{w}</g>')
    js = fr("#s1-w", 0.3, T[1] + 0.9, {"x": 0}, {"x": -1240}, "sine.inOut")
    js += "tl.set('#s1-a-box',{opacity:1},0);\n"
    js += walk("s1-a", 0.0, 5.6, 0, 720) + walk("s1-b", 0.2, 5.0, 0, -520) + walk("s1-c", 0.6, 6.2, 0, 640)
    js += fr("#s1-sun", 0.3, D - 0.4, {"y": 150}, {"y": 0}, "sine.out")
    js += fr("#s1-flow", T[1] + 0.1, 1.9, {"strokeDasharray": "0 200"}, {"strokeDasharray": "100 200"}, "power1.inOut")
    return body, js, [(0.1, "whoosh-short", .0)]


# ================================================================ 2. A new order arrives
def s2(S):
    T, D = S.T, S.D
    rows = "".join(row(f"s2-r{i}", 16 + i * 78, f"<b>SO-10{41-i}</b>&nbsp;&nbsp;{n}", extra="") for i, n in enumerate(["An Phu Mart", "Bao Cafe", "Minh Store"], 1))
    new = row("s2-new", 16, "<b>SO-1041</b>&nbsp;&nbsp;Lan's Mini Mart" + tag("s2-nt", "New order", WMS), op=0, extra=f"border-color:{WMS};background:#EAF1FC")
    got = row("s2-got", 16, "<b>SO-1041</b>&nbsp;&nbsp;Lan's Mini Mart" + tag("s2-gt", "Received", TMS), op=0, extra=f"border-color:{TMS};background:#E8F5F4")
    old = "".join(row(f"s2-o{i}", 16 + i * 78, f"<b>SO-10{41-i}</b>&nbsp;&nbsp;{n}") for i, n in enumerate(["An Phu Mart", "Bao Cafe", "Minh Store"], 1))
    body = svg(office_bg() + ground() + fig("s2-w", "wh_f", 470, FY - 34, 1.7, pose=TYPE) + desk(470, w=420))
    body += mon("s2-m1", 110, 170, 740, 420, "Orders", f'<div class="pn">{rows}{new}</div>', "WMS")
    body += mon("s2-m2", 1070, 170, 740, 420, "Incoming orders", f'<div class="pn">{old}{got}</div>')
    body += svg(link("s2-l", 830, 300, 1090, 300, 90))
    body += (f'<div id="s2-ok" class="abs" style="left:1105px;top:690px;width:670px;height:110px;opacity:0"><div class="card" style="position:relative;width:100%;height:100%;font-size:40px;gap:20px">{check(64)}Sent automatically</div></div>')
    t = T[0] + 0.9
    js = ""
    for i in range(1, 4):
        js += fr(f"#s2-r{i}", t, 0.35, {"y": -78}, {"y": 0})
    js += show("#s2-new", t + 0.15, 0.35, -40) + pop("#s2-nt", t + 0.5)
    for k in range(9):
        js += to("#s2-w-foreR", 0.3 + k * .24, .2, "sine.inOut", rotation=58 if k % 2 else 82, svgOrigin="0 0")
    L = S.at(0, .62)
    js += link_js("s2-l", L, 1.3, .35)
    g = L + 1.55
    for i in range(1, 4):
        js += fr(f"#s2-o{i}", g, 0.35, {"y": -78}, {"y": 0})
    js += show("#s2-got", g + 0.12, 0.35, -40) + pop("#s2-gt", g + 0.4)
    js += pop("#s2-ok", T[1])
    return body, js, [(t + .15, "ping", .3), (g + .1, "chime", .22)]


# ================================================================ 3. Delivery orders
def s3(S):
    T, D = S.T, S.D
    X = [18, 186, 440, 756, 884]
    head = "".join(f'<div class="abs lbl" style="left:{X[i]+18}px;top:12px">{h}</div>' for i, h in enumerate(["Order", "Customer", "Address", "Date", "Status"]))
    rows = ""
    for i, o in enumerate(ORDERS):
        cells = "".join(f'<div class="abs" style="left:{X[j]}px;font-weight:{900 if j==0 else 700}">{v}</div>' for j, v in enumerate(o))
        rows += row(f"s3-r{i}", 56 + i * 92, cells + tag(f"s3-t{i}", "New", WMS), 78, 0)
    body = svg(office_bg() + ground() + fig("s3-d", "delivery", 1318, pose=HOLD, hand=pda_svg("s3-d")))
    body += mon("s3-m", 90, 170, 1090, 620, "Delivery orders", f'<div class="pn">{head}{rows}</div>')
    pr = "".join(row(f"s3-p{i}", 66 + i * 112, f'<div><b style="font-size:30px">{o[1]}</b><br><span class="lbl">{o[2]}</span></div>', 100, 0, "line-height:1.3") for i, o in enumerate(ORDERS))
    body += phone("s3-ph", 1455, 100, "Upcoming deliveries", f'<div id="s3-lit" class="pn" style="opacity:0;padding:0"><div class="lbl" style="margin:16px 22px">Mar 12–13 · 5 orders</div>{pr}</div><div id="s3-dark" class="abs" style="inset:0;background:#1D2633"></div>')
    js = fr("#s3-ph", 0.35, .5, {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0})
    for i in range(5):
        t = T[0] + 0.15 + i * .5
        js += show(f"#s3-r{i}", t, .3, 24) + pop(f"#s3-t{i}", t + .22, .28)
    p = T[1] - 0.15
    js += fade("#s3-dark", p, 0, .25) + fade("#s3-lit", p, 1, .2)
    for i in range(5): js += show(f"#s3-p{i}", p + .25 + i * .3, .3, 24)
    js += tap("s3-d", p + 1.2)
    return body, js, [(p, "notification", .28)]


# ---------------------------------------------------------------- shared by scenes 15 and 4: group tiles
GCOL = ["#DCEBFB", "#DDF3E6", "#FFEBD2"]
GX = lambda g: 122 + g * 244


def tile(pre, g, title, code, left, op=1):
    """One group: ids {pre}-g{g}, {pre}-f{g} (frame), {pre}-c{n} (chips)."""
    chips = "".join(f'<div id="{pre}-c{g*3+k}" class="card" style="left:12px;top:{70 + k*84}px;width:204px;height:72px;background:{GCOL[g]}">{code}{41 + g*3 + k}</div>' for k in range(3))
    return (f'<div id="{pre}-g{g}" class="abs" style="left:{left}px;top:280px;width:228px;height:334px;opacity:{op}"><div id="{pre}-f{g}" class="abs" style="inset:0;border:4px solid {INK};border-radius:20px;background:#F7F9FC">'
            f'<div style="text-align:center;font-size:30px;font-weight:900;margin-top:8px">{title} {g+1}</div></div>{chips}{ok(f"{pre}-ok{g}", 180, -28, 68)}</div>')


# ================================================================ 15 (plays third). Group by delivery staff -> MDO
def s15(S):
    T, D = S.T, S.D
    MX, DX = 90, 960
    body = svg(office_bg() + ground())
    body += mon("s15-m1", MX, 180, 780, 640, "Group by delivery staff", "", "WMS") + mon("s15-m2", MX + DX, 180, 780, 640, "Master delivery orders")
    body += svg(link("s15-l", 840, 400, 1080, 400, 60) + "".join(fig(f"s15-p{g}", "delivery", GX(g) + 114, 792, .98) for g in range(3)))
    body += "".join(tile("s15a", g, "Group", "SO-10", GX(g)) + tile("s15b", g, "MDO", "DO-20", GX(g) + DX, 0) for g in range(3))
    body += (f'<div id="s15-in" class="abs" style="left:{GX(0)+DX}px;top:654px;width:716px;opacity:0"><div class="card" style="position:relative;height:84px;font-size:34px;gap:16px;border-color:{TMS}">{check(52)}Inherited from the WMS</div></div>')
    # scattered start: a loose shuffled grid, kept inside the WMS screen
    spot = [(4, -7), (0, 8), (8, -5), (2, 6), (6, -9), (1, -6), (3, 9), (7, 5), (5, -8)]
    js = ""
    for i, (cell, r) in enumerate(spot):
        g, k = divmod(i, 3); c, q = cell % 3, cell // 3
        x = 135 + c * 245 + (q % 2) * 20 - (GX(g) + 12); y = 290 + q * 105 + (c % 2) * 14 - (280 + 70 + k * 84)
        js += fr(f"#s15a-c{i}", T[0] + .5 + i * .05, .75, {"x": x, "y": y, "rotation": r}, {"x": 0, "y": 0, "rotation": 0}, "power3.inOut")
    for g in range(3):
        js += fr(f"#s15a-f{g}", T[0] + 1.25 + g * .1, .3, {"opacity": 0}, {"opacity": 1}, "none")
        js += show(f"#s15-p{g}", .45 + g * .12, .3, 20)
    n = T[1] + .1
    js += link_js("s15-l", n, 1.0, 1.0)
    for g in range(3): js += fr(f"#s15b-g{g}", n + .4 + g * .3, .7, {"opacity": 0, "x": -260}, {"opacity": 1, "x": 0}, "power3.out")
    e = S.at(1, .62)
    js += pop("#s15-in", e)
    for g in range(3): js += press(f"#s15b-g{g}", e + .5 + g * .15)
    return body, js, [(T[0] + 1.3, "ping", .22), (e, "chime", .22)]


# ================================================================ 4. Stock check and reservation
def s4(S):
    T, D = S.T, S.D
    MX, DX = 90, 960
    body = svg(office_bg() + ground())
    body += mon("s4-m1", MX, 180, 780, 640, "Check and reserve stock", "", "WMS") + mon("s4-m2", MX + DX, 180, 780, 640, "Master delivery orders")
    body += "".join(tile("s4a", g, "Group", "SO-10", GX(g)) + tile("s4b", g, "MDO", "DO-20", GX(g) + DX) for g in range(3))
    body += (f'<div id="s4-gd" class="abs" style="left:{GX(1)}px;top:640px;width:472px;height:112px;border:4px dashed #8C96A3;border-radius:20px;opacity:0"><div class="lbl" style="position:absolute;left:24px;top:32px">Waiting</div></div>')
    body += (f'<div id="s4-warn" class="abs" style="left:{GX(0)}px;top:654px;width:228px;opacity:0"><div class="card" style="position:relative;height:84px;border-color:{RED};color:{RED};font-size:32px">Low stock</div></div>')
    body += (f'<div id="s4-in" class="abs" style="left:{GX(0)+DX}px;top:654px;width:716px;opacity:0"><div class="card" style="position:relative;height:84px;font-size:34px;gap:16px;border-color:{TMS}">{check(52)}Stock reserved, picking can start</div></div>')
    c = S.at(0, .6)
    js = pop("#s4a-ok0", c) + pop("#s4a-ok1", c + .45)
    w = T[1] + .1
    js += pop("#s4-warn", w) + to("#s4a-c8", w, .2, "none", borderColor=RED)
    b = S.at(1, .5)
    js += "tl.set('#s4a-g2',{zIndex:3},0);\n" + fade("#s4-gd", b, 1, .25) + to("#s4a-c8", b + .25, .55, "power2.inOut", x=-32, y=138, borderColor=INK)
    js += fade("#s4b-c8", b + .6, 0, .35) + fade("#s4-warn", max(b + 1.3, w + 2.1), 0, .2)
    g = T[2] + .15
    js += pop("#s4a-ok2", g) + pop("#s4-in", g + .5)
    return body, js, [(c, "ping", .25), (w, "error", .16), (g, "chime", .22)]


# ================================================================ 5. Picking
def s5(S):
    T, D = S.T, S.D
    x0, cw, lh = 420, 270, 205
    stops = [400, 940]                     # worker x at each stop
    w = interior() + ground() + rack("s5-r", x0, 5, 3, cw, lh, skip=((0, 1), (2, 1)))
    shelf = FY - 26 - lh
    bx = [x0 + cw / 2, x0 + 2 * cw + cw / 2]
    for i, x in enumerate(bx):
        w += f'<g id="s5-b{i}">{carton(x-46, shelf-72, 92, 72)}{barcode(x-24, shelf-46, 48, 26)}</g>'
        w += carton(x - 128, shelf - 60, 76, 60) + carton(x + 52, shelf - 60, 76, 60)
    s = 1.3
    cart = st.trolley("s5-k", "Group 1", 6).replace('id="s5-k-code"', 'id="s5-k-code" transform="translate(98,-6)"')
    w += f'<g transform="translate({stops[0]-560},{FY})"><g id="s5-mv"><g transform="translate(76,0) scale({s})">{cart}</g></g></g>'
    w += fig("s5-w", "wh_m", stops[0] - 560, pose=PUSH, hand=pda_svg("s5-w"))
    for i, x in enumerate(bx):
        wx = stops[i]; hx, hy = hand_xy(wx, FY, 1.55, -112, -14, "R", 34)
        w += scan(f"s5-l{i}", hx, hy, x, shelf - 32)
    body = svg(w)
    body += (f'<div id="s5-st" class="abs" style="left:1330px;top:56px;width:500px;height:150px"><div class="card" style="position:relative;width:100%;height:100%;display:block;overflow:hidden">'
             f'<div class="hd" style="background:{TMS};height:52px"><b>TMS</b><span>MDO 1</span></div><div class="row" style="top:64px;height:66px;border:0;font-size:32px">Status{tag("s5-t0","Picking",AMBER)}{tag("s5-t1","Picked",GREEN,0)}</div></div></div>')
    js = ""
    for i in range(3): js += f'tl.set("#s5-k-k{i}",{{opacity:1}},0);\n'
    off = 560
    js += fr("#s5-mv", .1, 1.1, {"x": 0}, {"x": off}, "sine.out") + fr("#s5-w", .1, 1.1, {"x": 0}, {"x": off}, "sine.out") + walk_js("s5-w-sw", .1, 1.2)
    cues = []

    def grab(i, t, wx):
        slot = 3 + i
        px, py = [(8, -140), (68, -140), (128, -140)][i]
        gx = wx + 76 + (px + 29) * s; gy = FY + (py + 28) * s
        j = pose("s5-w", t, {"armR": (-112, -14), "armL": (16, -8)}, .28) + scan_js(f"s5-l{i}", t + .32, .5)
        dx, dy = gx - bx[i], gy - (shelf - 36)
        j += to(f"#s5-b{i}", t + .95, .3, "power2.out", y=-46) + to(f"#s5-b{i}", t + 1.2, .5, "power1.inOut", x=dx, scale=.82, transformOrigin="50% 50%") + to(f"#s5-b{i}", t + 1.25, .45, "power2.in", y=dy)
        j += f'tl.set("#s5-b{i}",{{opacity:0}},{t+1.72:.2f});\ntl.set("#s5-k-k{slot}",{{opacity:1}},{t+1.7:.2f});\n'
        return j + pose("s5-w", t + 1.2, PUSH, .35)
    a = 1.25
    js += grab(0, a, stops[0]); m = a + 1.75
    d2 = off + stops[1] - stops[0]
    js += to("#s5-mv", m, 1.2, "sine.inOut", x=d2) + walk_on("s5-w", m, m + 1.2, d2)
    b = m + 1.25
    js += grab(1, b, stops[1])
    p = max(b + 1.8, S.at(1, .42))
    js += swap("#s5-t0", "#s5-t1", p) + press("#s5-st", p)
    js += to("#s5-mv", p + .35, D + .05 - p, "sine.in", x=d2 + 420) + walk_on("s5-w", p + .35, D + .4, d2 + 420).replace("sine.inOut", "sine.in", 1)
    return body, js, [(a + .35, "ping", .28), (b + .35, "ping", .28), (p, "chime", .24)]


# ================================================================ 6. Checked and ready
def s6(S):
    T, D = S.T, S.D
    w = interior() + ground()
    w += f'<rect x="120" y="{FY+12}" width="860" height="30" rx="8" fill="#FFF3C9" stroke="#D9A400" stroke-width="5" stroke-dasharray="26 16"/>'
    w += f'<rect x="380" y="180" width="320" height="84" rx="14" fill="#FFD23F" stroke="{INK}" stroke-width="5"/><text x="540" y="238" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="44" fill="{INK}">OUTBOUND</text>'
    w += f'<rect x="370" y="{FY-22}" width="340" height="22" rx="3" fill="{C["pal_r"]}" stroke="{INK}" stroke-width="3"/>'
    pos = [(380, 0), (490, 0), (600, 0), (380, 1), (490, 1), (600, 1), (435, 2), (545, 2)]
    for i, (x, l) in enumerate(pos): w += carton(x, FY - 22 - 82 * (l + 1), 106, 80)
    w += fig("s6-a", "wh_m", 215, pose={"armR": (-78, -10)}) + fig("s6-b", "wh_f", 880, flip=True, pose=HOLD, hand=pda_svg("s6-b"))
    body = svg(w)
    for i, (x, l) in enumerate(pos):
        body += f'<div id="s6-n{i}" class="abs" style="left:{x+25}px;top:{FY-22-82*(l+1)+12}px;width:56px;height:56px;border-radius:50%;background:{INK};color:#fff;font-size:32px;font-weight:900;text-align:center;line-height:56px;opacity:0">{i+1}</div>'
    body += f'<div id="s6-ok" class="abs" style="left:390px;top:440px;width:300px;height:92px;opacity:0"><div class="card" style="position:relative;width:100%;height:100%;font-size:36px;gap:14px">{check(54)}8 of 8</div></div>'
    rows = ""
    for i in range(4):
        rows += row(f"s6-r{i}", 24 + i * 100, f"<b>{ORDERS[i][0]}</b>" + tag(f"s6-a{i}", "Picked", AMBER) + tag(f"s6-b{i}", "Ready to ship", GREEN, 0), 84, extra="font-size:32px")
    body += mon("s6-m", 1090, 170, 740, 520, "Delivery orders", f'<div class="pn">{rows}</div>')
    js, step = "", .27
    for i in range(8):
        t = .45 + i * step
        js += pop(f"#s6-n{i}", t, .22) + to("#s6-a-armR", t, .12, "sine.inOut", rotation=-78 - (8 if i % 2 else -6) - (pos[i][1]) * 12, svgOrigin="0 0")
    c = .45 + 8 * step + .15
    js += tap("s6-b", c) + pop("#s6-ok", c + .35) + pose("s6-a", c, {"armR": REST["armR"]})
    for i in range(4): js += swap(f"#s6-a{i}", f"#s6-b{i}", c + .75 + i * .38)
    return body, js, [(c + .3, "click-soft", .4), (c + .8, "chime", .22)]


# ================================================================ 7. Planning the trips
LL = {"2044": (10.8040, 106.6900), "2045": (10.8065, 106.7030), "2046": (10.7950, 106.6975), "2047": (10.7870, 106.7080),
      "2048": (10.7700, 106.7000), "2053": (10.7745, 106.7120), "2050": (10.7640, 106.7080), "2051": (10.7625, 106.7200), "2052": (10.7735, 106.7215)}
LL = dict(sorted(LL.items()))
MOTO = ["2041", "2042", "2043"]                        # MDO 1: one delivery staff member, one kind of vehicle
DC_LL = (10.7800, 106.6720)
BLUE7, ORG7, PUR7 = "#2F7DE1", "#E8650A", "#7C4DCC"


def s7(S):
    """Split by vehicle -> pins from lat/long, grouped by area -> fleet recommendation -> auto / manual -> send."""
    T, D = S.T, S.D
    MX, MY, MW, MH = 330, 144, 1520, 778
    ox, oy = MX + 19, MY + 19 + 60                     # content origin in scene px
    CW, CH, PX, PW = 1482, 680, 884, 580               # content size; right panel x and width
    XY = lambda ll: ((ll[1] - 106.655) / .08 * 860, (10.815 - ll[0]) / .065 * CH)
    P = {k: XY(v) for k, v in LL.items()}
    dc = XY(DC_LL)
    # --- beat 1: motorbike / truck columns
    moto, trk = MOTO, list(LL)
    colbg = lambda x, w, t: f'<div class="abs" style="left:{x}px;top:18px;width:{w}px;height:656px;border-radius:18px;background:#F1F4F8"><div style="font-size:38px;font-weight:900;padding:16px 26px">{t}</div></div>'
    split = colbg(20, 400, "Motorbike") + colbg(444, 1018, "Truck")
    k = 0
    order = sorted(moto + trk)
    js = ""
    for n in order:
        if n in moto:
            i = moto.index(n); x, y, c = 50, 104 + i * 104, "#FFEBD2"
        else:
            i = trk.index(n); x, y, c = 474 + (i % 3) * 326, 104 + (i // 3) * 104, "#DCEBFB"
        split += f'<div id="s7-c{n}" class="card" style="left:{x}px;top:{y}px;width:{340 if n in moto else 306}px;height:84px;background:{c};font-size:40px">DO-{n}</div>'
        sx, sy = 60 + (k % 4) * 350, 130 + (k // 4) * 170      # unsorted start grid
        js += fr(f"#s7-c{n}", .55 + k * .05, .7, {"x": sx - x, "y": sy - y, "rotation": (-4, 3, -2, 4)[k % 4]}, {"x": 0, "y": 0, "rotation": 0}, "power3.inOut")
        k += 1
    split += f'<div id="s7-go" class="btn abs" style="left:50px;top:440px;width:340px;background:{GREEN};font-size:32px;opacity:0">MDO accepted</div>'
    # --- beat 2: map
    m = f'<svg class="abs" style="left:0;top:0" width="860" height="{CH}" viewBox="0 0 860 {CH}"><rect width="860" height="{CH}" fill="#EAF0E4"/>'
    m += f'<path d="M700,-20 C640,120 800,220 760,330 S820,520 790,{CH+20} H880 V-20 Z" fill="#BFDDF2"/>'
    for d in ("M-10,150 L700,60", "M-10,410 L760,330", "M-10,610 L790,500", "M120,-10 L230,700", "M330,-10 L430,700", "M530,-10 L640,700"):
        m += f'<path d="{d}" stroke="#fff" stroke-width="14" fill="none"/>'
    pts = lambda ks: " ".join(f"{P[q][0]:.0f},{P[q][1]:.0f}" for q in ks)
    hull = lambda hid, ks, c: f'<g id="{hid}" opacity="0"><polygon points="{pts(ks)}" fill="{c}" stroke="{c}" stroke-width="92" stroke-linejoin="round"/></g>'
    m += hull("s7-hA0", ["2044", "2045", "2046"], BLUE7) + hull("s7-hA1", ["2044", "2045", "2047", "2046"], BLUE7)
    m += hull("s7-hB", ["2048", "2050"], ORG7) + hull("s7-hC0", ["2047", "2052", "2051", "2053"], PUR7) + hull("s7-hC1", ["2053", "2052", "2051"], PUR7)
    line = lambda i, p, c: f'<polyline id="{i}" points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in p)}" fill="none" stroke="{c}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 15" opacity="0"/>'
    m += line("s7-rA", [dc, P["2044"], P["2045"], P["2046"]], BLUE7) + line("s7-rA2", [P["2046"], P["2047"]], BLUE7)
    m += line("s7-rB", [dc, P["2048"], P["2050"]], ORG7) + line("s7-rC", [P["2050"], P["2051"], P["2052"], P["2053"]], PUR7) + line("s7-rC2", [P["2053"], P["2047"]], PUR7)
    m += (f'<g transform="translate({dc[0]:.0f},{dc[1]:.0f})"><rect x="-44" y="-40" width="88" height="66" rx="10" fill="{INK}"/><path d="M-54,-36 L0,-72 L54,-36 Z" fill="{INK}"/>'
          f'<text y="10" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="36" fill="#fff">DC</text></g>')
    for n, (x, y) in P.items():
        m += (f'<g transform="translate({x:.0f},{y:.0f})"><g id="s7-pin{n}" opacity="0"><path id="s7-pf{n}" d="M0,0 C-8,-16 -24,-24 -24,-42 A24,24 0 1 1 24,-42 C24,-24 8,-16 0,0 Z" fill="#5A6880" stroke="{INK}" stroke-width="3.5"/><circle cy="-42" r="9" fill="#fff"/>'
              f'<rect x="-40" y="5" width="80" height="36" rx="8" fill="#fff" stroke="{INK}" stroke-width="2.5"/><text y="33" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="28" fill="{INK}">{n}</text></g></g>')
    m += "</svg>"
    # right panel a: coordinates
    pa = f'<div class="abs" style="left:{PX}px;top:20px;font-size:34px;font-weight:900">Stops by latitude, longitude</div>'
    for i, (n, (la, lo)) in enumerate(LL.items()):
        pa += (f'<div id="s7-l{n}" class="abs" style="left:{PX}px;top:{82+i*66}px;width:{PW}px;height:56px;border:3px solid #DDE3EC;border-radius:12px;background:#fff;font-size:30px;line-height:49px;opacity:0"><b class="abs" style="left:18px">DO-{n}</b><span class="abs" style="right:18px;font-weight:700">{la:.4f}, {lo:.4f}</span></div>')
    # right panel b: fleet and recommendation
    fleet = [("1-ton truck", 3, 1, .62), ("2-ton truck", 2, 1, .8), ("5-ton truck", 1, 0, 1.0)]
    pb = f'<div class="abs" style="left:{PX}px;top:20px;font-size:34px;font-weight:900">Trucks at this DC</div>'
    for i, (nm, av, use, sc) in enumerate(fleet):
        ic = (f'<svg class="abs" style="left:14px;top:2px" width="140" height="92" viewBox="0 0 140 92"><g transform="translate({70-66*sc:.0f},88) scale({sc})"><rect x="2" y="-78" width="88" height="62" rx="4" fill="#fff" stroke="{INK}" stroke-width="5"/>'
              f'<path d="M90,-56 h22 l18,20 v20 h-40 Z" fill="#BFD8F5" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><circle cx="26" cy="-14" r="12" fill="{INK}"/><circle cx="106" cy="-14" r="12" fill="{INK}"/></g></svg>')
        col = GREEN if use else "#5A6880"
        pb += (f'<div id="s7-f{i}" class="abs" style="left:{PX}px;top:{76+i*112}px;width:{PW}px;height:102px;border:4px solid #DDE3EC;border-radius:16px;background:#fff;opacity:0">{ic}'
               f'<div class="abs" style="left:170px;top:6px;font-size:34px;font-weight:900">{nm}</div><div class="abs lbl" style="left:170px;top:50px;font-size:28px">{av} available</div>'
               f'<div id="s7-u{i}" class="abs" style="right:18px;top:19px;height:56px;line-height:56px;padding:0 24px;border-radius:28px;background:{col};color:#fff;font-size:32px;font-weight:900;opacity:0">{"Use 1" if use else "Skip"}</div></div>')
    pb += f'<div id="s7-chk" class="abs lbl" style="left:{PX}px;top:416px;width:{PW}px;line-height:1.35;opacity:0"><b style="color:{INK}">Also checked:</b> weight, volume, delivery windows, driver hours, truck bans</div>'
    pb += (f'<div id="s7-rec" class="abs" style="left:{PX}px;top:512px;width:{PW}px;height:156px;border-radius:20px;background:{TMS};color:#fff;padding:18px 28px;opacity:0"><div style="font-size:32px;font-weight:700">Recommended: lowest cost</div>'
           f'<div style="font-size:50px;font-weight:900;line-height:1.3">Use 2 of 6 trucks</div></div>')
    # right panel c: the two trips
    seg = lambda i, x, t: f'<div class="abs" style="left:{x}px;top:0;width:286px;height:60px;line-height:60px;text-align:center;font-size:32px;font-weight:900">{t}</div>'
    pc = (f'<div class="abs" style="left:{PX}px;top:14px;width:{PW}px;height:60px;border-radius:30px;background:#DDE3EC"><div id="s7-sw" class="abs" style="left:4px;top:4px;width:284px;height:52px;border-radius:26px;background:#fff;border:3px solid {INK}"></div>'
          + seg(0, 3, "Automatic") + seg(1, 291, "Manual") + "</div>")
    TA, TB, TC = ["2044", "2045", "2046"], ["2048", "2050"], ["2053", "2051", "2052", "2047"]
    CARD = [(94, 192, "Driver 1 · 1-ton truck", BLUE7, "70%", "92%"), (304, 278, "Driver 2 · 2-ton truck", INK, "99%", "88%")]
    ROWY = [94 + 106, 304 + 106, 304 + 188]             # one row per trip; driver 2 carries two trips
    slot = lambda t, i: (PX + 158 + i * 104, ROWY[t])
    for t, (y, h, nm, c, p0, p1) in enumerate(CARD):
        pc += (f'<div class="abs" style="left:{PX}px;top:{y}px;width:{PW}px;height:{h}px;border:4px solid {INK};border-radius:18px;background:#fff"><div class="abs" style="left:18px;top:10px;font-size:32px;font-weight:900">{nm}</div>'
               f'<div id="s7-q{t}a" class="abs" style="right:18px;top:8px;font-size:36px;font-weight:900">{p0}</div><div id="s7-q{t}b" class="abs" style="right:18px;top:8px;font-size:36px;font-weight:900;opacity:0">{p1}</div>'
               f'<div class="abs" style="left:18px;top:62px;width:536px;height:24px;border-radius:12px;background:#E3E8EF;overflow:hidden"><div id="s7-bar{t}" style="width:536px;height:24px;background:{TMS};transform-origin:0 50%"></div></div></div>')
    for t, (nm, c, bgc, ks) in enumerate([("TR-018", BLUE7, "#DCEBFB", TA), ("TR-019", ORG7, "#FFEBD2", TB), ("TR-020", PUR7, "#EBE2FA", TC)]):
        pc += f'<div id="s7-n{t}" class="abs" style="left:{PX+18}px;top:{ROWY[t]}px;width:128px;height:62px;line-height:62px;border-radius:12px;background:{c if t != 1 else "#B84E05"};color:#fff;font-size:28px;font-weight:900;text-align:center">{nm}</div>'
        for i, n in enumerate(ks):
            x, y = slot(t, i)
            pc += f'<div id="s7-k{n}" class="card" style="left:{x}px;top:{y}px;width:96px;height:62px;font-size:30px;border-width:3px;background:{bgc}">{n}</div>'
    pc += (f'<div id="s7-btn" class="btn abs" style="left:{PX}px;top:596px;width:{PW}px;height:72px;line-height:72px;background:{ORANGE};color:{INK}">Send trips</div>'
           f'<div id="s7-sent" class="btn abs" style="left:{PX}px;top:596px;width:{PW}px;height:72px;line-height:72px;background:{GREEN};opacity:0">Sent to 2 drivers</div>')
    layer = lambda i, h, o=0: f'<div id="{i}" class="abs" style="inset:0;opacity:{o}">{h}</div>'
    content = f'<div class="abs" style="left:0;top:60px;width:{CW}px;height:{CH}px;overflow:hidden">{layer("s7-split", split, 1)}{layer("s7-map", m)}{layer("s7-pa", pa)}{layer("s7-pb", pb)}{layer("s7-pc", pc)}</div>'
    body = svg(office_bg() + ground() + fig("s7-d", "dispatcher", 165, scale=1.8)) + mon("s7-m", MX, MY, MW, MH, "Trip planning", content) + cursor("s7-c")
    # ---------------- motion
    js += pose("s7-d", .3, {"armR": (-112, 6)}, .5)
    g = S.at(0, .62)
    js += pop("#s7-go", g)
    for i, n in enumerate(moto): js += to(f"#s7-c{n}", g + i * .08, .25, "power1.out", backgroundColor="#DDF3E6")
    a = T[1] - .1                                       # map + coordinates
    js += fade("#s7-split", a, 0, .25) + fade("#s7-map", a + .15, 1, .3) + fade("#s7-pa", a + .15, 1, .3)
    for i, n in enumerate(LL):
        t = a + .5 + i * .2
        js += show(f"#s7-l{n}", t, .22, 14) + fr(f"#s7-pin{n}", t + .05, .3, {"opacity": 0, "y": -50}, {"opacity": 1, "y": 0}, "back.out(1.7)")
    c = max(S.at(1, .42), a + 2.5)                      # nearby stops become groups
    for hid, ks, col, bgc, dt in (("s7-hA0", TA, BLUE7, "#EAF2FD", 0), ("s7-hB", TB, ORG7, "#FFF1E4", .5), ("s7-hC0", TC, PUR7, "#F3EDFC", 1.0)):
        js += to("#" + hid, c + dt, .45, "power1.out", opacity=.26)
        for n in ks: js += to(f"#s7-pf{n}", c + dt, .25, "none", fill=col) + to(f"#s7-l{n}", c + dt, .25, "none", borderColor=col, backgroundColor=bgc)
    f = T[2] - .1                                       # fleet
    js += fade("#s7-pa", f, 0, .2) + fade("#s7-pb", f + .15, 1, .2)
    for i in range(3): js += show(f"#s7-f{i}", f + .25 + i * .3, .3, 20)
    js += show("#s7-chk", S.at(2, .24), .3, 14)
    r = S.at(2, .62)
    js += pop("#s7-rec", r)
    for i in range(3):
        js += pop(f"#s7-u{i}", r + .5 + i * .22)
        js += to(f"#s7-f{i}", r + .5 + i * .22, .25, "none", **({"borderColor": GREEN, "backgroundColor": "#EDF9F1"} if i < 2 else {"borderColor": "#C3CCD8"}))
    p = T[3] - .15                                      # trips: automatic
    js += fade("#s7-pb", p, 0, .2) + fade("#s7-pc", p + .15, 1, .25)
    for t, (v0, v1) in enumerate(((.70, .92), (.99, .88))): js += fr(f"#s7-bar{t}", p + .2, .7, {"scaleX": 0}, {"scaleX": v0}, "power2.out")
    for rid in ("rA", "rB", "rC", "rC2"): js += fade(f"#s7-{rid}", p + .4, 1, .35)
    h = S.at(3, .56)                                    # "...or adjust it by hand"
    js += to("#s7-sw", h, .3, "power2.inOut", x=288)
    x0, y0 = slot(2, 3); x1, y1 = slot(0, 3)
    cx, cy = ox + x0 + 62, oy + y0 + 34
    js += fr("#s7-c", h - .15, .45, {"opacity": 0, "x": cx + 60, "y": cy + 130}, {"opacity": 1, "x": cx, "y": cy})
    d = h + .5
    js += "tl.set('#s7-k2047',{zIndex:5},0);\n" + to("#s7-k2047", d, .85, x=x1 - x0, y=y1 - y0) + to("#s7-c", d, .85, x=cx + x1 - x0, y=cy + y1 - y0)
    e = d + .85
    js += to("#s7-k2047", e, .2, "none", backgroundColor="#DCEBFB") + to("#s7-pf2047", e, .25, "none", fill=BLUE7)
    js += to("#s7-hA0", e, .3, "none", opacity=0) + to("#s7-hC0", e, .3, "none", opacity=0) + to("#s7-hA1", e, .3, "none", opacity=.26) + to("#s7-hC1", e, .3, "none", opacity=.26)
    js += fade("#s7-rC2", e, 0, .2) + fade("#s7-rA2", e + .1, 1, .25)
    for t, v1 in enumerate((.92, .88)): js += to(f"#s7-bar{t}", e, .4, "power2.out", scaleX=v1) + fade(f"#s7-q{t}a", e, 0, .1) + fade(f"#s7-q{t}b", e + .1, 1, .15)
    v = max(T[4] + .2, e + .6)                          # "one driver can carry several trips"
    for t in (1, 2): js += to(f"#s7-n{t}", v + (t - 1) * .25, .2, "power2.out", scale=1.14) + to(f"#s7-n{t}", v + .55 + (t - 1) * .25, .25, scale=1)
    b = max(S.at(4, .62), v + 1.2)
    js += to("#s7-c", b - .6, .5, x=ox + PX + 330, y=oy + 640) + press("#s7-c", b) + press("#s7-btn", b)
    js += fade("#s7-btn", b + .1, 0, .06) + fade("#s7-sent", b + .15, 1, .15) + fade("#s7-c", b + 1.0, 0) + pose("s7-d", b + .2, {"armR": REST["armR"]})
    return body, js, [(g, "ping", .2), (c, "ping", .22), (r, "chime", .22), (e, "click-soft", .45), (b, "click-soft", .5)]


# ================================================================ 8. Driver accepts
def s8(S):
    T, D = S.T, S.D
    w = sky(gid="s8sky") + skyline() + ground() + warehouse_wall(-300, 700, -60, 330, sign="")
    w += f'<g transform="translate(0,0)">{truck("s8-tr", 620, scale=1.75)}</g>'
    for i, (x, y) in enumerate([(0, 0), (1, 0), (0, 1)]):
        w += f'<g>{carton(300 + x*92, FY-68*(y+1), 88, 66)}</g>'
    w += fig("s8-d", "driver", 540, scale=1.75, pose=HOLD, hand=pda_svg("s8-d"))
    body = svg(w)
    kv = lambda i, a, b: f'<div id="s8-k{i}" style="opacity:0;margin-bottom:22px"><div class="lbl">{a}</div><div class="big">{b}</div></div>'
    inner = (f'<div class="pn"><div class="lbl">2 trips</div><div class="big" style="margin-bottom:22px;font-size:38px">TR-019, TR-020</div>' + kv(0, "Orders", "5 orders") + kv(1, "Load", "1,760 kg (88%)") +
             f'<div style="position:relative;height:80px;margin-top:20px"><div id="s8-btn" class="btn abs" style="left:0;right:0;background:{ORANGE};color:{INK}">Accept trips</div><div id="s8-acc" class="btn abs" style="left:0;right:0;background:{GREEN};opacity:0">Trips accepted</div></div></div>')
    body += phone("s8-ph", 1400, 150, "New trips", inner, w=440, h=690)
    js = fr("#s8-ph", .3, .5, {"opacity": 0, "y": 70}, {"opacity": 1, "y": 0})
    # script order: he sees the numbers, accepts, opens the door
    js += pop("#s8-k0", .75) + pop("#s8-k1", 1.05)
    a = S.at(0, .16) + .55
    js += tap("s8-d", a - .3) + press("#s8-btn", a) + fade("#s8-btn", a + .1, 0, .06) + fade("#s8-acc", a + .15, 1, .15)
    d = a + 1.1
    js += pose("s8-d", d, {"armR": (-96, -6)}, .4) + fr("#s8-tr-door", d + .4, .55, {"scaleX": 0}, {"scaleX": 1}, "power2.out", svgOrigin="0 0")
    js += pose("s8-d", d + 1.1, HOLD, .4)
    js += to("#s8-k0", S.at(0, .52), .2, "power1.out", scale=1.1, color=TMS, transformOrigin="0% 50%") + to("#s8-k0", S.at(0, .70), .25, scale=1)
    js += to("#s8-k1", S.at(0, .74), .2, "power1.out", scale=1.05, color=TMS, transformOrigin="0% 50%") + to("#s8-k1", S.at(0, .97), .25, scale=1)
    return body, js, [(.4, "notification", .28), (a, "click-soft", .5), (d + .5, "whoosh-short", .2)]


# ================================================================ 9. Pickup: delivery staff -> driver
def s9(S):
    T, D = S.T, S.D
    w = sky(gid="s9sky") + skyline(500, 1420) + ground() + warehouse_wall(-200, 760, 40, 420, 440, top=250)
    tx, ts, off = 1405, 1.28, 590
    w += truck("s9-tr", tx, scale=ts, driver=True).replace('id="s9-tr-drv"', 'id="s9-tr-drv" opacity="0"')
    w += fig("s9-w", "wh_m", 130, pose={"armR": (-70, -10)})
    k = 1.25
    big = [(12, -28 - 66, 88, 66), (104, -28 - 66, 88, 66), (58, -28 - 132, 88, 66)]       # on the trolley, for the truck
    hx = 370
    cartsvg = st.trolley("s9-k", "", 0); cartsvg = cartsvg[:cartsvg.index('<g id="s9-k-code">')] + "</g>"
    w += f'<g transform="translate({hx},{FY})"><g id="s9-mv"><g transform="scale({k})">{cartsvg}' + "".join(f'<g id="s9-b{i}">{carton(*b)}</g>' for i, b in enumerate(big)) + "</g></g></g>"
    w += fig("s9-d", "delivery", hx - 74, pose=HOLD, hand=pda_svg("s9-d"))
    w += fig("s9-v", "driver", 1310, flip=True)
    mx = 900
    w += motorbike("s9-m", mx, scale=1.3, rider_op=0, parcels=2, parcel_op=0)
    sm = [(668, 0, 75, 55), (673, 1, 65, 49)]                                              # parcels, for the motorbike
    for i, (x, l, bw, bh) in enumerate(sm): w += f'<g id="s9-p{i}">{carton(x, FY - 55 - 49 * l, bw, bh)}</g>'
    body = svg(w)
    ids = [(hx + (b[0] + b[2] / 2) * k, FY + b[1] * k + 14) for b in big] + [(x + bw / 2, FY - 55 - 49 * l + (2 if l == 0 else -1)) for x, l, bw, bh in sm]
    for i, (x, y) in enumerate(ids):
        body += f'<div id="s9-n{i}" class="abs" style="left:{x-25:.0f}px;top:{y:.0f}px;width:50px;height:50px;border-radius:50%;background:{INK};color:#fff;font-size:30px;font-weight:900;text-align:center;line-height:50px;opacity:0">{i+1}</div>'
    body += phone("s9-ph", 640, 90, "Pickup", f'<div class="pn"><div class="lbl">Goods checked</div><div class="big">5 of 5 boxes</div><div style="position:relative;margin-top:24px"><div id="s9-btn" class="btn abs" style="left:0;right:0;background:{ORANGE};color:{INK};font-size:30px">Confirm pickup</div><div id="s9-done" class="btn abs" style="left:0;right:0;background:{GREEN};font-size:30px;opacity:0">Pickup complete</div></div></div>', w=380, h=410, op=0)
    body += f'<div id="s9-ho" class="abs" style="left:1130px;top:250px;width:430px;height:92px;opacity:0"><div class="card" style="position:relative;width:100%;height:100%;font-size:36px;gap:16px">{check(54)}Handed to driver</div></div>'
    rows = "".join(row(f"s9-r{i}", 18 + i * 84, f"<b>{ORDERS[i][0]}</b>" + tag(f"s9-a{i}", "Ready", AMBER) + tag(f"s9-s{i}", "Shipped", GREEN, 0), 70, extra="font-size:30px") for i in range(3))
    body += mon("s9-m1", 1130, 90, 640, 380, "Shipments", f'<div class="pn">{rows}</div>', "WMS", op=0)
    js = ""
    for i in range(5): js += pop(f"#s9-n{i}", .55 + i * .28, .22)
    js += show("#s9-ph", 1.4, .4, 40)
    c = 2.4
    js += tap("s9-d", c - .3) + press("#s9-btn", c) + fade("#s9-btn", c + .1, 0, .06) + fade("#s9-done", c + .15, 1, .15) + pose("s9-w", c, {"armR": REST["armR"]})
    for i in range(5): js += fade(f"#s9-n{i}", c + .4, 0, .15)
    l = c + .65
    for i, (x, lv, bw, bh) in enumerate(sm):                                                # onto the rack of the bike
        px, py = [(-108, -122), (-104, -160)][i]
        dx, dy = mx + px * 1.3 - x, py * 1.3 + 55 + 49 * lv
        t = l + i * .3
        js += to(f"#s9-p{i}", t, .6, "power1.inOut", x=dx) + to(f"#s9-p{i}", t, .3, "power2.out", y=dy - 40) + to(f"#s9-p{i}", t + .3, .3, "power2.in", y=dy)
        js += f'tl.set("#s9-p{i}",{{opacity:0}},{t+.61:.2f});\ntl.set("#s9-m-p{i}",{{opacity:1}},{t+.6:.2f});\n'
    h = T[1] - .35                                                                          # trolley to the driver
    js += pose("s9-d", h - .1, PUSH, .3) + to("#s9-mv", h, 1.4, "sine.inOut", x=off) + walk_on("s9-d", h, h + 1.4, off)
    js += fade("#s9-ph", h + .3, 0, .25)
    js += fr("#s9-tr-door", h + .7, .35, {"scaleX": 0}, {"scaleX": 1}, "power2.out", svgOrigin="0 0")
    a = h + 1.45
    js += pose("s9-v", a - .2, {"armR": (-72, -14), "armL": (66, 14)}, .3)
    for q, i in enumerate((2, 1, 0)):                                                       # driver takes each box and loads it
        bx, by, bw, bh = big[i]; t = a + q * .42
        gx = (tx + 30 - (hx + off)) / k - bx; gy = -190 / k - by
        js += to(f"#s9-b{i}", t, .62, "power1.inOut", x=gx) + to(f"#s9-b{i}", t, .3, "power2.out", y=gy - 26) + to(f"#s9-b{i}", t + .3, .32, "power2.in", y=gy) + fade(f"#s9-b{i}", t + .52, 0, .12)
    e = a + 1.6
    js += pop("#s9-ho", e - .25) + pose("s9-v", e - .1, REST, .3)
    js += fade("#s9-d", e + .1, 0, .2) + fade("#s9-m-rider", e + .15, 1, .2) + to("#s9-tr-door", e, .3, scaleX=0, svgOrigin="0 0")
    js += fade("#s9-v", e + .45, 0, .2) + fade("#s9-tr-drv", e + .5, 1, .2)
    m = max(T[2] - .1, e + 1.05)
    js += fade("#s9-ho", m, 0, .2) + show("#s9-m1", m + .15, .35, 30)
    js += to("#s9-tr", e + .9, 1.9, "power2.in", x=900) + to("#s9-m", e + 1.3, 2.0, "power2.in", x=1300) + fade("#s9-mv", e + 1.0, 0, .3)
    js += pose("s9-w", e + 1.0, {"armR": (-150, -24)}, .3)
    sh = max(S.at(2, .45), m + .9)
    for i in range(3): js += swap(f"#s9-a{i}", f"#s9-s{i}", sh + i * .22)
    return body, js, [(c, "click-soft", .5), (e - .25, "ping", .25), (sh, "chime", .24)]


# ================================================================ 10. Drop-off point
def s10(S):
    T, D = S.T, S.D
    w = sky(gid="s10sky") + skyline() + ground(col="#D9DEE6")
    w += f'<rect x="-10" y="{FY+92}" width="1940" height="8" fill="#fff"/>'
    w += (f'<rect x="70" y="{FY-420}" width="16" height="420" fill="#5D7290" stroke="{INK}" stroke-width="3"/><rect x="560" y="{FY-420}" width="16" height="420" fill="#5D7290" stroke="{INK}" stroke-width="3"/>'
          f'<rect x="86" y="{FY-330}" width="474" height="330" fill="#EEF3F8"/><rect x="30" y="{FY-470}" width="590" height="96" rx="14" fill="{TMS}" stroke="{INK}" stroke-width="5"/>'
          f'<text x="325" y="{FY-404}" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="52" fill="#fff">Drop-off point</text>')
    tx = 1060
    w += truck("s10-tr", tx, scale=1.6, driver=True)
    pos = [(596, 0), (698, 0), (647, 1)]
    for i, (x, l) in enumerate(pos): w += f'<g id="s10-b{i}" opacity="0">{carton(x, FY-76*(l+1), 98, 74)}</g>'
    w += fig("s10-d", "driver", 890, flip=True, pose=HOLD, hand=pda_svg("s10-d"), op=0) + fig("s10-o", "delivery", 330, pose=HOLD, hand=pda_svg("s10-o"))
    body = svg(w)

    def note(nid, x, who, what, col):
        return (f'<div id="{nid}" class="abs" style="left:{x}px;top:170px;width:560px;height:150px;opacity:0"><div class="card" style="position:relative;width:100%;height:100%;display:block;overflow:hidden">'
                f'<div class="hd" style="background:{TMS};height:54px"><b>{who}</b></div><div style="font-size:38px;padding:14px 24px">{what}</div></div>{ok(nid+"-ok", 470, 62, 72)}</div>')
    body += note("s10-n1", 1000, "Driver app", "Arrived, 3 boxes", 0) + note("s10-n2", 340, "Delivery staff app", "3 boxes accepted", 0)
    js = fr("#s10-tr", .05, 1.5, {"x": -1900}, {"x": 0}, "power2.out")
    js += fade("#s10-tr-drv", 1.6, 0, .15) + fade("#s10-d", 1.65, 1, .2) + tap("s10-d", 1.85) + show("#s10-n1", 1.9, .3, 24)
    js += fr("#s10-tr-door", 2.4, .35, {"scaleX": 0}, {"scaleX": 1}, "power2.out", svgOrigin="0 0")
    js += pose("s10-d", 2.7, {"armL": (62, 16)}, .3)
    for i, (x, l) in enumerate(pos):
        y0 = FY - 76 * (l + 1); t = 2.85 + i * .7
        js += f'tl.set("#s10-b{i}",{{x:{tx-60-x},y:{FY-230-y0}}},0);\n' + fade(f"#s10-b{i}", t, 1, .1)
        js += to(f"#s10-b{i}", t, .75, "power1.inOut", x=0) + to(f"#s10-b{i}", t, .3, "power1.out", y=FY - 300 - y0) + to(f"#s10-b{i}", t + .3, .45, "power2.in", y=0)
    js += pose("s10-d", 5.2, {"armL": REST["armL"]}, .35)
    js += pose("s10-o", 5.3, {"armL": (-60, -30)}, .3)
    a = max(5.7, S.at(0, .9))
    js += pose("s10-o", a, {"armL": REST["armL"]}, .3) + show("#s10-n2", a, .3, 24)
    js += pop("#s10-n1-ok", S.at(1, .15)) + tap("s10-d", S.at(1, 0)) + pop("#s10-n2-ok", S.at(1, .45)) + tap("s10-o", S.at(1, .3))
    # second way: straight to the customer, the driver delivers
    w = sky(gid="s10sky2") + skyline() + ground() + shop(60, 760, "Bao Cafe", awn="#3FA796")
    w += truck("s10-t2", 1080, scale=1.6) + fig("s10-c2", "shop_m", 420, scale=1.6) + fig("s10-d2", "driver", 960, scale=1.6, flip=True, box=True, pose=CARRY)
    w += f'<g id="s10-x2" opacity="0">{carton(500, FY-78, 104, 78)}</g>'
    body += f'<div id="s10-two" class="abs" style="inset:0;opacity:0">{svg(w)}{note("s10-n3", 1000, "Driver app", "Same delivery steps", 0)}</div>'
    k = T[2] - .15
    js += "tl.set('#s10-d2-box',{opacity:1},0);\n" + fade("#s10-n1", k - .15, 0, .12) + fade("#s10-n2", k - .15, 0, .12) + fade("#s10-two", k, 1, .35)
    js += to("#s10-d2", k + .5, 1.5, "sine.inOut", x=-290) + walk_js("s10-d2-sw", k + .5, k + 2.0)
    h = k + 2.1
    js += pose("s10-c2", h - .2, {"armR": (-70, -25)}, .3) + f"tl.set('#s10-d2-box',{{opacity:0}},{h:.2f});\ntl.set('#s10-x2',{{opacity:1}},{h:.2f});\ntl.set('#s10-x2',{{x:110,y:-85}},0);\n"
    js += to("#s10-x2", h, .4, "power2.in", x=0, y=0) + pose("s10-d2", h + .1, {"armL": REST["armL"], "armR": REST["armR"]}, .3) + pose("s10-c2", h + .4, {"armR": REST["armR"]}, .3)
    js += show("#s10-n3", h + .2, .3, 24) + pop("#s10-n3-ok", h + .6)
    return body, js, [(h + .6, "chime", .2), (2.0, "ping", .26), (S.at(1, .45), "chime", .24)]


# ================================================================ 11. Delivery to the customer
def s11(S):
    T, D = S.T, S.D
    w = sky(gid="s11sky") + skyline() + ground() + shop(430, 830, "Lan's Mini Mart")
    w += motorbike("s11-m", 190, scale=1.25, rider=False, parcels=0)
    w += fig("s11-s", "shop_f", 1010, scale=1.6, grin=True)
    w += fig("s11-d", "delivery", 330, scale=1.6, box=True, pose=CARRY)
    w += f'<g id="s11-bx" opacity="0">{carton(835, FY-78, 104, 78)}</g><g id="s11-bx2" opacity="0">{carton(842, FY-144, 90, 66)}</g>'
    w += (f'<g id="s11-cash" opacity="0"><rect x="905" y="{FY-160}" width="92" height="50" rx="6" fill="#9ED8B4" stroke="{INK}" stroke-width="3.5"/><circle cx="951" cy="{FY-135}" r="14" fill="#fff" stroke="{INK}" stroke-width="3"/></g>')
    w += (f'<g id="s11-cam" opacity="0" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><path d="M770,{FY-200} v-40 h40 M970,{FY-240} h40 v40 M1010,{FY-20} v40 h-40 M810,{FY+20} h-40 v-40"/></g>'
          f'<rect id="s11-fl" x="770" y="{FY-240}" width="240" height="260" rx="16" fill="#fff" opacity="0"/>')
    body = svg(w)
    st_ = lambda i, y, txt: (f'<div class="abs" style="left:22px;right:22px;top:{y}px;height:84px;font-size:32px;font-weight:900;line-height:84px;border-bottom:3px solid #E3E8EF">{txt}</div>' + ok(f"s11-o{i}", 338, y + 14, 56))
    inner = (f'<div class="abs" style="inset:60px 0 0 0"><div class="lbl" style="position:absolute;left:22px;top:18px">DO-2041 · Lan\'s Mini Mart</div>'
             + st_(0, 58, '<span id="s11-ci">Check in</span>') + st_(1, 146, "Hand over goods") + st_(2, 234, "Take photos") +
             f'<div id="s11-th" class="abs" style="left:22px;top:328px;display:flex;gap:16px;opacity:0"><svg width="176" height="104" viewBox="0 0 176 104"><rect width="176" height="104" rx="10" fill="#DCE6F2"/><path d="M60,14 h56 v76 h-56 Z" fill="#fff" stroke="{INK}" stroke-width="3"/><path d="M70,32 h36 M70,46 h36 M70,60 h24" stroke="#8C96A3" stroke-width="5"/></svg>'
             f'<svg width="176" height="104" viewBox="0 0 176 104"><rect width="176" height="104" rx="10" fill="#DCE6F2"/>{carton(54,50,70,44)}{carton(60,16,56,34)}</svg></div>'
             f'<div class="abs" style="left:22px;right:22px;top:446px"><div class="lbl">Cash on delivery</div><div class="big" id="s11-cod">1,250,000 ₫</div></div>' + ok("s11-o3", 338, 462, 56) +
             f'<div id="s11-btn" class="btn abs" style="left:22px;right:22px;top:566px;background:#66758C">In progress</div><div id="s11-fin" class="btn abs" style="left:22px;right:22px;top:566px;background:{GREEN};opacity:0">Completed</div></div>')
    body += phone("s11-ph", 1380, 90, "Delivery", inner, w=460, h=840)
    at = lambda f: S.at(0, f)
    js = 'tl.set("#s11-d-box",{opacity:1},0);\n' + walk("s11-d", .1, 1.5, 0, 420)
    js += pose("s11-s", 1.2, {"armL": (130, 10)}, .3) + pose("s11-s", 1.9, {"armL": REST["armL"]}, .3)
    c = at(.2)
    js += press("#s11-ci", c) + pop("#s11-o0", c + .1)
    h = at(.33)
    js += pose("s11-s", h - .1, {"armL": (70, 20)}, .3)
    js += f'tl.set("#s11-d-box",{{opacity:0}},{h+.3:.2f});\ntl.set("#s11-bx",{{opacity:1}},{h+.3:.2f});\n'
    js += f'tl.set("#s11-bx",{{x:-80,y:-85}},0);\n' + to("#s11-bx", h + .3, .4, "power2.in", x=0, y=0) + pose("s11-d", h + .3, {"armL": REST["armL"], "armR": (-60, -20)}, .3)
    js += fr("#s11-bx2", h + .75, .35, {"opacity": 0, "y": -70}, {"opacity": 1, "y": 0}, "power2.in") + pop("#s11-o1", h + .8) + pose("s11-s", h + .8, {"armL": REST["armL"]}, .3)
    p = at(.6)
    js += fade("#s11-cam", p - .25, 1, .15) + fr("#s11-fl", p, .35, {"opacity": .95}, {"opacity": 0}, "power2.out", immediateRender=False) + fade("#s11-cam", p + .35, 0, .15)
    js += pop("#s11-th", p + .2) + pop("#s11-o2", p + .4)
    k = at(.84)
    js += pose("s11-s", k - .4, {"armL": (62, 14)}, .3) + fade("#s11-cash", k - .2, 1, .15) + to("#s11-cash", k, .55, "power1.inOut", x=-105) + fade("#s11-cash", k + .65, 0, .2)
    js += pop("#s11-o3", k + .55) + pose("s11-s", k + .6, {"armL": REST["armL"]}, .3) + pose("s11-d", k + .8, {"armR": REST["armR"]}, .3)
    f = T[1] + .25
    js += press("#s11-btn", f) + fade("#s11-btn", f + .1, 0, .06) + fade("#s11-fin", f + .15, 1, .15)
    js += pose("s11-s", f + .2, {"armR": (-128, -20)}, .3) + fade("#s11-s-grin", f + .1, 1, .15)
    for i in range(3): js += to("#s11-s-foreR", f + .55 + i * .22, .2, "sine.inOut", rotation=-50 if i % 2 == 0 else -8, svgOrigin="0 0")
    return body, js, [(c, "click-soft", .45), (p, "click-soft", .5), (f + .15, "chime", .26)]


# ================================================================ 12. Partial delivery
def s12(S):
    T, D = S.T, S.D
    w = sky(gid="s12sky") + skyline() + ground() + shop(60, 830, "Minh Store", awn="#3FA796")
    w += fig("s12-c", "shop_m", 330, scale=1.6) + fig("s12-d", "delivery", 850, scale=1.6, flip=True, pose=HOLD, hand=pda_svg("s12-d"))
    w += carton(440, FY - 80, 104, 78) + carton(548, FY - 80, 104, 78) + f'<g id="s12-b">{carton(494, FY-160, 104, 78)}</g>'
    body = svg(w)
    opt = lambda i, t: f'<div id="s12-o{i}" class="abs" style="left:22px;right:22px;top:{270+i*76}px;height:64px;border:4px solid #C9D3E0;border-radius:14px;font-size:30px;font-weight:700;line-height:56px;padding-left:20px">{t}</div>'
    inner = (f'<div class="abs" style="inset:60px 0 0 0"><div class="lbl" style="position:absolute;left:22px;top:16px">DO-2043 · Minh Store</div><div class="lbl abs" style="left:22px;top:66px">Delivered boxes</div>'
             f'<div class="abs" style="left:22px;right:22px;top:106px;height:96px;border-radius:16px;background:#F1F4F8"></div>'
             f'<div id="s12-mi" class="abs" style="left:34px;top:118px;width:90px;height:72px;border-radius:12px;background:{INK};color:#fff;font-size:52px;font-weight:900;text-align:center;line-height:66px">−</div>'
             f'<div id="s12-q3" class="abs" style="left:150px;width:200px;top:118px;font-size:50px;font-weight:900;text-align:center;line-height:72px">3 of 3</div><div id="s12-q2" class="abs" style="left:150px;width:200px;top:118px;font-size:50px;font-weight:900;text-align:center;line-height:72px;color:{AMBER};opacity:0">2 of 3</div>'
             f'<div class="lbl abs" style="left:22px;top:222px">Reason</div>{opt(0,"Wrong item")}{opt(1,"Damaged box")}{opt(2,"Not needed")}'
             f'<div id="s12-btn" class="btn abs" style="left:22px;right:22px;top:536px;background:{ORANGE};color:{INK}">Confirm</div><div id="s12-fin" class="btn abs" style="left:22px;right:22px;top:536px;background:{AMBER};opacity:0;font-size:32px">Partially delivered</div></div>')
    body += phone("s12-ph", 1380, 100, "Update delivery", inner, w=460, h=800)
    for i, (t, nx) in enumerate([("Partial delivery", "Rest goes back to stock"), ("Return", "Goods go back to stock"), ("New delivery date", "Back to trip planning")]):
        body += f'<div id="s12-k{i}" class="abs" style="left:950px;top:{170+i*136}px;width:390px;height:120px;opacity:0"><div class="card" style="position:relative;width:100%;height:100%;font-size:34px;flex-direction:column">{t}<div class="lbl" style="font-size:28px">{nx}</div></div></div>'
    a = .55
    js = pose("s12-c", a - .2, {"armR": (-70, -25)}, .3) + to("#s12-b", a, .35, "power2.out", y=-60) + to("#s12-b", a + .3, .6, "power1.inOut", x=196) + to("#s12-b", a + .65, .4, "power2.in", y=80) + pose("s12-c", a + .6, {"armR": REST["armR"]}, .3)
    js += pop("#s12-k0", S.at(0, .02)) + pop("#s12-k1", S.at(0, .18)) + pop("#s12-k2", S.at(0, .30))
    q = max(a + 1.2, S.at(0, .16))
    js += press("#s12-mi", q) + fade("#s12-q3", q + .1, 0, .08) + pop("#s12-q2", q + .14, .25) + tap("s12-d", q - .3)
    r = S.at(0, .5)
    js += to("#s12-o1", r, .2, "power1.out", borderColor=TMS, backgroundColor="#DDF1EF") + press("#s12-o1", r)
    f = S.at(0, .72)
    js += tap("s12-d", f - .3) + press("#s12-btn", f) + fade("#s12-btn", f + .1, 0, .06) + fade("#s12-fin", f + .15, 1, .15)
    return body, js, [(q, "click-soft", .45), (r, "click-soft", .45), (f + .1, "chime", .22)]


# ================================================================ 13. Results go back
def s13(S):
    T, D = S.T, S.D
    rx, cw, lh = 1240, 250, 178
    w = interior() + ground() + rack("s13-r", rx, 2, 2, cw, lh, skip=((0, 1),), top_gap=14)
    shelf = FY - 26 - lh
    w += carton(rx + 30, shelf - 60, 66, 60)
    wx = 1110
    w += fig("s13-w", "wh_m", 420, pose=HOLD, hand=pda_svg("s13-w"))
    w += f'<g id="s13-b">{carton(560, FY-76, 100, 74)}{barcode(584, FY-52, 52, 28)}</g>'
    hx, hy = hand_xy(420, FY, 1.55, -48, -14, "R", 34)
    w += scan("s13-s", hx, hy, 610, FY - 38)
    body = svg(w)
    LIST = [o for o in ORDERS if o[0] != "DO-2043"]     # that one was the partial delivery in scene 12
    rows = "".join(row(f"s13-r{i}", 12 + i * 70, f"<b>{LIST[i][0]}</b>&nbsp;&nbsp;{LIST[i][1]}" + tag(f"s13-a{i}", "Delivering", AMBER) + tag(f"s13-c{i}", "Completed", GREEN, 0), 60) for i in range(4))
    body += mon("s13-m1", 90, 150, 740, 390, "Delivery orders", f'<div class="pn">{rows}</div>')
    inv = (f'<div class="pn"><div class="lbl" style="margin-top:2px">Delivery results</div><div style="position:relative;height:62px"><div class="big" id="s13-e0" style="position:absolute;color:#66758C">Waiting</div><div class="big" id="s13-e1" style="position:absolute;color:{GREEN};opacity:0">4 orders received</div></div>'
           f'<div class="lbl" style="margin-top:14px">In stock</div><div style="position:relative;height:62px"><div class="big" id="s13-q0" style="position:absolute">47 boxes</div><div class="big" id="s13-q1" style="position:absolute;color:{GREEN};opacity:0">48 boxes</div></div></div>')
    body += mon("s13-m2", 1090, 150, 740, 330, "Inventory", inv, "WMS")
    for i, (t, x) in enumerate([("Cash handed in", 90), ("Reconciled", 520)]):
        body += f'<div id="s13-m{i+3}" class="abs" style="left:{x}px;top:640px;width:400px;height:130px;opacity:0"><div class="card" style="position:relative;width:100%;height:100%;font-size:34px;gap:18px;border-color:{GREEN}">{check(56)}{t}</div></div>'
    body += svg(link("s13-l", 815, 300, 1105, 300, 80))
    js = ""
    for i in range(4): js += swap(f"#s13-a{i}", f"#s13-c{i}", .85 + i * .28) + to(f"#s13-r{i}", .85 + i * .28, .2, "none", borderColor=C["green"], backgroundColor="#EDF9F1")
    l = 2.0
    js += link_js("s13-l", l, 1.2, .35) + fade("#s13-e0", l + 1.4, 0, .1) + pop("#s13-e1", l + 1.45)
    s = max(T[1] - .3, l + 1.6)
    js += pose("s13-w", s - .3, {"armR": (-48, -14)}, .25) + scan_js("s13-s", s, .55)
    g = s + .7
    js += pose("s13-w", g, CARRY, .3) + to("#s13-b", g, .3, "power2.out", x=-190, y=-84)
    m = g + .4; dx = wx - 420
    js += walk_on("s13-w", m, m + 1.5, dx) + to("#s13-b", m, 1.5, "sine.inOut", x=-190 + dx)
    e = m + 1.5
    js += pose("s13-w", e, {"armR": (-120, -10), "armL": (16, -8)}, .35) + to("#s13-b", e, .3, "power2.out", y=shelf - FY - 30) + to("#s13-b", e + .25, .4, "power2.inOut", x=rx + 160 - 610) + to("#s13-b", e + .6, .2, "power2.in", y=shelf - FY + 2)
    js += pose("s13-w", e + .85, REST, .35)
    js += pop("#s13-m3", S.at(2, .3)) + pop("#s13-m4", S.at(2, .68))
    js += fade("#s13-q0", e + .85, 0, .1) + pop("#s13-q1", e + .9)
    return body, js, [(l + 1.4, "ping", .25), (s, "ping", .22), (e + .85, "chime", .24), (S.at(2, .68), "ping", .22)]


# ================================================================ 14. Closing
def s14(S):
    T, D = S.T, S.D
    office = svg(office_bg() + ground() + fig("s14-d", "dispatcher", 260, scale=2.0, grin=True))
    res = [("Completed", GREEN)] * 12; res[2] = ("Partial", AMBER); res[7] = ("New date", WMS)
    cells = ""
    for i, (r, c) in enumerate(res):
        cells += f'<div id="s14-c{i}" class="abs" style="left:{18 + (i%3)*424}px;top:{78 + (i//3)*137}px;width:408px;height:120px;border:4px solid {c};border-radius:16px;background:#fff;padding:12px 20px;opacity:0"><div class="lbl">DO-20{41+i+(i > 7)}</div><div style="font-size:34px;font-weight:900;color:{c};line-height:1.2">{r}</div></div>'
    office += mon("s14-m", 500, 150, 1330, 670, "Today: 12 of 12 orders have a result", cells)
    w = sky("#5B6FB0", "#FFB870", gid="s14sky") + f'<g id="s14-sun"><circle cx="1330" cy="700" r="110" fill="#FFE3A0"/><circle cx="1330" cy="700" r="170" fill="#FFE3A0" opacity=".25"/></g>'
    w += skyline(col="#8A7FA8", win="#FFD58A") + ground(col="#B9A9B5", line="#9A8B9C") + warehouse_wall(-160, 640, 30, 340, 420, top=290)
    w += f'<rect x="34" y="{FY-370}" width="332" height="368" fill="#FFE2A3" opacity=".75"/>'
    w += truck("s14-tr", 1470, scale=1.2, driver=True, flip=True) + motorbike("s14-m1", 800, scale=1.05, flip=True) + motorbike("s14-m2", 1700, scale=1.05, flip=True)
    end = svg(w)
    end += (f'<div id="s14-t" class="abs" style="left:460px;top:222px;width:1000px;height:370px;text-align:center;background:#fff;border:6px solid {INK};border-radius:40px;opacity:0">'
            f'<div style="font-size:200px;font-weight:900;line-height:1.1;margin-top:18px;color:{TMS}">TMS</div><div id="s14-s" style="font-size:40px;font-weight:700;opacity:0">Connecting warehouse, dispatch and delivery</div></div>')
    body = f'<div id="s14-off" class="abs" style="inset:0">{office}</div><div id="s14-end" class="abs" style="inset:0;opacity:0">{end}</div>'
    js = ""
    for i in range(12): js += pop(f"#s14-c{i}", .45 + i * .11, .25)
    js += fade("#s14-d-grin", 1.9, 1, .15) + pose("s14-d", 1.9, {"armR": (-112, 6)}, .4)
    x = max(S.at(0, .72), 3.2)
    js += fade("#s14-end", x, 1, .7) + fade("#s14-off", x + .7, 0, .05)
    js += fr("#s14-sun", x, D - x, {"y": -60}, {"y": 60}, "none")
    js += fr("#s14-tr", x, 3.2, {"x": 900}, {"x": 0}, "power2.out") + fr("#s14-m1", x, 2.8, {"x": 1100}, {"x": 0}, "power2.out") + fr("#s14-m2", x, 3.6, {"x": 700}, {"x": 0}, "power2.out")
    js += fr("#s14-t", T[1] - .1, .5, {"opacity": 0, "scale": .85}, {"opacity": 1, "scale": 1}, "back.out(1.6)", transformOrigin="50% 50%") + show("#s14-s", T[1] + .75, .4, 14)
    return body, js, [(T[1] - .1, "whoosh", .25), (T[1] + .3, "chime", .24)]


SCENES = [
    Scene(1, "", s1, lead=.6, tail=.5),
    Scene(2, "New order", s2, tail=.9),
    Scene(15, "Grouping by delivery staff", s15, tail=1.0),
    Scene(3, "Delivery orders", s3, tail=.9),
    Scene(4, "Stock check", s4, gaps={1: .3, 2: .2}, tail=1.4),
    Scene(5, "Picking", s5, lead=.8, gaps={1: 1.7}, tail=1.0),
    Scene(6, "Checked and ready to ship", s6, gaps={1: .3}, tail=1.0),
    Scene(7, "Trip planning", s7, lead=1.0, gaps={1: .5, 2: .4, 3: .5, 4: 1.1}, tail=1.3),
    Scene(8, "Driver accepts the trips", s8, tail=1.0),
    Scene(9, "Pickup at the warehouse", s9, gaps={1: .5, 2: 1.0}, tail=1.0),
    Scene(10, "Delivery by truck", s10, gaps={2: .5}, tail=1.0),
    Scene(11, "Delivery to the customer", s11, lead=.8, tail=1.3),
    Scene(12, "Partial delivery", s12, lead=.9, tail=1.0),
    Scene(13, "Results back to the warehouse", s13, gaps={1: .5, 2: .3}, tail=1.1),
    Scene(14, "", s14, tail=2.4),
]
# "|" marks where a sentence breaks into the next subtitle
SUBS = [
    ["Every day, a warehouse has to pick, dispatch|and deliver a large number of orders.", "The TMS connects it all in one single flow."],
    ["Orders are created in the warehouse system, the WMS,|and sent to the TMS automatically.", "No retyping needed."],
    ["Each delivery order starts as New,|with the customer, address and delivery date.", "Delivery staff can preview them right on their phones."],
    ["The WMS checks stock for each group, then reserves it.", "If stock is short, the short order waits for another group.", "The rest of the group goes ahead."],
    ["The warehouse picks goods group by group.", "Once picking is done,|the status updates in the TMS right away."],
    ["Goods are counted and confirmed as ready.", "Dispatchers know exactly which orders can go out."],
    ["Motorbike orders skip trip planning.|Delivery staff accept them once they are ready to ship.", "For truck orders, the TMS groups nearby stops into trips,|using latitude and longitude.",
     "It checks available trucks, capacity,|delivery windows and truck bans,|then recommends the lowest-cost plan.", "Accept the plan automatically, or adjust it by hand.", "One driver can carry several trips,|and one click sends them all."],
    ["Drivers accept trips right in the app,|and know exactly how many orders|and how much cargo they will carry."],
    ["Delivery staff check and confirm the goods at the warehouse.", "They hand the truck goods over to the driver.", "The warehouse system records the shipment|at the same moment."],
    ["Trucks can go to a drop-off point,|where the driver hands the goods back to delivery staff.", "Both sides confirm in the app.", "Or the truck goes straight to the customer,|and the driver makes the delivery."],
    ["On arrival, delivery staff check in, hand over the goods,|take photos as proof of delivery|and confirm the cash collected.", "The order is complete."],
    ["Partial delivery, a return or a new delivery date:|every case is recorded on the spot, with a reason."],
    ["Delivery results are sent back to the warehouse system.", "Returned goods go back into stock,|so inventory matches reality.", "Cash on delivery is handed in at the warehouse,|and reconciled with accounting."],
    ["From the warehouse to the customer's hands,|every step is clear in one system.", "TMS: connecting warehouse, dispatch and delivery."],
    ["The WMS groups the orders by delivery staff.", "The TMS creates the delivery orders,|and inherits each group as a master delivery order, or MDO."],
]


def subtitles(starts):
    """[(start, end, text)] on the video timeline; breaks land on the word heard in the recording."""
    import difflib, re
    heard = json.load(open(os.path.join(HERE, "tms_words.json")))
    norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
    out = []
    for S, t0 in zip(SCENES, starts):
        for k, line in enumerate(SUBS[S.n - 1]):
            parts = line.split("|"); W = heard[f"s{S.n:02d}-{k+1}"]; L = LEN[S.n - 1][k]
            words = [norm(w) for p in parts for w in p.split()]
            match = {b.a + i: b.b + i for b in difflib.SequenceMatcher(None, words, [norm(w[0]) for w in W], autojunk=False).get_matching_blocks() for i in range(b.size)}
            cuts, n = [0.0], 0
            for p in parts[:-1]:
                n += len(p.split())
                assert n in match, (S.n, k, words[n], W)
                cuts.append(max(0, W[match[n]][1] - .05))
            cuts.append(L + .25)
            for p, a, b in zip(parts, cuts, cuts[1:]):
                out.append([round(t0 + S.T[k] + a, 2), round(t0 + S.T[k] + b, 2), p])
    for a, b in zip(out, out[1:]): a[1] = min(a[1], b[0])
    return out


def write_subtitles(subs, total):
    h = "".join(f'<div id="sub{i+1}" class="clip sub" data-start="{a}" data-duration="{round(b-a,2)}" data-track-index="0"><span>{t}</span></div>\n' for i, (a, b, t) in enumerate(subs))
    css = (f"#root{{position:absolute;inset:0;font-family:{FONT};background:transparent}}\n.sub{{position:absolute;left:0;bottom:44px;width:1920px;text-align:center}}\n"
           f".sub span{{display:inline-block;white-space:nowrap;background:{INK};color:#fff;font-weight:700;font-size:44px;line-height:1.3;padding:8px 30px;border-radius:14px}}")
    open(os.path.join(OUT, "compositions", "subtitles.html"), "w").write(
        f'<template>\n<style>\n{font_css()}\n{css}\n</style>\n<div id="root" data-composition-id="subtitles" data-width="1920" data-height="1080" data-duration="{total}">\n{h}</div>\n'
        f'<script>\nconst tl=gsap.timeline({{paused:true}});\nwindow.__timelines["subtitles"]=tl;\n</script>\n</template>\n')
    ts = lambda t: f"{int(t//3600):02d}:{int(t//60)%60:02d}:{int(t)%60:02d},{int(round((t%1)*1000))%1000:03d}"
    open(os.path.join(OUT, "subtitles.srt"), "w").write("\n".join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{t}\n" for i, (a, b, t) in enumerate(subs)))


SFX_LEN = {"chime": 2.54, "whoosh-short": .57, "whoosh": .57, "click-soft": .36, "ping": .6, "error": 1.61, "notification": 1.0}


def build():
    os.makedirs(os.path.join(OUT, "compositions"), exist_ok=True)
    t, hosts, voice, cues, starts = 0.0, [], [], [], []
    for i, S in enumerate(SCENES):
        starts.append(t)
        body, js, sfx = S.build(S)
        dur = round(S.D + (0 if i == len(SCENES) - 1 else WIPE + .05), 2)      # keeps playing under the next wipe
        chip = f'<div id="{S.cid}-chip" class="chip">{S.title}</div>' if S.title else ""
        if i:   # each scene wipes in over the one before it
            js = fr(f"#{S.cid}-page", 0, WIPE, {"clipPath": "inset(0% 0% 0% 100%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, "power3.inOut") + js
        html = (f'<template>\n<style>\n{font_css()}\n{CSS}\n#root{{background:transparent}}\n</style>\n<div id="root" data-composition-id="{S.cid}" data-width="1920" data-height="1080" data-duration="{dur}">\n'
                f'<div id="{S.cid}-page" class="abs" style="inset:0;overflow:hidden;background:{C["ground"]}">{body}{chip}</div>\n</div>\n<script>\nconst tl=gsap.timeline({{paused:true}});\n{js}window.__timelines["{S.cid}"]=tl;\n</script>\n</template>\n')
        open(os.path.join(OUT, "compositions", S.cid + ".html"), "w").write(html)
        hosts.append(f'<div id="{S.cid}" data-composition-id="{S.cid}" data-composition-src="compositions/{S.cid}.html" data-start="{t:.2f}" data-duration="{dur}" data-track-index="{i%2}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:{i+1}"></div>')
        for k, a in enumerate(S.T):
            voice.append(f'<audio id="vo{S.n:02d}-{k+1}" class="clip" src="assets/voice/s{S.n:02d}-{k+1}.wav" data-start="{t+a:.2f}" data-duration="{LEN[S.n - 1][k]}" data-track-index="2" data-volume="1"></audio>')
        cues += [(round(t + a, 2), f, v) for a, f, v in sfx if v]
        print(f"{t:7.2f} {S.D:6.2f} {S.cid}  T={S.T}")
        t = round(t + S.D, 2)
    total, lanes, snd = t, [], []
    write_subtitles(subtitles(starts), total)
    hosts.append(f'<div id="subtitles" data-composition-id="subtitles" data-composition-src="compositions/subtitles.html" data-start="0" data-duration="{total}" data-track-index="20" data-track-kind="captions" data-width="1920" data-height="1080" style="z-index:50"></div>')
    for i, (a, f, v) in enumerate(sorted(cues)):
        d = min(SFX_LEN[f], round(total - a, 2))
        for li, e in enumerate(lanes):
            if e <= a: lanes[li] = a + d; break
        else:
            lanes.append(a + d); li = len(lanes) - 1
        snd.append(f'<audio id="fx{i+1}" class="clip" src="assets/sfx/{f}.mp3" data-start="{a}" data-duration="{d}" data-track-index="{4+li}" data-volume="{v}"></audio>')
    bed = f'<audio id="music" class="clip" src="assets/music/bed.wav" data-start="0" data-duration="{total}" data-track-index="3" data-volume="0.16"></audio>'
    nl = "\n      "
    open(os.path.join(OUT, "index.html"), "w").write(f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <title>TMS demo</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
{font_css()}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1920px; height:1080px; overflow:hidden; background:{C['ground']}; }}
      #root {{ position:relative; width:1920px; height:1080px; font-family:{FONT}; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1920" data-height="1080">
      {nl.join(hosts)}
      {nl.join(voice)}
      {bed}
      {nl.join(snd)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
''')
    print("TOTAL", total)


if __name__ == "__main__":
    build()
