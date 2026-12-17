#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Trump on Fed Chair Kevin Warsh, Dec 17 2026 (American Business Forum, Miami; interview w/ Maria Bartiromo).
Quote verified: Reuters (Jarrett Renshaw, Dec 17) + event video audio (faster-whisper small.en): "...disappointed so far, but let's see what happens."
"lowest interest rate anywhere in the world": @RapidResponse47 clip 2133658729669448042 (audio, 0:02-0:06).
Rate path: federalreserve.gov FOMC statements, 2026 (all 8 meetings). Dec 9 statement: raised 1/4 pt to 4 to 4-1/4 percent, 12-0; "Inflation remains elevated."
Does not post."""
import sys
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa"); sys.path.insert(0, "/home/box/whip/breaking/2026-12-17-ogles-ethics-referral")
from v4base import wrap
from cardcss import render, RED, YEL, PAPER, MUTE, INK
OUT = Path(__file__).resolve().parent
NAME = "breaking-trump-warsh-disappointed"
# (meeting, lower bound, upper bound) from FOMC statements
M = [("JAN 28", 3.50, 3.75), ("MAR 18", 3.50, 3.75), ("APR 29", 3.50, 3.75), ("JUN 17", 3.50, 3.75),
     ("JUL 29", 3.50, 3.75), ("SEP 16", 3.75, 4.00), ("OCT 28", 3.75, 4.00), ("DEC 9", 4.00, 4.25)]
W, H, X0, Y0 = 500, 196, 10, 10
lo, hi = 3.25, 4.40
def y(v): return Y0 + (hi - v) / (hi - lo) * H
cw = W / len(M)
bars, labels, vals = [], [], []
for i, (d, a, b) in enumerate(M):
    x = X0 + i * cw + 8
    last = i == len(M) - 1
    hike = i > 0 and a > M[i-1][1]
    col = YEL if last else ("#c8c4ba" if hike else "#55525a")
    bars.append(f'<rect x="{x:.1f}" y="{y(b):.1f}" width="{cw-16:.1f}" height="{y(a)-y(b):.1f}" fill="{col}"/>')
    labels.append(f'<text x="{x+(cw-16)/2:.1f}" y="{Y0+H+22}" text-anchor="middle" class="ml{" on" if last else ""}">{d}</text>')
    if hike: vals.append(f'<text x="{x+(cw-16)/2:.1f}" y="{y(b)-10:.1f}" text-anchor="middle" class="hv{" on" if last else ""}">HIKE</text>')
grid = "".join(f'<line x1="{X0}" x2="{X0+W}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#2a2a32" stroke-width="1"/><text x="{X0+W+6}" y="{y(v)+5:.1f}" class="gl">{v:.2f}%</text>' for v in (3.5, 3.75, 4.0, 4.25))
svg = f'<svg width="580" height="240" viewBox="0 0 580 240">{grid}{"".join(bars)}{"".join(vals)}{"".join(labels)}</svg>'
html = wrap(f"""
<div class="footer"><span>Sources: Federal Reserve FOMC statements, 2026; Reuters and event video, Dec. 17; @RapidResponse47</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; MARKETS &middot; FEDERAL RESERVE</span></div>
<div class="left">
  <div class="h1">TRUMP ON WARSH:<br><span class="y">&ldquo;DISAPPOINTED<br>SO FAR&rdquo;</span></div>
  <div class="q">&ldquo;&hellip;but let&rsquo;s see what happens.&rdquo;<div class="who">President Trump on Fed Chair Kevin Warsh, Dec. 17</div></div>
  <div class="other"><span class="ol">FED, DEC. 9</span>Raised rates, 12&ndash;0: &ldquo;Inflation remains elevated.&rdquo;</div>
</div>
<div class="panel">
  <div class="ph">FED&rsquo;S TARGET RATE RANGE, 2026 MEETINGS</div>
  {svg}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">The Fed&rsquo;s rate is now <b>4%&ndash;4.25%</b>, after two hikes this year. Credit card and loan rates tend to follow it.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#4a0c14 0%,#22080e 44%,#09090b 84%)}}
.tag{{position:absolute;top:70px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:118px;width:540px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:66px;line-height:1.0;color:{PAPER};letter-spacing:.01em}}
.q{{font-family:'Inter',sans-serif;font-weight:800;font-size:25px;line-height:1.2;color:{PAPER};margin-top:16px;border-left:6px solid {YEL};padding-left:14px}}
.who{{font-family:'Inter',sans-serif;font-weight:600;font-size:14px;color:#c8c4ba;margin-top:4px}}
.other{{font-family:'Inter',sans-serif;font-weight:700;font-size:17px;line-height:1.3;color:{PAPER};margin-top:14px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.14em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;margin-right:10px;vertical-align:2px}}
.panel{{position:absolute;right:48px;top:118px;width:560px;height:350px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 16px 0}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{PAPER};margin-bottom:14px}}
.ml{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.06em;fill:{MUTE}}} .ml.on{{fill:{YEL}}}
.hv{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;fill:#c8c4ba}} .hv.on{{fill:{YEL}}}
.gl{{font-family:'Barlow Condensed',sans-serif;font-weight:700;font-size:16px;fill:{MUTE}}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:25px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
.mt b{{color:{YEL}}}
""")
if __name__ == "__main__": render(OUT, NAME, html)
