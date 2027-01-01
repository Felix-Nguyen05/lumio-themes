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


def cho(net, x, y, goc=0, k=1, lat=1):
    """Đặt một hình vẽ quanh 0, 0 vào chỗ khác: phóng k, lật dọc, quay goc độ, rồi dời. net: [(lệnh, x, y, ...)]."""
    c, s = cos(goc * pi / 180) * k, sin(goc * pi / 180) * k
    out = ""
    for lenh, *so in net:
        out += lenh + " ".join(f"{n(x + u * c - v * lat * s)} {n(y + u * s + v * lat * c)}" for u, v in zip(so[::2], so[1::2]))
    return out


# Chim lạc bay về bên phải: mỏ dài, mào, hai cánh, đuôi xòe.
CHIM_LAC = [("M", 11, .4), ("L", 5, -1.3), ("L", .6, -4.4), ("L", 2, -1.5), ("L", -.6, -1.6), ("L", -5.6, -7.6), ("L", -4.2, -1.5), ("L", -11.5, -2.8), ("L", -9.8, 0), ("L", -11.5, 2.4),
            ("L", -4.2, 1.4), ("L", -6, 7), ("L", -.2, 1.5), ("L", 4.6, 1.2), ("Z",)]


def trong_dong():
    """Một phần tư mặt trống đồng, tâm ở góc dưới bên phải: vành và tia, vành răng cưa, rồi chim lạc bay ngược chiều kim đồng hồ."""
    o = lambda r, g: (50 + r * cos(g * pi / 180), 50 + r * sin(g * pi / 180))
    p = lambda r, g: " ".join(n(v) for v in o(r, g))
    vanh = "".join(cung(50, 50, r, 180, 270) for r in (24, 27, 41, 44, 60, 63, 84, 88, 92))
    cham = "".join(tron(*o(52, 185 + 10 * i), 2.6) for i in range(9)) + "".join(tron(*o(52, 185 + 10 * i), .9) for i in range(9))
    tia = "".join(f"M{p(9, 180 + 22.5 * i)}L{p(21, 191.25 + 22.5 * i)}L{p(9, 202.5 + 22.5 * i)}Z" for i in range(4))
    rang = "".join(f"M{p(29, 180 + 9 * i)}L{p(39, 184.5 + 9 * i)}L{p(29, 189 + 9 * i)}Z" for i in range(10))
    chim = "".join(cho(CHIM_LAC, *o(73.5, g), g - 90, .98) for g in (190.5, 213.5, 236.5, 259.5))
    return vanh, cham, tia + rang, chim


def tia_nang(so=9, r=104):
    """Tia nắng quanh góc dưới bên phải, đầu ngoài nhọn, một tia dài rồi một tia ngắn."""
    p = lambda k, g: f"{n(50 + k * cos(g * pi / 180))} {n(50 + k * sin(g * pi / 180))}"
    out, buoc = "", 90 / so
    for i in range(so):
        g = 180 + buoc * (i + .5)
        out += f"M{p(40, g - buoc * .36)}L{p(r * (.74 if i % 2 else 1), g)}L{p(40, g + buoc * .36)}Z"
    return out


def canh_sen(x, y, dai, rong, goc):
    """Một cánh sen nhọn, gốc ở x, y, chỉ về góc goc."""
    return cho([("M", 0, 0), ("C", dai * .22, -rong * 1.15, dai * .7, -rong * .95, dai, 0), ("C", dai * .7, rong * .95, dai * .22, rong * 1.15, 0, 0), ("Z",)], x, y, goc)


def hoa_sen(x, y, k):
    """Bông sen nhìn ngang: cánh sau, rồi cánh trước."""
    sau = "".join(canh_sen(x, y, k * d, k * .2, g) for g, d in ((-164, .98), (-16, .98), (-140, 1.04), (-40, 1.04), (-113, 1.08), (-67, 1.08)))
    truoc = "".join(canh_sen(x, y, k * d, k * .21, g) for g, d in ((-152, .8), (-28, .8), (-126, .86), (-54, .86), (-90, .92)))
    return sau, truoc


