"""TMS demo video (English, 14 scenes) -> ./video-tms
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
    path = f'M1150,{FY+80} H3260'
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


# ================================================================ 4. Grouping + stock check
def s4(S):
    T, D = S.T, S.D
    MX, DX = 90, 960                      # TMS monitor x, distance to the WMS monitor
    body = svg(office_bg() + ground())
    body += mon("s4-m1", MX, 180, 780, 640, "Group orders") + mon("s4-m2", MX + DX, 180, 780, 640, "Reserve stock", "", "WMS")
    body += svg(link("s4-l1", 840, 400, 1080, 400, 60) + link("s4-l2", 1080, 720, 840, 720, -200))
    gx = lambda g: 122 + g * 244
    cols = ["#DCEBFB", "#DDF3E6", "#FFEBD2"]
    # scattered start: a loose shuffled grid, kept inside the TMS screen
    spot = [(4, -7), (0, 8), (8, -5), (2, 6), (6, -9), (1, -6), (3, 9), (7, 5), (5, -8)]
    for g in range(3):
        body += (f'<div class="abs" style="left:{gx(g)}px;top:280px;width:220px;height:326px;border:4px dashed #C3CCD8;border-radius:20px;display:flex;align-items:center;justify-content:center" id="s4-h{g}"><div class="lbl">Group {"ABC"[g]}</div></div>')
    for g in range(3):
        chips = ""
        for k in range(3):
            i = g * 3 + k
            chips += f'<div id="s4-c{i}" class="card" style="left:12px;top:{70 + k*84}px;width:204px;height:72px;background:{cols[g]}">DO-20{41+i}</div>'
        body += (f'<div id="s4-g{g}" class="abs" style="left:{gx(g)}px;top:280px;width:228px;height:334px">'
                 f'<div id="s4-f{g}" class="abs" style="inset:0;border:4px solid {INK};border-radius:20px;background:#F7F9FC;opacity:0"><div style="text-align:center;font-size:30px;font-weight:900;margin-top:8px">Group {"ABC"[g]}</div></div>'
                 f'{chips}{ok(f"s4-ok{g}", 180, -28, 68)}</div>')
    body += (f'<div id="s4-gd" class="abs" style="left:{gx(1)}px;top:640px;width:472px;height:112px;border:4px dashed #8C96A3;border-radius:20px;opacity:0"><div class="lbl" style="position:absolute;left:24px;top:32px">Next group</div></div>')
    body += (f'<div id="s4-warn" class="abs" style="left:{gx(2)-150+DX}px;top:645px;width:378px;opacity:0"><div class="card" style="position:relative;height:84px;border-color:{RED};color:{RED};font-size:32px">Low stock: 2 of 3</div></div>')
    js = ""
    for i, (cell, r) in enumerate(spot):
        g, k = divmod(i, 3); c, q = cell % 3, cell // 3
        x = 135 + c * 245 + (q % 2) * 20 - (gx(g) + 12); y = 300 + q * 165 + (c % 2) * 35 - (280 + 70 + k * 84)
        js += fr(f"#s4-c{i}", T[0] + .25 + i * .06, .75, {"x": x, "y": y, "rotation": r}, {"x": 0, "y": 0, "rotation": 0}, "power3.inOut")
    for g in range(3): js += fade(f"#s4-f{g}", T[0] + .95 + g * .1, 1, .3)
    a = S.at(0, .42)
    js += link_js("s4-l1", a - .1, 1.0, .5)
    for g in range(3): js += fr(f"#s4-h{g}", a + .3 + g * .22, .3, {"opacity": 0}, {"opacity": 1}) + to(f"#s4-g{g}", a + .15 + g * .22, .8, "power2.inOut", x=DX)
    c = a + 1.5
    js += pop("#s4-ok0", c) + pop("#s4-ok1", c + .45)
    w = max(c + 1.0, T[1])
    js += pop("#s4-warn", w) + to("#s4-c8", w, .2, "none", borderColor=RED)
    b = w + 1.75
    js += fade("#s4-warn", b, 0, .2) + link_js("s4-l2", b - .1, .8, .2) + to("#s4-g2", b, .7, x=0)
    js += fade("#s4-gd", b + .5, 1, .25) + to("#s4-c8", b + .8, .5, "power2.inOut", x=-32, y=138, borderColor=INK)
    e = b + 1.45
    js += to("#s4-g2", e, .75, x=DX) + to("#s4-c8", e, .75, x=-32 - DX) + pop("#s4-ok2", e + .85)
    return body, js, [(c, "ping", .28), (w, "error", .16), (e + .85, "chime", .22)]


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
    cart = st.trolley("s5-k", "Group A", 6).replace('id="s5-k-code"', 'id="s5-k-code" transform="translate(98,-6)"')
    w += f'<g transform="translate({stops[0]-560},{FY})"><g id="s5-mv"><g transform="translate(76,0) scale({s})">{cart}</g></g></g>'
    w += fig("s5-w", "wh_m", stops[0] - 560, pose=PUSH, hand=pda_svg("s5-w"))
    for i, x in enumerate(bx):
        wx = stops[i]; hx, hy = hand_xy(wx, FY, 1.55, -112, -14, "R", 34)
        w += scan(f"s5-l{i}", hx, hy, x, shelf - 32)
    body = svg(w)
    body += (f'<div id="s5-st" class="abs" style="left:1330px;top:56px;width:500px;height:150px"><div class="card" style="position:relative;width:100%;height:100%;display:block;overflow:hidden">'
             f'<div class="hd" style="background:{TMS};height:52px"><b>TMS</b><span>Group A</span></div><div class="row" style="top:64px;height:66px;border:0;font-size:32px">Status{tag("s5-t0","Picking",AMBER)}{tag("s5-t1","Picked",GREEN,0)}</div></div></div>')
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
    w += f'<rect x="90" y="{FY+24}" width="900" height="110" rx="14" fill="#FFF3C9" stroke="#D9A400" stroke-width="6" stroke-dasharray="26 16"/><text x="540" y="{FY+94}" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="40" fill="#7A5B00">OUTBOUND</text>'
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
        rows += row(f"s6-r{i}", 24 + i * 100, f"<b>{ORDERS[i][0]}</b>" + tag(f"s6-a{i}", "Picked", AMBER) + tag(f"s6-b{i}", "Ready for pickup", GREEN, 0), 84, extra="font-size:32px")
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
def s7(S):
    T, D = S.T, S.D
    body = svg(office_bg() + ground() + fig("s7-d", "dispatcher", 215, scale=1.8))
    MX, MY = 440, 150
    col = lambda i, x, t, s: (f'<div class="abs" style="left:{x}px;top:18px;width:330px;height:530px;border-radius:18px;background:#F1F4F8"><div style="font-size:34px;font-weight:900;padding:14px 22px">{t}</div></div>')
    trk = (f'<svg class="abs" style="left:730px;top:200px" width="620" height="350" viewBox="0 0 620 350"><rect x="14" y="20" width="430" height="260" rx="10" fill="#fff" stroke="{INK}" stroke-width="6"/>'
           f'<path d="M444,104 h84 l52,78 v98 h-136 Z" fill="#F3F6FA" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M462,122 h56 l32,54 h-88 Z" fill="#BFD8F5" stroke="{INK}" stroke-width="4"/>'
           f'<circle cx="110" cy="290" r="40" fill="{INK}"/><circle cx="110" cy="290" r="16" fill="#8FA3BF"/><circle cx="500" cy="290" r="40" fill="{INK}"/><circle cx="500" cy="290" r="16" fill="#8FA3BF"/></svg>')
    cap = (f'<div class="abs" style="left:744px;top:18px;width:590px"><div style="display:flex;justify-content:space-between;font-size:34px;font-weight:900"><span>Trip TR-018</span></div>'
           f'<div class="lbl" style="margin-top:14px;font-size:28px">Truck capacity</div><div class="abs" style="left:0;top:104px;width:590px;height:40px;border-radius:20px;background:#E3E8EF;overflow:hidden"><div id="s7-cap" style="width:590px;height:40px;background:{TMS};transform-origin:0 50%"></div></div>'
           + "".join(f'<div id="s7-p{i}" class="abs" style="right:0;top:44px;font-size:36px;font-weight:900;opacity:{1 if i==0 else 0}">{p}</div>' for i, p in enumerate(["0%", "25%", "48%", "70%", "92%"])) + '</div>')
    btn = (f'<div id="s7-btn" class="abs btn" style="left:744px;top:578px;width:590px;background:{ORANGE};color:{INK}">Confirm trip</div>'
           f'<div id="s7-sent" class="abs btn" style="left:744px;top:578px;width:590px;background:{GREEN};opacity:0">✔ Sent to driver</div>').replace("✔ ", "")
    body += mon("s7-m", MX, MY, 1400, 780, "Trip planning", col(0, 22, "Motorbike", "").replace("top:18px", "top:82px") + col(1, 376, "Truck", "").replace("top:18px", "top:82px")
                + f'<div class="abs" style="left:0;top:60px;width:100%;height:680px">{trk}{cap}{btn}</div>')
    # order cards live above the monitor so they can travel between panels
    ox, oy = MX + 19, MY + 19 + 60       # panel origin in scene px (border 5 + inset 14)
    names = ["DO-2041", "DO-2045", "DO-2047"], ["DO-2042", "DO-2043", "DO-2044", "DO-2046"]
    for i, n in enumerate(names[0]):
        body += f'<div id="s7-b{i}" class="card" style="left:{ox+42}px;top:{oy+96+i*92}px;width:290px;height:76px;background:#FFEBD2;font-size:42px">{n}</div>'
    for i, n in enumerate(names[1]):
        body += f'<div id="s7-t{i}" class="card" style="left:{ox+396}px;top:{oy+96+i*92}px;width:290px;height:76px;background:#DCEBFB;font-size:42px">{n}</div>'
    body += f'<div id="s7-go" class="abs" style="left:{ox+42}px;top:{oy+400}px;width:290px;opacity:0"><div class="btn" style="background:{GREEN};font-size:28px">Out for delivery</div></div>'
    body += cursor("s7-c")
    js = pose("s7-d", .3, {"armR": (-118, 10)}, .5)
    # split: everything starts in one mixed stack in the middle
    mix = [("b", 0), ("t", 0), ("t", 1), ("b", 1), ("t", 2), ("b", 2), ("t", 3)]
    for k, (g, i) in enumerate(mix):
        sx = 177 if g == "b" else -177
        js += fr(f"#s7-{g}{i}", .55 + k * .1, .55, {"x": sx, "y": k * 74 - 10 - i * 92, "rotation": (-2, 2, -1.5, 1.5, 2, -2, 1.5)[k]}, {"x": 0, "y": 0, "rotation": 0}, "power3.inOut")
    js += pop("#s7-go", S.at(0, .45))
    for i in range(3): js += to(f"#s7-b{i}", S.at(0, .45) + i * .08, .25, "power1.out", backgroundColor="#DDF3E6")
    js += fr("#s7-cap", 0, .01, {"scaleX": 0}, {"scaleX": 0.0001}, "none")
    tx = [762, 962, 762, 962]; ty = [372, 372, 262, 262]
    lv = [.25, .48, .70, .92]

    def load(i, t, d=.6):
        # cards shrink a little as they enter the truck box
        dx = tx[i] + 100 - (396 + 145); dy = ty[i] + 38 - (96 + i * 92 + 38)
        j = to(f"#s7-t{i}", t, d, "power2.inOut", x=dx, y=dy, scale=.68)
        j += to("#s7-cap", t + d - .1, .35, "power2.out", scaleX=lv[i])
        return j + fade(f"#s7-p{i}", t + d, 0, .1) + fade(f"#s7-p{i+1}", t + d, 1, .1)
    t = T[1] + .5
    for i in range(3): js += load(i, t + i * .6)
    h = S.at(1, .53)                      # "...or by hand"
    x0, y0 = ox + 396 + 180, oy + 96 + 3 * 92 + 40
    dx = tx[3] + 100 - (396 + 145); dy = ty[3] + 38 - (96 + 3 * 92 + 38)
    js += fr("#s7-c", h - .45, .45, {"opacity": 0, "x": x0 + 160, "y": y0 + 150}, {"opacity": 1, "x": x0, "y": y0}, "power2.out")
    js += to("#s7-c", h + .1, .95, "power2.inOut", x=x0 + dx - 14, y=y0 + dy) + load(3, h + .1, .95)
    bx, by = ox + 744 + 330, oy + 578 + 36
    k = T[2] + .35
    js += to("#s7-c", k - .75, .65, "power2.inOut", x=bx, y=by) + press("#s7-c", k) + press("#s7-btn", k)
    js += fade("#s7-btn", k + .2, 0, .1) + fade("#s7-sent", k + .15, 1, .15) + fade("#s7-c", k + 1.1, 0)
    js += pose("s7-d", k + .2, {"armR": REST["armR"]})
    return body, js, [(S.at(0, .45), "ping", .2), (k, "click-soft", .5), (k + .4, "whoosh-short", .25)]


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
    inner = (f'<div class="pn"><div class="lbl">Trip</div><div class="big" style="margin-bottom:22px">TR-018</div>' + kv(0, "Orders", "4 orders") + kv(1, "Load", "920 kg (92%)") +
             f'<div style="position:relative;height:80px;margin-top:20px"><div id="s8-btn" class="btn abs" style="left:0;right:0;background:{ORANGE};color:{INK}">Accept trip</div><div id="s8-acc" class="btn abs" style="left:0;right:0;background:{GREEN};opacity:0">Trip accepted</div></div></div>')
    body += phone("s8-ph", 1400, 150, "New trip", inner, w=430, h=690)
    js = fr("#s8-ph", .3, .5, {"opacity": 0, "y": 70}, {"opacity": 1, "y": 0})
    # script order: he sees the numbers, accepts, opens the door
    js += pop("#s8-k0", .75) + pop("#s8-k1", 1.05)
    a = S.at(0, .16) + .55
    js += tap("s8-d", a - .3) + press("#s8-btn", a) + fade("#s8-btn", a + .2, 0, .1) + fade("#s8-acc", a + .15, 1, .15)
    d = a + 1.1
    js += pose("s8-d", d, {"armR": (-96, -6)}, .4) + fr("#s8-tr-door", d + .4, .55, {"scaleX": 0}, {"scaleX": 1}, "power2.out", svgOrigin="0 0")
    js += pose("s8-d", d + 1.1, HOLD, .4)
    js += to("#s8-k0", S.at(0, .52), .2, "power1.out", scale=1.1, color=TMS, transformOrigin="0% 50%") + to("#s8-k0", S.at(0, .70), .25, scale=1)
    js += to("#s8-k1", S.at(0, .74), .2, "power1.out", scale=1.08, color=TMS, transformOrigin="0% 50%") + to("#s8-k1", S.at(0, .97), .25, scale=1)
    return body, js, [(.4, "notification", .28), (a, "click-soft", .5), (d + .5, "whoosh-short", .2)]


# ================================================================ 9. Pickup at the warehouse
def s9(S):
    T, D = S.T, S.D
    w = sky(gid="s9sky") + skyline(500, 1420) + ground() + warehouse_wall(-200, 760, 60, 400, 440, top=250)
    tx = 1330; ts = 1.35
    w += truck("s9-tr", tx, scale=ts, driver=True)
    w += motorbike("s9-m", 1010, scale=1.3, rider_op=0, parcels=2, parcel_op=0)
    bx = [(300, 0, 96, 74), (400, 0, 96, 74), (300, 1, 96, 74)]        # larger boxes -> truck
    sm = [(510, 0, 75, 55), (512, 1, 65, 49)]                          # parcels -> motorbike
    ids = []
    for i, (x, l, bw, bh) in enumerate(bx):
        y = FY - bh * (l + 1); w += f'<g id="s9-b{i}">{carton(x, y, bw, bh)}</g>'; ids.append((x + bw / 2, y))
    for i, (x, l, bw, bh) in enumerate(sm):
        y = FY - 55 - (49 if l else 0); w += f'<g id="s9-p{i}">{carton(x, y, bw, bh)}</g>'; ids.append((x + bw / 2, y))
    w += fig("s9-w", "wh_m", 190, pose={"armR": (-70, -10)}) + fig("s9-d", "delivery", 700, flip=True, pose=HOLD, hand=pda_svg("s9-d"))
    body = svg(w)
    for i, (x, y) in enumerate(ids):
        body += f'<div id="s9-n{i}" class="abs" style="left:{x-26}px;top:{y+4 if i>2 else y+10}px;width:52px;height:52px;border-radius:50%;background:{INK};color:#fff;font-size:30px;font-weight:900;text-align:center;line-height:52px;opacity:0">{i+1}</div>'
    body += phone("s9-ph", 640, 90, "Pickup", f'<div class="pn"><div class="lbl">Goods checked</div><div class="big">5 of 5 boxes</div><div style="position:relative;margin-top:24px"><div id="s9-btn" class="btn abs" style="left:0;right:0;background:{ORANGE};color:{INK};font-size:30px">Confirm pickup</div><div id="s9-done" class="btn abs" style="left:0;right:0;background:{GREEN};font-size:30px;opacity:0">Pickup complete</div></div></div>', w=380, h=410, op=0)
    rows = "".join(row(f"s9-r{i}", 18 + i * 84, f"<b>{ORDERS[i][0]}</b>" + tag(f"s9-a{i}", "Ready", AMBER) + tag(f"s9-s{i}", "Shipped", GREEN, 0), 70, extra="font-size:30px") for i in range(3))
    body += mon("s9-m1", 1130, 90, 640, 380, "Shipments", f'<div class="pn">{rows}</div>', "WMS", op=0)
    js = ""
    for i in range(5):
        js += pop(f"#s9-n{i}", .55 + i * .3, .22)
    js += show("#s9-ph", 1.5, .4, 40)
    c = 2.45
    js += tap("s9-d", c - .3) + press("#s9-btn", c) + fade("#s9-btn", c + .2, 0, .1) + fade("#s9-done", c + .15, 1, .15)
    for i in range(5): js += fade(f"#s9-n{i}", c + .4, 0, .15)
    l = c + .55
    for i, (x, _, bw, bh) in enumerate(sm):   # onto the rack of the bike
        px, py, pw, ph_ = [(-108, -122, 58, 42), (-104, -160, 50, 38)][i]
        gx, gy = 1010 + px * 1.3, FY + py * 1.3
        t = l + i * .22
        js += to(f"#s9-p{i}", t, .7, "power1.inOut", x=gx - x) + to(f"#s9-p{i}", t, .35, "power2.out", y=gy - (FY - 55 - 49 * i) - 60) + to(f"#s9-p{i}", t + .35, .35, "power2.in", y=gy - (FY - 55 - 49 * i))
        js += f'tl.set("#s9-p{i}",{{opacity:0}},{t+.71:.2f});\ntl.set("#s9-m-p{i}",{{opacity:1}},{t+.7:.2f});\n'
    js += fr("#s9-tr-door", l - .1, .35, {"scaleX": 0}, {"scaleX": 1}, "power2.out", svgOrigin="0 0")
    for i, k in enumerate([2, 1, 0]):          # into the truck from the rear
        x, lv, bw, bh = bx[k]; t = l + .3 + i * .28; y0 = FY - bh * (lv + 1)
        js += to(f"#s9-b{k}", t, .8, "power1.inOut", x=tx - 10 - x) + to(f"#s9-b{k}", t, .4, "power2.out", y=FY - 330 - y0) + to(f"#s9-b{k}", t + .4, .4, "power2.in", y=FY - 190 - y0)
        js += fade(f"#s9-b{k}", t + .68, 0, .12)
    g = l + 2.05
    js += to("#s9-tr-door", g - .3, .3, scaleX=0, svgOrigin="0 0") + fade("#s9-d", g - .45, 0, .2) + fade("#s9-m-rider", g - .4, 1, .2)
    js += to("#s9-tr", g + .1, 1.9, "power2.in", x=900) + to("#s9-m", g + .45, 1.9, "power2.in", x=1200)
    js += fade("#s9-ph", g, 0, .25) + show("#s9-m1", max(T[1] - .1, g - .2), .35, 30)
    sh = max(S.at(1, .5), g + .6)
    for i in range(3): js += swap(f"#s9-a{i}", f"#s9-s{i}", sh + i * .22)
    js += pose("s9-w", c, {"armR": REST["armR"]})
    js += pose("s9-w", g + .6, {"armR": (-150, -24)}, .3)
    return body, js, [(c, "click-soft", .5), (sh, "chime", .24)]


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
    a = max(5.9, S.at(0, .9))
    js += pose("s10-o", a, {"armL": REST["armL"]}, .3) + show("#s10-n2", a, .3, 24)
    js += pop("#s10-n1-ok", S.at(1, .15)) + tap("s10-d", S.at(1, 0)) + pop("#s10-n2-ok", S.at(1, .45)) + tap("s10-o", S.at(1, .3))
    return body, js, [(2.0, "ping", .26), (S.at(1, .45), "chime", .24)]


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
    js += press("#s11-btn", f) + fade("#s11-btn", f + .2, 0, .1) + fade("#s11-fin", f + .15, 1, .15)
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
    for i, t in enumerate(["Partial delivery", "Return", "New delivery date"]):
        body += f'<div id="s12-k{i}" class="abs" style="left:950px;top:{210+i*104}px;width:390px;height:84px;opacity:0"><div class="card" style="position:relative;width:100%;height:100%;font-size:34px">{t}</div></div>'
    a = .55
    js = pose("s12-c", a - .2, {"armR": (-70, -25)}, .3) + to("#s12-b", a, .35, "power2.out", y=-60) + to("#s12-b", a + .3, .6, "power1.inOut", x=196) + to("#s12-b", a + .65, .4, "power2.in", y=80) + pose("s12-c", a + .6, {"armR": REST["armR"]}, .3)
    js += pop("#s12-k0", S.at(0, .02)) + pop("#s12-k1", S.at(0, .18)) + pop("#s12-k2", S.at(0, .30))
    q = max(a + 1.2, S.at(0, .16))
    js += press("#s12-mi", q) + fade("#s12-q3", q + .1, 0, .08) + pop("#s12-q2", q + .14, .25) + tap("s12-d", q - .3)
    r = S.at(0, .5)
    js += to("#s12-o1", r, .2, "power1.out", borderColor=TMS, backgroundColor="#DDF1EF") + press("#s12-o1", r)
    f = S.at(0, .72)
    js += tap("s12-d", f - .3) + press("#s12-btn", f) + fade("#s12-btn", f + .2, 0, .1) + fade("#s12-fin", f + .15, 1, .15)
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
    js += fade("#s13-q0", e + .85, 0, .1) + pop("#s13-q1", e + .9)
    return body, js, [(l + 1.4, "ping", .25), (s, "ping", .22), (e + .85, "chime", .24)]


# ================================================================ 14. Closing
def s14(S):
    T, D = S.T, S.D
    office = svg(office_bg() + ground() + fig("s14-d", "dispatcher", 260, scale=2.0, grin=True))
    res = [("Completed", GREEN)] * 12; res[2] = ("Partial", AMBER); res[7] = ("New date", WMS)
    cells = ""
    for i, (r, c) in enumerate(res):
        cells += f'<div id="s14-c{i}" class="abs" style="left:{18 + (i%3)*424}px;top:{78 + (i//3)*137}px;width:408px;height:120px;border:4px solid {c};border-radius:16px;background:#fff;padding:12px 20px;opacity:0"><div class="lbl">DO-20{41+i}</div><div style="font-size:34px;font-weight:900;color:{c};line-height:1.2">{r}</div></div>'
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
    Scene(3, "Delivery orders", s3, tail=.9),
    Scene(4, "Grouping and stock check", s4, gaps={1: .5}, tail=1.3),
    Scene(5, "Picking", s5, lead=.8, gaps={1: 1.7}, tail=1.0),
    Scene(6, "Checked and ready to ship", s6, gaps={1: .3}, tail=1.0),
    Scene(7, "Trip planning", s7, lead=1.0, gaps={1: .2, 2: .1}, tail=1.0),
    Scene(8, "Driver accepts the trip", s8, tail=1.0),
    Scene(9, "Pickup at the warehouse", s9, gaps={1: 1.4}, tail=.9),
    Scene(10, "Handover at the drop-off point", s10, tail=1.0),
    Scene(11, "Delivery to the customer", s11, lead=.8, tail=1.3),
    Scene(12, "Partial delivery", s12, lead=.9, tail=1.0),
    Scene(13, "Results back to the warehouse", s13, gaps={1: .5}, tail=1.0),
    Scene(14, "", s14, tail=2.4),
]
SFX_LEN = {"chime": 2.54, "whoosh-short": .57, "whoosh": .57, "click-soft": .36, "ping": .6, "error": 1.61, "notification": 1.0}


def build():
    os.makedirs(os.path.join(OUT, "compositions"), exist_ok=True)
    t, hosts, voice, cues = 0.0, [], [], []
    for i, S in enumerate(SCENES):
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
            voice.append(f'<audio id="vo{S.n:02d}-{k+1}" class="clip" src="assets/voice/s{S.n:02d}-{k+1}.wav" data-start="{t+a:.2f}" data-duration="{LEN[i][k]}" data-track-index="2" data-volume="1"></audio>')
        cues += [(round(t + a, 2), f, v) for a, f, v in sfx if v]
        print(f"{t:7.2f} {S.D:6.2f} {S.cid}  T={S.T}")
        t = round(t + S.D, 2)
    total, lanes, snd = t, [], []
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
