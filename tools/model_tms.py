"""Model sheet for the TMS demo cast.  Run: python3 tools/model_tms.py -> design/model-tms.html"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from kit import C, FONT, ROLE, font_css, stick, pda_svg
from stage import carton

INK = C["ink"]
OUT = os.path.join(os.path.dirname(__file__), "..", "design", "model-tms.html")
CARRY = {"armL": (-30, -55), "armR": (30, 55)}
CAST = [
    ("wh_m", "Blue shirt, short dark hair", "Scenes 1, 5, 6, 9, 13", {"armR": (-30, -80)}, pda_svg("a")),
    ("wh_f", "Blue shirt, ponytail", "Scene 2", {}, ""),
    ("delivery", "Orange shirt and cap", "Scenes 3, 9–12", {"armR": (-30, -80)}, pda_svg("c")),
    ("driver", "Gray shirt, gray hair, mustache", "Scenes 8, 10", {"armR": (-150, -24)}, ""),
    ("dispatcher", "White shirt, black bob", "Scenes 7, 14", {"armR": (-128, 10)}, ""),
    ("shop_f", "Pink shirt, apron, hair bun", "Scene 11", {}, ""),
    ("shop_m", "Teal shirt, brown hair", "Scene 12", {}, ""),
]
cells = ""
for i, (role, look, sc, pose, hand) in enumerate(CAST):
    x, y = 70 + (i % 4) * 452, 190 + (i // 4) * 430
    cells += (f'<div class="c" style="left:{x}px;top:{y}px"><svg width="424" height="275" viewBox="-106 -166 212 180">'
              f'<line x1="-90" y1="3" x2="90" y2="3" stroke="{C["floor_line"]}" stroke-width="2"/>{stick("m%d" % i, role, 1.0, pose=pose, hand_r=hand)}</svg>'
              f'<b><i style="background:{ROLE[role][0]}"></i>{ROLE[role][1]}</b><p>{look}</p><p class="s">{sc}</p></div>')
x, y = 70 + 3 * 452, 190 + 430
cells += (f'<div class="c" style="left:{x}px;top:{y}px"><svg width="424" height="275" viewBox="-106 -166 212 180">'
          f'<line x1="-90" y1="3" x2="90" y2="3" stroke="{C["floor_line"]}" stroke-width="2"/>'
          f'<g transform="translate(-45,0)">{stick("h1", "delivery", 1.0, pose=CARRY)}{carton(-32, -94, 64, 44)}</g>'
          f'<g transform="translate(52,0)">{stick("h2", "shop_f", 1.0, pose={"armL": (62, 10), "armR": (-20, 0)})}</g></svg>'
          f'<b>Handing over a box</b><p>Carry and receive poses</p><p class="s">Scenes 9–13</p></div>')
open(OUT, "w").write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><style>
{font_css('../video-cxad/assets/fonts/')}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1920px;height:1080px;background:{C["ground"]};font-family:{FONT};color:{INK};position:relative;overflow:hidden}}
h1{{position:absolute;left:70px;top:48px;font-size:58px;font-weight:900}}h2{{position:absolute;left:70px;top:122px;font-size:28px;font-weight:500;color:{C["muted"]}}}
.c{{position:absolute;width:424px;height:404px;background:#fff;border:3px solid #E3E8EF;border-radius:20px}}
.c b{{display:flex;align-items:center;gap:12px;font-size:30px;font-weight:900;margin:0 24px}}.c i{{width:28px;height:28px;border-radius:8px;border:3px solid {INK}}}
.c p{{font-size:23px;margin:3px 24px 0;font-weight:500}}.c .s{{color:{C["muted"]}}}
</style></head><body><h1>TMS demo: new characters</h1><h2>Same drawing style as the v3 set. Shirt colors follow the script.</h2>{cells}</body></html>''')
