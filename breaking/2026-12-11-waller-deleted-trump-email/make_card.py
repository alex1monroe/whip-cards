#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Fed Gov. Christopher Waller says he "read it and deleted it" re: a White House aide's email
on President Trump's behalf telling the Fed to cut rates. Source: Reuters, Dec 11, 2026 (Atlantic Council event).
Context: Fed raised rates a quarter point Dec. 9 and signaled more hikes.
Copy-build of ../2026-12-11-spacexsi-southaven-noise-wall/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-waller-deleted-trump-email"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

def building(cx, base, w, pediment, label):
    """Simple columned building icon centered at cx, sitting on y=base."""
    h = 70; x = cx - w/2; top = base - h
    cols = "".join(f'<rect x="{x+10+i*(w-28)/4:.1f}" y="{top+14}" width="8" height="{h-24}" fill="{PAPER}"/>' for i in range(5))
    if pediment:
        roof = f'<polygon points="{x-6},{top+12} {cx},{top-22} {x+w+6},{top+12}" fill="{PAPER}"/>'
    else:  # flat roof, small flag
        roof = (f'<rect x="{x-6}" y="{top+2}" width="{w+12}" height="10" fill="{PAPER}"/>'
                f'<line x1="{cx}" y1="{top+2}" x2="{cx}" y2="{top-26}" stroke="{PAPER}" stroke-width="3"/>'
                f'<rect x="{cx}" y="{top-26}" width="20" height="12" fill="{RED}"/>')
    return (f'{roof}<rect x="{x}" y="{top+12}" width="{w}" height="4" fill="{PAPER}"/>{cols}'
            f'<rect x="{x-8}" y="{base-10}" width="{w+16}" height="10" fill="{PAPER}"/>'
            f'<text x="{cx}" y="{base+24}" text-anchor="middle" class="bl">{label}</text>')

env_x, env_y, env_w, env_h = 168, 58, 94, 62
trash_cx, trash_top = 352, 244
svg = f"""<svg width="430" height="345" viewBox="0 0 430 345">
<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="{YEL}"/></marker></defs>
{building(64, 140, 92, False, "WHITE HOUSE")}
{building(352, 140, 92, True, "FED")}
<!-- envelope -->
<rect x="{env_x}" y="{env_y}" width="{env_w}" height="{env_h}" rx="4" fill="{YEL}"/>
<polyline points="{env_x},{env_y} {env_x+env_w/2},{env_y+34} {env_x+env_w},{env_y}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>
<text x="{env_x+env_w/2}" y="{env_y+env_h+24}" text-anchor="middle" class="bn2" fill="{YEL}">&#8220;CUT RATES&#8221;</text>
<line x1="124" y1="{env_y+env_h/2}" x2="{env_x-8}" y2="{env_y+env_h/2}" stroke="{YEL}" stroke-width="4" marker-end="url(#ah)"/>
<line x1="{env_x+env_w+8}" y1="{env_y+env_h/2}" x2="290" y2="{env_y+env_h/2}" stroke="{YEL}" stroke-width="4" marker-end="url(#ah)"/>
<!-- Fed -> trash -->
<line x1="{trash_cx}" y1="172" x2="{trash_cx}" y2="{trash_top-38}" stroke="{RED}" stroke-width="4" stroke-dasharray="7 5" marker-end="url(#ah)"/>
<g transform="rotate(-18 {trash_cx} {trash_top-20})"><rect x="{trash_cx-19}" y="{trash_top-33}" width="38" height="25" rx="2" fill="{YEL}"/>
<polyline points="{trash_cx-19},{trash_top-33} {trash_cx},{trash_top-20} {trash_cx+19},{trash_top-33}" fill="none" stroke="{INK}" stroke-width="2.5"/></g>
<!-- trash can -->
<rect x="{trash_cx-44}" y="{trash_top}" width="88" height="10" rx="2" fill="{RED}"/>
<rect x="{trash_cx-14}" y="{trash_top-8}" width="28" height="8" rx="2" fill="{RED}"/>
<polygon points="{trash_cx-38},{trash_top+14} {trash_cx+38},{trash_top+14} {trash_cx+30},{trash_top+92} {trash_cx-30},{trash_top+92}" fill="{RED}"/>
<line x1="{trash_cx-16}" y1="{trash_top+26}" x2="{trash_cx-13}" y2="{trash_top+80}" stroke="#b81d1b" stroke-width="5"/>
<line x1="{trash_cx}" y1="{trash_top+26}" x2="{trash_cx}" y2="{trash_top+80}" stroke="#b81d1b" stroke-width="5"/>
<line x1="{trash_cx+16}" y1="{trash_top+26}" x2="{trash_cx+13}" y2="{trash_top+80}" stroke="#b81d1b" stroke-width="5"/>
<text x="{trash_cx-62}" y="{trash_top+62}" text-anchor="end" class="bn" fill="{PAPER}">DELETED</text>
</svg>"""

html = wrap(f"""
<div class="footer"><span>Source: Reuters, Dec. 11, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">THE FED &middot; RATES</span></div>
<div class="left">
  <div class="q">&#8220;I READ IT<br>AND <span class="y">DELETED IT.</span>&#8221;</div>
  <div class="attr">&mdash; Fed Gov. Christopher Waller</div>
  <div class="sub">On a White House aide&rsquo;s email for President Trump telling the Fed to cut rates</div>
</div>
<div class="panel">
  <div class="ph">THE EMAIL</div>
  {svg}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">The Fed raised rates a quarter point Dec. 9 and signaled more hikes. The White House is pushing for cuts.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a1414 0%,#1c0f0f 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:132px;width:620px;z-index:5}}
.q{{font-family:'Anton',sans-serif;font-size:96px;line-height:1.0;color:{PAPER};letter-spacing:.01em;margin-left:-4px}}
.attr{{font-family:'Archivo Black',sans-serif;font-size:22px;color:{PAPER};margin-top:12px;letter-spacing:.02em}}
.sub{{font-family:'Inter',sans-serif;font-weight:700;font-size:17px;line-height:1.3;color:#c8c4ba;margin-top:12px;border-left:6px solid {YEL};padding-left:14px;width:540px}}
.panel{{position:absolute;right:48px;top:100px;width:470px;height:372px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:12px 20px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:2px}}
.bn{{font-family:'Anton',sans-serif;font-size:30px}}
.bn2{{font-family:'Anton',sans-serif;font-size:22px}}
.bl{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.08em;fill:{PAPER}}}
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