def mau_don(x, y, r, lech=0):
    """Mẫu đơn giấy: các lớp cánh lồng nhau, lớp trong xoay nửa cánh; trả về từng lớp, ngoài vào trong."""
    return [hoa(x, y, r * k, so, lech + i * 19, .84) for i, (k, so) in enumerate(((1, 8), (.77, 7), (.55, 6), (.34, 5)))]


def la(x, y, dai, goc, rong=.3):
    """Một chiếc lá nhọn và gân giữa."""
    return cho([("M", 0, 0), ("C", dai * .25, -dai * rong, dai * .65, -dai * rong * .9, dai, 0), ("C", dai * .65, dai * rong * .9, dai * .25, dai * rong, 0, 0), ("Z",)], x, y, goc), \
        cho([("M", dai * .08, 0), ("L", dai * .86, 0)], x, y, goc)


def bong_bay(x, y, r, goc=0):
    """Bóng bay: quả bóng, nút buộc, dây và vệt sáng."""
    bong = cho([("M", 0, r * 1.18), ("C", -r * .62, r * .98, -r, r * .5, -r, -r * .08), ("C", -r, -r * .72, -r * .56, -r * 1.1, 0, -r * 1.1), ("C", r * .56, -r * 1.1, r, -r * .72, r, -r * .08),
                ("C", r, r * .5, r * .62, r * .98, 0, r * 1.18), ("Z",), ("M", 0, r * 1.14), ("L", -r * .16, r * 1.36), ("L", r * .16, r * 1.36), ("Z",)], x, y, goc)
    sang = cho([("M", -r * .56, -r * .3), ("C", -r * .5, -r * .62, -r * .34, -r * .78, -r * .12, -r * .84)], x, y, goc)
    return bong, sang


def day_co(dau, cuoi, vong, so, k):
    """Dây cờ võng từ dau tới cuoi: dây, rồi cờ lẻ, cờ chẵn."""
    (x0, y0), (x1, y1) = dau, cuoi
    giua = (x0 + x1) / 2, (y0 + y1) / 2 + vong * 2
    o = lambda t: tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for a, b, c in zip(dau, giua, cuoi))
    day = "M" + "L".join(f"{n(x)} {n(y)}" for x, y in (o(i / 14) for i in range(15)))
    co = ["", ""]
    for i in range(so):
        a, b = o((i + .14) / so), o((i + .86) / so)
        dx, dy = b[0] - a[0], b[1] - a[1]
        dinh = (a[0] + b[0]) / 2 - dy * .25, (a[1] + b[1]) / 2 + k + dx * .1
        co[i % 2] += f"M{n(a[0])} {n(a[1])}L{n(b[0])} {n(b[1])}L{n(dinh[0])} {n(dinh[1])}Z"
    return (day, *co)


def trai_tim(x, y, r, goc=0):
    """Trái tim, tâm x, y."""
    return cho([("M", 0, r * .92), ("C", -r * .22, r * .62, -r, r * .2, -r, -r * .32), ("C", -r, -r * .74, -r * .7, -r * .92, -r * .48, -r * .92), ("C", -r * .24, -r * .92, -r * .06, -r * .76, 0, -r * .54),
                ("C", r * .06, -r * .76, r * .24, -r * .92, r * .48, -r * .92), ("C", r * .7, -r * .92, r, -r * .74, r, -r * .32), ("C", r, r * .2, r * .22, r * .62, 0, r * .92), ("Z",)], x, y, goc)


def chong_chong(x, y, r, goc=0):
    """Chong chóng bốn cánh gập: cánh lẻ, cánh chẵn, nếp gập."""
    canh, nep = ["", ""], ""
    for i in range(4):
        g = goc + 90 * i
        canh[i % 2] += cho([("M", 0, 0), ("L", r, -r * .08), ("C", r * .98, r * .3, r * .8, r * .62, r * .5, r * .74), ("Z",)], x, y, g)
        nep += cho([("M", r * .5, r * .74), ("C", r * .46, r * .44, r * .3, r * .14, 0, 0)], x, y, g)
    return (*canh, nep)


