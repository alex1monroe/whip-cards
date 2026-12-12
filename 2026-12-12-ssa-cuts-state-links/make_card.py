#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): SSA suspends connections with state unemployment systems amid cyberattacks (AP, Dec 12, 2026).
Copy-build of ../2026-12-12-nspm19-cyber-grants/make_card.py. Illustration only."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-ssa-cuts-state-links"
RED, YEL, INK, PAPER, MUTE, GRN = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#3ddc84"
tiles = [("KS", "OFFLINE", RED), ("MD", "OFFLINE", RED), ("MO", "OFFLINE", RED), ("TX", "OFFLINE", RED), ("NJ", "BACK UP", GRN), ("WI", "BACK UP", GRN)]
parts = []
for i, (st, lab, col) in enumerate(tiles):
    x = (i % 3) * 142; y = (i // 3) * 132
    fill = col if lab == "OFFLINE" else "none"
    tc = INK if lab == "OFFLINE" else col
    parts.append(f'<rect x="{x+2}" y="{y+2}" width="128" height="112" rx="10" fill="{fill}" stroke="{col}" stroke-width="4"/>')
    parts.append(f'<text x="{x+66}" y="{y+68}" text-anchor="middle" class="st" fill="{tc}">{st}</text>')
    parts.append(f'<text x="{x+66}" y="{y+98}" text-anchor="middle" class="sl" fill="{tc}">{lab}</text>')
svg = f'<svg width="430" height="270" viewBox="0 0 430 270">{"".join(parts)}</svg>'
html = wrap(f"""
<div class="footer"><span>Source: AP, Dec. 12, 2026 (SSA statement; state status as of Sat. afternoon)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">CYBER &middot; JOBLESS BENEFITS</span></div>
<div class="left">
  <div class="q">SSA CUTS<br><span class="y">STATE LINKS</span></div>
  <div class="attr">SOCIAL SECURITY PAUSES DATA LINKS</div>
  <div class="sub">To state unemployment systems, to keep the cyberattacks from spreading</div>
</div>
<div class="panel"><div class="ph">STATE UNEMPLOYMENT SYSTEMS</div><div style="padding:0 20px">{svg}</div></div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">New jobless claims may take longer to verify. Ongoing claims are less likely to be affected.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0f12 0%,#1c0b0e 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:126px;width:620px;z-index:5}}
.q{{font-family:'Anton',sans-serif;font-size:104px;line-height:1.0;color:{PAPER};letter-spacing:.01em;margin-left:-4px}}
.attr{{font-family:'Archivo Black',sans-serif;font-size:22px;color:{PAPER};margin-top:12px;letter-spacing:.04em}}
.sub{{font-family:'Inter',sans-serif;font-weight:700;font-size:20px;line-height:1.3;color:#c8c4ba;margin-top:12px;border-left:6px solid {YEL};padding-left:14px;width:560px}}
.panel{{position:absolute;right:48px;top:100px;width:470px;height:372px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:24px 0 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.1em;color:{MUTE};text-align:center;margin-bottom:18px}}
.st{{font-family:'Anton',sans-serif;font-size:52px}}
.sl{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.1em}}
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
