#!/usr/bin/env python3
"""BREAKING card (v4, 16:9, Tech/AI): Apple-Micron ~$8.5B U.S.-made memory deal (Dec 16, 2026).
Primary: Apple Newsroom press release, Dec 16, 2026
  https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/
Data: BLS CPI Nov 2026, Table 2 (https://www.bls.gov/news.release/cpi.t02.htm), 12-month change, not seasonally adjusted;
  series CUUR0000SEEE01 (computers, peripherals & smart home assistants) cross-checked via BLS API.
Illustration only. Does not post."""
import sys, json, math, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-apple-micron-us-memory"
RED, YEL, INK, PAPER, MUTE, SKY = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#3fb6ff"

# ---- mini map: Virginia + neighbors, pin at Manassas (approx lon/lat) ----
MW, MH = 250, 150
LON0, LON1, LAT0, LAT1 = -84.2, -74.8, 35.6, 40.6
K = math.cos(math.radians(38.2))
sx = MW / ((LON1 - LON0) * K); sy = MH / (LAT1 - LAT0); s = min(sx, sy)
def P(lon, lat): return ((lon - LON0) * K * s, (LAT1 - lat) * s)
paths = ""
for f in json.load(open(OUT / "va-region.json"))["features"]:
    g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    va = f["properties"]["name"] == "Virginia"
    for poly in polys:
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in (P(*p) for p in poly[0])) + "Z"
        fill = "#3a1220" if va else "#17161b"; stroke = RED if va else "#34323a"
        paths += f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{1.6 if va else 0.8}"/>'
px_, py_ = P(-77.475, 38.751)  # Manassas, VA
MAP = (f'<svg width="{MW}" height="{MH}" viewBox="0 0 {MW} {MH}">{paths}'
       f'<circle cx="{px_:.1f}" cy="{py_:.1f}" r="13" fill="{YEL}" opacity=".25"/>'
       f'<circle cx="{px_:.1f}" cy="{py_:.1f}" r="6" fill="{YEL}" stroke="{INK}" stroke-width="2"/>'
       f'<text x="{px_-10:.1f}" y="{py_-14:.1f}" text-anchor="end" font-family="Archivo Black" font-size="12" fill="{YEL}" letter-spacing="1">MANASSAS, VA</text>'
       f'<text x="{P(-80.6,37.15)[0]:.1f}" y="{P(-80.6,37.15)[1]:.1f}" text-anchor="middle" font-family="Archivo Black" font-size="11" fill="{PAPER}" opacity=".55" letter-spacing="2">VIRGINIA</text></svg>')

# ---- BLS CPI, 12-month % change, Nov 2025 -> Nov 2026, not seasonally adjusted (Table 2) ----
BARS = [("COMPUTERS &amp; PERIPHERALS", 10.5), ("ALL ITEMS (CPI)", 3.7), ("SMARTPHONES", -8.5)]
LO, HI, PW = -9.0, 11.5, 170
ZERO = PW * (-LO) / (HI - LO)
rows = ""
for lab, v in BARS:
    w = abs(v) * PW / (HI - LO); neg = v < 0
    left = ZERO - w if neg else ZERO
    col = SKY if neg else (YEL if v > 5 else "#c8c4ba")
    val = f"{v:+.1f}%".replace("-", "&minus;")
    vs = (f"left:{left+6:.1f}px;color:{INK}" if neg else f"left:{left+w+6:.1f}px;color:{col}")
    rows += (f'<div class="crow"><div class="clab">{lab}</div><div class="plot">'
             f'<div class="cbar" style="left:{left:.1f}px;width:{w:.1f}px;background:{col}"></div>'
             f'<div class="cval" style="{vs}">{val}</div></div></div>')

