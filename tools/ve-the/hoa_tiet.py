"""Họa tiết ở góc hay khắp mặt thẻ. Ô vẽ 100 x 100 quanh 0, 0: ở góc thì cạnh ô trùng cạnh thẻ, khắp mặt thì ô này nối ô kia."""
from math import cos, pi, sin
from random import Random

from do_vat import cung, n, tron


def ho(at, size, c, a, *lop):
    """lop: (d, w) hoặc (d, w, a)."""
    return dict(at=at, size=size, c=c, a=a, layers=[dict(zip(("d", "w", "a"), one)) for one in lop])


def hoa(x, y, r, so=5, lech=-90, sau=.62):
    """Bông hoa nhìn thẳng, cánh tròn; sau: kẽ giữa hai cánh sâu tới đâu."""
    p = lambda k, goc: f"{n(x + k * cos(goc))} {n(y + k * sin(goc))}"
    out, buoc, dau = "", 2 * pi / so, lech * pi / 180
    for i in range(so):
        g = dau + i * buoc
        out += ("" if i else "M" + p(r * sau * .72, g - buoc / 2)) + "C" + " ".join((p(r * 1.02, g - buoc * .56), p(r * 1.22, g - buoc * .2), p(r * .98, g))) \
            + "C" + " ".join((p(r * 1.22, g + buoc * .2), p(r * 1.02, g + buoc * .56), p(r * sau * .72, g + buoc / 2)))
    return out + "Z"


def nhuy(x, y, r, so=5, lech=-54):
    """Nhụy: các sợi ngắn quanh tâm."""
    return "".join(f"M{n(x + r * .3 * cos(g))} {n(y + r * .3 * sin(g))}L{n(x + r * cos(g))} {n(y + r * sin(g))}" for g in (lech * pi / 180 + 2 * pi / so * i for i in range(so)))


def hoa_nghieng(x, y, r, goc):
    """Nụ hoa: ba cánh khép."""
    g = goc * pi / 180
    p = lambda doc, ngang: f"{n(x + doc * cos(g) - ngang * sin(g))} {n(y + doc * sin(g) + ngang * cos(g))}"
    return (f"M{p(0, 0)}C{p(r * .2, -r * .8)} {p(r * 1.1, -r * .8)} {p(r * 1.5, 0)}C{p(r * 1.1, r * .8)} {p(r * .2, r * .8)} {p(0, 0)}Z")


def canh_mai():
    """Nhành mai ở góc dưới bên phải: cành, rồi hoa."""
    canh = "M52 26C34 27 22 20 8 24C-4 28 -14 38 -34 36M22 23C16 12 10 6 -2 4M-4 28C-10 22 -16 20 -24 21M38 25C34 10 36 0 30 -12M30 2C26 -4 22 -6 16 -8"
    bong = [(30, -16, 11), (-4, 2, 9), (14, 26, 12), (-36, 36, 8)]
    nu = [(16, -8, 5, 200), (-24, 21, 5, 190), (41, 6, 5, -40), (-16, 42, 4, 120)]
    return canh, "".join(hoa(x, y, r, lech=-90 + 20 * i) for i, (x, y, r) in enumerate(bong)) + "".join(hoa_nghieng(*one) for one in nu), \
        "".join(nhuy(x, y, r * .45, lech=-54 + 20 * i) for i, (x, y, r) in enumerate(bong))


def may_den():
    """Vân mây cuộn và đèn ông sao, góc dưới bên phải."""
    may = "".join(("M-46 44H50", "M-30 44C-42 44 -42 28 -30 28C-20 28 -20 39 -28 39C-32 39 -33 34 -29 34", "M-22 30C-20 14 0 12 4 26",
                   "M4 44C-8 44 -8 24 6 24C18 24 18 38 8 38C3 38 2 31 7 31", "M16 28C20 10 44 12 44 30", "M36 44C26 44 26 30 37 30C47 30 46 41 39 41"))
    cx, cy, r = 22, -14, 22
    dinh = [(cx + r * k * cos(-pi / 2 + pi / 5 * i), cy + r * k * sin(-pi / 2 + pi / 5 * i)) for i in range(10) for k in ((1, .42)[i % 2],)]
    sao = "M" + "L".join(f"{n(x)} {n(y)}" for x, y in dinh) + "Z"
    gan = "".join(f"M{cx} {cy}L{n(x)} {n(y)}" for x, y in dinh[::2]) + f"M{cx} -50V{cy - r}M{cx} {cy + r * .45 + 0:g}V{cy + r + 10}M{cx - 4} {cy + r + 4}V{cy + r + 14}M{cx + 4} {cy + r + 4}V{cy + r + 14}"
    return may, sao, gan, tron(cx, cy, r + 2)


def canh_thong():
    """Cành thông ở góc trên bên phải và dưới bên phải: thân, lá kim; quả riêng."""
    than, la = "M52 38C30 36 10 40 -16 30M52 8C36 14 22 14 4 6", ""
    for (x0, y0), (x1, y1), so in (((50, 38), (-16, 30), 13), ((50, 8), (4, 6), 9)):
        for i in range(so):
            t = i / (so - 1)
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + 5 * sin(pi * t) * (.3 if y0 > 20 else 1.4)
            d = 15 - 5 * t
            la += f"M{n(x)} {n(y)}L{n(x - d * .8)} {n(y - d * .75)}M{n(x)} {n(y)}L{n(x - d * .75)} {n(y + d * .7)}"
    qua = tron(20, 25, 5) + tron(32, 20, 5) + tron(28, 31, 4.4)
    return than, la, qua


def bong_tuyet(x, y, r):
    out = ""
    for i in range(6):
        g = pi / 3 * i + pi / 6
        ex, ey = x + r * cos(g), y + r * sin(g)
        out += f"M{n(x)} {n(y)}L{n(ex)} {n(ey)}"
        for h in (-1, 1):
            out += f"M{n(x + r * .58 * cos(g))} {n(y + r * .58 * sin(g))}L{n(x + r * .58 * cos(g) + r * .3 * cos(g + h * pi / 3))} {n(y + r * .58 * sin(g) + r * .3 * sin(g + h * pi / 3))}"
    return out


def phao_hoa(x, y, r, so, tu=.35):
    tia, cham = "", ""
    for i in range(so):
        g = 2 * pi / so * i
        dai = r * (1 if i % 2 else .76)
        tia += f"M{n(x + r * tu * cos(g))} {n(y + r * tu * sin(g))}L{n(x + dai * .86 * cos(g))} {n(y + dai * .86 * sin(g))}"
        cham += tron(x + dai * cos(g), y + dai * sin(g), r * .035)
    return tia, cham


def gach():
    """Một viên gạch bông: hoa tám cánh ở giữa, một phần tư vòng tròn ở mỗi góc."""
    goc = "".join(cung(x, y, r, t, t + 90) for r in (24, 34) for x, y, t in ((-50, -50, 0), (50, -50, 90), (50, 50, 180), (-50, 50, 270)))
    return hoa(0, 0, 25, 8, 0, .5), hoa(0, 0, 13, 8, 22.5, .5), goc


def tuyet_roi(so=9, hat=3):
    r = Random(hat)
    return "".join(tron(r.uniform(-46, 46), r.uniform(-46, 46), r.choice((1, 1.5, 2.2))) for _ in range(so))
