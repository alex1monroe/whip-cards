#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): CBS News, from Patel's 2025 OGE financial disclosure: FBI Director Kash Patel bought $100,001-$250,000
of Direxion Daily Semiconductor Bull 3X Shares on April 9, 2025, the day Trump announced a 90-day tariff pause; fund jumped about 55% that day.
Filing lists date, not time. Sold $250,001-$500,000 Oct 2025. FBI: fully compliant; ethics officials consulted before purchase, no conflict.
Source: https://www.cbsnews.com/news/kash-patel-chip-stock-fund-trump-tariffs/
Copy-build of ../2026-12-09-hatch-act-cabinet-mamdani/make_card.py (v4base). Two-tone chip, no dot. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-patel-chip-fund-tariff-pause"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

STEPS = [("APR 9, 2025", "Patel buys $100K&ndash;$250K of a 3x chip-stock fund (time not listed)", True),
         ("APR 9, 2025", "Trump announces 90-day tariff pause. Fund jumps about 55%", False),
         ("OCT 2025", "Patel sells $250K&ndash;$500K of his stake", False)]
tl = "".join(f'<div class="st{" on" if on else ""}"><div class="dt">{d}</div><div class="dot"></div><div class="sx">{t}</div></div>' for d, t, on in STEPS)
html = wrap(f"""
<div class="footer"><span>Source: CBS News, Patel&rsquo;s 2025 financial disclosure (OGE) &middot; Dec 9, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">GOVERNMENT CORRUPTION &amp; ETHICS</span></div>
<div class="left">
  <div class="h1">FBI CHIEF BOUGHT<br>CHIP FUND ON<br><span class="y">TARIFF-PAUSE DAY</span></div>
  <div class="other"><span class="ol">THE FBI&rsquo;S RESPONSE</span><br>Patel &ldquo;is fully compliant with all Department of Justice rules.&rdquo; Ethics officials were consulted first.</div>
</div>
<div class="panel">
  <div class="ph">WHAT PATEL&rsquo;S FILING SHOWS</div>
  <div class="tlw">{tl}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">The filing lists the date of the trade, not the time.</div>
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

.tlw{{position:relative;display:flex;flex-direction:column;gap:14px;margin-top:18px;padding-left:8px}}
.tlw:before{{content:'';position:absolute;left:112px;top:14px;bottom:14px;width:4px;background:#3a3a44}}
.st{{display:flex;align-items:center;gap:16px;background:#141419;height:82px;padding:0 14px;box-sizing:border-box}}
.dt{{flex:0 0 80px;line-height:1.2;font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.08em;color:{MUTE}}}
.dot{{flex:0 0 18px;height:18px;border-radius:50%;background:#3a3a44;border:3px solid {MUTE};z-index:2}}
.sx{{flex:1;font-family:'Inter',sans-serif;font-weight:800;font-size:17px;line-height:1.15;color:{PAPER}}}
.on{{border-left:6px solid {RED}}}
.on .dt{{color:{YEL}}}
.on .dot{{background:{RED};border-color:{YEL}}}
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
