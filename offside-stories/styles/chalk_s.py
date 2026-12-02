import sys; sys.path.insert(0,'/home/user/portfolio/.claude/skills/claude-drawing/lib')
import numpy as np
from chalk import Chalkboard, WHITE, YELLOW, PINK, BLUE, RED
cb=Chalkboard(1080,1920,seed=5); cb.slate()
cb.swipe([(60,700),(500,660),(1020,720)],160,0.5,haze=0.05); cb.swipe([(60,1300),(1020,1260)],150,0.45,haze=0.05)
cb.dust(); cb.frame()
cb.text('CHELSEA',540,250,150,BLUE,anchor='ms'); cb.text('v',540,340,70,WHITE,anchor='ms'); cb.text('LIVERPOOL',540,480,140,RED,anchor='ms')
cb.underline(170,910,510,YELLOW,width=6,double=True)
x0,y0,x1,y1=250,640,830,1380
cb.box(x0,y0,x1,y1,WHITE,width=5); cb.line(x0,(y0+y1)/2,x1,(y0+y1)/2,WHITE,width=4.4); cb.circle(540,(y0+y1)/2,84,WHITE,width=4.4)
for yy,d in ((y0,1),(y1,-1)):
    cb.stroke([(390,yy),(390,yy+d*130),(690,yy+d*130),(690,yy)],WHITE,width=4.4,smooth=False)
    cb.stroke([(470,yy),(470,yy+d*48),(610,yy+d*48),(610,yy)],WHITE,width=4,smooth=False)
cb.text('EMPTY',540,890,120,YELLOW,anchor='ms',rot=6); cb.text('STADIUM',540,1150,110,YELLOW,anchor='ms',rot=6)
cb.loop(540,1010,330,250,YELLOW,width=5,rot=-6)
cb.text('1892',150,1500,84,PINK); cb.arrow([(330,1470),(420,1440),(470,1390)],PINK,width=4.4)
cb.text('1905',760,1500,84,PINK); cb.arrow([(750,1470),(670,1440),(620,1390)],PINK,width=4.4)
cb.text('same reason.',540,1650,74,WHITE,anchor='ms')
TY=cb.tray_y; cb.chalk_stick(260,TY,90,WHITE,rot=-1); cb.chalk_stick(360,TY,60,YELLOW,rot=2,worn='left'); cb.eraser(820,TY+2)
cb.save('chalk.png')