html = wrap(f"""
<div class="footer"><span>Source: Apple &amp; Micron press release, Dec 16, 2026; BLS CPI, Nov 2026 (12-mo. change, not seas. adj.) &middot; Whip illustration</span><span>Wed Dec 16, 2026</span></div>
<div class="tag"><span class="dot"></span><span class="tl">BREAKING</span><span class="tc">&middot; TECH / AI</span></div>
<div class="h1">$8.5B U.S. MEMORY DEAL. <span class="y">FIRST CHIPS: 2028.</span></div>
<div class="panel">
  <div class="ct">APPLE &amp; MICRON &middot; MEMORY FOR APPLE'S 5G MODEMS</div>
  <div class="tl3">
    <div class="line"></div>
    <div class="st s1"><div class="yr r">TODAY</div><div class="node r"></div><div class="sd"><b>Memory for consumer products &ldquo;remains constrained&rdquo;</b><br>&mdash; Apple CEO John Ternus</div></div>
    <div class="st s2"><div class="yr">2028</div><div class="node"></div><div class="sd"><b>Production expected to begin</b><br>First U.S.-made LPDDR5X (low-power DRAM)</div></div>
    <div class="st s3"><div class="yr w">2030+</div><div class="node w"></div><div class="sd"><b>Production to last beyond 2030</b><br>at Micron's Manassas, Va., fab</div></div>
  </div>
  <div class="map">{MAP}</div>
  <div class="nums">
    <div class="n"><div class="nb">~$8.5B</div><div class="nl">APPLE COMMITMENTS<br><i>memory purchases from Manassas</i></div></div>
    <div class="n"><div class="nb">$1B+</div><div class="nl">NEW MICRON INVESTMENT<br><i>$3.5B+ total in Virginia</i></div></div>
    <div class="n"><div class="nb">3,100+</div><div class="nl">JOBS SUPPORTED<br><i>manufacturing &amp; community</i></div></div>
  </div>
</div>
<div class="facts">
  <div class="ct">PRICES &middot; 12-MONTH CHANGE, NOV. 2026</div>
  <div class="rows"><div class="zero" style="left:{130+12+ZERO:.1f}px"></div>{rows}</div>
  <div class="cn">BLS Consumer Price Index, quality-adjusted. Smartphone index is a special index from a smaller sample.</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">New U.S. supply <b>starts in 2028</b>, not now &middot; Apple's CEO says consumer memory <b>remains constrained</b> &middot; Micron: demand <b>continues to exceed supply</b></div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 24% 64%,#3d0a22 0%,#1a0b1c 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{PAPER}}}
.tl{{color:{PAPER}}} .tc{{color:{YEL}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:60px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.13em;color:{MUTE};margin-bottom:8px}}
.panel{{position:absolute;left:48px;top:206px;width:680px;height:396px;z-index:5;background:rgba(10,10,14,.88);border-top:4px solid {RED};padding:14px 18px 12px}}
.tl3{{position:absolute;left:18px;top:46px;width:390px;height:224px}}
.line{{position:absolute;left:98px;top:14px;bottom:24px;width:4px;background:linear-gradient(180deg,{RED},{YEL} 55%,{PAPER})}}
.st{{position:absolute;left:0;right:0;display:flex;align-items:flex-start;gap:0}}
.s1{{top:0}} .s2{{top:78px}} .s3{{top:156px}}
.yr{{flex:0 0 84px;text-align:right;font-family:'Anton',sans-serif;font-size:34px;line-height:1;color:{YEL}}}
.yr.r{{color:{RED}}} .yr.w{{color:{PAPER}}}
.node{{flex:0 0 18px;height:18px;margin:8px 12px 0 7px;border-radius:50%;background:{YEL};border:3px solid {INK};box-shadow:0 0 0 2px {YEL}}}
.node.r{{background:{RED};box-shadow:0 0 0 2px {RED}}} .node.w{{background:{PAPER};box-shadow:0 0 0 2px {PAPER}}}
.sd{{font-family:'Inter',sans-serif;font-weight:600;font-size:14px;line-height:1.3;color:{MUTE}}}
.sd b{{font-family:'Archivo Black',sans-serif;font-weight:400;font-size:15px;color:{PAPER};letter-spacing:.01em}}
.map{{position:absolute;right:16px;top:58px;width:{MW}px;height:{MH}px}}
.nums{{position:absolute;left:18px;right:18px;bottom:14px;height:86px;display:flex;gap:14px;border-top:1px solid #2a2830;padding-top:12px}}
.n{{flex:1;display:flex;flex-direction:column;gap:4px}}
.nb{{font-family:'Anton',sans-serif;font-size:36px;line-height:1;color:{YEL}}}
.nl{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.06em;color:{PAPER};line-height:1.3}}
.nl i{{font-family:'Inter',sans-serif;font-style:normal;font-weight:600;font-size:12px;letter-spacing:0;color:{MUTE}}}
.facts{{position:absolute;left:748px;right:48px;top:206px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {SKY};padding:12px 12px 10px}}
.rows{{position:relative;margin-top:6px}}
.zero{{position:absolute;top:-4px;bottom:-4px;width:2px;background:{PAPER};opacity:.8;z-index:2}}
.crow{{display:flex;align-items:center;height:50px;gap:12px}}
.clab{{flex:0 0 130px;text-align:right;font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.05em;color:{PAPER};line-height:1.15}}
.plot{{position:relative;width:{PW}px;height:34px}}
.cbar{{position:absolute;top:0;height:34px}}
.cval{{position:absolute;top:0;line-height:34px;font-family:'Anton',sans-serif;font-size:23px;white-space:nowrap;z-index:3}}
.cn{{margin-top:8px;font-family:'Inter',sans-serif;font-weight:600;font-size:12px;line-height:1.35;color:{MUTE}}}
.strip{{position:absolute;left:748px;right:48px;top:476px;height:126px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:16px;padding:10px 18px}}
.wt{{font-family:'Anton',sans-serif;font-size:28px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:700;font-size:15.5px;line-height:1.3;letter-spacing:-.01em;color:{PAPER}}}
.mt b{{font-weight:900;color:{YEL}}}
""")
def render(html):
    out_html = OUT / f"{NAME}.html"; out_html.write_text(html)
    png = OUT / "card.png"
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", "--window-size=1200,675", f"--screenshot={png}",
                        "file://" + str(out_html)], capture_output=True, text=True)
    if r.returncode != 0: sys.exit("render failed: " + r.stderr[-800:])
    return png
if __name__ == "__main__":
    p = render(html); print(p, p.stat().st_size)
