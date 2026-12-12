#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Maryland declares State of Emergency over AI-driven cyber incidents; BEACON UI system offline
(Gov. Moore press release Dec 11, 2026; AP: first state to declare). Grid: AP (Dec 9-10) at least 17 states' UI systems hit,
at least 7 portals offline, per a government official. Copy-build of ../2026-12-11-aca-marketplace-outage/make_card.py. Illustration only."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-maryland-cyber-emergency"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
cells = []
for i in range(17):
    r, c = divmod(i, 6)
    x, y = 30 + c*70, 20 + r*70
    if i == 0: fill, stroke = YEL, YEL
    elif i < 7: fill, stroke = RED, RED
    else: fill, stroke = "#2a2a30", "#4a4a52"
    cells.append(f'<rect x="{x}" y="{y}" width="58" height="58" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
cells.append(f'<text x="59" y="58" text-anchor="middle" class="md" fill="{INK}">MD</text>')
svg = f"""<svg width="470" height="300" viewBox="0 0 470 300">{''.join(cells)}
<rect x="30" y="242" width="16" height="16" rx="3" fill="{YEL}"/><text x="54" y="256" class="cl" fill="{PAPER}">EMERGENCY</text>
<rect x="170" y="242" width="16" height="16" rx="3" fill="{RED}"/><text x="194" y="256" class="cl" fill="{PAPER}">PORTAL OFFLINE</text>
<rect x="350" y="242" width="16" height="16" rx="3" fill="#2a2a30" stroke="#4a4a52"/><text x="374" y="256" class="cl" fill="{PAPER}">HIT</text>
</svg>"""
html = wrap(f"""
<div class="footer"><span>Sources: Office of Gov. Wes Moore; AP, Dec. 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">CYBER &middot; JOBLESS BENEFITS</span></div>
<div class="left">
  <div class="q">STATE OF<br><span class="y">EMERGENCY</span></div>
  <div class="attr">MARYLAND &middot; FIRST STATE TO DECLARE</div>
  <div class="sub">Unemployment portal still offline after AI-driven cyberattacks</div>
</div>
<div class="panel"><div class="ph">STATE UNEMPLOYMENT SYSTEMS HIT: AT LEAST 17</div>{svg}</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Maryland can fast-track rules, staff and National Guard cyber help. Filers should use only official state sites.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0f12 0%,#1c0b0e 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:126px;width:620px;z-index:5}}
.q{{font-family:'Anton',sans-serif;font-size:112px;line-height:1.0;color:{PAPER};letter-spacing:.01em;margin-left:-4px}}
.attr{{font-family:'Archivo Black',sans-serif;font-size:22px;color:{PAPER};margin-top:12px;letter-spacing:.04em}}
.sub{{font-family:'Inter',sans-serif;font-weight:700;font-size:20px;line-height:1.3;color:#c8c4ba;margin-top:12px;border-left:6px solid {YEL};padding-left:14px;width:560px}}
.panel{{position:absolute;right:48px;top:100px;width:470px;height:372px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:24px 0 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.1em;color:{MUTE};text-align:center;margin-bottom:14px}}
.md{{font-family:'Archivo Black',sans-serif;font-size:20px}}
.cl{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.08em}}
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
