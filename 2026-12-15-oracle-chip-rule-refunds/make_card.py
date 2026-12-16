#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Oracle 10-Q discloses $13.3B refundable customer prepayments tied to U.S. rules published Nov 2026 (Dec 15, 2026).
Primary: Oracle Form 10-Q for quarter ended Nov 30, 2026, filed Dec 15, 2026 (accepted 4:10 PM ET), Note on revenue: refundable prepayments
  $6.5B (other current liabilities) + $6.8B (other non-current liabilities):
  https://www.sec.gov/Archives/edgar/data/1341439/000119312526497485/orcl-20261130.htm
Rule: BIS interim final rule "Addressing Remote Access to Advanced Semiconductors", released Nov 16, published Nov 19, 2026 (Pillsbury summary):
  https://www.pillsburylaw.com/en/news-and-insights/commerce-restricts-remote-access-advanced-chips.html
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-oracle-chip-rule-refunds"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"

CHIP = f'<svg width="96" height="96" viewBox="0 0 96 96"><rect x="22" y="22" width="52" height="52" rx="4" fill="#1c1c24" stroke="{YEL}" stroke-width="5"/><rect x="36" y="36" width="24" height="24" fill="{YEL}"/>' + "".join(f'<rect x="{28+i*12}" y="8" width="5" height="12" fill="{PAPER}"/><rect x="{28+i*12}" y="76" width="5" height="12" fill="{PAPER}"/><rect x="8" y="{28+i*12}" width="12" height="5" fill="{PAPER}"/><rect x="76" y="{28+i*12}" width="12" height="5" fill="{PAPER}"/>' for i in range(4)) + '</svg>'
DC = f'<svg width="96" height="96" viewBox="0 0 96 96">' + "".join(f'<rect x="18" y="{14+i*24}" width="60" height="18" rx="3" fill="#1c1c24" stroke="{PAPER}" stroke-width="4"/><circle cx="30" cy="{23+i*24}" r="3" fill="#2ee07a"/>' for i in range(3)) + '</svg>'
CO = f'<svg width="96" height="96" viewBox="0 0 96 96"><rect x="20" y="30" width="56" height="56" fill="#1c1c24" stroke="{PAPER}" stroke-width="4"/>' + "".join(f'<rect x="{30+c*14}" y="{40+r*14}" width="8" height="8" fill="{PAPER}"/>' for r in range(3) for c in range(3)) + f'<path d="M20 30 L48 12 L76 30" fill="none" stroke="{PAPER}" stroke-width="4"/></svg>'

html = wrap(f"""
<div class="footer"><span>Sources: Oracle Form 10-Q, filed Dec. 15, 2026; Commerce Dept. (BIS) rule, Nov. 19, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; AI CHIPS</span></div>
<div class="h1">ORACLE TO REFUND <span class="y">$13.3B</span></div>
<div class="flow">
  <div class="sh">COMMERCE&rsquo;S NOV. RULE: CLOUD ACCESS COUNTS</div>
  <div class="row">
    <div class="n">{CHIP}<div class="nl">U.S. AI CHIPS</div></div>
    <div class="arw"><div class="al"></div><div class="ah"></div></div>
    <div class="n">{DC}<div class="nl">DATA CENTER</div></div>
    <div class="arw"><div class="al"></div><div class="ah"></div><div class="stop">LICENSE<br>NEEDED</div></div>
    <div class="n">{CO}<div class="nl">CHINA-BASED FIRM</div></div>
  </div>
</div>
<div class="side">
  <div class="sh">REFUNDS IN THE FILING</div>
  <div class="bar"><div class="b1"></div><div class="b2"></div></div>
  <div class="lg"><span><i class="d1"></i>$6.5B WITHIN A YEAR</span></div>
  <div class="lg"><span><i class="d2"></i>$6.8B LATER</span></div>
  <div class="pk">ON ORACLE&rsquo;S NOV. 30 BALANCE SHEET</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Oracle ties the refunds to U.S. rules published in November. The filing doesn&rsquo;t name the customers.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 30% 45%,#0f3d5c 0%,#0a1d33 46%,#09090b 88%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{RED}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:48px;top:124px;font-family:'Anton',sans-serif;font-size:74px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.sh{{font-family:'Archivo Black',sans-serif;font-size:15px;letter-spacing:.16em;color:{YEL}}}
.flow{{position:absolute;left:48px;top:236px;width:600px;height:240px;z-index:5}}
.row{{display:flex;align-items:flex-start;margin-top:22px}}
.n{{width:130px;display:flex;flex-direction:column;align-items:center}}
.nl{{white-space:nowrap;font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.08em;color:{PAPER};margin-top:8px;text-align:center}}
.arw{{flex:1;display:flex;align-items:center;margin-top:44px;position:relative}}
.al{{flex:1;height:5px;background:{PAPER}}}
.ah{{width:0;height:0;border-top:12px solid transparent;border-bottom:12px solid transparent;border-left:18px solid {PAPER}}}
.stop{{position:absolute;left:50%;top:22px;transform:translateX(-50%);background:{RED};color:{PAPER};font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.08em;padding:4px 8px;text-align:center;line-height:1.2;white-space:nowrap}}
.side{{position:absolute;left:680px;right:48px;top:236px;height:240px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid #c8c4ba;padding:18px 24px}}
.bar{{display:flex;height:40px;margin-top:20px}}
.b1{{flex:6.5;background:{RED}}} .b2{{flex:6.8;background:{YEL}}}
.lg{{font-family:'Anton',sans-serif;font-size:28px;color:{PAPER};margin-top:12px}}
.lg i{{display:inline-block;width:18px;height:18px;margin-right:10px}} .d1{{background:{RED}}} .d2{{background:{YEL}}}
.pk{{font-family:'Archivo Black',sans-serif;font-size:11px;letter-spacing:.12em;color:{MUTE};margin-top:14px}}
.strip{{position:absolute;left:48px;right:48px;top:500px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:30px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:36px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:27px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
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
