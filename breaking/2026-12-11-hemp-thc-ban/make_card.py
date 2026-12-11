#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): federal ban on most hemp-derived THC drinks/gummies sold outside licensed dispensaries
takes effect at midnight ending Fri Dec 11, 2026. Cap: 0.4 mg THC per container (Nov 2025 spending law; CNBC).
A 10 mg gummy = 25x the cap. Gov. Andy Beshear (D-KY) signed an executive order today (AP; Beshear on X).
Copy-build of ../2026-12-11-waller-deleted-trump-email/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-hemp-thc-ban"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

# Bar graphic: 10 mg gummy bar is 25x the 0.4 mg cap bar (to scale).
X0, LONG = 10, 400
SHORT = LONG / 25  # 16 px
svg = f"""<svg width="430" height="330" viewBox="0 0 430 330">
<text x="{X0}" y="56" class="bl">NEW FEDERAL CAP</text>
<rect x="{X0}" y="72" width="{SHORT:.1f}" height="64" fill="{YEL}"/>
<text x="{X0+SHORT+14:.1f}" y="118" class="bn" fill="{YEL}">0.4 mg</text>
<text x="{X0}" y="214" class="bl">ONE HEMP GUMMY</text>
<rect x="{X0}" y="228" width="{LONG}" height="64" fill="{RED}"/>
<text x="{X0+LONG-14}" y="274" text-anchor="end" class="bn" fill="{PAPER}">10 mg = 25X</text>
</svg>"""

html = wrap(f"""
<div class="footer"><span>Sources: AP, CNBC, Gov. Beshear, Dec. 11, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">HEMP &middot; POLICY</span></div>
<div class="left">
  <div class="q"><span class="y">0.4 mg</span></div>
  <div class="attr">THC CAP PER CONTAINER</div>
  <div class="sub">Federal hemp THC ban takes effect at midnight</div>
</div>
<div class="panel">
  <div class="ph">TO SCALE</div>
  {svg}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Hemp THC gummies and drinks sold outside dispensaries become illegal under federal law. Kentucky&rsquo;s governor ordered protections for hemp farmers.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#14361c 0%,#0f1c12 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:126px;width:620px;z-index:5}}
.q{{font-family:'Anton',sans-serif;font-size:190px;line-height:1.0;color:{PAPER};letter-spacing:.01em;margin-left:-6px}}
.attr{{font-family:'Archivo Black',sans-serif;font-size:28px;color:{PAPER};margin-top:14px;letter-spacing:.04em}}
.sub{{font-family:'Inter',sans-serif;font-weight:700;font-size:20px;line-height:1.3;color:#c8c4ba;margin-top:14px;border-left:6px solid {YEL};padding-left:14px;width:540px}}
.panel{{position:absolute;right:48px;top:100px;width:470px;height:372px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:12px 20px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:2px}}
.bn{{font-family:'Anton',sans-serif;font-size:40px}}
.bl{{font-family:'Archivo Black',sans-serif;font-size:16px;letter-spacing:.1em;fill:{PAPER}}}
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
