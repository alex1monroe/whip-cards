#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): ProPublica, Dec 16, 2026 6:30 AM ET -- ex-Navatek CEO Martin Kao told the FBI (late 2024) he illegally
bankrolled Sen. Brian Schatz's 2014 primary; Schatz's office: allegations are false.
https://www.propublica.org/article/brian-schatz-campaign-contributions-martin-kao-navatek
Kao convictions: DOJ OPA 22-1023 (Sept 27, 2022 plea, conduit contributions, Collins 2020 case);
USAO-HI Feb 13, 2025 (87 months, PPP wire fraud, money laundering, bank fraud).
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
OUT = Path(__file__).resolve().parent
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
NAME = "breaking-schatz-kao-propublica"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
STEPS = [("AUG. 2014", "Schatz wins Hawaii primary by 1,782 votes", "#e8e3d6"),
         ("2014&ndash;2020", "Navatek gets ~$30M from a Navy fund Schatz backed", "#e8e3d6"),
         ("2020&ndash;2022", "Kao arrested; pleads guilty to fraud, illegal donations", "#e8e3d6"),
         ("LATE 2024", "Kao tells FBI he covered Schatz campaign costs", "#e8e3d6"),
         ("DEC. 16, 2026", "ProPublica publishes Kao&rsquo;s account", YEL)]
tl = ""
for d, t, c in STEPS:
    tl += (f'<div class="st"><div class="node" style="background:{c}"></div>'
           f'<div class="sd" style="color:{c}">{d}</div><div class="sx">{t}</div></div>')
html = wrap(f"""
<div class="footer"><span>Sources: ProPublica, Dec. 16, 2026; U.S. Justice Dept. (2022 plea, 2025 sentencing) &middot; Kao&rsquo;s claims are allegations</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; ETHICS</span></div>
<div class="h1">CONTRACTOR TOLD FBI HE <span class="y">BANKROLLED SCHATZ</span></div>
<div class="quote">
  <div class="qm">&ldquo;</div>
  <div class="qt">Martin Kao&rsquo;s allegations are false.</div>
  <div class="qa">SCHATZ SPOKESMAN MIKE INACAY<br>TO PROPUBLICA &middot; DEC. 2026</div>
  <div class="who"><b>SEN. BRIAN SCHATZ (D-HAWAII)</b><br>Elected No. 2 Senate Democrat this month</div>
</div>
<div class="chart">
  <div class="ct">KAO, NAVATEK &amp; SCHATZ &middot; TIMELINE</div>
  <div class="line"></div>
  {tl}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Kao, <b>serving 87 months for fraud</b>, made the claims to the FBI; ProPublica confirmed some unreported spending by his wife. Schatz&rsquo;s office says he <b>never traded official action for political support</b>. ProPublica says the FBI follow-up <b>ended in 2025</b>.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 76% 40%,#5a0f1c 0%,#2a0a14 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:#fff}} .tc{{color:#fff}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:60px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:430px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:6px 26px 14px;display:flex;flex-direction:column;justify-content:center}}
.qm{{font-family:'Anton',sans-serif;font-size:96px;line-height:.7;color:{YEL};height:46px}}
.qt{{font-family:'Inter',sans-serif;font-weight:800;font-size:31px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
.qa{{margin-top:12px;font-family:'Archivo Black',sans-serif;font-size:12.5px;letter-spacing:.1em;color:{MUTE};line-height:1.4}}
.who{{margin-top:14px;border-top:1px solid #2a2a30;padding-top:10px;font-family:'Inter',sans-serif;font-weight:700;font-size:15px;line-height:1.3;color:{MUTE}}}
.who b{{color:{PAPER};font-family:'Archivo Black',sans-serif;font-weight:400;letter-spacing:.06em;font-size:14px}}
.chart{{position:absolute;left:498px;right:48px;top:206px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:12px 22px 8px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:6px}}
.line{{position:absolute;left:36px;top:48px;height:180px;width:4px;background:linear-gradient({PAPER},{YEL})}}
.st{{position:relative;height:43px;padding-left:46px}}
.node{{position:absolute;left:6px;top:3px;width:18px;height:18px;border-radius:50%;border:4px solid #0a0a0e}}
.sd{{font-family:'Anton',sans-serif;font-size:17px;line-height:1.05;letter-spacing:.03em}}
.sx{{font-family:'Inter',sans-serif;font-weight:800;font-size:16.5px;line-height:1.15;color:{PAPER};white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:19px;line-height:1.24;letter-spacing:-.01em;color:{PAPER}}}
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
