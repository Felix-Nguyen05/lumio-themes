"""Màn chờ: các dịp lễ còn lại và mười theme đã phát. python them.py <phần,...> <cỡ> <mẫu>"""
from dip_le import *
import dip_le
from do_vat import Mai, long_den, may_cuon, tron_xoay


def nen(tg, manh, troi, troi2, C, r1=150, r2=520, sang=.35):
    moi(MAU, the_gioi=tg, manh=manh)
    khung(0, 0, W, H, K_)
    tam(box(-80, -80, 1360, 800), -2.2, giay(troi, troi2, tam_=C, tu=r1, den=r2, sang=sang))


def sang_deu(C, trai, mau="#FFF2DC", cong=620, loi="#FFE0A0", loi_c=20):
    """Đèn chính từ góc tối của tranh, đèn phụ ngay sau lỗ sáng."""
    s = -1 if trai else 1
    den_dien(C[0] + s * 590, -160, 8, 200, 200, mau, cong, (-s * .5, -.42, -1))
    den_dien(C[0], C[1], -.2, 300, 300, loi, loi_c, (0, 0, -1))


def den_truoc(x, y, cong=90, mau="#FFF1E4"):
    """Đèn dịu chiếu thẳng vào vật ở tiền cảnh."""
    den_dien(x, y, 5.5, 260, 200, mau, cong, (0, 0, -1))


def bong(ten_, w, h, ve, tg="#5a5550", manh=.7, den=("#FFF4E6", 420)):
    """Một món rời, nền trong."""
    moi(MAU, True, tg, manh)
    khung(0, 0, w, h, K_)
    ve()
    den_dien(-260, -260, 7, 200, 200, den[0], den[1], (.42, -.42, -1))
    dung(ten_)


# ---------------------------------------------------------------- hoa giấy nhiều lớp
def hoa_giay(x, y, z, r, m1, m2, hat=0, lop=6, nghieng=(-18, 14), nhuy="#F6C65B"):
    rr = random.Random(hat)
    for i in range(lop):
        q = r * (1 - .78 * i / lop)
        n = (9, 8, 7, 6, 5, 4, 3)[i]
        vl = giay(m1, m2, tam_=(x, y), tu=r * .1, den=r * 1.05, xuyen=.3, nham=.7, van=.3)
        for k in range(n):
            g = 2 * math.pi * (k + .5 * (i % 2)) / n + rr.uniform(-.1, .1)
            P = canh_hoa(g, q * rr.uniform(.94, 1.06), q * (1.02 + .06 * i), cong=.12 + .20 * i, khum=.6 + .12 * i, xe=.03, cuong=.3, hat=hat * 50 + i * 9 + k)
            P[..., 2] += i * r * .055
            luoi(dat(P, x, y, z, (*nghieng, 0)), vl, .010)
    if nhuy:
        cau(x, y, z + r * lop * .055 / 100 + .05, r * .10, giay(nhuy, xuyen=0, van=.6), 10)


def la_dai(x, y, z, dai, rong, goc, m1, m2, cong=.25, hat=0, gan=True):
    P = canh_hoa(math.radians(goc), dai, rong, cong=cong, khum=.9, xe=-.10, cuong=.04, n=18, hat=hat)
    luoi(dat(P, x, y, z), giay(m1, m2, tam_=(x, y), tu=0, den=dai, xuyen=.25, nham=.7, van=.35), .010)


HX, HY = 880, 330
HONG = ["#F4B7BE", "#E08C9C", "#BE5F78", "#8C3A56", "#5C2140", "#38112A"]


def h_nen():
    nen("#5a2a3c", .55, "#FFE9DC", "#F2A9AE", (HX, HY), 60, 420, .40)
    tam(Point(HX, HY - 20).buffer(150, 96), -2.05, giay("#FFF6E4", "#FFD9B8", tam_=(HX, HY - 20), tu=0, den=160, sang=.55))
    hang_lop(HX, HY, HONG, 240, 68, 171)
    for i, (x, y, r, a, b, h) in enumerate([(1120, 560, 120, "#FFF1EC", "#F7A8B4", 1), (930, 610, 104, "#FFD3D2", "#E4708A", 2), (1236, 420, 84, "#FFC2BE", "#D9566F", 3), (770, 668, 78, "#FFF4EA", "#F6B9A6", 4),
                                            (1040, 450, 52, "#FFE4D6", "#F08C8C", 5), (1250, 660, 92, "#F6A1B0", "#B43C62", 6), (640, 712, 56, "#FFCFCB", "#DE6F86", 7)]):
        for k in range(5):
            la_dai(x, y, .42 + .02 * i, r * 1.5, r * .5, 25 + 72 * k + i * 19, "#6F8F5E", "#2F5A48", .1, i * 7 + k)
        hoa_giay(x, y, .55 + .04 * i, r, a, b, h, 6, (rnd(i, -24, 24), rnd(i + 9, -24, 24)))
    den_truoc(1060, 600, 150)
    sang_deu((HX, HY), True, "#FFF0E6", 760, "#FFD2B8", 22)
    dung("hoa-nen")


def rnd(i, a, b):
    return random.Random(i * 7919 + 3).uniform(a, b)


# ---------------------------------------------------------------- Quốc khánh, 30/4
QX, QY = 880, 350
SON = ["#F6A56A", "#E0643F", "#BC3227", "#8C1A1C", "#5C1016", "#340A10"]


def bo_cau(x, y, k, lat=1, goc=0):
    from de import muot
    g = [muot([(-46, 6), (-20, -4), (6, -10), (24, -20), (36, -24), (44, -18), (54, -14), (43, -10), (34, 2), (12, 14), (-14, 14), (-46, 22), (-62, 26), (-56, 14)]),
         muot([(-8, -6), (-22, -34), (-18, -66), (4, -84), (10, -58), (20, -34), (18, -12)]), muot([(2, 4), (-22, -18), (-52, -36), (-78, -34), (-58, -14), (-30, 8), (-6, 14)])]
    return affinity.translate(affinity.rotate(affinity.scale(unary_union(g).buffer(0), lat * k, k, origin=(0, 0)), goc, origin=(0, 0)), x, y)