def dieu_giay(x, y, r, goc=0):
    """Diều thoi: thân, khung và đuôi, nơ trên đuôi."""
    than = cho([("M", 0, -r), ("L", r * .72, -r * .2), ("L", 0, r * 1.1), ("L", -r * .72, -r * .2), ("Z",)], x, y, goc)
    day = cho([("M", 0, -r), ("L", 0, r * 1.1), ("M", -r * .72, -r * .2), ("L", r * .72, -r * .2), ("M", 0, r * 1.1), ("C", r * .5, r * 1.6, -r * .5, r * 2, 0, r * 2.5), ("C", r * .3, r * 2.8, r * .1, r * 3, -r * .1, r * 3.2)], x, y, goc)
    no = "".join(cho([("M", cx * r, cy * r), ("L", (cx - .24) * r, (cy - .15) * r), ("L", (cx - .24) * r, (cy + .15) * r), ("L", (cx + .24) * r, (cy - .15) * r), ("L", (cx + .24) * r, (cy + .15) * r), ("Z",)], x, y, goc)
                 for cx, cy in ((.12, 1.5), (-.1, 1.95), (.02, 2.5), (.16, 2.9)))
    return than, day, no


def gon_nuoc(hang):
    """Gợn nước: mỗi hàng (x, y, dài) là một nét lượn."""
    return "".join(f"M{n(x)} {n(y)}C{n(x + d * .25)} {n(y - 3.4)} {n(x + d * .3)} {n(y - 3.4)} {n(x + d * .5)} {n(y)}C{n(x + d * .7)} {n(y + 3.4)} {n(x + d * .75)} {n(y + 3.4)} {n(x + d)} {n(y)}" for x, y, d in hang)


def bi_ngo(x, y, r):
    """Bí ngô khoét mặt cười: thân, múi, cuống, mắt mũi miệng."""
    than = cho([("M", 0, -r * .7), ("C", r * .5, -r * .98, r * 1.16, -r * .66, r * 1.12, r * .04), ("C", r * 1.1, r * .68, r * .6, r * .86, 0, r * .76), ("C", -r * .6, r * .86, -r * 1.1, r * .68, -r * 1.12, r * .04),
                ("C", -r * 1.16, -r * .66, -r * .5, -r * .98, 0, -r * .7), ("Z",)], x, y)
    mui = cho([("M", -r * .34, -r * .78), ("C", -r * .7, -r * .4, -r * .7, r * .5, -r * .34, r * .8), ("M", r * .34, -r * .78), ("C", r * .7, -r * .4, r * .7, r * .5, r * .34, r * .8)], x, y)
    cuong = cho([("M", -r * .1, -r * .7), ("C", -r * .08, -r * .94, 0, -r * 1.06, r * .18, -r * 1.16), ("L", r * .3, -r * 1.02), ("C", r * .16, -r * .94, r * .12, -r * .84, r * .12, -r * .7), ("Z",)], x, y)
    mat = "".join(cho([("M", s * r * .18, -r * .14), ("L", s * r * .58, -r * .14), ("L", s * r * .38, -r * .46), ("Z",)], x, y) for s in (-1, 1)) \
        + cho([("M", -r * .64, r * .14), ("L", -r * .4, r * .22), ("L", -r * .3, r * .36), ("L", -r * .18, r * .25), ("L", r * .18, r * .25), ("L", r * .3, r * .36), ("L", r * .4, r * .22), ("L", r * .64, r * .14),
               ("C", r * .46, r * .58, r * .2, r * .64, 0, r * .64), ("C", -r * .2, r * .64, -r * .46, r * .58, -r * .64, r * .14), ("Z",)], x, y)
    return than, mui, cuong, mat


