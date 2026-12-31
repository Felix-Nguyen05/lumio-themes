"""Dê núi cắt giấy (năm Mùi): thân, sừng cong, râu. Trả hình phẳng, chân chạm y = 0, cao khoảng 100, hướng phải."""
from giay import *


def muot(diem, n=10):
    """Catmull-Rom khép kín."""
    p = np.array(diem, float)
    N = len(p)
    ra = []
    for i in range(N):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % N], p[(i + 2) % N]
        for t in np.linspace(0, 1, n, endpoint=False):
            ra.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return Polygon(ra).buffer(0)


def _thon(diem, r0, r1, n=60):
    """Nét thuôn dọc đường cong."""
    p = np.array(diem, float)
    t = np.linspace(0, len(p) - 1, n)
    i = np.arange(len(p))
    from scipy.interpolate import CubicSpline
    c = CubicSpline(i, p)(t)
    return unary_union([Point(*q).buffer(r0 + (r1 - r0) * k / (n - 1), 16) for k, q in enumerate(c)])


def de():
    # thân và cổ, đầu
    than = muot([(-34, -62), (-20, -66), (0, -64), (14, -68), (24, -80), (30, -94), (37, -103), (45, -104), (52, -97), (61, -89), (62, -84), (55, -82), (47, -84), (42, -80),
                 (39, -70), (36, -58), (31, -47), (24, -40), (8, -36), (-12, -35), (-24, -38), (-35, -44), (-39, -53)])
    chan = [_thon([(27, -46), (31, -28), (30, -14), (33, -1)], 5.6, 1.9), _thon([(17, -42), (14, -27), (17, -13), (15, -1)], 5.2, 1.8),
            _thon([(-29, -48), (-35, -31), (-29, -16), (-33, -1)], 7.6, 1.9), _thon([(-20, -42), (-20, -30), (-15, -15), (-17, -1)], 6, 1.8)]
    mong = [Polygon([(x - 2.2, -4), (x + 2.4, -4), (x + 4.4, 0), (x - 2.8, 0)]).buffer(.5) for x in (33, 15, -33, -17)]
    sung = [_thon([(41, -101), (37, -113), (26, -121), (12, -120), (3, -111), (3, -103)], 4.3, .7), _thon([(45, -102), (44, -116), (34, -127), (19, -129), (7, -122)], 3.6, .6)]
    tai = _thon([(38, -97), (30, -96), (24, -91)], 2.6, .8)
    rau = _thon([(52, -83), (51, -76), (47, -70)], 2.6, .5)
    duoi = _thon([(-36, -58), (-43, -63), (-45, -70)], 3.4, 1.0)
    return unary_union([than, *chan, *mong, *sung, tai, rau, duoi]).buffer(.6).buffer(-.6)


if __name__ == "__main__":
    from PIL import Image, ImageDraw
    g = affinity.translate(affinity.scale(de(), 5, 5, origin=(0, 0)), 330, 690)
    im = Image.new("RGB", (760, 720), "#F6B65C")
    d = ImageDraw.Draw(im)
    for p in _manh(g) if False else ([g] if isinstance(g, Polygon) else g.geoms):
        d.polygon(list(p.exterior.coords), fill="#5a0f16")
    im.save("ra/de.png")
