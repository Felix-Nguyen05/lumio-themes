import sys
from PIL import Image, ImageDraw
fs=sys.argv[2:]; W=480; H=270; c=3
im=Image.new("RGB",(W*c,(H+16)*-(-len(fs)//c)),(60,60,60)); d=ImageDraw.Draw(im)
for i,f in enumerate(fs):
    a=Image.open(f); a=a.convert("RGBA"); a.thumbnail((W,H)); x,y=i%c*W,i//c*(H+16)
    im.paste(a,(x,y+16),a); d.text((x+4,y+2),f.split('/')[-1],fill="white")
im.save(sys.argv[1])
