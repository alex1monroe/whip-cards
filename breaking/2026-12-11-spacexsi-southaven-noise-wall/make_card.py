#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): SpaceXSI (formerly xAI) plans a 64-foot sound wall around the Stanton Road gas-turbine plant
that powers its Colossus data centers in Southaven, Miss., after neighbors' noise complaints and lawsuits.
Sources: WSJ "Elon Musk Is Building a 64-Foot Wall Around His Data Center to Stop the Noise" (Dec 11, 2026; paywalled,
facts via CBS News, The Guardian, The Independent, Quartz); Southaven Mayor Darren Musselwhite at the Dec 1 Board of
Aldermen meeting (Local Memphis, WREG, DeSoto Times, Action News 5); H.R. 11352 (congress.gov).
Comparison heights per The Independent (Great Wall tallest sections ~46 ft; U.S.-Mexico border wall ~30 ft). Home drawn ~25 ft for scale.
Copy-build of ../2026-12-11-waters-sec-nvidia-huang/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-spacexsi-southaven-noise-wall"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

# scale chart: ground at y=300, 4 px per foot
G, S = 300, 4
def bar(x, w, ft, color, label, sub):
    h = ft * S
    return (f'<rect x="{x}" y="{G-h}" width="{w}" height="{h}" fill="{color}"/>'
            f'<text x="{x+w/2}" y="{G-h-10}" text-anchor="middle" class="bn" fill="{PAPER}">{label}</text>'
            f'<text x="{x+w/2}" y="{G+22}" text-anchor="middle" class="bl">{sub[0]}</text>'
            f'<text x="{x+w/2}" y="{G+38}" text-anchor="middle" class="bl">{sub[1]}</text>')
house_h = 25 * S
hx, hw = 336, 70
svg = f"""<svg width="430" height="345" viewBox="0 0 430 345">
<defs><pattern id="brick" width="20" height="10" patternUnits="userSpaceOnUse">
<rect width="20" height="10" fill="{RED}"/><path d="M0 9.5H20M10 0V5M0 5H20M0 5V10M20 5V10" stroke="#b81d1b" stroke-width="1"/></pattern></defs>
{bar(8, 92, 64, "url(#brick)", "64 FT", ("SPACEXSI", "WALL (PLANNED)"))}
{bar(122, 78, 46, "#6b6860", "~46 FT", ("GREAT WALL", "(TALLEST)"))}
{bar(226, 78, 30, "#4a4842", "~30 FT", ("BORDER", "WALL"))}
<rect x="{hx}" y="{G-house_h*0.62}" width="{hw}" height="{house_h*0.62}" fill="#2a2a32" stroke="{PAPER}" stroke-width="2"/>
<polygon points="{hx-6},{G-house_h*0.62} {hx+hw/2},{G-house_h} {hx+hw+6},{G-house_h*0.62}" fill="#2a2a32" stroke="{PAPER}" stroke-width="2"/>
<rect x="{hx+12}" y="{G-house_h*0.5}" width="16" height="14" fill="{YEL}"/><rect x="{hx+42}" y="{G-house_h*0.5}" width="16" height="14" fill="{YEL}"/>
<rect x="{hx+28}" y="{G-28}" width="14" height="28" fill="{YEL}"/>
<text x="{hx+hw/2}" y="{G+22}" text-anchor="middle" class="bl">TWO-STORY</text>
<text x="{hx+hw/2}" y="{G+38}" text-anchor="middle" class="bl">HOME</text>
<line x1="0" y1="{G}" x2="430" y2="{G}" stroke="{YEL}" stroke-width="3"/>
</svg>"""

html = wrap(f"""
<div class="footer"><span>Source: WSJ, Dec. 11, 2026 (via CBS News, The Guardian, The Independent); Southaven Mayor Darren Musselwhite, Dec. 1 aldermen meeting; H.R. 11352, congress.gov</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">DATA CENTERS &middot; NOISE</span></div>
<div class="left">
  <div class="h1">A 64-FOOT WALL<br>TO QUIET THE PLANT<br><span class="y">POWERING COLOSSUS</span></div>
  <div class="sub">Southaven, Miss. &middot; gas-turbine plant &middot; neighbors have sued over noise</div>
  <div class="other"><span class="ol">THE OTHER SIDE</span><br>SpaceXSI says the plant and data centers are not a public nuisance and it has spent millions on sound walls and quieter turbines.</div>
</div>
<div class="panel">
  <div class="ph">HOW TALL IS 64 FEET?</div>
  {svg}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">The mayor expects the wall working by end of January. A House bill filed Dec. 10 would have the EPA set data-center noise guidance.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a1414 0%,#1c0f0f 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:132px;width:620px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:60px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.sub{{font-family:'Inter',sans-serif;font-weight:700;font-size:16px;color:#c8c4ba;margin-top:10px}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:19px;line-height:1.25;color:{PAPER};margin-top:12px;border-left:6px solid {YEL};padding-left:14px;width:560px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:100px;width:470px;height:372px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:12px 20px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:2px}}
.bn{{font-family:'Anton',sans-serif;font-size:26px}}
.bl{{font-family:'Archivo Black',sans-serif;font-size:10px;letter-spacing:.06em;fill:{PAPER}}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:25px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
