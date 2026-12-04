"""YouTube thumbnail project (1920x1080 -> export a still). Run from the work dir."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
class T: pass
A = T(); A.B = {"thumb": (0.0, 2.0)}; A.order = ["thumb"]; A.TOTAL = 2.0; A.sfx = []; A.scenes = {}
A.add = lambda cid, css, body, js, bg="paper": A.scenes.__setitem__(cid, (css, body, js, bg))
A.add("thumb", f"""
    #th-a{{left:90px;top:90px;font-size:200px;color:rgba(245,245,240,.6)}}
    #th-ar{{left:560px;top:60px;font-size:200px;color:{Y};font-family:Inter;font-weight:900;line-height:1}}
    #th-b{{left:90px;top:300px;font-size:420px;color:{Y}}}
    #th-c{{left:0;top:760px;width:1920px;height:320px;background:{R};padding:40px 90px}}
    #th-c .lg{{font-size:250px;color:{WH}}}
    #th-st{{left:1130px;top:330px;font-size:150px;color:{R};border-color:{R};mix-blend-mode:normal;background:rgba(10,10,10,.7);transform:rotate(-9deg)}}
""", f"""
    <div class="dark"></div>
    <div id="th-a" class="a lg">£304M</div><div id="th-ar" class="a">→</div>
    <div id="th-b" class="a lg">£6.7BN</div>
    <div id="th-st" class="stamp">–£948M lost</div>
    <div id="th-c" class="a"><div class="lg">Breaking football?</div></div>
""", "", bg="dark")
write_project(A, "thumb")