def q_nen():
    nen("#5a2418", .55, "#FFF0C4", "#F7B267", (QX, QY), 60, 420, .42)
    kim = vang("#F2C15E")
    tia = []
    for k in range(36):                                            # tia nắng xòe quạt sau sao
        a = math.radians(k * 10 + 5)
        tia.append(Polygon([(QX, QY)] + [(QX + 560 * math.cos(a + d), QY + 560 * math.sin(a + d)) for d in (-.036, .036)]))
    tam(unary_union(tia), -2.12, giay("#FFFBE6", "#FFD28A", tam_=(QX, QY), tu=40, den=420, sang=.45), day=.01, vat=.003)
    tam(Point(QX, QY - 30).buffer(112, 96), -2.0, giay("#FFFDF0", "#FFE3A0", tam_=(QX, QY - 30), tu=0, den=120, sang=.75))
    tam(sao5(QX, QY - 30, 84, None), -1.93, kim, day=.03, vat=.014)
    hang_lop(QX, QY, SON, 240, 68, 201)
    for i, (y, b, h) in enumerate([(QY + 120, 26, 31), (QY + 172, 22, 34), (QY + 232, 20, 39), (QY + 292, 18, 44)]):
        lop_dat(i, y, b, h, -1.72 + i * .36 + .14, SON[i], SON[i + 1], QX, QY, 240 + 68 * i, n=5)
    trang = giay("#FFFDF6", "#FFE6C8", tu=60, den=420, xuyen=.2, van=.25)
    for k, (x, y, s, l, g) in enumerate([(700, 236, .62, 1, -10), (806, 150, .44, 1, -16), (1070, 206, .52, -1, 12), (604, 330, .40, 1, -4), (1010, 118, .32, -1, 8)]):
        tam(bo_cau(x, y, s, l, g), -.55 + .12 * k, trang, day=.012, vat=.005)
    for i, (x, y, r) in enumerate([(1120, 640, 84), (880, 676, 72), (1262, 566, 60), (684, 706, 52)]):
        for k in range(3):
            la = lo_huu_co(x + (k - 1) * r * 1.5, y + r * .52 + 10 * (k % 2), r * 1.1, r * .30, 60 + i * 3 + k, .04, 4, 1)
            tam(la, .30 + .03 * k, giay("#3E7A58", "#173F36", tam_=(x, y), tu=0, den=r * 2.4, xuyen=.1, van=.3), day=.012, vat=.005)
        sen(x, y, .62 + .05 * i, r, "#FFE3E0", "#EE5F78", i)
    den_truoc(960, 660, 90)
    sang_deu((QX, QY), True, "#FFF0DC", 760, "#FFCE8A", 24)
    dung("quoc-khanh-nen")


def sen(x, y, z, r, m1, m2, hat=0):
    """Hoa sen nhìn ngang: cánh ngoài xòe, cánh trong đứng."""
    for lop, (n, dai, rong, xoe, zz) in enumerate([(7, 1.18, .62, 78, 0), (6, 1.22, .58, 56, .06), (5, 1.18, .54, 34, .12), (3, 1.02, .5, 14, .20)]):
        vl = giay(m2 if lop % 2 == 0 else m1, m1, tu=y - r, den=y + r * .45, xuyen=.35, nham=.65, van=.25)
        for k in range(n):
            a = -90 + (k - (n - 1) / 2) * 2 * xoe / max(1, n - 1)
            P = canh_hoa(math.radians(-a), r * dai, r * rong, cong=.10, khum=1.1, xe=-.12, cuong=.22, hat=hat * 40 + lop * 8 + k)
            luoi(dat(P, x, y + r * .42, z + zz - abs(k - (n - 1) / 2) * .012), vl, .010)


# ---------------------------------------------------------------- Giỗ Tổ
DX, DY = 860, 340
DAT_ = ["#D9A75C", "#A8743A", "#7A4F2A", "#54351F", "#362216", "#1E130E"]


def chim_lac(x, y, k, goc=0, lat=1):
    from de import muot
    g = [muot([(-70, 4), (-30, -5), (10, -8), (34, -14), (52, -20), (60, -14), (112, -10), (60, -5), (44, 2), (20, 10), (-24, 10)]),
         _nhon([(10, -6), (-16, -40), (-52, -70), (-34, -34), (-16, -4)]), _nhon([(4, 6), (-26, 34), (-58, 50), (-34, 22), (-14, 4)]),
         _nhon([(50, -18), (20, -40), (-8, -48), (24, -28), (44, -12)]), _nhon([(-64, 2), (-120, -8), (-108, 4), (-122, 12), (-64, 8)])]
    return affinity.translate(affinity.rotate(affinity.scale(unary_union(g).buffer(.6), lat * k, k, origin=(0, 0)), goc, origin=(0, 0)), x, y)


def _nhon(p):
    return Polygon(p).buffer(0)


def g_nen():
    nen("#3a2a1a", .5, "#FFE7AE", "#D98F42", (DX, DY), 80, 460, .34)
    tam(Point(DX, DY).buffer(206, 96), -2.05, giay("#FFF3C8", "#F6C06A", tam_=(DX, DY), tu=120, den=220, sang=.6))
    hang_lop(DX, DY, DAT_, 262, 66, 231)
    kim = vang("#E8B45C")
    for i, (y, b, h, nh) in enumerate([(DY + 176, 34, 51, .5), (DY + 218, 28, 55, .3), (DY + 270, 24, 58, .1), (DY + 330, 20, 61, 0)]):
        lop_dat(i, y, b, h, -1.72 + i * .36 + .14, DAT_[i + 1], DAT_[min(5, i + 2)], DX, DY, 262 + 66 * i, n=5, nhon=nh)
    for k, (x, y, s, g) in enumerate([(560, 130, .92, -14), (420, 236, .74, -18), (1168, 96, .66, 10)]):
        tam(chim_lac(x, y, s, g), .05 + .05 * k, kim, day=.010, vat=.004)
    sang_deu((DX, DY), True, "#FFEBCB", 640, "#FFC878", 20)
    dung("gio-to-nen")


