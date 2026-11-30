"""P-B1 carousel: Before Bosman (8 slides, 1080x1350). Facts: lf-01-bosman/FACTS.md. Each slide is shown for 1 s; snapshot at k+0.5."""
W, H = 1080, 1350
Y, R, INK, WH = "#FFE600", "#D7261E", "#1B1A17", "#F5F5F0"
TORN = "polygon(0% 2%,8% 0%,18% 1.5%,29% 0%,41% 2%,53% .5%,64% 2%,76% 0%,88% 1.5%,100% .5%,99% 20%,100% 40%,98.5% 60%,100% 80%,99% 99%,88% 98%,76% 100%,64% 98.5%,52% 100%,40% 98%,28% 100%,16% 98.5%,6% 100%,0% 98%,1% 80%,0% 60%,1.5% 40%,0% 20%)"
LOCK = '<svg viewBox="0 0 200 240" width="100%" height="100%"><path d="M50 110 V70 a50 50 0 0 1 100 0 V110" fill="none" stroke="#26231d" stroke-width="22" stroke-linecap="round"/><rect x="20" y="104" width="160" height="126" rx="18" fill="#26231d"/><circle cx="100" cy="156" r="16" fill="#ece6d8"/><rect x="93" y="160" width="14" height="38" rx="5" fill="#ece6d8"/></svg>'
def slide(k, body):
    return f'<div class="sl" id="s{k}" data-start="{k}" data-duration="1" data-track-index="0">{body}<div class="num">{k+1}/8</div><div class="brand">OFFSIDE STORIES</div></div>'
S = []
# 1 cover
S.append(slide(0, f'''
  <div class="kick" style="left:70px;top:90px">BEFORE BOSMAN</div>
  <div class="card" style="left:560px;top:190px;width:420px;height:560px;transform:rotate(4deg)"><img src="assets/img/bosman.png" style="object-fit:contain;background:#ff7a00"></div>
  <div class="tape" style="left:700px;top:165px;transform:rotate(-6deg)"></div>
  <div class="h1" style="left:70px;top:220px;width:520px">In 1990 his contract <span style="background:{Y};padding:0 10px">ended.</span></div>
  <div class="h1" style="left:70px;top:800px;width:940px">His club still <span style="color:{R}">owned him.</span></div>
  <div class="sub" style="left:70px;top:1060px;width:900px">How football worked before one player broke it →</div>
  <div class="cred" style="left:70px;top:1170px">Panini sticker · Wikimedia Commons (public domain)</div>'''))
# 2
S.append(slide(1, f'''
  <div class="kick" style="left:70px;top:110px">THE OLD RULE</div>
  <div class="h1" style="left:70px;top:190px;width:940px">Contract over?<br>You still weren't free.</div>
  <div class="paper" style="left:120px;top:640px;width:840px;transform:rotate(-2deg)"><b>YOUR CONTRACT</b><br>Ends: ✓<br>Free to leave: ✗<br><span style="color:{R}">Transfer fee still owed by your next club</span></div>
  <div style="position:absolute;left:820px;top:560px;width:180px;height:216px">{LOCK}</div>'''))
# 3
S.append(slide(2, f'''
  <div class="kick" style="left:70px;top:110px">THE CATCH</div>
  <div class="h1" style="left:70px;top:190px;width:940px">No fee paid?<br><span style="color:{R}">No move.</span></div>
  <div class="sub" style="left:70px;top:560px;width:900px">If no club paid what your old club demanded, you stayed stuck. In practice, the club owned your career.</div>
  <div class="stamp" style="left:240px;top:900px;font-size:120px;transform:rotate(-6deg)">Transfer refused</div>'''))
# 4
S.append(slide(3, f'''
  <div class="kick" style="left:70px;top:110px">MEET THE PLAYER</div>
  <div class="card" style="left:70px;top:200px;width:360px;height:480px;transform:rotate(-4deg)"><img src="assets/img/bosman.png" style="object-fit:contain;background:#ff7a00"></div>
  <div class="lbl" style="left:500px;top:230px">JEAN-MARC BOSMAN</div>
  <div class="lbl" style="left:500px;top:310px;background:{Y}">AGE 25 · MIDFIELDER</div>
  <div class="lbl" style="left:500px;top:390px">RFC LIÈGE · BELGIUM</div>
  <div class="h1" style="left:70px;top:760px;width:940px">1990: his contract ends.<br>Liège offers a new one…</div>
  <div class="big" style="left:70px;top:1030px;color:{R}">≈ −70% PAY</div>'''))
# 5
S.append(slide(4, f'''
  <div class="kick" style="left:70px;top:110px">THE MOVE THAT DIED</div>
  <div class="map" style="left:70px;top:190px;width:940px;height:520px">
    <div class="pin" style="left:610px;top:330px">LIÈGE</div><div class="pin" style="left:60px;top:60px">DUNKERQUE</div><div style="position:absolute;left:120px;top:400px;font-family:IBM Plex Mono;font-size:30px;color:#7a7a6a">FRANCE</div><div style="position:absolute;left:700px;top:120px;font-family:IBM Plex Mono;font-size:30px;color:#7a7a6a">BELGIUM</div>
    <svg viewBox="0 0 940 520" width="940" height="520" style="position:absolute;inset:0"><path d="M640 330 C 520 220, 330 140, 200 120" fill="none" stroke="{INK}" stroke-width="8" stroke-dasharray="20 14"/><path d="M420 165 l50 50 M470 165 l-50 50" stroke="{R}" stroke-width="16" stroke-linecap="round"/></svg>
  </div>
  <div class="h2" style="left:70px;top:770px;width:940px">Dunkerque wanted him. Liège wanted <span style="background:{Y};padding:0 8px">~£500,000 up front.</span></div>
  <div class="sub" style="left:70px;top:1040px;width:940px">Dunkerque refused. The move collapsed. Liège suspended him.</div>'''))
