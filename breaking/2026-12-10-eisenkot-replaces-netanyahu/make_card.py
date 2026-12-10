#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Knesset seats Gadi Eisenkot's government 58-50; Netanyahu goes to the opposition.
Sources: AP (Dec 10, 2026, 3:31 PM ET post; article 8058feab...), Ynet (58 for, 50 against, 11 Joint List abstained, 1 absent),
Guardian (sworn in; "national rupture and division"), AP Dec 1 (Trump: "on the same wavelength" on Iran).
Copy-build of ../2026-12-09-senate-funding-package-fails/make_card.py (v4base). Seat grid = 120 Knesset seats. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-eisenkot-replaces-netanyahu"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
FOR, AGN, OTH = 58, 50, 12
seats = "".join(f'<i class="{c}"></i>' for c in ["f"]*FOR + ["a"]*AGN + ["o"]*OTH)
html = wrap(f"""
<div class="footer"><span>Source: AP; Knesset vote via Ynet &middot; Dec 10, 2026. Trump quote: AP, Dec 1, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">WORLD &middot; U.S.&ndash;ISRAEL</span></div>
<div class="left">
  <div class="h1">NETANYAHU OUT.<br><span class="y">EISENKOT IS ISRAEL'S<br>PRIME MINISTER</span></div>
  <div class="other"><span class="ol">TRUMP, DEC. 1, ON IRAN</span><br>&ldquo;We&rsquo;re all on the same wavelength.&rdquo;</div>
</div>
<div class="panel">
  <div class="ph">KNESSET CONFIDENCE VOTE &middot; 120 SEATS</div>
  <div class="grid">{seats}</div>
  <div class="leg">
    <div><b class="k f"></b><span class="n y">{FOR}</span><span class="l">FOR</span></div>
    <div><b class="k a"></b><span class="n r">{AGN}</span><span class="l">AGAINST</span></div>
    <div><b class="k o"></b><span class="n m">{OTH}</span><span class="l">ABSTAINED<br>OR ABSENT</span></div>
  </div>
  <div class="pn">Passed without a 61-seat majority, backed by Arab lawmakers outside the coalition</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Israel's most nationalist government is out. A new coalition now sets policy on Iran and Gaza with the U.S.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#0d1f3a 0%,#0a1020 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}} .r{{color:{RED}}} .m{{color:{MUTE}}}
.left{{position:absolute;left:48px;top:132px;width:600px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:64px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:24px;line-height:1.25;color:{PAPER};margin-top:16px;border-left:6px solid {YEL};padding-left:14px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 22px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.14em;color:{MUTE};text-align:center}}
.grid{{display:grid;grid-template-columns:repeat(15,1fr);gap:6px;margin:14px 6px 0}}
.grid i{{display:block;height:19px;border-radius:50%}}
.grid i.f,.k.f{{background:{YEL}}} .grid i.a,.k.a{{background:{RED}}} .grid i.o,.k.o{{background:#3a3a42}}
.leg{{display:flex;justify-content:space-between;margin-top:16px;padding:0 6px}}
.leg div{{display:flex;align-items:center;gap:8px}}
.k{{display:inline-block;width:14px;height:14px;border-radius:50%}}
.n{{font-family:'Anton',sans-serif;font-size:40px;line-height:1}}
.l{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{PAPER};line-height:1.2}}
.pn{{font-family:'Inter',sans-serif;font-weight:700;font-size:14px;line-height:1.3;color:#c8c4ba;margin-top:12px;text-align:center}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:28px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
