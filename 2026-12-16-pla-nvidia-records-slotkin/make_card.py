#!/usr/bin/env python3
"""UPDATE card (v4, 16:9): Chinese military procurement records show requests for export-barred Nvidia chips; Sen. Slotkin calls for a ban;
Lutnick testifies Thu. Dec. 17, 9 AM ET (Senate Banking, "Oversight of U.S. Export Controls").
Washington Post, Dec 16 7:04 AM ET: https://www.washingtonpost.com/world/2026/12/16/chinas-military-sought-banned-nvidia-chips-shadowy-air-base-records-show/
  Oct. 2024 + Apr. 2025 requests from a Xinjiang PLA unit for Hopper H100 chips; WaPo ties them to Malan Air Base (drone testing per analysts);
  records "do not always confirm receipt"; Nvidia (John Rizzo): "We oppose use of our products by any adverse military..."
CBS News (Boswell/Vincent), Dec 15: https://www.cbsnews.com/news/nvidia-ai-chips-china-military/
  Strider review: 304 procurements June 2023-Sept 2026; 64 sought hardware already under U.S. export restrictions; A100 banned Aug. 2022.
Sen. Slotkin X video, Dec 16 9:02 AM ET: https://x.com/SenatorSlotkin/status/2133201133212479921
Senate Banking: https://www.banking.senate.gov/hearings/oversight-of-u-s-export-controls/
Illustration only. Does not post."""
import sys, subprocess
from pathlib import Path
OUT = Path(__file__).resolve().parent
sys.path.insert(0, "/home/box/whip/threads/2026-11-14-faa")
from v4base import wrap
NAME = "update-pla-nvidia-records-slotkin"
RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
STEPS = [("AUG. 2022", "U.S. bars Nvidia A100 exports to China", "#e8e3d6"),
         ("OCT. 2024", "PLA unit seeks barred H100s; records tie it to Malan Air Base", "#e8e3d6"),
         ("DEC. 15&ndash;16 &middot; RECORDS REVIEWED", "64 of 304 PLA requests since 2023 sought restricted Nvidia gear", "#e8e3d6"),
         ("THU. DEC. 17 &middot; 9 AM ET", "Lutnick testifies at Senate Banking on export controls", YEL)]
tl = ""
for d, t, c in STEPS:
    tl += (f'<div class="st"><div class="node" style="background:{c}"></div>'
           f'<div class="sd" style="color:{c}">{d}</div><div class="sx">{t}</div></div>')
html = wrap(f"""
<div class="footer"><span>Sources: Washington Post; CBS News (Strider Technologies review); Senate Banking Committee &middot; Sen. Slotkin on X, Dec. 16, 2026</span><span>Whip illustration</span></div>
<div class="tag"><span class="tl">UPDATE</span><span class="tc">&middot; TECH &amp; AI</span></div>
<div class="h1">CHINA&rsquo;S MILITARY SOUGHT <span class="y">BANNED NVIDIA CHIPS</span></div>
<div class="quote">
  <div class="qm">&ldquo;</div>
  <div class="qt">We need to immediately ban China&rsquo;s access to these chips.</div>
  <div class="qa">SEN. ELISSA SLOTKIN (D-MICH.) &middot; X VIDEO, DEC. 16</div>
</div>
<div class="chart">
  <div class="ct">NVIDIA CHIPS &amp; CHINA&rsquo;S MILITARY &middot; TIMELINE</div>
  <div class="line"></div>
  {tl}
</div>
<div class="strip">
  <div class="wt">WHAT THIS<br>MEANS</div>
  <div class="mt">The records show <b>requests</b>, not always delivery. Nvidia says it <b>opposes use</b> of its products by any adverse military and supports efforts to combat diversion. Commerce enforces the rules; <b>Lutnick faces senators Thursday</b>.</div>
</div>
""", f"""
body{{background:radial-gradient(ellipse at 76% 40%,#5a0f1c 0%,#2a0a14 46%,#09090b 86%)}}
.tag{{position:absolute;top:76px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {YEL};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{YEL}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}}
.h1{{position:absolute;left:48px;right:40px;top:122px;font-family:'Anton',sans-serif;font-size:56px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.quote{{position:absolute;left:48px;top:206px;width:430px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {YEL};padding:6px 26px 18px;display:flex;flex-direction:column;justify-content:center}}
.qm{{font-family:'Anton',sans-serif;font-size:96px;line-height:.7;color:{YEL};height:46px}}
.qt{{font-family:'Inter',sans-serif;font-weight:800;font-size:31px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
.qa{{margin-top:16px;font-family:'Archivo Black',sans-serif;font-size:12.5px;letter-spacing:.1em;color:{MUTE};line-height:1.4}}
.chart{{position:absolute;left:498px;right:48px;top:206px;height:256px;z-index:5;background:rgba(10,10,14,.9);border-top:4px solid {RED};padding:12px 22px 8px}}
.ct{{font-family:'Archivo Black',sans-serif;font-size:14px;letter-spacing:.12em;color:{MUTE};margin-bottom:8px}}
.line{{position:absolute;left:36px;top:52px;height:168px;width:4px;background:linear-gradient({PAPER},{YEL})}}
.st{{position:relative;height:53px;padding-left:46px}}
.node{{position:absolute;left:6px;top:4px;width:20px;height:20px;border-radius:50%;border:4px solid #0a0a0e}}
.sd{{font-family:'Anton',sans-serif;font-size:20px;line-height:1.05;letter-spacing:.03em}}
.sx{{font-family:'Inter',sans-serif;font-weight:800;font-size:17.5px;line-height:1.15;color:{PAPER};white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.strip{{position:absolute;left:48px;right:48px;top:480px;height:120px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:20px;line-height:1.22;letter-spacing:-.01em;color:{PAPER}}}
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
