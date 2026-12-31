"""xem_truoc.py <nguồn>: thumb.jpg và preview-1.jpg của gói scene, intro từ hình ở hinh/."""
import sys, io
from pathlib import Path
from PIL import Image
def vua(im, co, kb, ra):
    im = im.resize(co, Image.LANCZOS)
    for q in range(90, 30, -3):
        b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True, subsampling=0)
        if b.tell() <= kb * 1024: break
    ra.write_bytes(b.getvalue())
for loai in ('scene', 'intro'):
    for d in sorted((Path(sys.argv[1]) / f'{loai}s').iterdir()):
        im = Image.open(f'hinh/{d.name}.png').convert('RGB')
        vua(im, (320, 180), 25, d / 'thumb.jpg'); vua(im, (960, 540), 100, d / 'preview-1.jpg')
