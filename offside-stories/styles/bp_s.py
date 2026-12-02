import sys; sys.path.insert(0,'/home/user/portfolio/.claude/skills/claude-drawing/lib')
from blueprint import Blueprint
bp=Blueprint(1080,1920,seed=4)
bp.border(50,50,1030,1870)
bp.text('CHELSEA v LIVERPOOL',540,200,46,'ms'); bp.text('TWO CLUBS BUILT TO FILL A GROUND',540,270,22,'ms')
x0,y0,x1,y1=250,460,830,1320
bp.box(x0,y0,x1,y1,'heavy'); bp.line([(x0,(y0+y1)/2),(x1,(y0+y1)/2)],'medium'); bp.circle(540,(y0+y1)/2,90,'medium'); bp.dot(540,(y0+y1)/2,3)
for yy,d in ((y0,1),(y1,-1)):
    bp.line([(380,yy),(380,yy+d*150),(700,yy+d*150),(700,yy)],'medium'); bp.line([(470,yy),(470,yy+d*55),(610,yy+d*55),(610,yy)],'medium')
bp.box(x0-70,y0-70,x1+70,y1+70,'thick'); bp.hatch([[(x0-70,y0-70),(x1+70,y0-70),(x1+70,y0),(x0-70,y0)],[(x0-70,y1),(x1+70,y1),(x1+70,y1+70),(x0-70,y1+70)]],45,9,'fine')
bp.centerline([(540,y0-110),(540,y1+110)])
bp.dim((x0,y1+120),(x1,y1+120),0,'1 GROUND',size=20); bp.dim((x1+120,y0),(x1+120,y1),0,'0 TEAMS',size=20)
bp.leader([(700,700),(880,620),(960,620)],'ANFIELD 1892',size=18); bp.leader([(380,1080),(200,1160),(120,1160)],'STAMFORD BRIDGE 1905',size=16)
bp.view_title(540,1560,'PLAN: ONE EMPTY STADIUM','NOT TO SCALE',28)
bp.text('OFFSIDE STORIES  ·  DRG No. M-01',540,1780,20,'ms')
bp.red_text('TO LET',420,930,120,rot=8); bp.cloud([(380,780),(720,780),(720,980),(380,980)])
bp.save('blueprint.png')
