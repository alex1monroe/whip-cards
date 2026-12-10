#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): NYT analysis finds DOJ did not release dozens of Epstein records (FBI interview summaries
with Epstein's banker, reports about Trump and Barr, hours of Bannon-Epstein video, Saudi deal documents). 2M+ pages not released overall.
Source: New York Times analysis, Dec 9, 2026 (syndicated: staradvertiser.com/2026/12/09/breaking-news/epstein-files-release-omits-records-tied-to-trump-banker-bannon/).
Copy-build of ../2026-12-09-hatch-act-cabinet-mamdani/make_card.py (v4base). Two-tone chip, no dot. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-epstein-files-missing-records"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

ITEMS = [("FBI", "FBI interview summaries, incl. Epstein&rsquo;s banker"),
         ("RPT", "Reports about Trump and ex-AG Barr"),
         ("VID", "Hours of video: Bannon interviewing Epstein"),
         ("DOC", "Documents on a Saudi business deal")]
rows = "".join(f'<div class="row"><div class="ic">{i}</div><div class="rt">{t}</div><div class="x">NOT RELEASED</div></div>' for i, t in ITEMS)
html = wrap(f"""
<div class="footer"><span>Source: New York Times analysis &middot; Dec 9, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">GOVERNMENT CORRUPTION &amp; ETHICS</span></div>
<div class="left">
  <div class="h1">NYT: DOZENS OF<br>EPSTEIN FILES<br><span class="y">NEVER RELEASED</span></div>
  <div class="other"><span class="ol">DOJ&rsquo;S POSITION</span><br>Officials said the release was the full trove, minus a few exempt categories.</div>
</div>
<div class="panel">
  <div class="ph">WHAT THE TIMES SAYS IS MISSING</div>
  <div class="rows">{rows}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">The 2025 law required DOJ to release its Epstein files, with narrow exceptions.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d14 0%,#1c0a0c 42%,#09090b 82%)}}

.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}}
.tc{{color:{PAPER}}}
.left{{position:absolute;left:48px;top:130px;width:560px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:64px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.y{{color:{YEL}}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:118px;width:500px;height:354px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 18px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{MUTE};text-align:center}}
.strip{{position:absolute;left:48px;right:48px;top:490px;height:114px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:30px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}

.rows{{display:flex;flex-direction:column;gap:9px;margin-top:14px}}
.row{{display:flex;align-items:center;gap:12px;background:#141419;padding:10px 12px;height:64px;box-sizing:border-box}}
.ic{{flex:0 0 52px;height:40px;display:flex;align-items:center;justify-content:center;border:2px solid {YEL};color:{YEL};font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.08em}}
.rt{{flex:1;font-family:'Inter',sans-serif;font-weight:800;font-size:18px;line-height:1.15;color:{PAPER}}}
.x{{flex:0 0 auto;font-family:'Archivo Black',sans-serif;font-size:10px;letter-spacing:.12em;background:{RED};color:{PAPER};padding:3px 7px 2px}}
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
