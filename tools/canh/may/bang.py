"""bang.py ra.jpg <cột> tên=tệp…: bảng hình có tên."""
import sys; from PIL import Image, ImageDraw, ImageFont
c=int(sys.argv[2]); it=[x.split('=',1) for x in sys.argv[3:]]; W,H,g=640,360,24
F=ImageFont.truetype(__import__('os').environ['LUMIO_PANEL']+'/app/LumioPanel/assets/lumio-regular.ttf',24)
r=-(-len(it)//c); im=Image.new('RGB',(c*W+(c+1)*g,r*(H+48)+g*2),(16,17,20)); d=ImageDraw.Draw(im)
for i,(t,f) in enumerate(it):
    x,y=g+i%c*(W+g),g+i//c*(H+48); im.paste(Image.open(f).convert('RGB').resize((W,H),Image.LANCZOS),(x,y)); d.text((x+2,y+H+8),t.replace('_',' '),font=F,fill=(225,225,225))
im.save(sys.argv[1],quality=90)
