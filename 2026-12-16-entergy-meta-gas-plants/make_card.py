#!/usr/bin/env python3
"""BREAKING card (v4, 16:9): Louisiana PSC votes 4-1 (Dec 16, 2026) to approve Entergy Louisiana's plan (seven gas units + three batteries)
to power Meta's Richland Parish data center, and separately the Cottonwood plant acquisition. Entergy claims: Meta pays 100% of its power
costs, 20-year minimum bill, $3M/yr bill assistance, projected ~$100/yr average savings. Other side: Commissioner Davante Lewis (lone no),
Alliance for Affordable Energy, Sierra Club; court challenge to fast-track process. Sources: Entergy news release Dec 16, 2026;
Louisiana Illuminator (Dec 16, 5:25 PM); KSLA; Shreveport Times; @davantelewis X post 2133351119380472272. Illustration only."""
import sys, subprocess
from pathlib import Path
OUT = Path(__file__).resolve().parent
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
NAME = "breaking-entergy-meta-gas-plants"
RED, YEL, PAPER, MUTE, GRN, BLU = "#ff2d2a", "#ffcc00", "#f4f0e6", "#8a867c", "#4fd18b", "#5aa9ff"
YES = ["Eric Skrmetta", "Jean-Paul Coussan", "Mike Francis", "Foster Campbell"]
votes = "".join(f'<div class="v"><span class="vb" style="background:{GRN}">YES</span>{n}</div>' for n in YES) + \
        f'<div class="v"><span class="vb" style="background:{RED}">NO</span>Davante Lewis</div>'
html = wrap(f"""
<div class="footer"><span>Sources: Entergy Louisiana release, Dec. 16, 2026; Louisiana Public Service Commission meeting via Louisiana Illuminator, KSLA, Shreveport Times</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">BREAKING</span><span class="tc">&middot; TECH-AI &middot; ENERGY</span></div>
<div class="h1">LOUISIANA OKS <span class="y">GAS PLANTS</span> FOR META DATA CENTER</div>
<div class="quote">
  <div class="qk">PUBLIC SERVICE COMMISSION &middot; 4&ndash;1</div>
  {votes}
  <div class="qa">DEC. 16, 2026 &middot; SHREVEPORT &middot; ALSO APPROVED: ENTERGY&rsquo;S PURCHASE OF THE COTTONWOOD PLANT</div>
</div>
<div class="chart"><div class="ct">WHAT WAS APPROVED, AND THE FIGHT OVER WHO PAYS</div>
  <div class="row">
    <div class="s" style="border-top:5px solid {BLU}"><div class="sd" style="color:{BLU}">THE PLAN</div><div class="sv">7 GAS UNITS + 3 BATTERIES</div><div class="ss">About 5,300 megawatts of new capacity for Meta&rsquo;s Richland Parish campus, per Entergy</div></div>
    <div class="s" style="border-top:5px solid {GRN}"><div class="sd" style="color:{GRN}">ENTERGY SAYS</div><div class="sv">META PAYS ITS POWER COSTS</div><div class="ss">20-year minimum bill; $3M a year for bill help; projects average savings of about $100 a year</div></div>
    <div class="s" style="border-top:5px solid {RED}"><div class="sd" style="color:{RED}">CRITICS SAY</div><div class="sv">TOO FAST</div><div class="ss">Lewis: &ldquo;all too fast and loose.&rdquo; Consumer advocates fear customers pay if Meta exits early</div></div>
  </div>
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">Entergy can build new gas power for Meta&rsquo;s AI campus. <b>Bill savings are Entergy&rsquo;s projection.</b> A court challenge to the fast-track process is still open.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 72% 40%,#0d3a4a 0%,#0a1f30 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:{RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl,.tc{{color:#fff}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:54px;line-height:1.0;color:{PAPER};z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:380px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:12px 22px 12px;display:flex;flex-direction:column;justify-content:center}}
.qk{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{YEL};margin-bottom:8px}}
.v{{font-family:'Inter',sans-serif;font-weight:800;font-size:19px;line-height:1.2;color:{PAPER};display:flex;align-items:center;gap:12px;margin:3px 0}}
.vb{{font-family:'Archivo Black',sans-serif;font-size:12px;letter-spacing:.08em;color:#09090b;padding:3px 0 2px;width:42px;text-align:center}}
.qa{{margin-top:10px;font-family:'Archivo Black',sans-serif;font-size:10.5px;letter-spacing:.07em;color:{MUTE};line-height:1.45}}
.chart{{position:absolute;left:448px;right:48px;top:206px;height:256px;box-sizing:border-box;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:10px 16px 12px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:10px}}
.row{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}
.s{{background:#15151b;height:196px;box-sizing:border-box;padding:10px 12px}}
.sd{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.08em}}
.sv{{font-family:'Anton',sans-serif;font-size:25px;line-height:1.05;color:{PAPER};margin-top:6px}}
.ss{{font-family:'Inter',sans-serif;font-weight:700;font-size:14px;line-height:1.25;color:{PAPER};margin-top:8px;opacity:.92}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;box-sizing:border-box;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:20px;line-height:1.22;color:{PAPER}}}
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
