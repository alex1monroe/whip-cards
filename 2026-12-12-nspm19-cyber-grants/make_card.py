#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Trump NSPM-19 (Dec 11, 2026) federal cybersecurity review after AI-driven attacks on state systems.
Timeline from memo text (whitehouse.gov). Copy-build of ../2026-12-11-maryland-cyber-emergency/make_card.py. Illustration only."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-nspm19-cyber-grants"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
rows = [("30 DAYS", "Agencies list internet-facing systems", 0.08, PAPER),
        ("60 DAYS", "Review grants; tie funds to cyber rules", 0.16, YEL),
        ("90 DAYS", "Plan + cost to replace old systems", 0.25, PAPER),
        ("12 MONTHS", "Outdated systems out (if funded)", 1.0, RED)]
parts = []
for i, (lab, txt, frac, col) in enumerate(rows):
    y = 14 + i*70
    parts.append(f'<text x="0" y="{y+16}" class="rl" fill="{col}">{lab}</text>')
    parts.append(f'<rect x="0" y="{y+26}" width="{max(28, int(430*frac))}" height="14" rx="4" fill="{col}"/>')
    parts.append(f'<text x="0" y="{y+60}" class="rt" fill="#c8c4ba">{txt}</text>')
svg = f'<svg width="430" height="300" viewBox="0 0 430 300">{"".join(parts)}</svg>'
html = wrap(f"""
<div class="footer"><span>Source: White House NSPM-19, Dec. 11, 2026; AP</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">CYBER &middot; STATE SYSTEMS</span></div>
<div class="left">
  <div class="q">CYBER RULES<br><span class="y">FOR GRANTS</span></div>
  <div class="attr">TRUMP ORDERS FEDERAL CYBER REVIEW</div>
  <div class="sub">After AI-driven attacks hit state unemployment systems</div>
</div>
<div class="panel"><div class="ph">WHAT THE MEMO ORDERS, AND WHEN</div><div style="padding:0 20px">{svg}</div></div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Some federal grants could require minimum cyber safeguards. A replacement-cost plan for old systems is due in 90 days.</div>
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
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.1em;color:{MUTE};text-align:center;margin-bottom:10px}}
.rl{{font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.08em}}
.rt{{font-family:'Inter',sans-serif;font-weight:700;font-size:16px}}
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
