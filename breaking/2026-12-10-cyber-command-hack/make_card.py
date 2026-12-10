#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): NBC reports U.S. Cyber Command hacked by a foreign adversary (two sources). Attributed, not officially confirmed.
Sources:
- NBC News, Lubold/Kube/De Luce, Dec 10, 2026 11:32 AM ET (subscriber; lede + dek verified):
  nbcnews.com/politics/national-security/new-cyber-incidents-targeted-defense-department-systems-sources-say-rcna613881
- Reuters via StreetInsider, Dec 10 12:11 PM ET: two networks used for internal purposes; degree of disruption unclear;
  Cyber Command did not immediately respond. streetinsider.com/Reuters/Foreign+adversary+hacked+two+US+Cyber+Command+networks%2C+NBC+reports/27461746.html
- Jerusalem Post recap of NBC body: adversary not named; DoD spokesperson email to NBC: "The department and all of our functions
  remain mission-capable and fully operational." jpost.com/international/article-917816
- NBC Nov 27, 2026: hackers penetrated Air Force cloud computing platform, U.S. official confirmed. nbcnews.com/news/us-news/hackers-attack-penetrate-air-forces-computing-platform-rcna611559
- AP Dec 9, 2026: AI attacks hit at least 17 states' unemployment systems, at least 7 portals offline (government official).
  apnews.com/article/unemployment-systems-offline-cyberattacks-dcaa6e2515043c3442e8b0be5e305b6e
Copy-build of ../2026-12-10-dow-cpi-selloff/make_card.py (v4base). No link between incidents implied. Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
OUT = Path(__file__).resolve().parent
NAME = "breaking-cyber-command-hack"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
ITEMS = [("NOV 27", "Air Force cloud platform", "NBC"),
         ("DEC 9", "17+ states&rsquo; jobless systems", "AP"),
         ("DEC 10", "2 Cyber Command networks", "NBC")]
rows = "".join(f'''<div class="row{' hot' if i == len(ITEMS)-1 else ''}"><div class="dt">{d}</div><div class="nd"></div><div class="tx">{t}<span class="sr">{s}</span></div></div>''' for i, (d, t, s) in enumerate(ITEMS))
html = wrap(f"""
<div class="footer"><span>Source: NBC News (two sources), Dec 10; NBC Nov 27; AP Dec 9, 2026 &middot; Not officially confirmed</span><span>Whip illustration</span></div>
<div class="tag"><span class="dot"></span>BREAKING &middot; CYBERSECURITY</div>
<div class="left">
  <div class="h1">CYBER COMMAND<br><span class="y">HACKED</span><span class="nb">NBC REPORTS</span></div>
  <div class="q">NBC, citing two sources: a foreign adversary got into two networks.</div>
  <div class="os">Pentagon: &ldquo;fully operational.&rdquo;</div>
</div>
<div class="panel">
  <div class="ph">RECENT BREACHES &middot; DATE REPORTED</div>
  <div class="tl">{rows}</div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br><span class="y">MEANS</span></div>
  <div class="mt">Per NBC, the military&rsquo;s own cyber unit was breached. Damage is unclear; the attacker wasn&rsquo;t named.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 36%,#0d1f3a 0%,#0c0f22 42%,#09090b 82%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:10px;background:{RED};color:{PAPER};font-family:'Archivo Black',sans-serif;font-size:18px;letter-spacing:.18em;padding:7px 14px 6px;z-index:5}}
.dot{{width:10px;height:10px;border-radius:50%;background:{YEL};display:inline-block}}
.left{{position:absolute;left:48px;top:132px;width:580px;z-index:5}}
.h1{{font-family:'Anton',sans-serif;font-size:82px;line-height:1.02;color:{PAPER};letter-spacing:.01em;white-space:nowrap}}
.nb{{font-family:'Archivo Black',sans-serif;font-size:20px;letter-spacing:.16em;color:{PAPER};background:#1d2340;padding:6px 10px 5px;margin-left:16px;vertical-align:middle;position:relative;top:-8px}}
.y{{color:{YEL}}}
.q{{font-family:'Inter',sans-serif;font-weight:800;font-size:27px;line-height:1.2;letter-spacing:-.01em;color:{PAPER};margin-top:16px;border-left:6px solid {YEL};padding-left:14px}}
.os{{font-family:'Archivo Black',sans-serif;font-size:16px;letter-spacing:.06em;color:#c8c4ba;margin-top:10px}}
.panel{{position:absolute;right:48px;top:112px;width:500px;height:356px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:14px 24px 12px;box-sizing:border-box}}
.ph{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.14em;color:{PAPER};text-align:center}}
.tl{{position:relative;margin-top:30px}}
.tl:before{{content:'';position:absolute;left:107px;top:18px;bottom:30px;width:3px;background:#3a3a42}}
.row{{display:flex;align-items:center;gap:18px;height:92px}}
.dt{{font-family:'Anton',sans-serif;font-size:30px;color:#c8c4ba;width:82px;text-align:right}}
.nd{{width:18px;height:18px;border-radius:50%;background:#5a5a64;border:3px solid #0a0a0e;position:relative;z-index:2;flex:0 0 auto}}
.tx{{font-family:'Inter',sans-serif;font-weight:800;font-size:22px;line-height:1.15;color:{PAPER};white-space:nowrap;display:flex;flex-direction:column}}
.sr{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.14em;color:{MUTE};margin-top:4px}}
.hot .dt{{color:{YEL}}} .hot .nd{{background:{RED};box-shadow:0 0 0 4px rgba(255,45,42,.35)}} .hot .tx{{color:{YEL}}}
.strip{{position:absolute;left:48px;right:48px;top:486px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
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
