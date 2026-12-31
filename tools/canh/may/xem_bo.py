"""xem_bo.py <nguồn>: ảnh của bốn bộ theo dịp. preview-1: trang chủ chụp trong máy ảo; preview-2: màn chờ; thumb: chéo hai hình."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.argv = [sys.argv[0], sys.argv[1]]
from xem_truoc import vua
for d in sorted((Path(sys.argv[1]) / 'sets').iterdir()):
    t = d.name[4:]; nha, cho = Image.open(f'hinh/may/set-{t}-vi-bang0.png').convert('RGB'), Image.open(f'hinh/scene-{t}.png').convert('RGB')
    vua(nha, (960, 540), 100, d / 'preview-1.jpg'); vua(cho, (960, 540), 100, d / 'preview-2.jpg')
    m = Image.new('L', (1280, 720)); ImageDraw.Draw(m).polygon([(760, 0), (1280, 0), (1280, 720), (520, 720)], fill=255)
    a = nha if t not in ('trung-thu', 'nam-moi') else cho; b = cho if a is nha else nha
    vua(Image.composite(b, a, m), (320, 180), 25, d / 'thumb.jpg')
