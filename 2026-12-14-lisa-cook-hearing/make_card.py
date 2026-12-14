#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): White House panel holds closed-door hearing on firing Fed Gov. Lisa Cook.
Sources: AP Dec 11 https://apnews.com/article/trump-cook-federal-reserve-0b581df281c3cff9ceb78857a88be5a9
CNBC Dec 14 https://www.cnbc.com/2026/12/14/lisa-cook-kevin-hassett-doj-investigation-fed.html (also WaPo Dec 14)
Facts: hearing today (Mon Dec 14), Roosevelt Room, closed-door; 3-member panel incl. Kevin Hassett; Cook denies wrongdoing,
won't attend, lawyers call it an "ambush"; Hassett letter: "no active DOJ criminal investigation"; only DOJ civil attorneys attend;
Fed Act allows removal "for cause", cause undefined.
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-lisa-cook-hearing"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

ICON = {
 "wh": '<svg viewBox="0 0 64 64"><path d="M6 26 L32 10 L58 26 Z" fill="currentColor"/><rect x="10" y="28" width="44" height="4" fill="currentColor"/><rect x="14" y="34" width="5" height="18" fill="currentColor"/><rect x="25" y="34" width="5" height="18" fill="currentColor"/><rect x="36" y="34" width="5" height="18" fill="currentColor"/><rect x="47" y="34" width="5" height="18" fill="currentColor"/><rect x="8" y="54" width="48" height="5" fill="currentColor"/></svg>',
 "door": '<svg viewBox="0 0 64 64"><rect x="16" y="6" width="32" height="52" rx="2" fill="none" stroke="currentColor" stroke-width="5"/><circle cx="40" cy="34" r="3.5" fill="currentColor"/><rect x="8" y="56" width="48" height="4" fill="currentColor"/></svg>',
 "absent": '<svg viewBox="0 0 64 64"><circle cx="32" cy="20" r="11" fill="currentColor"/><path d="M12 58 C12 40 52 40 52 58 Z" fill="currentColor"/><line x1="6" y1="6" x2="58" y2="58" stroke="#ff2d2a" stroke-width="7" stroke-linecap="round"/></svg>',
 "doj": '<svg viewBox="0 0 64 64"><rect x="10" y="8" width="38" height="48" rx="3" fill="none" stroke="currentColor" stroke-width="5"/><line x1="18" y1="20" x2="40" y2="20" stroke="currentColor" stroke-width="4"/><line x1="18" y1="30" x2="40" y2="30" stroke="currentColor" stroke-width="4"/><circle cx="46" cy="46" r="13" fill="#09090b" stroke="#ff2d2a" stroke-width="5"/><line x1="37" y1="55" x2="55" y2="37" stroke="#ff2d2a" stroke-width="5"/></svg>',
}

def step(cls, icon, kicker, title):
    return f'<div class="st {cls}"><div class="ic">{ICON[icon]}</div><div class="k">{kicker}</div><div class="t">{title}</div></div>'

ARROW = '<div class="ar">&#9654;</div>'
html = wrap(f"""
<div class="footer"><span>Sources: AP (Dec. 11), CNBC (Dec. 14)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">FEDERAL RESERVE</span></div>
<div class="h1">WHITE HOUSE PANEL WEIGHS FIRING <span class="y">FED&rsquo;S LISA COOK</span></div>
<div class="flow">
  {step("", "wh", "3-MEMBER PANEL", "White House panel")}
  {ARROW}
  {step("hot", "door", "TODAY", "Closed-door hearing")}
  {ARROW}
  {step("", "absent", "DENIES WRONGDOING", "Cook won&rsquo;t attend")}
  {ARROW}
  {step("", "doj", "HASSETT LETTER", "DOJ: no active criminal probe")}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The Fed Act allows firing a governor &ldquo;for cause&rdquo; but doesn&rsquo;t define cause. Cook&rsquo;s lawyers say there is none.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 34%,#5a0f14 0%,#2a0a0e 44%,#09090b 84%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:124px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.flow{{position:absolute;left:48px;right:48px;top:210px;height:250px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;display:flex;align-items:flex-start;justify-content:space-between;padding:44px 22px 0}}
.st{{width:228px;text-align:center;color:#c8c4ba}}
.ic{{width:74px;height:74px;margin:0 auto}} .ic svg{{width:100%;height:100%}}
.hot{{color:{YEL}}}
.k{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.12em;color:{MUTE};margin-top:14px}}
.hot .k{{color:{YEL}}}
.t{{font-family:'Anton',sans-serif;font-size:30px;line-height:1.05;color:{PAPER};margin-top:8px}}
.hot .t{{color:{YEL};font-size:33px}}
.ar{{color:{RED};font-size:30px;flex:0 0 auto;margin-top:22px}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:26px;line-height:1.18;letter-spacing:-.01em;color:{PAPER}}}
""")
def render(html):
    out_html = OUT / f"{NAME}.html"; out_html.write_text(html)
    png = OUT / "card.png"
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", "--window-size=1200,675", f"--screenshot={png}",
                        "file://" + str(out_html)], capture_output=True, text=True)
    if r.returncode != 0: sys.exit("render failed: " + r.stderr[-800:])
    return png
if __name__ == "__main__":
    p = render(html); print(p, p.stat().st_size)
