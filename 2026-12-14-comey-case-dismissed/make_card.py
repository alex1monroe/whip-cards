#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Judge dismisses DOJ classified-leak case against James Comey (statute of limitations).
Sources: AP, Dec 14, 2026 (headline/lede; full text fetch got a 403):
  https://apnews.com/article/comey-trump-classified-leak-justice-82b662c2631bdd52ae4c3007cf546a98
NBC News (Reilly/Grumbach), CNBC (Mangan, 3:37 PM EST), Politico (Cheney/Gerstein), WaPo, Dec 14, 2026.
Court record: U.S. v. Comey, 1:26-cr-00229 (D.D.C.) - information filed Oct 5, 2026, unsealed Oct 26, 2026.
Timeline: Sep 25, 2025 E.D. Va. indictment (false statements/obstruction) -> Nov 24, 2025 dismissed (Halligan appointment).
Apr 28, 2026 N.C. indictment ("8647" post) - pending. Oct 5, 2026 D.C. criminal information -> Dec 14, 2026 dismissed.
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-comey-case-dismissed"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

def node(cls, date, kicker, title):
    return f'<div class="nd {cls}"><div class="dt">{date}</div><div class="dot"></div><div class="k">{kicker}</div><div class="t">{title}</div></div>'

html = wrap(f"""
<div class="footer"><span>Sources: AP; NBC News; CNBC; court docket U.S. v. Comey, D.D.C. (Dec. 14)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; ETHICS &amp; JUSTICE</span></div>
<div class="h1">JUDGE TOSSES COMEY LEAK CASE: <span class="y">THE CLOCK RAN OUT</span></div>
<div class="tl-box">
  <div class="lbl">THREE TRUMP DOJ CASES AGAINST JAMES COMEY</div>
  <div class="line"></div>
  <div class="nodes">
    {node("c1", "SEP 25, 2025", "CASE 1 &middot; VIRGINIA", "Indicted: false statements to Congress")}
    {node("x", "NOV 24, 2025", "DISMISSED", "Judge: prosecutor unlawfully appointed")}
    {node("p", "APR 28, 2026", "CASE 2 &middot; N. CAROLINA", "&ldquo;8647&rdquo; post &middot; still pending")}
    {node("c1", "OCT 5, 2026", "CASE 3 &middot; D.C.", "Filed as information, not indictment")}
    {node("x hot", "DEC 14, 2026", "DISMISSED", "Statute of limitations missed")}
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The 10-year deadline needed a grand jury indictment. The judge left room for a timely one; Trump says DOJ will refile.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 34%,#5a0f14 0%,#2a0a0e 44%,#09090b 84%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:124px;font-family:'Anton',sans-serif;font-size:50px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.tl-box{{position:absolute;left:48px;right:48px;top:210px;height:250px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;padding:18px 22px 0}}
.lbl{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{MUTE}}}
.line{{position:absolute;left:60px;right:60px;top:104px;height:4px;background:linear-gradient(90deg,#55524c,#55524c 70%,{RED})}}
.nodes{{position:absolute;left:22px;right:22px;top:50px;display:flex;justify-content:space-between}}
.nd{{width:204px;text-align:center;color:#c8c4ba}}
.dt{{font-family:'Archivo Black',sans-serif;font-size:16px;letter-spacing:.06em;color:{PAPER};height:26px}}
.dot{{width:30px;height:30px;border-radius:50%;margin:13px auto 0;background:#c8c4ba;border:5px solid #0a0a0e;box-shadow:0 0 0 3px #c8c4ba;position:relative;z-index:2}}
.x .dot{{background:{RED};box-shadow:0 0 0 3px {RED}}}
.p .dot{{background:{YEL};box-shadow:0 0 0 3px {YEL}}}
.k{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.1em;color:{MUTE};margin-top:16px}}
.x .k{{color:{RED}}} .p .k{{color:{YEL}}}
.t{{font-family:'Anton',sans-serif;font-size:25px;line-height:1.06;color:{PAPER};margin-top:6px}}
.hot .t{{color:{YEL};font-size:27px}} .hot .dt{{color:{YEL}}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:27px;line-height:1.18;letter-spacing:-.01em;color:{PAPER}}}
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
