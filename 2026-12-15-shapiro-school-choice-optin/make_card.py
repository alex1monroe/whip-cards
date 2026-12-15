#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Gov. Shapiro opts Pennsylvania into the Federal Scholarship Tax Credit (Dec 15, 2026).
Sources:
  IRS FSTC pages (updated Dec 9, 2026): nonrefundable credit up to $1,700 ($3,400 joint) for cash gifts to approved SGOs,
    beginning Jan. 1, 2027 / tax year 2027; only in states that elect in and submit approved SGO lists; donors in any state.
  26 CFR 1.25F-5T: election for 2027 by Jan. 1, 2027; SGO list by Feb. 15, 2027.
  Inquirer (Hanna, Baruchman, Dec 15): Shapiro statement; families up to 300% of area median income; Pritzker, Hobbs rejected;
    NEA president Princess Moss quote.
  PennLive via Scranton Times-Tribune (Dec 15): dollar-for-dollar; Colorado, New Mexico, New York governors opted in; Hobbs, Pritzker out.
  NYT X 2132913245065478367.
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-shapiro-school-choice-optin"
RED, YEL, INK, PAPER, MUTE, TEAL = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#2fd3c4"

html = wrap(f"""
<div class="footer"><span>Sources: IRS (Federal Scholarship Tax Credit, Sec. 25F); 26 CFR 1.25F-5T; Philadelphia Inquirer; PennLive; NYT</span><span>Whip illustration &middot; Dec. 15, 2026</span></div>
<div class="tag"><span class="dot"></span><span class="tl">BREAKING</span><span class="tc">&middot; SCHOOL CHOICE</span></div>
<div class="h1">SHAPIRO OPTS PA <span class="y">INTO FEDERAL SCHOLARSHIP CREDIT</span></div>
<div class="flow">
  <div class="ct">HOW THE CREDIT WORKS &middot; STARTS 2027</div>
  <div class="steps">
    <div class="st"><div class="sh">TAXPAYER</div><div class="sb">gives cash to an approved scholarship group</div></div>
    <div class="ar">&#10140;</div>
    <div class="st hot"><div class="sh">SCHOLARSHIP GROUP</div><div class="sb">must be on a state&rsquo;s approved list</div></div>
    <div class="ar">&#10140;</div>
    <div class="st"><div class="sh">STUDENTS</div><div class="sb">private tuition, tutoring, special ed, books</div></div>
  </div>
  <div class="back"><span class="bn">UP TO $1,700</span><span class="bt">federal tax credit back to the donor, dollar for dollar<br>($3,400 for a married couple filing jointly)</span></div>
</div>
<div class="map">
  <div class="ct">DEMOCRATIC GOVERNORS SO FAR</div>
  <div class="col in"><div class="chd">OPTED IN</div>
    <div class="pa">PENNSYLVANIA <i>today</i></div><div class="s">New York</div><div class="s">Colorado</div><div class="s">New Mexico</div></div>
  <div class="col out"><div class="chd">SAID NO</div><div class="s">Illinois</div><div class="s">Arizona</div></div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Groups the state approves qualify once it files its list by Feb. 15. Families up to <b>300% of area median income</b> are eligible. The NEA opposes it; Shapiro says it keeps donations with Pennsylvania students.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 26% 60%,#4a0e6e 0%,#22093a 46%,#09090b 88%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{PAPER}}}
.tl{{color:{PAPER}}} .tc{{color:{YEL}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:52px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE}}}
.flow{{position:absolute;left:48px;top:204px;width:690px;height:272px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 18px 10px}}
.steps{{display:flex;align-items:center;justify-content:space-between;margin-top:14px}}
.st{{width:190px;height:112px;background:#17171d;border:2px solid #34343c;padding:12px 12px;display:flex;flex-direction:column;gap:6px}}
.st.hot{{border-color:{YEL};background:rgba(255,204,0,.08)}}
.sh{{font-family:'Archivo Black',sans-serif;font-size:16px;letter-spacing:.04em;color:{YEL}}}
.sb{{font-family:'Inter',sans-serif;font-weight:700;font-size:15px;line-height:1.28;color:{PAPER}}}
.ar{{font-size:34px;color:{YEL}}}
.back{{margin-top:16px;display:flex;align-items:center;gap:16px;border-top:2px dashed #4a4a52;padding-top:12px}}
.bn{{font-family:'Anton',sans-serif;font-size:48px;line-height:1;color:{YEL};white-space:nowrap}}
.bt{{font-family:'Inter',sans-serif;font-weight:700;font-size:15px;line-height:1.3;color:{PAPER}}}
.map{{position:absolute;left:754px;right:48px;top:204px;height:272px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {TEAL};padding:14px 18px 10px}}
.col{{position:absolute;top:46px;bottom:12px}}
.col.in{{left:18px;width:200px}} .col.out{{left:236px;right:14px}}
.chd{{font-family:'Anton',sans-serif;font-size:24px;letter-spacing:.04em;margin-bottom:8px}}
.in .chd{{color:{TEAL}}} .out .chd{{color:{RED}}}
.pa{{font-family:'Archivo Black',sans-serif;font-size:17px;color:{INK};background:{TEAL};padding:6px 8px 5px;margin-bottom:8px;white-space:nowrap}}
.pa i{{font-family:'Inter',sans-serif;font-style:normal;font-weight:800;font-size:12px}}
.s{{font-family:'Inter',sans-serif;font-weight:800;font-size:18px;color:{PAPER};padding:5px 0;border-bottom:1px solid #26262c}}
.strip{{position:absolute;left:48px;right:48px;top:490px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:28px;padding:10px 26px}}
.wt{{font-family:'Anton',sans-serif;font-size:38px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:20px;line-height:1.25;letter-spacing:-.01em;color:{PAPER}}}
.mt b{{font-weight:900;color:{YEL}}}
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