def trong():
    """Mặt trống đồng, khung 400x400."""
    def ve():
        d = vang("#C08A45", .42, .8)
        s = vang("#F0C779", .30, .5)
        nen_ = giay("#5B3A1E", "#3A2413", tam_=(200, 200), tu=40, den=190, xuyen=0, van=.8, nham=.6)
        c = (200, 200)
        tam(Point(*c).buffer(192, 128), 0, d, day=.05, vat=.03)
        vong = lambda a, b: Point(*c).buffer(b, 128).difference(Point(*c).buffer(a, 128))
        for a, b in ((60, 84), (92, 124), (132, 150), (158, 180)):
            tam(vong(a, b), .102, nen_, day=.004, vat=.001)
        for a in (56, 88, 128, 154, 184):
            tam(vong(a - 1.6, a + 1.6), .110, s, day=.02, vat=.008)
        p = []
        for k in range(28):
            q = 2 * math.pi * k / 28
            p.append((c[0] + (52 if k % 2 == 0 else 20) * math.sin(q), c[1] - (52 if k % 2 == 0 else 20) * math.cos(q)))
        tam(Polygon(p), .120, s, day=.03, vat=.012)
        for k in range(48):
            q = 2 * math.pi * k / 48
            tam(affinity.rotate(box(c[0] - 1.6, c[1] - 176, c[0] + 1.6, c[1] - 162), math.degrees(q), origin=c), .112, s, day=.008, vat=.003)
        for k in range(36):
            q = 360 * k / 36
            tam(affinity.rotate(Point(c[0], c[1] - 72).buffer(5).difference(Point(c[0], c[1] - 72).buffer(2.6)), q, origin=c), .112, s, day=.008, vat=.003)
            tam(affinity.rotate(Polygon([(c[0] - 9, c[1] - 135), (c[0], c[1] - 147), (c[0] + 9, c[1] - 135)]), q, origin=c), .112, s, day=.006, vat=.002)
        for k in range(8):
            tam(affinity.rotate(chim_lac(c[0] - 6, c[1] - 108, .30), 45 * k, origin=c), .114, s, day=.012, vat=.005)
    bong("gio-to-trong", 400, 400, ve, "#8a7a60", .9, ("#FFF0D8", 520))


# ---------------------------------------------------------------- sinh nhật
SX, SY = 870, 340
TIM = ["#F7C9B4", "#E59AA6", "#B66C9E", "#7A4488", "#4C2B66", "#2A1840"]


def s_nen():
    nen("#3a2450", .55, "#FFF3DA", "#FFC9A8", (SX, SY), 60, 420, .42)
    hang_lop(SX, SY, TIM, 244, 68, 261)
    kim = vang("#F4CC7A")
    # bánh ba tầng
    z = -1.05
    for i, (w, h, y, a, b) in enumerate([(150, 74, SY + 196, "#FFF6EC", "#F3C9BE"), (110, 64, SY + 124, "#FFD9D2", "#EFA3A8"), (70, 54, SY + 62, "#FFF6EC", "#F3C9BE")]):
        tron_xoay([(w * .98, 0), (w, 4), (w, h - 6), (w * .97, h), (0, h)], giay(a, b, tu=y - h, den=y, xuyen=.15, van=.15), SX, y, z, 64, .004)
        for k in range(26):
            g = math.pi * k / 25
            day_to([(SX + w * math.cos(g), y - h + 4, z + w * math.sin(g) / 100), (SX + w * 1.01 * math.cos(g), y - h + 10 + 12 * (k % 3) / 2, z + w * 1.01 * math.sin(g) / 100)], [w * .075, w * .05], giay("#FFFFFF", "#FFE9E2", tu=y - h, den=y, xuyen=.2))
        for k in range(15):
            g = math.pi * (k + .5) / 15
            cau(SX + w * 1.01 * math.cos(g), y - 7, z + w * 1.01 * math.sin(g) / 100, 4.4, kim, 8)
    for k in range(5):
        x = SX - 44 + 22 * k
        day_to([(x, SY + 10, z + .3), (x, SY - 26, z + .3)], 3.2, giay(("#F0788C", "#FFC45C", "#7FC4C0", "#B48CE0", "#F0788C")[k], xuyen=.1))
        cau(x, SY - 34, z + .3, 5.6, phat("#FFD98A", 5), 10)
    lop_dat(1, SY + 206, 4, 71, -1.30, "#E59AA6", "#B66C9E", SX, SY, 300, n=3)
    lop_dat(2, SY + 256, 14, 74, -.94, "#B66C9E", "#7A4488", SX, SY, 380, n=3)
    lop_dat(3, SY + 312, 14, 77, -.58, "#7A4488", "#4C2B66", SX, SY, 440, n=3)
    for d, y0, vo in ((0, 0, 11), (1, 40, 13)):                    # dây cờ
        p = [(-40 + 1360 * t, y0 + 14 + 86 * (1 - (2 * ((t * 2) % 1) - 1) ** 2)) for t in np.linspace(0, 1, 2 * vo * 6 + 1)]
        day_to([(a, b, .62 + .1 * d) for a, b in p], 1.3, kim)
        for k in range(2 * vo):
            a, b = p[k * 6 + 1], p[k * 6 + 5]
            m = ("#F7A8A0", "#FFD27E", "#8CCBC4", "#C7A2E6", "#FFF1DC")[(k + d) % 5]
            tam(Polygon([a, b, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 44)]), .60 + .1 * d, giay(m, xuyen=.25, van=.25), day=.006, vat=.002)
    den_truoc(SX, SY + 90, 110)
    sang_deu((SX, SY), True, "#FFF0E6", 700, "#FFD2A8", 22)
    dung("sinh-nhat-nen")


