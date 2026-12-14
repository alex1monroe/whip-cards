#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Sen. Blumenthal presses 26 White House ballroom donors on favorable treatment.
Sources: Reuters, Dec 14, 2026 12:59 PM EST (David Shepardson); Washington Post, Dec 14, 2026
https://www.streetinsider.com/Reuters/Senator+probes+if+firms+made+White+House+ballroom+donations+for+favorable+treatment/27470217.html
https://www.washingtonpost.com/politics/2026/12/14/white-house-ballroom-donors-pressed-allegations-favorable-treatment/
Facts: top Democrat on Senate investigations subcommittee asked two dozen companies incl Google, Apple, Microsoft, Comcast,
T-Mobile, Amazon; also wrote to Lockheed Martin, Meta, Union Pacific and Brandon Lutnick (Cantor Fitzgerald chair, son of
Commerce Sec. Howard Lutnick). Said many donors had pending business or mergers before the administration. WaPo: 26 donors.
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-ballroom-donors-blumenthal"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

ICON = {
 "letter": '<svg viewBox="0 0 64 64"><rect x="6" y="14" width="52" height="36" rx="3" fill="none" stroke="currentColor" stroke-width="5"/><path d="M8 17 L32 36 L56 17" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/></svg>',
 "revoke": '<svg viewBox="0 0 64 64"><rect x="12" y="6" width="34" height="46" rx="3" fill="none" stroke="currentColor" stroke-width="5"/><line x1="19" y1="18" x2="39" y2="18" stroke="currentColor" stroke-width="4"/><line x1="19" y1="27" x2="39" y2="27" stroke="currentColor" stroke-width="4"/><circle cx="45" cy="45" r="14" fill="#09090b" stroke="#ff2d2a" stroke-width="5"/><line x1="35" y1="55" x2="55" y2="35" stroke="#ff2d2a" stroke-width="5"/></svg>',
 "chip": '<svg viewBox="0 0 64 64"><rect x="16" y="16" width="32" height="32" rx="3" fill="none" stroke="currentColor" stroke-width="5"/><rect x="25" y="25" width="14" height="14" fill="currentColor"/><g stroke="currentColor" stroke-width="4"><line x1="24" y1="4" x2="24" y2="14"/><line x1="32" y1="4" x2="32" y2="14"/><line x1="40" y1="4" x2="40" y2="14"/><line x1="24" y1="50" x2="24" y2="60"/><line x1="32" y1="50" x2="32" y2="60"/><line x1="40" y1="50" x2="40" y2="60"/><line x1="4" y1="24" x2="14" y2="24"/><line x1="4" y1="32" x2="14" y2="32"/><line x1="4" y1="40" x2="14" y2="40"/><line x1="50" y1="24" x2="60" y2="24"/><line x1="50" y1="32" x2="60" y2="32"/><line x1="50" y1="40" x2="60" y2="40"/></g></svg>',
 "capitol": '<svg viewBox="0 0 64 64"><path d="M20 30 C20 16 44 16 44 30 Z" fill="currentColor"/><rect x="30" y="6" width="4" height="10" fill="currentColor"/><rect x="10" y="30" width="44" height="4" fill="currentColor"/><rect x="14" y="36" width="5" height="16" fill="currentColor"/><rect x="25" y="36" width="5" height="16" fill="currentColor"/><rect x="36" y="36" width="5" height="16" fill="currentColor"/><rect x="47" y="36" width="5" height="16" fill="currentColor"/><rect x="8" y="54" width="48" height="5" fill="currentColor"/></svg>',
 "pin": '<svg viewBox="0 0 64 64"><path d="M32 58 C32 58 12 36 12 24 A20 20 0 0 1 52 24 C52 36 32 58 32 58 Z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><circle cx="32" cy="24" r="7" fill="currentColor"/></svg>',
 "server": '<svg viewBox="0 0 64 64"><rect x="10" y="6" width="44" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="5"/><rect x="10" y="25" width="44" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="5"/><rect x="10" y="44" width="44" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="5"/><circle cx="44" cy="13" r="3" fill="currentColor"/><circle cx="44" cy="32" r="3" fill="currentColor"/><circle cx="44" cy="51" r="3" fill="currentColor"/></svg>',
 "flask": '<svg viewBox="0 0 64 64"><path d="M24 6 H40 M27 6 V24 L10 54 Q8 58 13 58 H51 Q56 58 54 54 L37 24 V6" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M17 44 H47" stroke="currentColor" stroke-width="4"/></svg>',
 "dollar": '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="26" fill="none" stroke="currentColor" stroke-width="5"/><text x="32" y="44" text-anchor="middle" font-family="Archivo Black" font-size="34" fill="currentColor">$</text></svg>',
}

def step(cls, icon, kicker, title):
    return f'<div class="st {cls}"><div class="ic">{ICON[icon]}</div><div class="k">{kicker}</div><div class="t">{title}</div></div>'

ARROW = '<div class="ar">&#9654;</div>'
html = wrap(f"""
<div class="footer"><span>Sources: Reuters; Washington Post (Dec. 14)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; ETHICS</span></div>
<div class="h1">SENATOR PRESSES <span class="y">26 BALLROOM DONORS</span></div>
<div class="flow">
  {step("", "letter", "SEN. BLUMENTHAL", "Letters to 26 donors")}
  {step("", "server", "INCLUDES", "Google, Apple, Amazon, Meta")}
  {step("", "dollar", "ALSO", "Brandon Lutnick, Cantor chair")}
  {step("hot", "revoke", "THE QUESTION", "Gifts tied to favors?")}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">A request for answers, not a finding. He says many donors had business pending before the administration.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 34%,#5a0f14 0%,#2a0a0e 44%,#09090b 84%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:124px;font-family:'Anton',sans-serif;font-size:50px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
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
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:28px;line-height:1.18;letter-spacing:-.01em;color:{PAPER}}}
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
