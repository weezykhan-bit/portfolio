"""Round die-cut portrait badge, background removed and replaced by a club colour.
usage: python badge.py src.jpg x0 y0 size '#hex' out.png"""
import sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
from rembg import remove, new_session
src,x0,y0,sz,col,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5],sys.argv[6]
im=Image.open(src).convert('RGB').crop((x0,y0,x0+sz,y0+sz)).resize((560,560),Image.LANCZOS)
im=ImageEnhance.Contrast(im).enhance(1.2); im=ImageEnhance.Color(im).enhance(1.1)
im=im.filter(ImageFilter.UnsharpMask(3,110,2))
cut=remove(im,session=new_session('isnet-general-use'))
bg=Image.new('RGBA',(560,560),col)
# halftone-ish dots on the colour field
d=ImageDraw.Draw(bg)
for y in range(0,560,14):
    for x in range(0,560,14): d.ellipse((x+4,y+4,x+8,y+8),fill=(255,255,255,40))
bg.alpha_composite(cut)
W=640; b=Image.new('RGBA',(W,W),(0,0,0,0)); dd=ImageDraw.Draw(b)
dd.ellipse((0,0,W-1,W-1),fill=(251,248,241,255))
m=Image.new('L',(560,560),0); ImageDraw.Draw(m).ellipse((0,0,559,559),fill=255)
b.paste(bg,(40,40),m)
dd.ellipse((38,38,601,601),outline=(30,30,30,255),width=4)
b.save(out)
