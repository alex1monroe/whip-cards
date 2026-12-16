#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Trump says he raised the Jensen Huang allegations with Xi (G20 closing news conference, Doral, Dec 15, 2026).
Reuters (Rozen/Holland), Dec 15: https://www.investing.com/news/stock-market-news/trump-says-he-spoke-to-chinas-xi-about-nvidias-huang-5088573
  talked to Xi about allegations; Huang stepped down Nov 12; Trump urged board; returned Nov 23; "I don't want to preside over a depression."
CNBC, Dec 15: https://www.cnbc.com/2026/12/16/trump-xi-nvidia-huang.html  ("Let him go back to making his chips, and create another
  $5 trillion in value"; board "did the right thing"; board investigating; US probing Megaspeed over suspected chip diversion;
  Huang told lawmakers he did not believe she was an asset; Beijing denies.)
Politico, Dec 15: https://politi.co/3XPyfkk ; AP The Latest: https://apnews.com/article/trump-g20-xi-ai-russia-ukraine-f8d79142d5e13539b1661991a771e148
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-trump-xi-huang"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
STEPS = [("NOV. 12", "Huang steps down as Nvidia CEO", "#e8e3d6"),
         ("NOV. 23", "Reinstated after Trump urged the board", "#e8e3d6"),
         ("DEC. 15", "Trump says he raised the allegations with Xi", YEL)]
tl = ""
for i, (d, t, c) in enumerate(STEPS):
    tl += (f'<div class="st"><div class="node" style="background:{c}"></div>'
           f'<div class="sd" style="color:{c}">{d}</div><div class="sx">{t}</div></div>')
html = wrap(f"""
<div class="footer"><span>Sources: Reuters; CNBC; AP; Politico &middot; Trump remarks, G20 closing news conference, Doral, Fla., Dec. 15, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; GOVERNMENT ETHICS</span></div>
<div class="h1">TRUMP RAISED NVIDIA&rsquo;S HUANG <span class="y">WITH XI</span></div>
<div class="quote">
  <div class="qm">&ldquo;</div>
  <div class="qt">Let him go back to making his chips, and create another $5&nbsp;trillion in value.</div>
  <div class="qa">PRESIDENT TRUMP &middot; G20 CLOSING NEWS CONFERENCE &middot; DORAL, FLA. &middot; DEC. 15</div>
</div>
<div class="chart">
  <div class="ct">NVIDIA CEO JENSEN HUANG &middot; TIMELINE</div>
  <div class="line"></div>
  {tl}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Nvidia&rsquo;s board is <b>still investigating</b>, and U.S. authorities are probing Megaspeed over suspected chip diversion. Huang says he didn&rsquo;t believe the ex-Megaspeed executive was a Chinese asset. <b>Beijing denies</b> any link.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 76% 40%,#3a1060 0%,#1a0a2e 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {YEL};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:470px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:6px 26px 18px;display:flex;flex-direction:column;justify-content:center}}
.qm{{font-family:'Anton',sans-serif;font-size:96px;line-height:.7;color:{YEL};height:46px}}
.qt{{font-family:'Inter',sans-serif;font-weight:800;font-size:30px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
.qa{{margin-top:16px;font-family:'Archivo Black',sans-serif;font-size:12.5px;letter-spacing:.1em;color:{MUTE};line-height:1.4}}
.chart{{position:absolute;left:538px;right:48px;top:206px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;padding:14px 22px 10px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:14px}}
.line{{position:absolute;left:36px;top:68px;height:128px;width:4px;background:linear-gradient({PAPER},{YEL})}}
.st{{position:relative;height:64px;padding-left:46px}}
.node{{position:absolute;left:4px;top:6px;width:24px;height:24px;border-radius:50%;border:4px solid #0a0a0e}}
.sd{{font-family:'Anton',sans-serif;font-size:24px;line-height:1.05;letter-spacing:.02em}}
.sx{{font-family:'Inter',sans-serif;font-weight:800;font-size:20px;line-height:1.15;color:{PAPER}}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
.mt b{{color:{YEL}}}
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
