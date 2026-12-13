#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Louisiana House runoffs, Sat Dec 12, 2026.
AP calls: LA-5 Gabe Firment (R) 10:03 PM ET; LA-6 Blake Miguez (R) 10:09 PM ET.
AP results page (updated 10:13-10:14 PM ET): LA-5 Firment 74,208 (56.8%) vs Pat Moore (D) 56,456 (43.2%), est. 88% counted;
LA-6 Miguez 64,176 (57.2%) vs Chauna Banks (D) 48,059 (42.8%), est. 71% counted.
AP: last two House seats of the 2026 midterms; LA-6 was held by Democrat Cleo Fields, redrawn after the April SCOTUS ruling.
DDHQ called LA-6 at 9:40 PM ET and LA-5 at 9:51 PM ET. Copy-build of ../2026-12-12-trump-signs-stopgap/make_card.py.
Bars: two-party share. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-louisiana-runoffs"
RED, YEL, INK, PAPER, MUTE, BLUE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#3d7bff"
RACES = [  # district, R name, R pct, D name, D pct, counted, note
    ("LA-5", "FIRMENT", 56.8, "MOORE", 43.2, 88, "GOP HOLD"),
    ("LA-6", "MIGUEZ", 57.2, "BANKS", 42.8, 71, "GOP FLIP"),
]
def row(i, r):
    d, rn, rp, dn, dp, cnt, note = r
    return f"""
  <div class="row{' r2' if i else ''}">
    <div class="rh"><span class="nm">{d} &middot; {cnt}% COUNTED</span><span class="res">{note}</span></div>
    <div class="names"><span class="rn">{rn} (R) <b>{rp:.1f}%</b></span><span class="dn"><b>{dp:.1f}%</b> {dn} (D)</span></div>
    <div class="track"><div class="fr" style="width:{rp:.2f}%"></div><div class="fd" style="width:{dp:.2f}%"></div><div class="mid"></div></div>
  </div>"""
html = wrap(f"""
<div class="footer"><span>Source: AP race calls and results, Dec 12, 2026 (partial count); Decision Desk HQ</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">LOUISIANA RUNOFFS</span></div>
<div class="left">
  <div class="h1">GOP WINS<br><span class="y">LAST 2 SEATS</span></div>
  <div class="other">Firment and Miguez win the final House races of the 2026 midterms.</div>
  <div class="dl"><div class="dtx"><div class="dk">AP CALLS</div><div class="dv">10:03 &amp; 10:09 PM ET</div></div></div>
</div>
<div class="panel">{''.join(row(i, r) for i, r in enumerate(RACES))}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Every 2026 House race is now decided. LA-6, held by Democrat Cleo Fields, flips under a redrawn map.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d12 0%,#1c0a10 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{RED}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:134px;width:610px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:96px;line-height:1.0;color:{PAPER};letter-spacing:.01em}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:23px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px;width:560px}}
.dl{{margin-top:16px;display:inline-flex;align-items:center;gap:14px;background:{YEL};padding:8px 16px 8px 14px}}
.dk{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK}}}
.dv{{font-family:'Anton',sans-serif;font-size:30px;line-height:1;color:{INK}}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:22px 24px 0;box-sizing:border-box}}
.row{{position:relative}}
.r2{{margin-top:24px;padding-top:22px;border-top:1px solid #24242a}}
.rh{{display:flex;align-items:center;justify-content:space-between}}
.nm{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.14em;color:{PAPER}}}
.res{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;padding:3px 10px 2px;background:{YEL};color:{INK}}}
.names{{display:flex;justify-content:space-between;align-items:baseline;margin-top:10px;font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:20px;letter-spacing:.04em;white-space:nowrap}}
.names b{{font-family:'Anton',sans-serif;font-weight:400;font-size:36px;letter-spacing:0;margin:0 4px}}
.rn{{color:{PAPER}}} .rn b{{color:{RED}}} .dn{{color:{PAPER}}} .dn b{{color:{BLUE}}}
.track{{position:relative;height:40px;background:#2a2a30;margin-top:6px;display:flex}}
.fr{{background:{RED};height:100%}} .fd{{background:{BLUE};height:100%}}
.mid{{position:absolute;left:50%;top:-6px;bottom:-6px;width:2px;background:{PAPER};opacity:.8}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:27px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