def bong_bay(ten_, m1, m2):
    def ve():
        t = np.linspace(-1, 1, 33)
        ho = [(64 * math.sqrt(max(0, 1 - v * v)) * (1 + .14 * v), 78 * v) for v in t]
        v = giay(m1, m2, tu=20, den=180, xuyen=.35, nham=.24, van=.02)
        v.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = .8
        tron_xoay(ho, v, 75, 96, 0, 48, 0)
        tam(Polygon([(75, 172), (67, 184), (83, 184)]), .02, v, day=.02)
        kim = vang("#F4CC7A")
        day_to([(75 + 5 * math.sin(k / 3.2), 184 + k * 9, 0) for k in range(18)], .9, kim)
    bong(ten_, 150, 350, ve, "#7a6a80", .7)


# ---------------------------------------------------------------- mười theme đã phát
def sao_dan(n, hat, C, r, z=.34, y1=420, kim=None):
    rr = random.Random(hat)
    for k in range(n):
        x, y = rr.uniform(10, 1270), rr.uniform(10, y1)
        if math.hypot(x - C[0], y - C[1]) > r:
            tam(sao5(x, y, rr.choice((2.4, 3.0, 4.6)), None, rr.uniform(0, 72)), z, kim or vang("#F2D08A"), day=.006, vat=.002)


def nd_nen():
    """Ngày và Đêm: vòm cửa lồng nhau, nắng ở trong, đêm ở ngoài."""
    C = (870, 380)
    M = ["#F3B466", "#C97A45", "#8A4F3C", "#4F3140", "#2B2136", "#151422"]
    nen("#2a2030", .5, "#FFE3A6", "#F59E52", C, 40, 420, .5)
    tam(Point(C[0], C[1] - 40).buffer(104, 96), -2.05, giay("#FFFBE4", "#FFDC92", tam_=(C[0], C[1] - 40), tu=0, den=110, sang=.95))
    n = box(-80, -80, 1360, 800)
    for i, m in enumerate(M):
        w, t = 170 + 74 * i, 250 + 66 * i
        vom = unary_union([box(C[0] - w, C[1] - t + w, C[0] + w, C[1] + 176 + 34 * i), Point(C[0], C[1] - t + w).buffer(w, 128)])
        tam(n.difference(vom), -1.72 + i * .36, giay(m, M[min(5, i + 1)], tam_=C, tu=w * .9, den=w * 1.9, xuyen=.08, van=.3), day=.05, vat=.012)
        tam(box(C[0] - w - 6, C[1] + 172 + 34 * i, C[0] + w + 6, 800), -1.72 + i * .36 + .2, giay(M[max(0, i - 1)], m, tam_=C, tu=120, den=w * 1.5, xuyen=.05, van=.3), day=.16, vat=.01)
    sao_dan(40, 5, C, 560, .30, 520)
    sang_deu(C, True, "#D8DCFF", 420, "#FFC070", 60)
    dung("ngay-dem-nen")


def gb_nen():
    """Gạch bông: gạch dập nổi cả tường, ánh sáng quét chéo."""
    moi(MAU, the_gioi="#2a241e", manh=.45)
    khung(0, 0, W, H, K_)
    M = ["#F1E4CE", "#D9935F", "#5E7F86", "#8C3F2E", "#2E3B40"]
    v = [giay(m, xuyen=.02, van=.45, nham=.75) for m in M]
    c = 160
    q = lambda s, x, y, g=0: affinity.translate(affinity.rotate(s, g, origin=(0, 0)), x, y)
    canh = Polygon([(0, 0), (17, -24), (12, -50), (0, -66), (-12, -50), (-17, -24)]).buffer(3).buffer(-1)
    for i in range(-1, 9):
        for j in range(-1, 6):
            x, y = i * c + 80, j * c + 40
            tam(box(x - 79, y - 79, x + 79, y + 79), 0, v[4], day=.10, vat=.02)
            tam(Point(x, y).buffer(74, 64).difference(Point(x, y).buffer(67, 64)), .11, v[1], day=.02, vat=.01)
            for k in range(8):
                tam(q(canh, x, y, 45 * k), .12 + .02 * (k % 2), v[0] if k % 2 else v[1], day=.02, vat=.01)
            tam(Point(x, y).buffer(13, 32), .16, v[3], day=.03, vat=.02)
            for k in range(4):
                a = math.radians(45 + 90 * k)
                px, py = x + 80 * math.sqrt(2) * math.cos(a), y + 80 * math.sqrt(2) * math.sin(a)
                o = box(x - 78, y - 78, x + 78, y + 78)
                tam(Point(px, py).buffer(40, 48).intersection(o), .115, v[2], day=.02, vat=.008)
                tam(Point(px, py).buffer(25, 48).intersection(o), .135, v[0], day=.02, vat=.008)
                tam(Point(px, py).buffer(11, 48).intersection(o), .155, v[3], day=.02, vat=.008)
    den_dien(1500, -260, 3.2, 90, 90, "#FFD9A4", 900, (-.72, -.5, -.42))
    den_dien(-300, 900, 6, 300, 300, "#7FA6C0", 60, (.5, .5, -1))
    dung("gach-bong-nen")


