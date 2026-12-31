"""thumb, preview-1 (nua toi), preview-2 (nua sang) tu hinh app ve: anh_theme.py <thu muc hinh> <trang> <themes>..."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
h, trang = Path(sys.argv[1]), sys.argv[2]
def ghi(im, p, tran):
    for q in range(93, 60, -2):
        im.save(p, quality=q, subsampling=0, optimize=True)
        if p.stat().st_size <= tran: return
for d in map(Path, sys.argv[3:]):
    toi, sang = (Image.open(h / f"{d.name}-vi-{n}{trang}.png").convert("RGB") for n in ("", "ngay-"))
    for i, im in ((1, toi), (2, sang)): ghi(im.resize((960, 540), Image.LANCZOS), d / f"preview-{i}.jpg", 98 << 10)
    m = Image.new("L", (1280, 720)); ImageDraw.Draw(m).polygon([(760, 0), (1280, 0), (1280, 720), (520, 720)], fill=255)
    ghi(Image.composite(toi, sang, m).resize((320, 180), Image.LANCZOS), d / "thumb.jpg", 24 << 10)
