"""Cast sheet of the TMS demo video.  Run: python3 tools/model_tms.py -> design/model-tms.html
Default cast (model v3, round hands) for every role it has; only delivery staff and customers are extra."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from kit import C, FONT, ROLE, font_css, stick, pda_svg
from tms_kit import seated, PUSH, CARRY, HOLD
from stage import carton

INK = C["ink"]
OUT = os.path.join(os.path.dirname(__file__), "..", "design", "model-tms.html")
seat = lambda f, r: f'<g transform="translate(-10,0) scale(.72)">{seated(f, r, 0, 0, 1.3, 300)}</g>'
CAST = [
    ("xlct", "Nhập liệu (XLCT)", "Sơ mi xanh dương, ngồi máy tính", "Cảnh 2", seat("a", "xlct"), ""),
    ("planner", "Điều phối", "Cùng hình với nhập liệu", "Cảnh 8, 15", seat("b", "planner"), ""),
    ("picker", "Picker", "Áo + mũ vàng", "Cảnh 1, 6, 7", stick("c", "picker", 1.0, pose=HOLD, hand_r=pda_svg("c")), ""),
    ("checker", "Checker", "Áo + mũ tím", "Cảnh 1, 7, 10", stick("d", "checker", 1.0, pose=HOLD, hand_r=pda_svg("d")), ""),
    ("receiver", "Nhân viên nhận hàng", "Áo + mũ xanh lá", "Cảnh 1, 14", stick("e", "receiver", 1.0, pose=CARRY) + carton(-31, -101, 62, 44), ""),
    ("driver", "Tài xế xe tải", "Áo + mũ xám", "Cảnh 9, 10, 11", stick("f", "driver", 1.0), ""),
    ("delivery", "NV giao hàng", "Áo + nón lưỡi trai cam", "Cảnh 3, 4, 10–13", stick("g", "delivery", 1.0, pose=HOLD, hand_r=pda_svg("g")), "THÊM"),
    ("shop_f", "Khách hàng", "Áo hồng, tạp dề / áo xanh ngọc", "Cảnh 11–13", f'<g transform="translate(-42,0)">{stick("h", "shop_f", 1.0)}</g><g transform="translate(42,0)">{stick("i", "shop_m", 1.0)}</g>', "THÊM"),
]
cells = ""
for i, (role, name, look, sc, art, new) in enumerate(CAST):
    x, y = 70 + (i % 4) * 452, 190 + (i // 4) * 430
    badge = f'<em>{new}</em>' if new else ""
    cells += (f'<div class="c" style="left:{x}px;top:{y}px">{badge}<svg width="424" height="275" viewBox="-106 -166 212 180">'
              f'<line x1="-90" y1="3" x2="90" y2="3" stroke="{C["floor_line"]}" stroke-width="2"/>{art}</svg>'
              f'<b><i style="background:{ROLE[role][0]}"></i>{name}</b><p>{look}</p><p class="s">{sc}</p></div>')
open(OUT, "w").write(f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><style>
{font_css('../video-cxad/assets/fonts/')}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1920px;height:1080px;background:{C["ground"]};font-family:{FONT};color:{INK};position:relative;overflow:hidden}}
h1{{position:absolute;left:70px;top:48px;font-size:58px;font-weight:900}}h2{{position:absolute;left:70px;top:122px;font-size:28px;font-weight:500;color:{C["muted"]}}}
.c{{position:absolute;width:424px;height:404px;background:#fff;border:3px solid #E3E8EF;border-radius:20px}}
.c b{{display:flex;align-items:center;gap:12px;font-size:30px;font-weight:900;margin:0 24px;white-space:nowrap}}.c i{{width:28px;height:28px;border-radius:8px;border:3px solid {INK}}}
.c p{{font-size:23px;margin:3px 24px 0;font-weight:500}}.c .s{{color:{C["muted"]}}}
.c em{{position:absolute;right:16px;top:16px;background:{C["orange"]};border-radius:10px;padding:4px 14px;font-style:normal;font-weight:900;font-size:22px}}
</style></head><body><h1>Nhân vật – video demo TMS</h1><h2>Bộ mặc định v3 (bàn tay tròn). Nhãn THÊM = vai bộ mặc định chưa có.</h2>{cells}</body></html>''')
