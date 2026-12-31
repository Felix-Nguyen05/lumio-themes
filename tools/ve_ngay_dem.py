"""Ảnh nền của theme-ngay-dem: cùng một bức tường, nắng xiên qua cửa sổ ban ngày, đèn ấm ban đêm.

    python ve_ngay_dem.py            ghi day.jpg, background.jpg vào themes/theme-ngay-dem
"""
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter
W, H, K = 1280, 720, 2
OUT = Path(__file__).resolve().parents[1] / "themes" / "theme-ngay-dem"
def rgb(m): m = m.lstrip("#")[-6:]; return tuple(int(m[i:i+2], 16) for i in (0, 2, 4))
def dai(goc, a, b):
    im = Image.linear_gradient("L").resize((W*K, H*K))
    if goc: im = Image.linear_gradient("L").rotate(goc, expand=False).resize((W*K, H*K))
    return Image.composite(Image.new("RGB", im.size, rgb(b)), Image.new("RGB", im.size, rgb(a)), im)
def o_cua(xien, mo):
    """Mat na: hai canh cua, moi canh hai o kinh, nghieng theo nang."""
    m = Image.new("L", (W*K, H*K), 0); d = ImageDraw.Draw(m)
    for cx in (620, 905):
        for cy, cao in ((-60, 250), (212, 420)):
            p = [(cx, cy), (cx + 262, cy), (cx + 262, cy + cao), (cx, cy + cao)]
            d.polygon([((x + (y * xien)) * K, (y + (x - 620) * .10) * K) for x, y in p], fill=255)
    return m.filter(ImageFilter.GaussianBlur(mo * K))
def ngay():
    im = dai(0, "#E6E9EC", "#D9DEE3")
    m = o_cua(.42, 8)
    im = Image.composite(Image.new("RGB", im.size, rgb("#FFF6E6")), im, m.point(lambda v: int(v * .9)))
    # bong la mem cat ngang vet nang
    import random; r = random.Random(5); la = Image.new("L", im.size, 0); d = ImageDraw.Draw(la)
    for i in range(46):
        x, y = r.gauss(1130, 90), r.gauss(150, 110); a, b = r.uniform(34, 66), r.uniform(9, 17)
        e = Image.new("L", (int(a*4), int(a*4)), 0); ImageDraw.Draw(e).ellipse([a, 2*a - b, 3*a, 2*a + b], fill=255); e = e.rotate(r.uniform(20, 75), resample=Image.BICUBIC)
        la.paste(255, (int((x)*K), int(y*K)), e)
    la = ImageChops.multiply(la.filter(ImageFilter.GaussianBlur(7*K)), m)
    return Image.composite(Image.new("RGB", im.size, rgb("#D9DCDD")), im, la.point(lambda v: int(v * .75)))
def dem():
    im = dai(0, "#1B1613", "#0F0D0B")
    q = Image.radial_gradient("L").resize((1500*K, 1150*K)).point(lambda v: 255 - min(255, int(v * 1.42)))
    m = Image.new("L", im.size, 0); m.paste(q, (int((1010 - 750)*K), int((40 - 575)*K)))
    im = Image.composite(Image.new("RGB", im.size, rgb("#6B3F16")), im, m.point(lambda v: int(v * .62)))
    c = o_cua(.42, 9)  # vet cua so con lai rat mo, anh trang ngoai vuon
    return Image.composite(Image.new("RGB", im.size, rgb("#3A3630")), im, c.point(lambda v: int(v * .16)))
def rac(im):
    """Rac nhe mot muc: het vet ngang o dai chuyen mau."""
    import random; r = random.Random(3); n = Image.new("L", (W, H)); n.putdata([r.randint(0, 3) for _ in range(W*H)])
    return ImageChops.subtract(ImageChops.add(im, Image.merge("RGB", (n, n, n))), Image.new("RGB", im.size, (2, 2, 2)))
for ten, ve in (("day.jpg", ngay), ("background.jpg", dem)):
    rac(ve().resize((W, H), Image.LANCZOS)).save(OUT / ten, quality=93, subsampling=0, optimize=True)
