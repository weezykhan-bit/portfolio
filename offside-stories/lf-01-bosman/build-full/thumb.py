from common import *
import common
class T: pass
A = T(); A.B = {"thumb": (0.0, 2.0)}; A.order = ["thumb"]; A.TOTAL = 2.0; A.sfx = []; A.scenes = {}
A.add = lambda cid, css, body, js, bg="paper": A.scenes.__setitem__(cid, (css, body, js, bg))
A.add("thumb", f"""
    #th-bg{{inset:0;background:url(assets/img/court.jpg) center/cover;filter:grayscale(1) brightness(.28) contrast(1.2)}}
    #th-g{{inset:0;background:linear-gradient(90deg,rgba(0,0,0,.92) 0%,rgba(0,0,0,.6) 55%,rgba(0,0,0,.2) 100%)}}
    #th-1{{left:90px;top:130px;font-size:190px;color:{WH}}}
    #th-2{{left:84px;top:520px;font-size:260px;color:{Y};line-height:.8}}
    #th-lock{{left:1500px;top:170px;width:330px;height:396px;color:{Y};filter:drop-shadow(0 30px 50px rgba(0,0,0,.7))}}
    #th-st{{left:1440px;top:640px;font-size:110px;color:{R};border-color:{R};mix-blend-mode:normal;background:rgba(10,10,10,.6);transform:rotate(-8deg)}}
""", f"""
    <div id="th-bg" class="a"></div><div id="th-g" class="a"></div>
    <div id="th-1" class="a lg">He freed every<br>footballer.</div>
    <div id="th-2" class="a lg">Then went broke.</div>
    <div id="th-lock" class="a">{LOCK}</div>
    <div id="th-st" class="stamp">Bosman</div>
""", 'tl.set("#th-lock .sh", { y: -46 }, 0);', bg="none")
write_project(A, "thumb")
