#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Putin says he honored Trump's request not to put Coca-Cola bottler's Russian assets under state management.
Source: Reuters, Dec 10, 2026 (Soldatkin/Bryanski), Putin annual Q&A. Coca-Cola HBC is 21%-owned by The Coca-Cola Co. Kommersant (Nov) reported
Bochkari asked to be named temporary manager. Copy-build of ../2026-12-09-hatch-act-cabinet-mamdani/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-putin-trump-coca-cola-assets"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
STEPS = [("NOV", "Russian brewer asks to take over Coca-Cola bottler's Russia assets", "KOMMERSANT"),
         ("RECENTLY", "Trump asks Putin not to place them under state management", "PER PUTIN"),
         ("DEC 10", "Putin: &ldquo;Yes, we went along with it.&rdquo;", "REUTERS")]
steps = "".join(f'''<div class="st"><div class="sd">{d}</div><div class="sx">{t}</div><div class="ss">{s}</div></div>''' + ('<div class="ar">&#9660;</div>' if k < 2 else '') for k, (d, t, s) in enumerate(STEPS))
html = wrap(f"""
<div class="footer"><span>Source: Reuters, Putin annual Q&amp;A &middot; Dec 10, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">GOVERNMENT CORRUPTION &amp; ETHICS</span></div>
<div class="left">
  <div class="h1">PUTIN: TRUMP ASKED<br>HIM TO <span class="y">SPARE A<br>COCA-COLA BOTTLER</span></div>
  <div class="other"><span class="ol">WHAT PUTIN SAID</span><br>He raised Coca-Cola's Olympic sponsorship with Trump, and the company responded &ldquo;positively.&rdquo;</div>
</div>
<div class="panel">
  <div class="ph">HOW IT UNFOLDED</div>
  <div class="steps">{steps}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Putin says a Trump request kept a private firm's Russian assets out of state hands.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d14 0%,#1c0a0c 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:130px;width:580px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:62px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:118px;width:480px;height:354px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 18px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{MUTE};text-align:center}}
.steps{{display:flex;flex-direction:column;align-items:stretch;margin-top:10px}}
.st{{background:#141419;padding:9px 14px;display:grid;grid-template-columns:96px 1fr;grid-template-rows:auto auto;column-gap:12px}}
.sd{{grid-row:1/3;font-family:'Anton',sans-serif;font-size:24px;color:{YEL};align-self:center}}
.sx{{font-family:'Inter',sans-serif;font-weight:800;font-size:18px;line-height:1.15;color:{PAPER}}}
.ss{{font-family:'Archivo Black',sans-serif;font-size:10px;letter-spacing:.14em;color:{MUTE};margin-top:3px}}
.ar{{text-align:center;color:{RED};font-size:16px;line-height:18px}}
.strip{{position:absolute;left:48px;right:48px;top:490px;height:114px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:30px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
