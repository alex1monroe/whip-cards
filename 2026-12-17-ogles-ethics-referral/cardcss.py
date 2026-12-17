RED, YEL, INK, PAPER, MUTE = "#ff2d2a", "#ffcc00", "#09090b", "#f4f0e6", "#8a867c"
def css(bg, tagc=RED):
    return f"""
body{{background:{bg}}}
.tag{{position:absolute;top:70px;left:48px;display:flex;align-items:center;gap:12px;background:#141418;border:2px solid {RED};font-family:'Archivo Black',sans-serif;font-size:17px;letter-spacing:.14em;padding:6px 14px 5px;z-index:5}}
.tl{{color:{tagc}}} .tc{{color:{PAPER}}} .y{{color:{YEL}}} .r{{color:{RED}}}
.h1{{position:absolute;left:48px;right:48px;top:112px;font-family:'Anton',sans-serif;font-size:54px;line-height:1.0;color:{PAPER};letter-spacing:.01em;z-index:5;white-space:nowrap}}
.panel{{position:absolute;left:48px;right:48px;top:196px;height:272px;z-index:5;background:rgba(10,10,14,.92);border-top:4px solid #c8c4ba;display:flex;align-items:stretch}}
.sk{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.12em;color:{MUTE}}}
.pen{{flex:0 0 auto;width:400px;border-right:5px solid {YEL};padding:14px 22px 0}}
.tl2{{position:relative;margin-top:10px}}
.tl2:before{{content:'';position:absolute;left:8px;top:10px;bottom:16px;width:3px;background:#3a3a44}}
.step{{position:relative;display:flex;gap:14px;align-items:flex-start;margin-bottom:9px}}
.dot{{flex:0 0 19px;height:19px;border-radius:50%;background:#141418;border:3px solid {YEL};z-index:2;margin-top:1px}}
.dot.on{{background:{RED};border-color:{RED}}}
.dot.done{{background:{YEL}}}
.sd{{font-family:'Archivo Black',sans-serif;font-size:13px;letter-spacing:.1em;color:{YEL}}}
.sx{{font-family:'Inter',sans-serif;font-weight:800;font-size:15px;line-height:1.18;color:{PAPER};margin-top:2px}}
.chg{{flex:1;padding:12px 22px 0}}
.dh{{font-family:'Anton',sans-serif;font-size:26px;color:{PAPER};letter-spacing:.02em;margin-bottom:6px}}
.strip{{position:absolute;left:48px;right:48px;top:484px;height:118px;z-index:5;background:rgba(14,14,18,.94);border-top:4px solid {YEL};display:flex;align-items:center;gap:34px;padding:12px 28px}}
.wt{{font-family:'Anton',sans-serif;font-size:40px;line-height:.95;color:{YEL};flex:0 0 auto}}
.mt{{font-family:'Inter',sans-serif;font-weight:800;font-size:21px;line-height:1.2;letter-spacing:-.01em;color:{PAPER}}}
.mt b{{color:{YEL}}}
"""
import sys, subprocess
def render(OUT, NAME, html):
    out_html = OUT / f"{NAME}.html"; out_html.write_text(html)
    png = OUT / "card.png"
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", "--window-size=1200,675", f"--screenshot={png}",
                        "file://" + str(out_html)], capture_output=True, text=True)
    if r.returncode != 0: sys.exit("render failed: " + r.stderr[-800:])
    print(png, png.stat().st_size)
