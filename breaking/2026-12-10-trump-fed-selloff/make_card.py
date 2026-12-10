#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Trump blames Fed for Dec 10, 2026 stock drop. Update to ../2026-12-10-dow-cpi-selloff.
Sources:
- Trump, Truth Social, Dec 10, 2026 2:12 PM ET: https://truthsocial.com/@realDonaldTrump/117763600257404139
  (archive trumpstruth.org/statuses/43930: original post 02:12 pm EST). "$2.3 Trillion" = Trump's figure; no source found.
- AP, Stan Choe (apnews.com/article/stocks-markets-fed-ai-nvidia-2a6a615c765132b891b83eb692974919; barchart AP mirror 9217552):
  Dow -1,418 pts / -2.8% as of 1:57 p.m. ET; Fed indicated two more hikes likely next year; AI stocks down.
- BLS CPI USDL-26-1764 (bls.gov/news.release/cpi.nr0.htm): all items +3.7% 12 mo ending Nov 2026.
- FOMC statement Dec 9, 2026 (federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm): 12-0, +1/4 pt to 4 to 4-1/4 percent.
- Warsh press conference Dec 9, 2026 (federalreserve.gov/mediacenter/files/FOMCpresconf20261209.pdf): "Inflation, meanwhile, has remained too high."
Copy-build of ../2026-12-10-dow-cpi-selloff/make_card.py (v4base). Illustration only. Does not post or schedule."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-trump-fed-selloff"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
ROWS = [("DOW", "&minus;1,418 PTS", "&minus;2.8% &middot; AP, 1:57 PM ET"),
        ("CPI", "3.7%", "NOV, YEAR OVER YEAR &middot; BLS"),
        ("FED", "4&ndash;4.25%", "HIKED DEC 9 &middot; 12-0 VOTE")]
rows = "".join(f'<div class="row"><div class="rk">{k}</div><div class="rv">{v}</div><div class="rs">{s}</div></div>' for k, v, s in ROWS)
html = wrap(f"""
<div class="footer"><span>Source: Truth Social (Dec 10, 2:12 PM ET); AP; BLS; Federal Reserve &middot; Dec 9&ndash;10, 2026</span><span>Whip illustration</span></div>
<div class="tag">UPDATE &middot; <span class="w">ECONOMY</span></div>
<div class="left">
  <div class="qm">&ldquo;</div>
  <div class="h1">The Federal Reserve Board just drove down the <span class="y">Stock Market 1500 points</span>&hellip;&rdquo;</div>
  <div class="at">&mdash; PRESIDENT TRUMP &middot; TRUTH SOCIAL &middot; 2:12 PM ET</div>
</div>
<div class="panel">
  <div class="ph">WHAT THE DATA SHOWS</div>
  {rows}
  <div class="os"><span class="ol">FED CHAIR WARSH, DEC 9:</span> &ldquo;Inflation, meanwhile, has remained too high.&rdquo;</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">AP ties the drop to inflation, more Fed hikes signaled for 2027, and AI-stock losses.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a0d12 0%,#1c0a10 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;background:{INK};border:2px solid {YEL};color:{YEL};font-family:'Archivo Black',sans-serif;font-size:18px;letter-spacing:.18em;padding:6px 14px 5px;z-index:5}}
.w{{color:{PAPER}}}
.left{{position:absolute;left:48px;top:150px;width:580px;z-index:5}}
.qm{{font-family:'Anton',sans-serif;font-size:110px;line-height:.8;color:{YEL};height:58px}}
.h1{{font-family:'Inter',sans-serif;font-weight:900;font-size:48px;line-height:1.08;letter-spacing:-.02em;color:{PAPER}}}
.y{{color:{YEL}}}
.at{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.12em;color:#c8c4ba;margin-top:18px}}
.panel{{position:absolute;right:48px;top:112px;width:480px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 22px 12px;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{PAPER};text-align:center;margin-bottom:6px}}
.row{{display:grid;grid-template-columns:62px 1fr;grid-template-rows:auto auto;column-gap:12px;border-top:2px solid #3a3a42;padding:8px 0 7px}}
.rk{{grid-row:1/3;font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.12em;color:#c8c4ba;align-self:center}}
.rv{{font-family:'Anton',sans-serif;font-size:36px;line-height:1;color:{PAPER}}}
.row:first-of-type .rv{{color:{YEL}}}
.rs{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.1em;color:{MUTE};margin-top:3px}}
.os{{border-top:2px solid #3a3a42;padding-top:9px;font-family:'Inter',sans-serif;font-weight:800;font-size:19px;line-height:1.2;color:{PAPER}}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{YEL};display:block;margin-bottom:3px}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:31px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
