"""Hand-masked die-cut portrait badge: subject pops out of the top of a club-colour circle.
usage: python badge2.py src.jpg x0 y0 x1 y1 scale poly.json '#hex' out.png   (poly in scaled-crop coords)"""
import sys, json
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
src,x0,y0,x1,y1,sc,poly,col,out=sys.argv[1:10]; x0,y0,x1,y1,sc=map(int,(x0,y0,x1,y1,sc))
im=Image.open(src).convert('RGB').crop((x0,y0,x1,y1)); W,H=(x1-x0)*sc,(y1-y0)*sc
im=im.resize((W,H),Image.LANCZOS)
im=ImageEnhance.Contrast(im).enhance(1.15); im=ImageEnhance.Color(im).enhance(1.08)
im=im.filter(ImageFilter.UnsharpMask(4,120,2))
P=[tuple(p) for p in json.load(open(poly))]
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(P,fill=255); m=m.filter(ImageFilter.GaussianBlur(1.5))
subj=im.convert('RGBA'); subj.putalpha(m)
# die-cut white border
o=m.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1))
sticker=Image.new('RGBA',(W,H),(255,255,255,0)); sticker.putalpha(o)
sh=Image.new('RGBA',(W,H),(0,0,0,0)); sh.putalpha(o.point(lambda v:int(v*.35)))
fig=Image.new('RGBA',(W,H),(0,0,0,0)); fig.alpha_composite(sh,(0,0)); fig.alpha_composite(sticker); fig.alpha_composite(subj)
S=760; C=640; cx=S//2; cy=S-C//2-10   # canvas S, circle C at bottom
canvas=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(canvas)
d.ellipse((cx-C//2,cy-C//2,cx+C//2,cy+C//2),fill=(251,248,241,255))
r=C//2-36; disc=Image.new('RGBA',(S,S),(0,0,0,0)); dd=ImageDraw.Draw(disc)
dd.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col)
for y in range(cy-r,cy+r,14):
    for x in range(cx-r,cx+r,14):
        if (x-cx)**2+(y-cy)**2<(r-6)**2: dd.ellipse((x+4,y+4,x+8,y+8),fill=(255,255,255,45))
canvas.alpha_composite(disc)
# place figure: fit width to ~0.95*C, bottom clipped by the disc circle, top free
k=(C*0.95)/W; f=fig.resize((int(W*k),int(H*k)),Image.LANCZOS)
fx=cx-f.width//2+int(sys.argv[10]) if len(sys.argv)>10 else cx-f.width//2; fy=S-f.height
clip=Image.new('L',(S,S),0); cd=ImageDraw.Draw(clip)
cd.ellipse((cx-r,cy-r,cx+r,cy+r),fill=255); cd.rectangle((0,0,S,cy),fill=255)
layer=Image.new('RGBA',(S,S),(0,0,0,0)); layer.alpha_composite(f,(fx,fy))
a=layer.getchannel('A'); from PIL import ImageChops; layer.putalpha(ImageChops.multiply(a,clip))
canvas.alpha_composite(layer)
ImageDraw.Draw(canvas).arc((cx-r-2,cy-r-2,cx+r+2,cy+r+2),0,180,fill=(30,30,30,255),width=5)
canvas.save(out)
