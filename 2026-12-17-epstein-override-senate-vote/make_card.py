#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Senate vote on overriding President Trump's veto of the Epstein Files Transparency Act II (H.R. 185), Dec 17, 2026.
Primary: senate.gov roll call (vote.json beside this file, parsed from Senate LIS XML); clerk.house.gov Roll Call 379; Congress.gov H.R. 185 enrolled text; U.S. Const. Art. I, Sec. 7. Does not post."""
import sys, json
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa"); sys.path.insert(0, str(Path(__file__).resolve().parent))
from v4base import wrap
from cardcss import css, render, RED, YEL, PAPER, MUTE
OUT = Path(__file__).resolve().parent
NAME = "update-epstein-override-senate-vote"
v = json.load(open(OUT / "vote.json"))
Y, N, ROLL, TM, NV = v["yea"], v["nay"], v.get("roll"), v["time_et"], v.get("not_voting", 0)
RLAB = f"ROLL CALL {ROLL}" if ROLL else "DEC. 17"
SRCS = f"senate.gov, Senate Roll Call {ROLL}, Dec. 17" if ROLL else "Senate Press Gallery floor log, Dec. 17"
HY, HN = 415, 5
need = -(-2 * (Y + N) // 3)
passed = v["passed"]
spct = Y / (Y + N) * 100; hpct = HY / (HY + HN) * 100
if passed:
    H1 = 'SENATE OVERRIDES EPSTEIN FILES VETO. <span class="y">IT&rsquo;S LAW</span>'
    s2 = f'<div class="box done"><div class="bk">STEP 2 &middot; DONE</div><div class="bt">SENATE &#10003;</div><div class="bs">Overrode, {Y}-{N}</div></div>'
    s3 = '<div class="box now"><div class="bk">RESULT</div><div class="bt">LAW &#10003;</div><div class="bs">Without the President&rsquo;s signature</div></div>'
    MT = ('H.R. 185 <b>becomes law without the President&rsquo;s signature</b>. States and victims can sue DOJ over withheld or redacted '
          'Epstein records; Members of Congress get unredacted access within 7 days of a request.')
else:
    H1 = 'SENATE FALLS SHORT ON EPSTEIN FILES VETO. <span class="y">VETO STANDS</span>'
    s2 = f'<div class="box now"><div class="bk">STEP 2 &middot; FAILED</div><div class="bt">SENATE &#10007;</div><div class="bs">{Y}-{N}; {need} needed</div></div>'
    s3 = '<div class="box law"><div class="bk">RESULT</div><div class="bt">VETO STANDS</div><div class="bs">H.R. 185 does not become law</div></div>'
    MT = 'The override needed two-thirds in both chambers. The Senate fell short, so the veto stands and <b>H.R. 185 does not become law</b>.'
html = wrap(f"""
<div class="footer"><span>Sources: {SRCS}; clerk.house.gov, Roll Call 379; Congress.gov, H.R. 185 enrolled text; U.S. Const., Art. I, Sec. 7</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; CONGRESS &middot; EPSTEIN FILES</span></div>
<div class="h1">{H1}</div>
<div class="panel">
  <div class="pen">
    <div class="sk">THE SENATE VOTE &middot; {RLAB}</div>
    <div class="big"><span class="yv">{Y}</span><span class="dash">-</span><span class="nv">{N}</span></div>
    <div class="cap">Dec. 17 &middot; {TM} ET</div>
    <div class="need">Two-thirds of senators voting: <b>{need}</b> needed</div>
  </div>
  <div class="chg">
    <div class="dh">THE OVERRIDE PATH <span class="sub">TWO-THIRDS IN EACH CHAMBER</span></div>
    <div class="flow">
      <div class="box done"><div class="bk">STEP 1 &middot; DONE</div><div class="bt">HOUSE &#10003;</div><div class="bs">Overrode, {HY}-{HN}</div></div>
      <div class="arr">&#9654;</div>
      {s2}
      <div class="arr">&#9654;</div>
      {s3}
    </div>
    <div class="bar"><div class="bl">HOUSE YEAS VS. 2/3 LINE</div><div class="track"><div class="fill" style="width:{hpct:.2f}%"></div><div class="mark"><span>2/3 LINE</span></div></div><div class="bv">{HY}</div></div>
    <div class="bar b2"><div class="bl">SENATE YEAS VS. 2/3 LINE</div><div class="track"><div class="fill" style="width:{spct:.2f}%"></div><div class="mark"></div></div><div class="bv">{Y}</div></div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">{MT}</div>
</div>
""", css("radial-gradient(ellipse at 72% 40%,#6a0a12 0%,#2e0714 42%,#09090b 84%)", YEL) + f"""
.h1{{font-size:48px}}
.sub{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.12em;color:{MUTE};margin-left:10px;vertical-align:middle}}
.pen{{width:360px}}
.big{{font-family:'Anton',sans-serif;font-size:100px;line-height:1;margin-top:10px;white-space:nowrap}}
.yv{{color:{YEL}}} .nv{{color:{PAPER}}} .dash{{color:{MUTE};margin:0 6px}}
.cap{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.1em;color:{PAPER};margin-top:8px}}
.need{{font-family:'Inter',sans-serif;font-weight:800;font-size:16px;color:{PAPER};margin-top:12px;opacity:.9}}
.need b{{color:{RED}}}
.flow{{display:flex;align-items:stretch;gap:8px;margin-top:6px}}
.box{{flex:1;background:#16161b;border:2px solid #34343c;padding:8px 12px 9px}}
.box.done{{border-color:#c8c4ba;background:#1d1d22}}
.box.now{{border-color:{YEL};background:#2a2410}}
.box.law{{border-color:#34343c}}
.bk{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{MUTE}}}
.box.now .bk{{color:{YEL}}}
.bt{{font-family:'Anton',sans-serif;font-size:34px;line-height:1.05;color:{PAPER}}}
.bs{{font-family:'Inter',sans-serif;font-weight:700;font-size:13px;line-height:1.2;color:{PAPER};opacity:.85}}
.arr{{align-self:center;color:{RED};font-size:20px}}
.bar{{display:flex;align-items:center;gap:12px;margin-top:20px}}
.bar.b2{{margin-top:10px}}
.bl{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.1em;color:{MUTE};width:110px;line-height:1.2}}
.track{{position:relative;flex:1;height:22px;background:#1c1c22;border:1px solid #34343c}}
.fill{{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(90deg,{YEL},#ffb000)}}
.mark{{position:absolute;left:66.67%;top:-6px;bottom:-6px;width:3px;background:{RED}}}
.mark span{{position:absolute;top:-15px;left:-22px;font-family:'Archivo Black',sans-serif;font-size:10px;letter-spacing:.1em;color:{RED};white-space:nowrap}}
.bv{{font-family:'Anton',sans-serif;font-size:28px;color:{YEL};width:52px}}
.mt{{font-size:19px}}
""")
if __name__ == "__main__": render(OUT, NAME, html)