def con_doi(x, y, r, goc=0):
    nua = [(0, -.3), (.12, -.52), (.2, -.28)], [(.44, -.5), (.8, -.46), (1.1, -.06)], [(.86, -.12), (.74, .0), (.7, .16)], [(.56, .02), (.42, .04), (.34, .2)], [(.24, .1), (.1, .16), (0, .38)]
    p = [("M", 0, -.3)] + [("C", *(v for o in ba for v in o)) for ba in nua]
    trai = []
    for i, ba in enumerate(reversed(nua)):
        dau = nua[3 - i][2] if i < 4 else (0, -.3)
        trai.append(("C", -ba[1][0], ba[1][1], -ba[0][0], ba[0][1], -dau[0], dau[1]))
    return cho(p + trai + [("Z",)], x, y, goc, r)


def mang_nhen(so=4, vong=4, r=92):
    """Mạng nhện ở góc trên bên phải."""
    o = lambda k, g: (50 + k * cos(g * pi / 180), -50 + k * sin(g * pi / 180))
    goc = [90 + 90 * i / so for i in range(so + 1)]
    out = "".join(f"M50 -50L{n(o(r, g)[0])} {n(o(r, g)[1])}" for g in goc[1:-1])
    for v in range(1, vong + 1):
        k = r * (.16 + .2 * v)
        for a, b in zip(goc, goc[1:]):
            (x0, y0), (x1, y1), (xm, ym) = o(k, a), o(k, b), o(k * .8, (a + b) / 2)
            out += f"M{n(x0)} {n(y0)}C{n((x0 + 2 * xm) / 3)} {n((y0 + 2 * ym) / 3)} {n((x1 + 2 * xm) / 3)} {n((y1 + 2 * ym) / 3)} {n(x1)} {n(y1)}"
    return out


def sach_mo(x, y, k):
    """Sách mở: bìa, trang giấy, dòng chữ."""
    bia = cho([("M", 0, .34), ("C", -.3, .14, -.8, .14, -1.1, .3), ("L", -1.1, -.34), ("L", -1, -.34), ("M", 0, .34), ("C", .3, .14, .8, .14, 1.1, .3), ("L", 1.1, -.34), ("L", 1, -.34)], x, y, 0, k)
    trang = "".join(cho([("M", 0, .24), ("C", s * .28, .02, s * .7, .0, s, .14), ("L", s, -.5), ("C", s * .7, -.64, s * .28, -.62, 0, -.4), ("Z",)], x, y, 0, k) for s in (-1, 1))
    dong = "".join(cho([("M", s * .16, -.3 + .15 * i), ("C", s * .36, -.44 + .15 * i, s * (.6 if i < 2 else .46), -.45 + .15 * i, s * (.84 if i < 2 else .62), -(.36 if i < 2 else .44) + .15 * i)], x, y, 0, k) for s in (-1, 1) for i in range(3))
    return bia, trang, dong


def hac_giay(x, y, k, goc=0, lat=1):
    """Hạc giấy gấp: mặt sáng, mặt tối, nếp gấp."""
    d = lambda *ds: [("M", ds[0][0] * lat, ds[0][1])] + [("L", a * lat, b) for a, b in ds[1:]] + [("Z",)]
    dau, mo, gay, a, b, bung, duoi, ct, cp, lung = (1.18, -.64), (1.46, -.48), (.98, -.48), (.42, .02), (-.42, .02), (0, .4), (-1.16, -.7), (.5, -1.12), (-.46, -1.18), (0, -.14)
    f = lambda *ds: cho(d(*ds), x, y, goc, k)
    return f(ct, a, lung) + f(dau, a, (.24, .2)) + f(dau, mo, gay) + f(duoi, b, (-.24, .2)), f(cp, lung, b) + f(a, b, bung), f(ct, a, lung) + f(cp, lung, b) + f(a, b, bung) + f(dau, a, (.24, .2)) + f(duoi, b, (-.24, .2))
