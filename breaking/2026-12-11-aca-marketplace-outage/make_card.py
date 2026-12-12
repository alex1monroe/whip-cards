#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Georgia Access (GA's ACA marketplace) taken offline for unscheduled security maintenance
after OCI learned late Thu Dec 10, 2026 that "some state technology systems around the country were experiencing unusual
activity"; January-coverage deadline moved Dec. 15 -> Dec. 22 (Georgia OCI press release, Dec 11, 2026).
Copy-build of ../2026-12-11-hemp-thc-ban/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-aca-marketplace-outage"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

# Calendar graphic: old deadline page struck through, arrow, new deadline page highlighted.
def page(x, num, head_fill, body_fill, num_fill, head_txt_fill, cls=""):
    return f"""<g class="{cls}">
<rect x="{x}" y="40" width="170" height="190" rx="10" fill="{body_fill}"/>
<rect x="{x}" y="40" width="170" height="46" rx="10" fill="{head_fill}"/>
<rect x="{x}" y="70" width="170" height="16" fill="{head_fill}"/>
<rect x="{x+38}" y="26" width="12" height="30" rx="4" fill="{MUTE}"/>
<rect x="{x+120}" y="26" width="12" height="30" rx="4" fill="{MUTE}"/>
<text x="{x+85}" y="75" text-anchor="middle" class="ch" fill="{head_txt_fill}">DEC.</text>
<text x="{x+85}" y="200" text-anchor="middle" class="cn" fill="{num_fill}">{num}</text>
</g>"""
svg = f"""<svg width="470" height="300" viewBox="0 0 470 300">
{page(10, "15", "#3a3a40", "#1c1c22", "#77746c", "#9a968c")}
<line x1="22" y1="216" x2="168" y2="104" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>
<path d="M200 135 L248 135 L248 118 L274 145 L248 172 L248 155 L200 155 Z" fill="{YEL}"/>
{page(290, "22", RED, PAPER, INK, PAPER)}
<rect x="284" y="20" width="182" height="216" rx="14" fill="none" stroke="{YEL}" stroke-width="5"/>
</svg>"""

html = wrap(f"""
<div class="footer"><span>Source: Georgia Office of Insurance, Dec. 11, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">HEALTH COVERAGE &middot; CYBER</span></div>
<div class="left">
  <div class="q"><s class="old">DEC. 15</s><br><span class="arr">&rarr;</span> <span class="y">DEC. 22</span></div>
  <div class="attr">JANUARY COVERAGE DEADLINE</div>
  <div class="sub">Georgia Access offline for emergency security work</div>
</div>
<div class="panel">
  {svg}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Georgians shopping for January coverage get an extra week. Other states&rsquo; marketplaces may also see disruptions.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0f12 0%,#1c0b0e 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:126px;width:620px;z-index:5}}
.q{{font-family:'Anton',sans-serif;font-size:118px;line-height:1.0;color:{PAPER};letter-spacing:.01em;margin-left:-4px}}
.old{{color:#77746c;text-decoration-color:{RED};text-decoration-thickness:12px}}
.arr{{color:{RED}}}
.attr{{font-family:'Archivo Black',sans-serif;font-size:22px;color:{PAPER};margin-top:12px;letter-spacing:.04em}}
.sub{{font-family:'Inter',sans-serif;font-weight:700;font-size:20px;line-height:1.3;color:#c8c4ba;margin-top:12px;border-left:6px solid {YEL};padding-left:14px;width:560px}}
.panel{{position:absolute;right:48px;top:100px;width:470px;height:372px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:46px 0 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:20px}}
.ch{{font-family:'Archivo Black',sans-serif;font-size:22px;letter-spacing:.12em}}
.cn{{font-family:'Anton',sans-serif;font-size:104px}}
.cl{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.1em}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:24px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
""")
def render(html):
    out_html = OUT / f"{NAME}.html"; out_html.write_text(html)
    png = OUT / "card.png"
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", "--window-size=1200,675", f"--screenshot={png}",
                        "file://" + str(out_html)], capture_output=True, text=True)
    if r.returncode != 0: sys.exit("render failed: " + r.stderr[-800:])
    out_html.unlink()
    return png
if __name__ == "__main__":
    p = render(html); print(p, p.stat().st_size)