def gx_nen():
    """Gốm xanh: đầm sen men lam."""
    C = (470, 300)
    M = ["#DCE8F6", "#9FBCE2", "#5E86C6", "#2F569E", "#1A3570", "#0C1B42"]
    nen("#26406e", .5, "#F2F8FF", "#A9C6EA", C, 60, 460, .16)
    tam(Point(*C).buffer(150, 96), -2.05, giay("#FFFFFF", "#EAF2FF", tam_=C, tu=0, den=160, sang=.4))
    hang_lop(*C, M, 246, 70, 291)
    for i, (y, h) in enumerate([(C[1] + 150, 81), (C[1] + 210, 84), (C[1] + 276, 88), (C[1] + 344, 91)]):
        lop_dat(i, y, 9, h, -1.72 + i * .36 + .14, M[i + 1], M[min(5, i + 2)], *C, 246 + 70 * i, n=4)
    lam = giay("#2F5CB0", "#16347A", tam_=(300, 640), tu=60, den=620, xuyen=.05, van=.7, nham=.5)
    for k, (x, y, r) in enumerate([(150, 640, 96), (360, 690, 84), (610, 660, 74), (820, 704, 66), (36, 560, 54)]):
        tam(lo_huu_co(x + 40, y + r * .55, r * 1.35, r * .36, 90 + k, .04, 4, 1), .2, lam, day=.012, vat=.006)
        tam(lo_huu_co(x - r, y + r * .72, r * .9, r * .24, 95 + k, .04, 4, 1), .26, lam, day=.012, vat=.006)
        sen(x, y, .5 + .05 * k, r, "#FFFFFF", "#8FB4EC", k)
    for k, (x, y, s) in enumerate([(600, 150, .5), (690, 104, .38), (250, 120, .34)]):
        tam(bo_cau(x, y, s, 1, -12), -.5, giay("#3E6CBC", xuyen=.05), day=.01, vat=.004)
    den_truoc(380, 660, 120, "#F0F6FF")
    sang_deu(C, False, "#F2F7FF", 520, "#E6F0FF", 14)
    dung("gom-xanh-nen")


def vl_nen():
    """Vườn lá: lá nhiều lớp quanh khoảng sáng."""
    C = (860, 340)
    M = ["#D7E8A8", "#9CC56C", "#5E9A54", "#336B45", "#1B4433", "#0D2620"]
    nen("#1c3a2a", .5, "#FFFBD8", "#CFE59A", C, 60, 430, .42)
    tam(Point(C[0], C[1] - 30).buffer(120, 96), -2.05, giay("#FFFFF0", "#F6F3B8", tam_=(C[0], C[1] - 30), tu=0, den=130, sang=.7))
    hang_lop(*C, M, 250, 68, 311)
    rr = random.Random(21)
    for i in range(6):
        for k in range(9 + i * 2):
            a = 2 * math.pi * k / (9 + i * 2) + rr.uniform(-.2, .2)
            R = 262 + 68 * i
            x, y = C[0] + R * 1.18 * math.cos(a), C[1] + R * .98 * math.sin(a)
            if not (-60 < x < 1340 and -60 < y < 780) or (x < 560 and y < 560 and i > 2):
                continue
            g = 180 - math.degrees(a) + rr.uniform(-50, 50)
            la_dai(x, y, -1.66 + i * .36, rr.uniform(70, 110) + 10 * i, rr.uniform(26, 40) + 3 * i, g, M[max(0, i - 1)], M[min(5, i + 1)], rr.uniform(.1, .3), i * 20 + k)
    for k, (x, y, g, d) in enumerate([(1290, 740, 140, 330), (1300, 620, 160, 300), (1180, 760, 112, 300), (1010, 770, 96, 220), (-20, 760, 52, 260), (90, 770, 74, 210)]):   # lá chuối
        P = canh_hoa(math.radians(g), d, d * .30, cong=.16, khum=1.0, xe=-.1, cuong=.1, n=30, m=17, hat=k)
        luoi(dat(P, x, y, .5 + .05 * k), giay("#6FB060", "#1E5238", tam_=(x, y), tu=40, den=d, xuyen=.3, nham=.55, van=.4), .012)
    sang_deu(C, True, "#F4FFE4", 620, "#F4F0B0", 24)
    dung("vuon-la-nen")