# 6
S.append(slide(5, f'''
  <div class="kick" style="left:70px;top:110px">SO HE SUED</div>
  <div class="card torn" style="left:70px;top:190px;width:940px;height:600px;transform:rotate(-1.5deg)"><img src="assets/img/ecj.jpg"></div>
  <div class="h2" style="left:70px;top:860px;width:940px;font-size:72px">Liège → appeal court (1993) → EU Court of Justice, Luxembourg.</div>
  <div class="sub" style="left:70px;top:1090px;width:940px">Five years. His career fell apart while he waited.</div>
  <div class="cred" style="left:70px;top:805px">Court of Justice of the EU · Cédric Puisney, CC BY 2.0</div>'''))
# 7
S.append(slide(6, f'''
  <div class="kick" style="left:70px;top:110px">15 DECEMBER 1995</div>
  <div class="card torn bw" style="left:70px;top:190px;width:940px;height:520px;transform:rotate(1deg)"><img src="assets/img/court.jpg"></div>
  <div class="h1" style="left:70px;top:770px;width:940px"><span style="background:{Y};padding:0 10px">He won.</span></div>
  <div class="paper" style="left:70px;top:940px;width:940px;font-size:38px">① Free to move when a contract ends.<br>② No limit on EU players in a team.</div>
  <div class="cred" style="left:70px;top:720px">CJEU grand courtroom · Cédric Puisney, CC BY 2.0</div>'''))
# 8 CTA
S.append(slide(7, f'''
  <div class="kick" style="left:70px;top:110px">THE TWIST</div>
  <div class="h1" style="left:70px;top:190px;width:940px">Players got rich. Agents took over.<br><span style="color:{R}">Bosman ended up broke.</span></div>
  <div class="paper" style="left:70px;top:720px;width:940px;text-align:center"><b style="font-size:64px;font-family:'League Gothic';font-weight:400">FULL DOCUMENTARY · 13 DEC</b><br>YouTube · link in bio</div>
  <div class="save" style="left:170px;top:1000px;width:740px">🔖 SAVE THIS for Sunday</div>'''))
html = f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }} html, body {{ width:{W}px; height:{H}px; overflow:hidden; }}
#root {{ position:relative; width:{W}px; height:{H}px; }}
.sl {{ position:absolute; inset:0; background:#ece6d8 url(assets/img/paper.jpg) center/cover; color:{INK}; font-family:Inter,sans-serif; overflow:hidden }}
.sl > * {{ position:absolute }}
.kick {{ font-family:'IBM Plex Mono',monospace; font-weight:700; font-size:34px; letter-spacing:.06em; background:#fbf8f0; padding:8px 18px; box-shadow:0 6px 14px rgba(0,0,0,.2) }}
.h1 {{ font-family:'League Gothic',sans-serif; font-size:118px; line-height:.95; text-transform:uppercase }}
.h2 {{ font-family:'League Gothic',sans-serif; font-size:86px; line-height:1; text-transform:uppercase }}
.big {{ font-family:'League Gothic',sans-serif; font-size:190px; line-height:1 }}
.sub {{ font-size:40px; line-height:1.3; font-weight:600 }}
.card {{ background:#fff; padding:12px; box-shadow:0 18px 40px rgba(0,0,0,.35) }}
.card img {{ display:block; width:100%; height:100%; object-fit:cover }}
.bw img {{ filter:grayscale(1) contrast(1.2) }}
.torn {{ clip-path:{TORN} }}
.tape {{ width:150px; height:44px; background:rgba(255,236,150,.75) }}
.lbl {{ font-family:'IBM Plex Mono',monospace; font-weight:700; font-size:34px; background:#fbf8f0; padding:10px 18px; box-shadow:0 6px 14px rgba(0,0,0,.22); white-space:nowrap }}
.paper {{ background:#f7f2e4; padding:34px 40px; font-family:'IBM Plex Mono',monospace; font-size:40px; line-height:1.6; box-shadow:0 16px 34px rgba(0,0,0,.28) }}
.stamp {{ font-family:'League Gothic'; text-transform:uppercase; color:{R}; border:10px solid {R}; padding:14px 30px 2px; line-height:1; white-space:nowrap; mix-blend-mode:multiply }}
.map {{ background:#dfe6d6; border:10px solid #fff; box-shadow:0 18px 40px rgba(0,0,0,.3); clip-path:{TORN} }}
.pin {{ position:absolute; font-family:'IBM Plex Mono',monospace; font-weight:700; font-size:34px; background:{INK}; color:{WH}; padding:6px 14px }}
.cred {{ font-family:'IBM Plex Mono',monospace; font-size:28px; color:rgba(27,26,23,.75) }}
.save {{ font-family:'League Gothic'; font-size:96px; line-height:1; text-align:center; background:{Y}; padding:24px 20px 10px; clip-path:{TORN}; box-shadow:0 10px 24px rgba(0,0,0,.3) }}
.num {{ right:60px; bottom:52px; font-family:'IBM Plex Mono',monospace; font-weight:700; font-size:30px }}
.brand {{ left:70px; bottom:52px; font-family:'League Gothic'; font-size:40px; letter-spacing:.04em }}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="8" data-width="{W}" data-height="{H}">
{chr(10).join(S)}
</div>
<script>window.__timelines["main"] = gsap.timeline({{ paused: true }}); window.__timelines["main"].to({{}}, {{ duration: 8 }}, 0);</script>
</body></html>"""
open("index.html", "w").write(html); print("ok")
