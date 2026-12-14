#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Vietnam fast-tracks $920M Trump Tower Hanoi.
Source: AP via The Independent wire, Dec 14 2026 04:14 GMT; AP https://apnews.com/article/trump-hanoi-vietnam-tower-1111155cdc3fc03ac0f65692c1612b12
Facts: 7 ministries + Party Central Committee Office weighed in within 8 days; decision Friday (Dec 11), 2 days after Vietnam announced completed US trade talks (Dec 9),
a day before President To Lam left for the G20 at a Trump-owned Florida resort (Dec 12). 86 stories; 80% loan/other financing.
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-vietnam-trump-tower-hanoi"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
html = wrap(f"""
<div class="footer"><span>Source: Associated Press (documents reviewed by AP, Dec. 14)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">ETHICS &middot; VIETNAM</span></div>
<div class="h1">VIETNAM FAST-TRACKS <span class="y">$920M TRUMP TOWER</span></div>
<div class="tl-wrap">
  <div class="line"></div>
  <div class="ev e1"><div class="dot"></div><div class="d">DEC. 9</div><div class="t">Vietnam says U.S. trade talks are done</div></div>
  <div class="ev e2 hot"><div class="dot"></div><div class="d">DEC. 11</div><div class="t">Hanoi Trump Tower approved</div></div>
  <div class="ev e3"><div class="dot"></div><div class="d">DEC. 12</div><div class="t">Vietnam&rsquo;s president leaves for G20 at Trump&rsquo;s Doral resort</div></div>
</div>
<div class="strip">
  <div class="wt">8 DAYS</div>
  <div class="mt">for 7 ministries and the Communist Party&rsquo;s central office to weigh in, AP found. The 86-story tower is 80% financed by loans and other funding.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 70% 34%,#5a0f14 0%,#2a0a0e 44%,#09090b 84%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:124px;font-family:'Anton',sans-serif;font-size:58px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.tl-wrap{{position:absolute;left:48px;right:48px;top:210px;height:250px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba}}
.line{{position:absolute;left:90px;right:90px;top:78px;height:6px;background:#3a3a40}}
.ev{{position:absolute;top:56px;width:300px;text-align:center;transform:translateX(-50%)}}
.e1{{left:16.5%}} .e2{{left:50%}} .e3{{left:83.5%}}
.dot{{width:44px;height:44px;border-radius:50%;background:#c8c4ba;margin:0 auto;border:5px solid #09090b}}
.hot .dot{{background:{YEL};width:56px;height:56px;margin-top:-6px;box-shadow:0 0 0 6px rgba(255,204,0,.25)}}
.d{{font-family:'Archivo Black',sans-serif;font-size:20px;letter-spacing:.14em;color:{MUTE};margin-top:14px}}
.hot .d{{color:{YEL}}}
.t{{font-family:'Anton',sans-serif;font-size:30px;line-height:1.05;color:{PAPER};margin-top:8px}}
.hot .t{{font-size:36px;color:{YEL}}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:64px;line-height:.92;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:25px;line-height:1.18;letter-spacing:-.01em;color:{PAPER}}}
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