def nha_co(x, y, w, h, z, m, m2, hat):
    """Nhà phố cổ: tường, mái ngói cong, cửa sáng."""
    rr = random.Random(hat)
    than = box(x, y - h, x + w, y + 60)
    mai = Polygon([(x - 14, y - h + 6), (x + 6, y - h - 24), (x + w - 6, y - h - 24), (x + w + 14, y - h + 6), (x + w * .5, y - h - 2)]).buffer(3)
    tam(than, z, giay(m, m2, tu=y - h, den=y + 40, xuyen=.03, van=.4), day=.03)
    tam(mai, z + .07, giay(m2, "#1a1216", tu=y - h - 26, den=y - h + 10, xuyen=0, van=.6), day=.04)
    n = max(1, int(w // 44))
    cs = unary_union([box(x + (k + .5) * w / n - 9, y - h * .62, x + (k + .5) * w / n + 9, y - h * .22).buffer(2) for k in range(n)])
    tam(cs, z + .035, giay("#FFB75E", sang=1.1), day=.004, vat=.001)
    if rr.random() < .6 and h > 100:
        tam(affinity.translate(cs, 0, h * .46), z + .035, giay("#FF9E4A", sang=.8), day=.004, vat=.001)


def dl_nen():
    """Đèn lồng: phố cổ bên sông về đêm."""
    C = (860, 330)
    M = ["#E0793E", "#A8482E", "#732C2A", "#481E28", "#2C1522", "#180D18"]
    nen("#2c1a26", .5, "#FFD694", "#E9813E", C, 60, 440, .4)
    tam(Point(C[0] + 60, C[1] - 80).buffer(74, 96), -2.05, giay("#FFF4CE", sang=.8))
    hang_lop(*C, M, 256, 68, 331)
    rr = random.Random(9)
    for i, (y, z, h0) in enumerate([(C[1] + 150, -1.55, 84), (C[1] + 186, -1.18, 112)]):
        x = C[0] - 330 - 60 * i
        while x < C[0] + 340 + 70 * i:
            w = rr.uniform(70, 118)
            nha_co(x, y, w - 6, h0 * rr.uniform(.8, 1.25), z + rr.uniform(0, .05), ("#D9A24E", "#C98A3E", "#B8743A")[int(x) % 3], "#5A2A24", int(x))
            x += w
    nuoc = giay("#5A2A3A", "#1E1022", tam_=(C[0], C[1] + 200), tu=60, den=620, xuyen=.05, nham=.32, van=.25)
    tam(nui(C[1] + 208, 3, 95, n=3), -.90, nuoc, day=.02)
    lop_dat(3, C[1] + 330, 10, 99, -.3, M[4], M[5], *C, 470, n=3)
    sang_deu(C, True, "#FFE8D0", 460, "#FFB060", 34)
    dung("den-long-nen")


def den_mau(ten_, m, sang_m):
    def ve():
        long_den(75, 104, 0, 46, than=m, sang=.9, mau_sang=sang_m, kim=vang("#F2C46A"), day_len=66)
    bong(ten_, 150, 250, ve, "#5a3a40", .55, ("#FFEEDC", 300))


def hd_nen():
    """Hoa đào: núi sương hồng, trăng sớm."""
    C = (470, 310)
    M = ["#FFD9D4", "#F2A9AE", "#CC7486", "#8E4560", "#57253F", "#301326"]
    nen("#5a2c3e", .55, "#FFF6E8", "#FFC9C2", C, 60, 440, .42)
    tam(Point(C[0] - 30, C[1] - 40).buffer(108, 96), -2.05, giay("#FFFFFF", "#FFF0DC", tam_=(C[0] - 30, C[1] - 40), tu=0, den=116, sang=.7))
    hang_lop(*C, M, 250, 70, 351)
    for i, (y, b, h, nh) in enumerate([(C[1] + 96, 52, 101, .55), (C[1] + 158, 44, 104, .4), (C[1] + 226, 34, 107, .2), (C[1] + 300, 26, 110, .1)]):
        lop_dat(i, y, b, h, -1.72 + i * .36 + .14, M[i], M[i + 2], *C, 230 + 64 * i, n=6, nhon=nh)
    sang_deu(C, False, "#FFF2EA", 700, "#FFDCC8", 22)
    dung("hoa-dao-nen")


def hd_canh():
    """Cành đào từ góc trên trái, khung 700x420, gốc (-40, -30)."""
    moi(MAU, True, "#7a4a56", .6)
    khung(-40, -30, 700, 420, K_)
    m = Mai("#FF9DB4", "#FFC2CE", "#FFE3A6", "#D9486A", "#7A5A3A", "#3E2226")
    rr = random.Random(15)
    dau = m.canh([(-50, 40), (60, 70), (160, 54), (262, 104), (360, 96), (452, 140), (540, 128)], 12, 2.6, 1.2, 6, 9, 92)
    dau += m.canh([(-50, 170), (30, 196), (84, 256), (150, 280), (186, 344)], 8, 2.2, 1.3, 11, 6, 74)
    for i, (x, y, h, g) in enumerate(dau):
        if i % 4 == 3:
            m.nu(x, y, 1.3, rr.uniform(10, 13), h, i * 31)
        else:
            m.hoa(x, y, 1.42 + .05 * (i % 3), rr.uniform(26, 36), (rr.uniform(-34, 34), rr.uniform(-34, 34)), rr.uniform(0, 72), i * 17, rr.uniform(.75, 1))
        if i % 2 == 0:
            m.nu(g[0], g[1], 1.3, rr.uniform(7, 10), h + rr.uniform(-1.4, 1.4), i * 13)
    for i, (x, y) in enumerate([(66, 66), (190, 72), (20, 60), (72, 248), (118, 276), (308, 106), (238, 96), (0, 180), (404, 116)]):
        m.hoa(x + rr.uniform(-8, 8), y + rr.uniform(-10, 10), 1.5 + .05 * (i % 3), rr.uniform(28, 40), (rr.uniform(-24, 24), rr.uniform(-24, 24)), rr.uniform(0, 72), 200 + i * 7)
    den_dien(1000, -160, 8, 220, 220, "#FFF4EC", 1100, (-.5, -.42, -1))
    den_dien(470, 340, -1.5, 300, 300, "#FFC2B0", 110, (-.3, .2, 1))
    dung("hoa-dao-canh")


def dc_nen():
    """Đồi chiều: đồi cỏ và hàng cây lúc mặt trời lặn."""
    C = (870, 330)
    M = ["#FF9E7A", "#E0685F", "#A8445C", "#6E2F54", "#432344", "#23162E"]
    nen("#3e2440", .5, "#FFE9B0", "#FF9A6A", C, 60, 440, .46)
    tam(Point(C[0], C[1] + 10).buffer(118, 96), -2.05, giay("#FFFBE0", "#FFCF86", tam_=(C[0], C[1] + 10), tu=0, den=124, sang=.95))
    hang_lop(*C, M, 252, 68, 371)
    r = random.Random(3)
    for i, (y, b, h) in enumerate([(C[1] + 84, 26, 121), (C[1] + 136, 26, 124), (C[1] + 200, 26, 127), (C[1] + 276, 24, 131), (C[1] + 344, 18, 134)]):
        dat_ = nui(y, b, h, n=4)
        cay = []
        for k in range((11, 9, 7, 0, 0)[i]):
            x = C[0] - 300 - 40 * i + (600 + 80 * i) * k / 10 + r.uniform(-20, 20)
            m0 = dat_.intersection(box(x, 0, x + 1, 800)).bounds
            hh = r.uniform(26, 50) + 9 * i
            cay.append(affinity.scale(Point(x, m0[1] - hh * .55).buffer(hh * .5), .42, 1).union(box(x - 1.4, m0[1] - hh * .2, x + 1.4, m0[1] + 6)))
        lop_dat(i, y, b, h, -1.72 + i * .36 + .14, M[i], M[min(5, i + 1)], *C, 230 + 64 * i, cay, n=4)
    sang_deu(C, True, "#FFEAD8", 640, "#FFB070", 26)
    dung("doi-chieu-nen")


def vd_nen():
    """Vịnh đêm: núi đá trên vịnh, trăng thấp."""
    C = (850, 310)
    M = ["#8CC7D6", "#4C8FA8", "#2A6480", "#16425C", "#0C2A40", "#061826"]
    nen("#123048", .5, "#E6F7F2", "#6FB3C8", C, 60, 460, .34)
    tam(Point(C[0] - 20, C[1] - 60).buffer(96, 96), -2.05, giay("#FFFFF4", "#EAF6EA", tam_=(C[0] - 40, C[1] - 80), tu=0, den=110, sang=.85))
    hang_lop(*C, M, 254, 68, 391)
    def da(x, y, w, h, hat):
        f = song(hat, 6, .8)
        t = np.linspace(-1, 1, 60)
        return Polygon([(x - w / 2, y + 30), *[(x + w / 2 * a, y - h * (1 - abs(a) ** 2.6) ** .7 * (1 + .10 * f(a * 2.4))) for a in t], (x + w / 2, y + 30)]).buffer(2).buffer(-1)
    ds = [[(-230, 90, 120), (-120, 120, 170), (120, 110, 130), (226, 130, 176)], [(-300, 150, 170), (286, 160, 214), (190, 90, 84)], [(-420, 190, 120), (400, 210, 230)]]
    for i, hang in enumerate(ds):
        y = C[1] + 128 + 26 * i
        tam(unary_union([da(C[0] + a, y, b, c, 7 * i + k) for k, (a, b, c) in enumerate(hang)]), -1.66 + i * .36, giay(M[i + 1], M[i + 2], tu=y - 200, den=y, xuyen=.06, van=.45), day=.03)
    nuoc = giay("#3C86A2", "#0C2C42", tam_=(C[0], C[1] + 150), tu=40, den=620, xuyen=.05, nham=.28, van=.2)
    for i, (y, z) in enumerate([(C[1] + 142, -1.2), (C[1] + 196, -.84), (C[1] + 262, -.42), (C[1] + 334, .0)]):
        tam(nui(y, 3.5, 140 + i, n=5), z + .22, nuoc if i < 2 else giay(M[i + 1], M[min(5, i + 2)], tam_=(C[0], C[1] + 150), tu=80, den=640, nham=.35, van=.25), day=.015, vat=.008)
    sao_dan(44, 12, C, 380, .40, 360, vang("#DCEBE4"))
    sang_deu(C, True, "#D6EEFF", 460, "#E6FFF2", 20)
    dung("vinh-dem-nen")


def vd_thuyen():
    """Thuyền nan có đèn, khung 190x120."""
    def ve():
        than = Polygon([(12, 74), (40, 92), (140, 94), (178, 70), (160, 104), (126, 112), (52, 110)]).buffer(3)
        tam(than, 0, giay("#6A4630", "#2C1C18", tu=70, den=112, xuyen=0, van=.7), day=.08, vat=.02)
        mui = Polygon([(66, 90), (70, 64), (92, 54), (116, 64), (120, 91)]).buffer(3)
        tam(mui, -.06, giay("#A87A48", "#5A3A24", tu=54, den=92, xuyen=.05, van=.8), day=.12, vat=.02)
        tam(Polygon([(80, 90), (83, 70), (103, 70), (106, 90)]), .08, giay("#FFC870", sang=1.6), day=.005)
        day_to([(150, 84, .02), (152, 40, .02)], 1.4, giay("#3A2418", xuyen=0))
        cau(152, 40, .06, 7, phat("#FFD890", 6), 12)
    bong("vinh-dem-thuyen", 190, 120, ve, "#4a6a7a", .6, ("#E0F0FF", 260))


def dm_nen():
    """Đồng mức: giấy xếp theo đường đồng mức, một màu."""
    moi(MAU, the_gioi="#3a3d42", manh=.45)
    khung(0, 0, W, H, K_)
    x, y = np.meshgrid(np.linspace(-80, 1360, 361), np.linspace(-80, 800, 221))
    f = 1.25 * np.exp(-((x - 900) ** 2 / 90000 + (y - 330) ** 2 / 52000)) + .62 * np.exp(-((x - 1200) ** 2 / 40000 + (y - 620) ** 2 / 30000)) + .34 * np.exp(-((x - 260) ** 2 / 60000 + (y - 640) ** 2 / 26000))
    f += .035 * np.sin(x / 88 + y / 140) + .03 * np.sin(y / 67 - x / 190)
    import cv2
    M = ["#17191C", "#1E2125", "#272B30", "#33383E", "#424850", "#565D66", "#6E7680", "#8A939D", "#AAB2BA", "#CBD1D6", "#E9ECEE"]
    F = cv2.resize(f.astype(np.float32), (1441, 881), interpolation=cv2.INTER_CUBIC)
    tam(box(-80, -80, 1360, 800), 0, giay(M[0], van=.35), day=.02)
    for i in range(1, 11):
        cs, hi = cv2.findContours((F > .085 + i * .108).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        g = unary_union([Polygon(c[:, 0, :].astype(float) - 80).buffer(0) for c in cs if len(c) > 40]).buffer(6).buffer(-12).buffer(6).simplify(.6)
        if not g.is_empty:
            tam(g, i * .16, giay(M[i], M[max(0, i - 1)], tam_=(900, 330), tu=40, den=700, xuyen=.08, van=.3), day=.035, vat=.012)
    den_dien(200, -260, 7, 160, 160, "#FFFFFF", 1250, (.55, -.5, -1))
    dung("dong-muc-nen")


def rx_nen():
    """Rõ từ xa: nền đen, một vành sáng mảnh."""
    moi(MAU, the_gioi="#000000", manh=.0)
    khung(0, 0, W, H, K_)
    tam(box(-80, -80, 1360, 800), 0, giay("#0A0A0B", "#050506", tam_=(640, 360), tu=100, den=760, van=.3), day=.02)
    tam(box(-80, -80, 1360, 800).difference(box(150, 90, 1130, 630).buffer(60, 64)), .5, giay("#101113", van=.35), day=.05, vat=.02)
    khe = box(150, 90, 1130, 630).buffer(60, 64)
    tam(khe.buffer(2).difference(khe.buffer(-1.5)), .42, phat("#FFB547", 2.2), day=.004, vat=.001)
    den_dien(640, 360, .22, 1000, 560, "#FFB547", 60, (0, 0, -1))
    den_dien(300, -300, 7, 200, 200, "#FFFFFF", 90, (.4, -.5, -1))
    dung("ro-xa-nen")


# ---------------------------------------------------------------- món nhỏ rơi
def canh_roi(ten_, m1, m2, w=64, rong=1.0, xe=.06):
    def ve():
        P = canh_hoa(math.pi / 2, w * .92, w * rong, cong=.35, khum=.8, xe=xe, cuong=.16, hat=4)
        P[..., 1] -= w * .46
        luoi(dat(P, w / 2 + 4, w / 2 + 4, 0), giay(m1, m2, tu=0, den=w, xuyen=.35, nham=.6, van=.3), .010)
    bong(ten_, w + 8, w + 8, ve, "#7a6a60", .8, ("#FFF4E6", 460))


def tuyet_roi():
    def ve():
        v = giay("#FFFFFF", xuyen=.3, van=.1)
        g = []
        for k in range(6):
            t = unary_union([box(-2.2, -34, 2.2, 0), *[affinity.rotate(box(-1.6, -13, 1.6, 0), s * 50, origin=(0, 0)).buffer(0) for s in ()]])
            nh = [affinity.translate(affinity.rotate(box(-1.6, -d, 1.6, 0), s * 52, origin=(0, 0)), 0, -h) for h, d in ((14, 11), (23, 8)) for s in (-1, 1)]
            g.append(affinity.rotate(unary_union([t, *nh]), 60 * k, origin=(0, 0)))
        tam(affinity.translate(unary_union(g).buffer(.8), 40, 40), 0, v, day=.02, vat=.008)
    bong("tuyet", 80, 80, ve, "#90a4aa", .9, ("#FFFFFF", 420))


def giay_mau(ten_, m):
    bong(ten_, 40, 40, lambda: luoi(dat(np.stack([*np.meshgrid(np.linspace(-9, 9, 5), np.linspace(-15, 15, 9)), 3 * np.sin(np.linspace(-15, 15, 9))[:, None] * np.ones((9, 5))], -1), 20, 20, 0), giay(m, xuyen=.2, van=.1), .01), "#8a8080", .8, ("#FFF4E6", 420))


def chim_bay():
    def ve():
        v = giay("#4A2A3E", xuyen=.05)
        for k, (x, y, s) in enumerate([(46, 40, 1), (92, 24, .8), (128, 46, .7), (30, 74, .62), (156, 22, .55)]):
            g = LineString([(-19, -9), (-9, -4), (0, 3), (9, -4), (19, -9)]).buffer(1.6)
            tam(affinity.translate(affinity.scale(unary_union([g, Polygon([(-9, -5), (0, 6), (9, -5), (0, 1)])]), s, s, origin=(0, 0)), x, y), 0, v, day=.01, vat=.003)
    bong("chim-bay", 190, 100, ve)


def dom_sang():
    """Đốm sáng mềm, dùng cho đom đóm và bụi vàng."""
    from PIL import Image
    n = 64
    y, x = np.mgrid[:n, :n]
    d = np.hypot(x - 31.5, y - 31.5) / 32
    a = np.clip(np.exp(-(d / .16) ** 2) + .42 * np.exp(-(d / .42) ** 2) * (1 - d), 0, 1)
    Image.fromarray(np.dstack([np.full((n, n), 255), 236 + 19 * np.exp(-(d / .2) ** 2), 160 + 90 * np.exp(-(d / .2) ** 2), 255 * a]).clip(0, 255).astype(np.uint8), "RGBA").save(os.path.join(RA, "dom.png"))
    print("dom 64 64")


PHAN = dict(h_nen=h_nen, q_nen=q_nen, g_nen=g_nen, trong=trong, s_nen=s_nen, bong1=lambda: bong_bay("bong-hong", "#F58A9A", "#C84C78"), bong2=lambda: bong_bay("bong-vang", "#FFD98C", "#E89A3C"),
            bong3=lambda: bong_bay("bong-xanh", "#9ADAD2", "#3E94A0"), nd_nen=nd_nen, gb_nen=gb_nen, gx_nen=gx_nen, vl_nen=vl_nen, dl_nen=dl_nen, hd_nen=hd_nen, hd_canh=hd_canh, dc_nen=dc_nen, vd_nen=vd_nen,
            vd_thuyen=vd_thuyen, dm_nen=dm_nen, rx_nen=rx_nen, den1=lambda: den_mau("den-do", "#D3301C", "#FF8A35"), den2=lambda: den_mau("den-vang", "#E8A020", "#FFD060"), den3=lambda: den_mau("den-xanh", "#2E8C86", "#9AE0A0"),
            mai=lambda: canh_roi("canh-mai", "#FFD94A", "#FFB31F"), dao=lambda: canh_roi("canh-dao", "#FFC7D2", "#FF8FAA"), hong=lambda: canh_roi("canh-hong", "#FFE3E0", "#F0899A", 64, .92, .03),
            la=lambda: canh_roi("la", "#9CCB6A", "#4E8A4A", 64, .46, -.12), tuyet=tuyet_roi, g1=lambda: giay_mau("giay-hong", "#F7899A"), g2=lambda: giay_mau("giay-vang", "#FFD070"), g3=lambda: giay_mau("giay-xanh", "#86D0C8"),
            chim=chim_bay, dom=dom_sang)
if __name__ == "__main__":
    K_, MAU = float(sys.argv[2]), int(sys.argv[3])
    dip_le.K_, dip_le.MAU = K_, MAU
    for p in sys.argv[1].split(","):
        PHAN[p]()
