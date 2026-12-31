"""Ba tranh phong canh da duyet o D-029 (ve_theme.py): giu nguyen net ve, mau tach ra de co nua sang va nua toi."""
import math, random
from PIL import Image, ImageChops, ImageDraw, ImageFilter
W, H, K = 1280, 720, 2


def rgb(m):
    m = m.lstrip("#")[-6:]
    return tuple(int(m[i:i + 2], 16) for i in (0, 2, 4))


def tron(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def doc(moc):
    """Dải dọc theo các mốc (vị trí 0..1, màu)."""
    im = Image.new("RGB", (1, H * K))
    for y in range(H * K):
        t = y / (H * K - 1)
        for (a, ma), (b, mb) in zip(moc, moc[1:]):
            if t <= b:
                im.putpixel((0, y), tron(rgb(ma), rgb(mb), (t - a) / (b - a)))
                break
    return im.resize((W * K, H * K))


def quang(im, x, y, r, mau, do):
    """Quầng sáng mềm cộng vào ảnh."""
    lop = Image.radial_gradient("L").resize((r * 2 * K, r * 2 * K)).point(lambda v: int((255 - min(255, v * 1.42)) * do))
    mat = Image.new("L", im.size, 0)
    mat.paste(lop, ((x - r) * K, (y - r) * K))
    return Image.composite(ImageChops.add(im, Image.new("RGB", im.size, rgb(mau))), im, mat)


def song(y, bien, buoc, pha, r):
    """Đường lượn từ ba sóng, trả các điểm."""
    a = [(bien * r.uniform(.5, 1), buoc * r.uniform(.8, 1.3), pha + r.uniform(0, 6)), (bien * .35, buoc * .42, r.uniform(0, 6)), (bien * .12, buoc * .17, r.uniform(0, 6))]
    return [(x * K, (y + sum(b * math.sin(x / s + p) for b, s, p in a)) * K) for x in range(-4, W + 8, 4)]


def doi_chieu(m):
    """Năm lớp đồi trong nắng cuối ngày."""
    r = random.Random(7)
    im = doc(m["troi"])
    im = quang(im, 930, 430, 420, m["quang"], .9)
    d = ImageDraw.Draw(im)
    d.ellipse([(930 - 58) * K, (418 - 58) * K, (930 + 58) * K, (418 + 58) * K], fill=m["mt"])
    for (y, b, s), mau in zip(((452, 26, 150), (506, 34, 120), (566, 38, 170), (628, 30, 140), (684, 22, 190)), m["doi"]):
        p = song(y, b, s, y, r)
        d.polygon([*p, (W * K, H * K), (0, H * K)], fill=mau)
    return im.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.3))


def vinh_dem(m):
    """Trăng trên vịnh, sóng là các vạch ngang."""
    r = random.Random(11)
    im = doc(m["troi"])
    im = quang(im, 900, 150, 420, m["quang"], .8)
    d = ImageDraw.Draw(im)
    khuyet = Image.new("L", im.size, 0)  # khoét bằng mặt nạ: phần tối là trời thật, không thành đĩa lộ qua thẻ
    dk = ImageDraw.Draw(khuyet)
    dk.ellipse([(900 - 46) * K, (62 - 46) * K, (900 + 46) * K, (62 + 46) * K], fill=255)  # nam giua ten may va nut bat, khong nam duoi chu
    dk.ellipse([(880 - 42) * K, (52 - 42) * K, (880 + 42) * K, (52 + 42) * K], fill=0)
    im.paste(rgb(m["trang"]), mask=khuyet)
    for _ in range(70):
        x, y, z = r.uniform(0, W), r.uniform(20, 340) ** 1, r.choice((1, 1, 1.6))
        if abs(x - 900) > 80 or abs(y - 62) > 80:
            d.ellipse([(x - z) * K, (y - z) * K, (x + z) * K, (y + z) * K], fill=r.choice(m["sao"]))
    d.polygon([*[(x, y) for x, y in song(418, 20, 90, 2, r) if x < 560 * K], (560 * K, 422 * K), (0, 422 * K)], fill=m["bo"])
    for i in range(26):
        y = 432 + i ** 1.42 * 2.9
        for _ in range(3 + i // 3):
            gan = max(0, 1 - i / 34)
            x, dai = r.gauss(900, 70 + i * 13), r.uniform(24, 90) + i * 3
            d.rounded_rectangle([(x - dai) * K, y * K, (x + dai) * K, (y + 1.6 + i * .1) * K], K * 2, fill=tron(rgb(m["nuoc"]), rgb(m["song"]), gan * r.uniform(.25, .8)))
    return im.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.3))


def dong_muc(m):
    """Đường đồng mức: tranh nét, một màu than."""
    im = doc(m["nen"])
    d = ImageDraw.Draw(im)
    dinh = [(1040, 190, 1.0, 300, 210), (560, 640, .85, 340, 190), (170, 120, .55, 240, 200), (1270, 640, .6, 220, 180)]
    n, buoc = 8, 6
    cot, dong = W // buoc + 2, H // buoc + 2

    def cao(x, y):
        return sum(h * math.exp(-(((x - a) / s) ** 2 + ((y - b) / t) ** 2)) for a, b, h, s, t in dinh) + .05 * math.sin(x / 97) * math.cos(y / 71)
    luoi = [[cao(i * buoc, j * buoc) for i in range(cot)] for j in range(dong)]
    for k in range(1, n * 2 + 1):                                        # marching squares, đủ mịn ở bước 6 px
        muc, dam = k / (n * 2), k % 4 == 0
        for j in range(dong - 1):
            for i in range(cot - 1):
                g = [luoi[j][i], luoi[j][i + 1], luoi[j + 1][i + 1], luoi[j + 1][i]]
                o = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                p = []
                for a in range(4):
                    b = (a + 1) % 4
                    if (g[a] > muc) != (g[b] > muc):
                        t = (muc - g[a]) / (g[b] - g[a])
                        p.append(((o[a][0] + (o[b][0] - o[a][0]) * t) * buoc * K, (o[a][1] + (o[b][1] - o[a][1]) * t) * buoc * K))
                for a in range(0, len(p) - 1, 2):
                    d.line([p[a], p[a + 1]], fill=m["dam"] if dam else m["nhat"], width=5 if dam else 3)
    return im.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.3))
