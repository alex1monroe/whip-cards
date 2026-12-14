#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Supreme Court declines to hear Texas/Louisiana Ten Commandments classroom-display cases.
Sources: USA Today Dec 14 2026 https://www.usatoday.com/story/news/politics/2026/12/14/supreme-court-10-commandments-public-schools-texas/93189524007/
also Bloomberg Law.
Facts: Dec 14 Court declined to hear disputes over TX and LA laws, enforcement continues; TX law requires King James
Ten Commandments display in every classroom; 1980 Court struck down nearly identical law (establishment clause);
5th Cir. upheld TX law, saying 1980 reasoning was dropped in 2022 praying-coach ruling; challenger families of several
faiths and no faith; TX outgoing AG urged Court not to take case (incoming AG won't defend law).
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-scotus-ten-commandments"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

# Simplified state silhouettes (illustrative, not to scale)
TX = '<svg viewBox="0 0 100 100"><path d="M18 8 L40 8 L40 34 L52 38 L66 40 L82 42 L92 46 L92 64 L84 70 L72 78 L64 86 L62 96 L54 94 L46 84 L40 72 L32 64 L24 66 L16 58 L8 46 L18 46 Z" fill="currentColor"/></svg>'
LA = '<svg viewBox="0 0 100 100"><path d="M12 14 L60 14 L58 30 L52 44 L74 44 L76 54 L84 62 L92 74 L82 84 L66 80 L54 86 L42 80 L28 82 L16 78 L18 62 L12 50 Z" fill="currentColor"/></svg>'

def state(svg, name):
    return f'<div class="sc"><div class="si">{svg}</div><div class="sn">{name}</div></div>'

def tstep(cls, year, title):
    return f'<div class="ts {cls}"><div class="dot"></div><div class="yr">{year}</div><div class="tt">{title}</div></div>'

html = wrap(f"""
<div class="footer"><span>Sources: USA Today, Bloomberg Law (Dec. 14)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">SUPREME COURT</span></div>
<div class="h1">SUPREME COURT LETS <span class="y">TEN COMMANDMENTS</span><br>CLASSROOM LAWS STAND</div>
<div class="panel">
  <div class="states">
    <div class="sk">DISPLAYS REQUIRED</div>
    <div class="row">{state(TX, "TEXAS")}{state(LA, "LOUISIANA")}</div>
  </div>
  <div class="tl-wrap">
    <div class="line"></div>
    {tstep("", "1980", "Court strikes down similar law")}
    {tstep("", "2022", "Coach-prayer ruling")}
    {tstep("", "5TH CIR.", "Upholds Texas law")}
    {tstep("hot", "DEC. 14", "Court declines review")}
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Texas and Louisiana schools can keep enforcing the displays. The Court didn&rsquo;t rule on the merits.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 34%,#5a0f14 0%,#2a0a0e 44%,#09090b 84%)}}
.tag{{position:absolute;top:70px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:114px;font-family:'Anton',sans-serif;font-size:52px;line-height:1.02;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.panel{{position:absolute;left:48px;right:48px;top:236px;height:228px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;display:flex;align-items:stretch}}
.states{{width:290px;flex:0 0 auto;border-right:2px solid #2a2a30;padding:20px 18px 0;text-align:center}}
.sk{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE}}}
.row{{display:flex;justify-content:space-around;margin-top:16px}}
.sc{{width:120px;color:{YEL}}}
.si{{width:96px;height:96px;margin:0 auto}} .si svg{{width:100%;height:100%}}
.sn{{font-family:'Anton',sans-serif;font-size:28px;color:{PAPER};margin-top:10px;letter-spacing:.02em}}
.tl-wrap{{flex:1;position:relative;display:flex;justify-content:space-between;padding:34px 24px 0}}
.line{{position:absolute;left:112px;right:112px;top:52px;height:4px;background:linear-gradient(90deg,#55535a 0%,#55535a 70%,{RED} 100%)}}
.ts{{width:176px;text-align:center;position:relative;z-index:2}}
.dot{{width:22px;height:22px;border-radius:50%;background:#c8c4ba;border:4px solid #0a0a0e;margin:8px auto 0;box-shadow:0 0 0 2px #c8c4ba}}
.hot .dot{{background:{YEL};box-shadow:0 0 0 3px {RED}}}
.yr{{font-family:'Archivo Black',sans-serif;font-size:20px;letter-spacing:.08em;color:{MUTE};margin-top:16px}}
.hot .yr{{color:{YEL}}}
.tt{{font-family:'Anton',sans-serif;font-size:27px;line-height:1.06;color:{PAPER};margin-top:8px}}
.hot .tt{{color:{YEL};font-size:27px}}
.strip{{position:absolute;left:48px;right:48px;top:482px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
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
