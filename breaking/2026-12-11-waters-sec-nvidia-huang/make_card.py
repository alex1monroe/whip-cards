#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Rep. Maxine Waters (D-CA) sent the SEC a letter Friday Dec 11, 2026 asking it to investigate Nvidia's
reinstatement of CEO Jensen Huang; questioned Trump's lobbying for Huang's return and pointed to his Nvidia stock, saying his involvement might
have violated securities laws. Source: WSJ/Dow Jones "Capitol Hill Now Has Trump Administration in Its Sights over Nvidia" (Dec 11, 2026),
mirror https://www.itiger.com/news/2690580514 . Letter itself not yet posted on democrats-financialservices.house.gov as of 11:25 AM ET.
Copy-build of ../2026-12-11-house-farm-bill-snap-e15/make_card.py (v4base). Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "update-waters-sec-nvidia-huang"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
html = wrap(f"""
<div class="footer"><span>Source: The Wall Street Journal, Dec. 11, 2026 (Waters letter to the SEC; Trump remarks)</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">NVIDIA &middot; SEC</span></div>
<div class="left">
  <div class="h1">WATERS ASKS<br>THE SEC TO PROBE<br><span class="y">HUANG&rsquo;S RETURN<br>AT NVIDIA</span></div>
  <div class="other"><span class="ol">THE OTHER SIDE</span><br>Trump has said Congress can fairly investigate. He likened Huang to &ldquo;Babe Ruth.&rdquo;</div>
</div>
<div class="panel">
  <div class="ph">WHERE THE SCRUTINY IS</div>
  <div class="row hot"><div class="who">SEC</div><div class="what">Asked by Rep. Waters to investigate the reinstatement</div></div>
  <div class="row"><div class="who">SENATE BANKING</div><div class="what">Commerce Sec. Lutnick appears next week</div></div>
  <div class="row"><div class="who">HOUSE FOREIGN AFFAIRS</div><div class="what">In talks with export-control official Jeffrey Kessler to testify</div></div>
  <div class="row"><div class="who">HOUSE INTEL</div><div class="what">Huang briefed members Dec. 10</div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Her letter questions Trump&rsquo;s lobbying for Huang and his Nvidia stock, saying it might have violated securities laws. The SEC decides next.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#3a1414 0%,#1c0f0f 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.left{{position:absolute;left:48px;top:132px;width:600px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:60px;line-height:1.02;color:{PAPER};letter-spacing:.01em}}
.other{{font-family:'Inter',sans-serif;font-weight:800;font-size:20px;line-height:1.25;color:{PAPER};margin-top:14px;border-left:6px solid {YEL};padding-left:14px;width:520px}}
.ol{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.16em;color:{INK};background:#c8c4ba;padding:3px 7px 2px;display:inline-block;margin-bottom:6px}}
.row{{display:flex;gap:14px;align-items:center;border-left:4px solid #3a3a42;background:#15151a;padding:9px 12px;margin-bottom:9px}} .row.hot{{border-left-color:{RED};background:#2a1214}} .who{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.08em;color:{YEL};width:128px;flex:0 0 auto;line-height:1.1}} .what{{font-family:'Inter',sans-serif;font-weight:700;font-size:15px;line-height:1.2;color:{PAPER}}}
.panel{{position:absolute;right:48px;top:112px;width:470px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:16px 24px 0;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE};text-align:center;margin-bottom:14px}}
.vrow{{display:flex;align-items:center;gap:10px;margin-bottom:12px}}
.vl{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.1em;color:{PAPER};width:42px}}
.vt{{flex:1;height:34px;background:#1c1c22;display:flex}}
.vd{{height:100%;background:#3b82f6}} .vr{{height:100%;background:{RED}}} .vg{{height:100%;background:{RED}}} .vi{{height:100%;background:#c8c4ba}}
.vn{{font-family:'Anton',sans-serif;font-size:32px;color:{PAPER};width:60px;text-align:right}}
.legend{{display:flex;gap:22px;justify-content:center;font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{PAPER};margin:4px 0 16px}}
.k{{display:inline-block;width:14px;height:10px;margin-right:6px;vertical-align:middle}} .kd{{background:#3b82f6}} .kr{{background:{RED}}} .ki{{background:#c8c4ba}}
.path{{display:flex;align-items:center;justify-content:center;gap:14px;margin-bottom:12px}}
.st{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{MUTE};text-align:center;padding:10px 16px;border:2px solid #3a3a42;width:150px}}
.st b{{font-size:15px;color:{PAPER}}}
.st.done{{border-color:{YEL}}} .st.done b{{color:{YEL}}}
.st.next{{border-style:dashed}}
.ar{{font-family:'Anton',sans-serif;font-size:30px;color:{YEL}}}
.note{{font-family:'Inter',sans-serif;font-weight:700;font-size:12px;color:{MUTE};text-align:center}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.92;color:{PAPER};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:25px;line-height:1.15;letter-spacing:-.01em;color:{PAPER}}}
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
