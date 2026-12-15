#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): House GOP pulls today's FISA Section 702 rule vote (Dec 15, 2026).
Sources:
  Jake Sherman / Punchbowl, X 2132911800345923584 (1:52 PM ET): pulling the FISA vote; rule was going to fail, HFC opposition.
  Lisa Desjardins / PBS NewsHour, X 2132912828793389286 (1:57 PM ET): source says they need more time to keep working on it.
  House Press Gallery, X 2132903682119508433 / 2132912829023899842: H.Res. 1699 (NDAA rule) debated; recorded vote requested, postponed.
  House Press Gallery, X 2132902942340468856: H.Res. 1698 (college sports rule) recorded vote postponed.
  Roll Call (Dec 15): Rules approved separate NDAA (8-3) and FISA (7-4) rules Monday; expiration moved to Sept. 30, 2027 from Dec. 31, 2029.
  Politico/Punchbowl (Dec 10): combined rule failed 197-224.
  Jayapal/Lofgren release (Dec 7): 702 expired in June; certifications allow surveillance until March 17, 2027.
  The Hill (Dec 15): HFC wants a warrant requirement.  @WhiteHouse X 2132911841089056914: Clayton quote, "REAUTHORIZE FISA!"
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-fisa-vote-pulled"
RED, YEL, INK, PAPER, MUTE, GRN = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c", "#3ddc84"

ROWS = [("DEFENSE BILL RULE", "for H.R. 11244 &middot; debated, vote postponed", "VOTE PENDING", "pend"),
        ("COLLEGE SPORTS RULE", "for S. 4668 &middot; debated, vote postponed", "VOTE PENDING", "pend"),
        ("FISA 702 RULE", "for H.R. 11245 &middot; Rules OK&rsquo;d it Monday, 7&ndash;4", "PULLED", "pull")]
rows = "".join(f'<div class="row {c}"><div class="rl"><div class="rn">{n}</div><div class="rs">{s}</div></div><div class="st {c}">{st}</div></div>'
               for n, s, st, c in ROWS)
TL = [("JUNE", "Section 702 statute lapses", ""),
      ("DEC. 10", "Combined NDAA + FISA rule fails, 197&ndash;224", ""),
      ("DEC. 14", "Rules splits the two; FISA renewal cut to Sept. 30, 2027", ""),
      ("TODAY", "FISA vote pulled before the floor", "now"),
      ("MAR. 2027", "Court-approved certifications run out", "end")]
tl = "".join(f'<div class="ti {c}"><div class="td">{d}</div><div class="tk"></div><div class="tt">{t}</div></div>' for d, t, c in TL)

html = wrap(f"""
<div class="footer"><span>Sources: Punchbowl News; PBS NewsHour; House Press Gallery; Roll Call; Politico; Reps. Jayapal/Lofgren letter (Dec. 7); The Hill</span><span>Whip illustration &middot; Dec. 15, 2026</span></div>
<div class="tag"><span class="dot"></span><span class="tl">BREAKING</span><span class="tc">&middot; SURVEILLANCE</span></div>
<div class="h1">HOUSE GOP <span class="r">PULLS TODAY&rsquo;S FISA 702 VOTE</span></div>
<div class="board">
  <div class="ct">HOUSE FLOOR TODAY &middot; RULES FOR DEBATE</div>
  {rows}
  <div class="note">Freedom Caucus members said they would vote no on the FISA rule.</div>
</div>
<div class="tlp">
  <div class="ct">HOW SECTION 702 GOT HERE</div>
  <div class="line"></div>
  <div class="tls">{tl}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">No House vote on renewing 702 today. Surveillance can continue on court-approved certifications <b>into March 2027</b>. The White House wants action now; Freedom Caucus members want a warrant requirement.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 22% 58%,#0a2a6e 0%,#08163a 46%,#09090b 88%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{PAPER}}}
.tl{{color:{PAPER}}} .tc{{color:{YEL}}} .r{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:6px}}
.board{{position:absolute;left:48px;top:204px;width:500px;height:272px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:14px 18px 10px}}
.row{{display:flex;align-items:center;justify-content:space-between;height:58px;border-bottom:1px solid #222228;padding:0 2px}}
.row.pull{{background:rgba(255,45,42,.12);border-left:6px solid {RED};padding-left:10px;margin-left:-8px}}
.rn{{white-space:nowrap;font-family:'Archivo Black',sans-serif;font-size:19px;color:{PAPER};letter-spacing:.02em}}
.rs{{font-family:'Inter',sans-serif;font-weight:600;font-size:12px;color:{MUTE}}}
.st{{white-space:nowrap;flex:0 0 auto;font-family:'Anton',sans-serif;font-size:24px;letter-spacing:.04em;padding:3px 10px 2px}}
.st.pend{{color:{YEL};border:2px solid {YEL}}}
.st.pull{{color:{PAPER};background:{RED};font-size:30px}}
.note{{font-family:'Inter',sans-serif;font-weight:700;font-size:14px;color:{PAPER};margin-top:14px;line-height:1.3}}
.tlp{{position:absolute;left:564px;right:48px;top:204px;height:272px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 18px 10px}}
.line{{position:absolute;left:30px;right:30px;top:118px;height:4px;background:linear-gradient(90deg,#4a4a52 0%,#4a4a52 62%,{RED} 74%,#4a4a52 86%)}}
.tls{{position:absolute;left:14px;right:14px;top:62px;display:flex;justify-content:space-between}}
.ti{{width:108px;display:flex;flex-direction:column;align-items:center;text-align:center}}
.td{{font-family:'Anton',sans-serif;font-size:22px;color:{PAPER};height:40px;display:flex;align-items:flex-end;line-height:1}}
.ti.now .td{{color:{RED};font-size:30px}} .ti.end .td{{color:{YEL}}}
.tk{{width:18px;height:18px;border-radius:50%;background:#6a6a72;border:3px solid #09090b;margin-top:9px}}
.ti.now .tk{{background:{RED};width:26px;height:26px;margin-top:5px;box-shadow:0 0 0 5px rgba(255,45,42,.3)}}
.ti.end .tk{{background:{YEL}}}
.tt{{font-family:'Inter',sans-serif;font-weight:700;font-size:13px;line-height:1.28;color:{PAPER};margin-top:12px}}
.ti.now .tt{{color:{RED};font-weight:900}}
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
