#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): China's MFA readout of the Trump-Xi dinner at Trump National Doral (Dec 15, 2026)
says Trump told Xi the US is "willing to export more chips to China." White House has not confirmed (as of ~12:15 PM ET Dec 16).
Primary: https://www.fmprc.gov.cn/eng/xw/zyxw/202612/t20261216_12080827.html  Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
OUT = Path(__file__).resolve().parent
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
NAME = "breaking-china-readout-trump-chips"
RED, YEL, INK, PAPER, MUTE, BLU = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#5aa9ff"
WASH = [("WHITE HOUSE", "NO READOUT", "Has not confirmed or denied China&rsquo;s account", RED),
        ("U.S. TRADE REPRESENTATIVE", "&ldquo;RIGHT TRAJECTORY&rdquo;", "@USTradeRep praised Trump&ndash;Xi ties Wed.; no word on chips", YEL),
        ("COMMERCE SEC. LUTNICK", "TESTIFIES THU.", "Senate Banking, export controls, 9 AM ET", BLU)]
rows = ""
for who, what, sub, c in WASH:
    rows += (f'<div class="row" style="border-left:5px solid {c}"><div class="rw">{who}</div>'
             f'<div class="rv" style="color:{c}">{what}</div><div class="rs">{sub}</div></div>')
html = wrap(f"""
<div class="footer"><span>Source: PRC Foreign Ministry readout, Dec. 16, 2026 (fmprc.gov.cn); Xinhua; @USTradeRep; Fox News &middot; U.S. status as of 12:15 PM ET Dec. 16</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; GLOBAL TRADE &middot; AI CHIPS</span></div>
<div class="h1">BEIJING: TRUMP <span class="y">&ldquo;WILLING TO EXPORT MORE CHIPS&rdquo;</span></div>
<div class="bj">
  <div class="pk"><span class="flag" style="background:{RED}">CN</span>WHAT BEIJING&rsquo;S READOUT SAYS</div>
  <div class="q">&ldquo;President Trump said the United States is <span class="y">willing to export more chips to China.</span> The two sides agreed to work together on chips&hellip;&rdquo;</div>
  <div class="q2">On Taiwan: Trump said U.S. policy &ldquo;has not changed&rdquo; and the U.S. &ldquo;does not support the views and actions of the leader of the Taiwan region.&rdquo;</div>
  <div class="qa">PRC FOREIGN MINISTRY &middot; NO CHIP TYPES, LICENSES OR DATES NAMED</div>
</div>
<div class="mid"><div class="chip">CHIPS</div><div class="arr">&#10142;</div><div class="qm">?</div></div>
<div class="dc">
  <div class="pk"><span class="flag" style="background:{BLU}">US</span>WHAT WASHINGTON HAS SAID</div>
  {rows}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The chip line is <b>Beijing&rsquo;s account only.</b> No U.S. readout yet, and no export rule change has been announced. Nvidia&rsquo;s top AI chips stay under U.S. curbs while Congress probes <b>chip diversion to China.</b></div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 30% 45%,#5a0d10 0%,#2a0a0e 44%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{RED}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.pk{{display:flex;align-items:center;gap:10px;font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:8px}}
.flag{{color:{INK};font-size:12px;padding:3px 6px 2px;letter-spacing:.08em}}
.bj{{position:absolute;left:48px;top:206px;width:470px;height:256px;z-index:5;background:rgba(10,10,14,.92);border-top:4px solid {RED};padding:12px 22px 12px;display:flex;flex-direction:column;justify-content:center}}
.q{{font-family:'Inter',sans-serif;font-weight:800;font-size:22px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
.q2{{margin-top:10px;font-family:'Inter',sans-serif;font-weight:700;font-size:14.5px;line-height:1.28;color:#d8d3c6}}
.qa{{margin-top:10px;font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.08em;color:{MUTE};line-height:1.4}}
.mid{{position:absolute;left:526px;top:206px;width:96px;height:256px;z-index:5;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px}}
.chip{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.1em;color:{INK};background:{YEL};padding:6px 8px 5px;border:3px dashed {INK};outline:3px solid {YEL}}}
.arr{{font-size:64px;line-height:1;color:{YEL};transform:scaleX(-1)}}
.qm{{font-family:'Anton',sans-serif;font-size:54px;line-height:1;color:{PAPER}}}
.dc{{position:absolute;left:630px;right:48px;top:206px;height:256px;z-index:5;background:rgba(10,10,14,.92);border-top:4px solid {BLU};padding:12px 16px 10px}}
.row{{background:#15151b;height:62px;margin-bottom:6px;padding:6px 12px 5px 14px}}
.rw{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.1em;color:{MUTE}}}
.rv{{font-family:'Anton',sans-serif;font-size:21px;line-height:1.05;letter-spacing:.02em}}
.rs{{font-family:'Inter',sans-serif;font-weight:700;font-size:12.5px;line-height:1.2;color:{PAPER}}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:19.5px;line-height:1.22;letter-spacing:-.01em;color:{PAPER}}}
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
