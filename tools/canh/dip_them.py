"""Năm dịp thêm: Tình nhân, Thiếu nhi, Vu Lan, Halloween, Nhà giáo. python dip_them.py <phần,...> <cỡ> <mẫu>"""
import them
from them import *
from de import muot, _thon
import mathutils
import giay as giay_


class dam:
    """Bản ban ngày: vật chính giữ màu đậm hơn giấy quanh nó để không chìm vào lỗ sáng."""
    def __init__(self, muc=".85,.40"):
        self.muc = muc

    def __enter__(self):
        self.cu = giay_.NGAY
        giay_.NGAY = self.cu and self.muc

    def __exit__(self, *a):
        giay_.NGAY = self.cu


def loi_(n):
    return n * (.25 if giay_.NGAY else 1)


def dat_phang(g, x, y, k=1.0, lat=1, goc=0):
    return affinity.translate(affinity.rotate(affinity.scale(g, lat * k, k, origin=(0, 0)), goc, origin=(0, 0)), x, y)


# ---------------------------------------------------------------- Tình nhân, 14/2
LX, LY = 870, 330
RUOU = ["#F9BFAE", "#E67F8C", "#BC4160", "#862447", "#55142E", "#2C0A1B"]


def tim(cx, cy, r, hat=None, do=.012):
    t = np.linspace(0, 2 * math.pi, 400, endpoint=False)
    x, y = 16 * np.sin(t) ** 3, 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)
    f = 1 + (do * song(hat, 4, 1.0)(t) if hat else 0)
    return Polygon(np.c_[cx + r * f * x / 16, cy - r * f * (y - 1.2) / 15]).buffer(r * .03).buffer(-r * .05).buffer(r * .02)


def thien_nga(x, y, k, z, lat=1, m1="#FFFCF6", m2="#E79AA2"):
    """Thiên nga giấy: thân, cổ, ba lớp cánh; (x, y) là giữa bụng ở mặt nước, nhìn sang phải."""
    p = lambda m, g, dz, **q: tam(dat_phang(g, x, y, k, lat), z + dz, m, day=.014, vat=.006)
    than = muot([(-70, -16), (-104, -46), (-74, -44), (-34, -46), (6, -38), (38, -30), (54, -12), (44, 4), (4, 12), (-44, 8)])
    co = _thon([(30, -16), (54, -44), (50, -78), (32, -106), (36, -134), (58, -146)], 15, 7.6)
    dau = muot([(50, -156), (64, -158), (76, -148), (78, -140), (66, -136), (52, -138)])
    to = lambda a, b, tu, den: giay(a, b, tu=y + tu * k, den=y + den * k, xuyen=.28, nham=.7, van=.25)
    p(to(m1, m2, -60, 14), than, 0)
    p(to(m1, m2, -160, 10), unary_union([co, dau]).buffer(1.2).buffer(-1.2), .05)
    p(giay("#F08A3C", xuyen=.1), Polygon([(74, -150), (102, -136), (76, -137)]).buffer(1), .065)
    p(giay("#3A1A22", xuyen=0), unary_union([Polygon([(66, -151), (78, -149), (77, -142), (70, -144)]), Point(66, -149).buffer(2.3)]), .08)
    for i, (w, h, dx, dy) in enumerate(((1.0, 1.0, 0, 0), (.80, .80, 4, 4), (.60, .58, 8, 8))):
        canh = muot([(24, -18), (8, -44), (-22, -66), (-60, -82), (-100, -88), (-84, -72), (-98, -66), (-78, -54), (-88, -46), (-66, -36), (-70, -26), (-40, -12), (-6, -4)])
        p(to(m1, m2 if i < 2 else "#FBE3DC", -90, 0), dat_phang(canh, dx, dy, w), .09 + .05 * i)


def tn_nen():
    nen("#4a2030", .55, "#FFE9D6", "#F5A99F", (LX, LY), 60, 420, .42)
    tam(Point(LX, LY - 30).buffer(118, 96), -2.05, giay("#FFF8E8", "#FFDDB6", tam_=(LX, LY - 30), tu=0, den=130, sang=.42))
    n = box(-80, -80, 1360, 800)
    for i, m in enumerate(RUOU):
        r = 268 + i * 84
        lo = tim(LX, LY + i * 12, r, 40 + i)
        tam(n.difference(lo), -1.72 + i * .36, giay(m, RUOU[min(5, i + 1)], tam_=(LX, LY), tu=r * .7, den=r * 1.6, xuyen=.1, van=.3), day=.018)
    kim = vang("#F4C88A")
    tam(tim(LX, LY, 271, 40).difference(tim(LX, LY, 266, 40)), -1.66, kim, day=.006, vat=.003)
    # mặt hồ: dải sóng giấy trong lòng trái tim
    for i, (y, b, h) in enumerate([(LY + 84, 4, 21), (LY + 112, 5, 24), (LY + 146, 6, 27)]):
        g = nui(y, b, h, n=12, mem=.5).intersection(tim(LX, LY, 282, 40))
        tam(g, -1.98 + i * .05, giay(("#FBC6B4", "#F0A09F", "#DB7C8A")[i], ("#F0A09F", "#DB7C8A", "#BC4F6C")[i], tam_=(LX, LY + 60), tu=20, den=260, xuyen=.2, sang=.1), day=.012, vat=.005)
    with dam(".95,.30"):
        thien_nga(LX - 111, LY + 128, 1.06, -1.30, 1)
        thien_nga(LX + 111, LY + 128, 1.06, -1.30, -1)
    for i, (x, y, r, a, b, h) in enumerate([(1136, 640, 74, "#FFE4DC", "#EE7F92", 1), (1236, 590, 62, "#F7A3AE", "#B8385A", 2), (1034, 688, 58, "#F58A9A", "#A82C50", 3), (1222, 700, 66, "#FFF0E6", "#F5A9AE", 4), (938, 712, 40, "#FFD6CE", "#E26C86", 5)]):
        for k in range(4):
            la_dai(x, y, .44 + .02 * i, r * 1.55, r * .5, 20 + 90 * k + i * 23, "#6B8A62", "#27483C", .1, i * 7 + k)
        hoa_giay(x, y, .56 + .04 * i, r, a, b, h + 30, 6, (rnd(i, -22, 22), rnd(i + 9, -22, 22)))
    den_truoc(LX, LY + 60, 60)
    den_truoc(1130, 640, 90)
    sang_deu((LX, LY), True, "#FFF0E6", 720, "#FFD0B0", loi_(22))
    dung("tinh-nhan-nen")


def tim_treo(ten_, m1, m2):
    """Tim giấy gập đôi treo chỉ vàng, khung 150x260, dây ở (75, 0)."""
    def ve():
        for s, a, b in ((-1, m1, m2), (1, m2, m1)):
            nua = tim(75, 178, 58).intersection(box(-50, 0, 75, 400) if s < 0 else box(75, 0, 300, 400))
            o = tam(nua, 0, giay(a, a, tu=110, den=250, xuyen=.35, nham=.5, van=.15), day=.012, vat=.005)
            p = mathutils.Matrix.Translation((X(75), 0, 0))
            o.matrix_world = p @ mathutils.Matrix.Rotation(math.radians(s * 26), 4, "Y") @ p.inverted()
        kim = vang("#F4C88A")
        day_to([(75, 0, .02), (75, 142, .02)], 1.0, kim)
        cau(75, 139, .05, 4.2, kim, 12)
    bong(ten_, 150, 260, ve, "#a08890", 1.1, ("#FFF0E6", 620))


def tim_roi():
    bong("tim-giay", 60, 60, lambda: tam(tim(30, 30, 24), 0, giay("#F58C9E", "#D64A6C", tu=6, den=54, xuyen=.35, van=.2), day=.012, vat=.006), "#a08890", 1.1, ("#FFF0E6", 620))


# ---------------------------------------------------------------- Thiếu nhi, 1/6
IX, IY = 860, 330
TROI = ["#CDEBDD", "#84CDC6", "#3F9DAE", "#256B8A", "#184562", "#0D2A40"]


def chong(x, y, r, z, mau, ten_=None):
    """Chong chóng bốn cánh gập, tâm (x, y)."""
    for k in range(4):
        a = math.radians(90 * k + 20)
        q = lambda u, v: (x + r * (u * math.cos(a) - v * math.sin(a)), y + r * (u * math.sin(a) + v * math.cos(a)))
        u, v = np.meshgrid(np.linspace(0, 1, 12), np.linspace(0, 1, 12), indexing="ij")
        # tam giác gập: gốc ở tâm, mép ngoài cong về phía tâm
        px = u * (1 - .50 * v ** 1.4)
        py = u * v * .86
        zz = .30 * np.sin(v * math.pi * .9) * u * r / 100
        P = np.stack([X(x + r * (px * math.cos(a) - py * math.sin(a))), Y(y + r * (px * math.sin(a) + py * math.cos(a))), z + zz + .01 * k], -1)
        luoi(P, giay(*mau[k % len(mau)], tam_=(x, y), tu=0, den=r, xuyen=.3, nham=.55, van=.15), .012)
    cau(x, y, z + .18, r * .11, vang("#F6CF7C"), 14)


DO_, VANG_, XANH_, HONG_ = ("#FF8A6B", "#E2452F"), ("#FFE08A", "#F2A92E"), ("#9BE0D0", "#2E9C98"), ("#FFC2CF", "#E8688C")


def tr_nen():
    C = (IX, IY)
    nen("#244a5a", .6, "#FFF9DE", "#BFE9E0", C, 60, 440, .42)
    tam(Point(IX + 84, IY - 84).buffer(66, 96), -2.05, giay("#FFFBE0", "#FFD97A", tam_=(IX + 84, IY - 84), tu=0, den=72, sang=.85))
    for k, (r, m) in enumerate(((236, "#F58A70"), (208, "#FBC56E"), (180, "#FBE8A6"), (152, "#9AD8BE"), (124, "#79B9DA"))):   # cầu vồng giấy
        with dam():
            tam(Point(IX - 30, IY + 150).buffer(r, 96).difference(Point(IX - 30, IY + 150).buffer(r - 27, 96)), -2.02 + .03 * k, giay(m, xuyen=.15, sang=.16, van=.2), day=.012, vat=.006)
    hang_lop(IX, IY, TROI, 252, 68, 331)
    LA = ["#CDE79A", "#8CC86E", "#4FA06A", "#2E7560", "#1B5150", "#123A40"]
    for i, (y, b, h) in enumerate([(IY + 128, 20, 41), (IY + 176, 20, 47), (IY + 236, 18, 52), (IY + 296, 16, 58)]):
        lop_dat(i, y, b, h, -1.72 + i * .36 + .14, LA[i], LA[i + 1], IX, IY + 60, 240 + 68 * i, n=4)
    may_ = giay("#FFFFFF", "#DDF1EE", tu=60, den=330, xuyen=.25, van=.2, sang=.34)
    may2 = giay("#FFFFFF", "#DCEFEC", tu=150, den=330, xuyen=.1, van=.2, sang=.17)
    for k, (x, y, w, z) in enumerate([(700, 196, 130, -1.6), (1040, 274, 120, -1.5), (1150, 120, 170, -.2), (560, 92, 130, -.1)]):
        tam(may(x, y, w, 12 + k), z, may_ if k > 1 else may2, day=.016, vat=.008)
    go = giay("#F2D6A4", "#B88A54", tu=470, den=740, xuyen=0, van=.4)
    for x, y0, y1, z in ((690, 520, 760, .36), (1056, 470, 760, .40), (1204, 560, 760, .46)):
        day_to([(x, y0, z), (x + 4, y1, z)], 4.2, go)
    rr = random.Random(5)
    co = giay("#3F9A66", "#1C5A50", tu=600, den=720, xuyen=.15)
    for k in range(150):                                           # cỏ giấy ở chân
        x = rr.uniform(470, 1300)
        h = rr.uniform(26, 62)
        d = rr.uniform(-16, 16)
        day_to([(x, 728, .5), (x + d * .3, 728 - h * .6, .55), (x + d, 728 - h, .6)], [3.0, 2.2, .5], co)
    for k, (x, y, r, m) in enumerate([(610, 690, 17, "#FFF3D0"), (770, 700, 19, "#FFB8A8"), (900, 696, 15, "#FFF3D0"), (980, 704, 18, "#FFD98C"), (1130, 694, 19, "#FFF3D0"), (1262, 690, 16, "#FFB8A8")]):
        v = giay(m, xuyen=.3)
        for q in range(8):
            luoi(dat(canh_hoa(math.pi / 4 * q, r, r * .62, cong=.15, hat=k * 9 + q), x, y, .72), v, .008)
        cau(x, y, .76, r * .26, giay("#F2A92E", xuyen=0), 10)
    den_truoc(900, 640, 90, "#FFF8E8")
    sang_deu(C, True, "#FFF8E8", 760, "#FFF0C0", loi_(20))
    dung("thieu-nhi-nen")


def chong_chong(ten_, mau):
    bong(ten_, 240, 240, lambda: chong(120, 120, 108, 0, mau), "#a0aaa8", 1.1, ("#FFF8EC", 620))


def dieu():
    """Diều thoi có đuôi nơ, khung 260x520, tâm thân (130, 130)."""
    def ve():
        c = (130, 120)
        dinh = [(130, 16), (222, 112), (130, 262), (38, 112)]
        mau = [DO_, VANG_, XANH_, HONG_]
        for k in range(4):
            a, b = dinh[k], dinh[(k + 1) % 4]
            P = np.zeros((9, 9, 3))
            for i, t in enumerate(np.linspace(0, 1, 9)):
                for j, u in enumerate(np.linspace(0, 1, 9)):
                    x = c[0] + t * (a[0] + (b[0] - a[0]) * u - c[0])
                    y = c[1] + t * (a[1] + (b[1] - a[1]) * u - c[1])
                    P[i, j] = X(x), Y(y), .34 * (1 - t) + .10 * math.sin(u * math.pi) * t
            luoi(P, giay(*mau[k], tam_=c, tu=0, den=130, xuyen=.35, nham=.6, van=.2), .012)
        kim = vang("#F2D08A")
        day_to([(130, 16, .02), (130, 120, .36), (130, 262, .02)], 1.7, kim)
        day_to([(38, 112, .02), (130, 112, .36), (222, 112, .02)], 1.7, kim)
        t = np.linspace(0, 1, 50)
        p = [(130 + 26 * math.sin(q * 9) * q ** .6, 262 + 236 * q, .02) for q in t]
        day_to(p, 1.3, kim)
        for k, j in enumerate((9, 19, 29, 39, 48)):
            x, y, _ = p[j]
            for s in (-1, 1):
                luoi(dat(canh_hoa(0 if s > 0 else math.pi, 24, 20, cong=.2, xe=.12, hat=k), x, y, .04, (0, 0, 14 * (-1) ** k)), giay(*mau[k % 4], tam_=(x, y), tu=0, den=24, xuyen=.3), .01)
    bong("dieu", 260, 520, ve, "#a0aaa8", 1.1, ("#FFF8EC", 620))


# ---------------------------------------------------------------- Vu Lan, rằm tháng Bảy
VX, VY = 440, 290
TIMD = ["#E9BFA6", "#A9758E", "#6A4C80", "#413562", "#27244A", "#141530"]


def chua(x, y, k):
    """Bóng chùa ba tầng mái cong."""
    g = [box(-3, -214, 3, -176)]
    for t, (w, yy, h) in enumerate(((52, 0, 62), (40, -66, 50), (28, -122, 42))):
        g.append(box(-w * .72, yy - h, w * .72, yy))
        g.append(muot([(-w * 1.5, yy - h - 6), (-w * 1.2, yy - h + 2), (-w * .5, yy - h - 2), (w * .5, yy - h - 2), (w * 1.2, yy - h + 2), (w * 1.5, yy - h - 6), (w * .9, yy - h - 12), (w * .5, yy - h - 24), (-w * .5, yy - h - 24), (-w * .9, yy - h - 12)], 6))
    g.append(Point(0, -218).buffer(5))
    return dat_phang(unary_union(g), x, y, k)


def hoa_dang(x, y, z, r, sang=1.0, hat=0):
    """Đèn hoa sen thả sông: cánh giấy hồng sáng từ trong, nến ở giữa."""
    tam(lo_huu_co(x, y + r * .46, r * 1.25, r * .24, 70 + hat, .05, 5, 1), z - .1, giay("#3F7A5E", "#1B3F44", tam_=(x, y), tu=0, den=r * 1.4, xuyen=.15), day=.012, vat=.005)
    for lop, (n, dai, rong, xoe, zz, m1, m2, s) in enumerate([(7, 1.10, .60, 80, 0, "#F0768E", "#FFB48E", .16), (6, 1.10, .58, 56, .08, "#F7959C", "#FFCB98", .32), (5, 1.0, .54, 34, .16, "#FFB8A8", "#FFDFA4", .55)]):
        vl = giay(m1, m2, tu=y - r * .7, den=y + r * .5, xuyen=.4, nham=.65, van=.2, sang=s * sang)
        for k in range(n):
            a = -90 + (k - (n - 1) / 2) * 2 * xoe / max(1, n - 1)
            P = canh_hoa(math.radians(-a), r * dai, r * rong, cong=.10, khum=1.1, xe=-.05, cuong=.14, hat=hat * 40 + lop * 8 + k)
            luoi(dat(P, x, y + r * .42, z + zz - abs(k - (n - 1) / 2) * .012), vl, .010)
    cau(x, y - r * .30, z + .30, r * .11, phat("#FFE2A0", 4 * sang), 12)


def vu_nen():
    C = (VX, VY)
    nen("#3a3260", .6, "#F3CDB4", "#96708E", C, 60, 440, .22)
    mat_trang(VX - 20, VY - 44, 132, -2.05, "#FFF3DC", "#F6CFA8", .42, 5)
    hang_lop(VX, VY, TIMD, 252, 70, 361)
    for i, (y, b, h, nh) in enumerate([(VY + 96, 30, 71, .35), (VY + 124, 22, 74, .2)]):
        g = nui(y, b, h, n=5, nhon=nh)
        if i == 0:
            g = g.union(chua(VX + 118, VY + 106, .62))
        tam(g.intersection(lo_huu_co(VX, VY, 400, 340, 3, .01)), -1.96 + .1 * i, giay(("#8E6E92", "#6A5484")[i], ("#6A5484", "#4A3E6C")[i], tam_=C, tu=60, den=330, xuyen=.1), day=.014, vat=.005)
    for i, (y, b, h) in enumerate([(VY + 168, 5, 21), (VY + 206, 6, 24), (VY + 252, 7, 27), (VY + 306, 8, 31), (VY + 366, 8, 36)]):   # sông
        lop_dat(i, y, b, h, -1.72 + i * .34 + .14, ("#7C6796", "#58497E", "#3E3766", "#2A2950", "#1B1D3E")[i], ("#58497E", "#3E3766", "#2A2950", "#1B1D3E", "#12132B")[i], VX, VY + 60, 240 + 66 * i, n=14, mem=.55)
    for i, (x, y, r, s) in enumerate([(296, 470, 30, 1), (566, 482, 26, 1), (420, 522, 42, 1), (690, 556, 36, .9), (172, 566, 44, .9)]):
        hoa_dang(x, y, -1.15 + .36 * (i // 2), r, s, i)
        den_diem(x, y - r * .2, -1.15 + .36 * (i // 2) + .7, "#FFB070", 1.6 * (r / 30) ** 2, 12)
    rr = random.Random(9)
    lau = giay("#6A5E96", "#2A2850", tu=420, den=760, xuyen=.1)
    for k in range(46):                                            # lau bên phải, chừa chỗ cho giờ
        x = 1290 - abs(rr.gauss(0, 78))
        h = rr.uniform(120, 250)
        d = -rr.uniform(10, 60)
        day_to([(x, 740, .62), (x + d * .2, 740 - h * .5, .66), (x + d * .6, 740 - h * .85, .70), (x + d, 740 - h, .72)], [2.4, 2.0, 1.4, .5], lau)
    sao_dan(44, 12, C, 380, .30, 340)
    sang_deu(C, False, "#E4E0FF", 520, "#FFDCA8", loi_(22))
    dung("vu-lan-nen")


def hoa_dang_roi():
    bong("hoa-dang", 300, 260, lambda: hoa_dang(150, 150, 0, 92, .9, 7), "#5a5078", .55, ("#E8E0FF", 200))


# ---------------------------------------------------------------- Halloween, 31/10
WX, WY = 870, 300
MA = ["#F3A243", "#C2603A", "#7E3550", "#4D244E", "#2D183C", "#170D22"]


def cay_kho(x, y, h, hat):
    r = random.Random(hat)
    g = []

    def nhanh(x, y, a, d, w, lop):
        p = [(x, y)]
        for _ in range(4):
            a += r.uniform(-.24, .24)
            p.append((p[-1][0] + d / 4 * math.cos(a), p[-1][1] + d / 4 * math.sin(a)))
        g.append(_thon(p, w, w * .58, 24))
        if lop:
            for s in (-1, 1) if lop > 1 else (r.choice((-1, 1)), ):
                nhanh(*p[-1], a + s * r.uniform(.35, .8), d * r.uniform(.6, .8), w * .58, lop - 1)
            if r.random() < .8:
                nhanh(*p[2], a - r.choice((-1, 1)) * r.uniform(.6, 1.1), d * .5, w * .4, max(0, lop - 2))
    nhanh(x, y, -math.pi / 2 - .1, h * .36, h * .055, 4)
    return unary_union(g)


def doi(k=1.0):
    nua = muot([(0, -6), (10, -16), (26, -20), (50, -30), (78, -18), (92, 6), (74, 0), (62, 10), (50, 4), (38, 14), (26, 8), (12, 18), (0, 16)], 8)
    return affinity.scale(unary_union([nua, affinity.scale(nua, -1, 1, origin=(0, 0)), Polygon([(-9, -12), (-8, -26), (0, -17), (8, -26), (9, -12)]), Point(0, -6).buffer(9)]).buffer(.5), k, k, origin=(0, 0))


def bi_ngo(x, y, r, z, mat=0, hat=0):
    """Bí ngô giấy múi khế; mat: kiểu mặt khoét, 0 là không khoét."""
    t = np.linspace(-1, 1, 25)
    ho = [(r * max(.02, math.sqrt(max(0, 1 - abs(v) ** 2.3))), r * .78 * v) for v in t]
    vl = giay("#FF9A3C", "#C9471C", tam_=(x - r * .25, y - r * .3), tu=0, den=r * 1.35, xuyen=.25, nham=.6, van=.25, sang=.06)
    tron_xoay(ho, vl, x, y, z, 40, .006, 11, .16)
    day_to([(x, y - r * .70, z), (x + r * .05, y - r * .92, z + .05), (x + r * .20, y - r * 1.10, z + .10)], [r * .12, r * .085, r * .07], giay("#7C9A4E", "#3E5A34", tu=y - r * 1.15, den=y - r * .7, xuyen=.05))
    if not mat:
        return
    q = r / 100
    mm = {1: [Polygon([(-52, -30), (-22, -30), (-36, -56)]), Polygon([(52, -30), (22, -30), (36, -56)]), Polygon([(-8, -4), (8, -4), (0, -20)]),
              Polygon([(-58, 8), (-40, 14), (-32, 26), (-22, 17), (0, 20), (20, 17), (30, 27), (40, 14), (58, 8), (46, 34), (20, 48), (-20, 48), (-46, 34)])],
          2: [Point(-34, -34).buffer(15), Point(34, -34).buffer(15), Polygon([(-6, -6), (6, -6), (0, -16)]), Polygon([(-44, 12), (44, 12), (30, 34), (12, 42), (8, 30), (-8, 30), (-12, 42), (-30, 34)]).buffer(2)],
          3: [muot([(-52, -32), (-36, -50), (-20, -32), (-36, -38)]), muot([(52, -32), (36, -50), (20, -32), (36, -38)]), muot([(-46, 10), (-20, 22), (0, 25), (20, 22), (46, 10), (26, 36), (0, 42), (-26, 36)])]}[mat]
    m = affinity.translate(affinity.scale(unary_union(mm), q, q, origin=(0, 0)), x, y)
    zt = z + r / 100 * 1.10
    tam(m.buffer(r * .022), zt - .015, giay("#8A3414", xuyen=.05), day=.006, vat=.002)
    tam(m, zt, phat("#FFC85A", 1.25), day=.006, vat=.002)
    den_diem(x, y + r * .2, zt + .5, "#FF9A3A", 3.0 * q * q, 20)


def nha_ma(x, y, k, z):
    """Nhà nghiêng mái nhọn, cửa sổ sáng."""
    b = lambda p: dat_phang(Polygon(p).buffer(0), x, y, k, 1, 0)
    khoi = unary_union([b([(-44, 6), (-40, -74), (30, -78), (38, 6)]), b([(-54, -68), (-10, -140), (40, -74)]), b([(18, 6), (20, -104), (58, -106), (60, 6)]), b([(10, -100), (42, -166), (68, -102)]), b([(-32, -98), (-32, -128), (-20, -128), (-20, -108)])])
    cua = unary_union([b([(-28, -56), (-8, -57), (-8, -34), (-28, -33)]), b([(32, -88), (46, -89), (46, -66), (32, -65)]), b([(30, -40), (48, -41), (48, -18), (30, -17)]), b([(-26, 6), (-26, -18), (-16, -26), (-6, -18), (-6, 6)])])
    tam(khoi.difference(cua), z, giay("#4A2348", "#251232", tu=y - 160 * k, den=y, xuyen=.05), day=.022)
    tam(cua.buffer(2), z - .03, giay("#FFC45E", sang=1.3), day=.004)


def ma_nen():
    C = (WX, WY)
    nen("#33203a", .5, "#FFE6B0", "#F09A44", C, 60, 420, .42)
    mat_trang(WX + 20, WY - 10, 172, -2.05, "#FFF0C4", "#FFC163", .9, 8)
    hang_lop(WX, WY, MA, 246, 70, 391)
    for i, (y, b, h) in enumerate([(WY + 134, 26, 81), (WY + 190, 22, 84), (WY + 250, 20, 87), (WY + 316, 16, 92)]):
        them_ = [cay_kho(WX + 300, WY + 250, 330, 6)] if i == 2 else []
        lop_dat(i, y, b, h, -1.72 + i * .36 + .14, MA[i + 1], MA[min(5, i + 2)], WX, WY, 246 + 70 * i, them_, n=5)
        if i == 0:
            nha_ma(WX - 46, WY + 142, .98, -1.50)
    den_ = giay("#35184A", xuyen=.05)
    for k, (x, y, s, g) in enumerate([(WX - 60, WY - 96, .42, -12), (WX + 92, WY - 60, .34, 10), (WX + 24, WY - 140, .26, 4)]):
        tam(dat_phang(doi(), x, y, s, 1, g), -1.9 + .02 * k, den_, day=.01, vat=.003)
    bi_ngo(1002, 648, 78, .62, 1)
    bi_ngo(840, 676, 56, .74, 2)
    bi_ngo(1140, 672, 60, .78, 3)
    bi_ngo(1228, 700, 40, .9, 0)
    bi_ngo(742, 704, 36, .9, 0)
    den_truoc(1000, 620, 70, "#FFD9B0")
    sang_deu(C, True, "#F4DCFF", 480, "#FFBE70", loi_(24))
    dung("halloween-nen")


def doi_bay():
    bong("doi", 200, 70, lambda: tam(affinity.translate(doi(1.0), 100, 36), 0, giay("#5A2E66", "#2E1640", tu=0, den=60, xuyen=.1), day=.012, vat=.006), "#8a7a98", 1.1)


# ---------------------------------------------------------------- Nhà giáo, 20/11
BX, BY = 440, 300
BANG = ["#F4E4B8", "#BDBE86", "#6F8F66", "#3E6450", "#254638", "#13271F"]


def sach(x, y, w, z):
    """Quyển sách mở nhìn hơi từ trên xuống, gáy ở (x, y)."""
    def mat_(s, cao, rong, sau, zz, vl, day=.01):
        u, v = np.meshgrid(np.linspace(0, 1, 26), np.linspace(0, 1, 6), indexing="ij")
        px = x + s * u * rong
        cong = cao * np.sin(np.clip(u, 0, 1) ** .55 * math.pi) * .9 + cao * .18 * (1 - u)
        py = y - cong + v * sau
        luoi(np.stack([X(px), Y(py), z + zz + v * .35 - .04 * u], -1), vl, day)
    for s in (-1, 1):
        mat_(s, 30, w * 1.05, w * .40, -.08, giay("#A8452E", "#6E2619", tam_=(x, y), tu=0, den=w * 1.1, xuyen=.02), .03)
        for k in range(5):
            mat_(s, 34 + 7 * k, w * (1.0 - .012 * k), w * .36, .02 * k, giay("#FFF9EA", "#EAD9B4", tam_=(x, y), tu=w * .1, den=w * 1.1, xuyen=.25, van=.12))
        muc = giay("#7E96A8", xuyen=0)
        for k in range(6):                                         # dòng kẻ
            v = .16 + .12 * k
            p = []
            for u in np.linspace(.14, .88 if k < 5 else .5, 18):
                cong = 62 * math.sin(u ** .55 * math.pi) * .9 + 62 * .18 * (1 - u)
                p.append((x + s * u * w * .952, y - cong + v * w * .36, z + .14 + v * .35 - .04 * u))
            day_to(p, .9, muc)
    tam(Polygon([(x - 5, y - 8), (x + 5, y - 8), (x + 7, y + w * .44), (x, y + w * .40), (x - 7, y + w * .44)]), z + .48, giay("#D9503A", "#9E2A20", tu=y, den=y + w * .5, xuyen=.1), day=.01, vat=.004)


def hac(k=1.0, x=0, y=0, z=0, goc=0, lat=1, m1="#FFFDF4", m2="#F1DDB4"):
    """Hạc giấy gấp: các mặt phẳng nghiêng bắt sáng khác nhau."""
    D = dict(dau=(-118, -64, 0), mo=(-146, -48, 2), gay=(-98, -48, 1), n1=(-22, 20, 6), n2=(24, 19, 4), co=(-34, 8, 0), lung=(0, -14, 16), bung=(0, 40, 0), duoi=(112, -70, 0), hong=(34, 8, 0), ct=(-52, -112, 52), cp=(46, -118, -30), a=(-44, 2, 14), b=(44, 2, 14), a2=(-34, 2, -14), b2=(38, 2, -14))
    c, s = math.cos(math.radians(goc)), math.sin(math.radians(goc))
    def q(t):
        px, py, pz = D[t]
        px *= lat * k
        py *= k
        return (X(x + px * c - py * s), Y(y + px * s + py * c), z + pz * k / 100)
    for i, (ds, m) in enumerate([(("cp", "a2", "b2"), m2), (("duoi", "hong", "bung"), m2), (("duoi", "b", "n2"), m1), (("dau", "co", "bung"), m2), (("dau", "a", "n1"), m1), (("dau", "mo", "gay"), m1), (("a", "b", "bung"), m2), (("ct", "a", "lung"), m1), (("ct", "lung", "b"), m2)]):
        P = [q(t) for t in ds]
        me = bpy.data.meshes.new(ten("hac"))
        me.from_pydata(P, [], [(0, 1, 2)])
        me.materials.append(giay(m, xuyen=.35, nham=.6, van=.15))
        o = bpy.data.objects.new(me.name, me)
        bpy.context.scene.collection.objects.link(o)
        md = o.modifiers.new("d", "SOLIDIFY")
        md.thickness = .012


def gv_nen():
    C = (BX, BY)
    nen("#2c4438", .6, "#FBEBC4", "#DDB877", C, 60, 430, .26)
    tam(Point(BX, BY - 20).buffer(140, 96), -2.05, giay("#FFFBEA", "#FFE3A2", tam_=(BX, BY - 20), tu=0, den=150, sang=.36))
    hang_lop(BX, BY, BANG, 250, 70, 421)
    for i, (y, b, h) in enumerate([(BY + 128, 18, 101), (BY + 176, 18, 104), (BY + 240, 16, 107)]):
        lop_dat(i, y, b, h, -1.72 + i * .36 + .14, BANG[i + 1], BANG[i + 2], BX, BY, 250 + 70 * i, n=4)
    # cành lá vàng hai bên lỗ sáng
    cuong = giay("#8A6430", xuyen=0)
    for k, (x, y, lat, n, L, a, b) in enumerate([(176, 540, -1, 8, 210, "#E9BE62", "#A8742E"), (120, 560, -1, 7, 160, "#DE9346", "#93502A"), (692, 550, 1, 8, 186, "#E9BE62", "#A8742E"), (738, 566, 1, 6, 112, "#DE9346", "#93502A")]):
        truc = [(x + lat * 46 * t ** 1.8, y - L * t, -.50 + .05 * k + .12 * t) for t in np.linspace(0, 1, 14)]
        day_to(truc, [2.2] * 7 + [1.5] * 4 + [1.0] * 3, cuong)
        for q in range(n * 2 + 1):
            t = .12 + .88 * q / (n * 2)
            px, py = x + lat * 46 * t ** 1.8, y - L * t
            g = 90 - lat * 18 * t + (0 if q == n * 2 else (48 if q % 2 else -48))
            dai = (46 - 20 * t) * L / 190
            la_dai(px, py, -.46 + .05 * k + .12 * t + .01 * (q % 2), dai, dai * .46, g, a, b, .15, 60 + k * 20 + q)
    sach(BX, BY + 300, 262, .50)
    # bó cúc giấy bên phải sách, bút chì bên trái
    for i, (x, y, r, a, b) in enumerate([(770, 628, 48, "#FFF8E6", "#F0C98A"), (836, 676, 42, "#FFD98C", "#DE8A3A"), (716, 684, 38, "#FFC9B0", "#D9603E"), (790, 706, 34, "#FFF8E6", "#F0C98A")]):
        for k in range(3):
            la_dai(x, y, .58, r * 1.6, r * .5, 30 + 120 * k + 31 * i, "#7FA06A", "#2F5442", .1, 90 + i * 5 + k)
        hoa_giay(x, y, .70 + .04 * i, r, a, b, 60 + i, 6, (rnd(i, -18, 18), rnd(i + 4, -18, 18)))
    go = [(64, 688), (196, 640)]
    day_to([(*go[0], .8), (*go[1], .86)], 8, giay("#E9A63A", "#C97A22", tu=630, den=700, xuyen=0))
    a = math.atan2(go[1][1] - go[0][1], go[1][0] - go[0][0])
    day_to([(*go[1], .86), (go[1][0] + 22 * math.cos(a), go[1][1] + 22 * math.sin(a), .87)], [8, .8], giay("#F3DDB6", xuyen=0))
    day_to([(go[0][0] - 12 * math.cos(a), go[0][1] - 12 * math.sin(a), .79), (*go[0], .8)], 8.4, giay("#E8786A", xuyen=0))
    for x, y, k, g, l, a, b in ((372, 236, .62, -10, -1, "#FFF7E4", "#E2A65C"), (560, 196, .42, -16, -1, "#F4A07C", "#C4512F")):
        hac(k, x, y, -1.0, g, l, a, b)
    den_truoc(450, 620, 80, "#FFF6E0")
    sang_deu(C, False, "#FFF6E0", 640, "#FFE2A0", loi_(22))
    dung("nha-giao-nen")


def hac_roi(ten_, m1, m2):
    bong(ten_, 300, 240, lambda: hac(1.0, 150, 130, 0, 0, -1, m1, m2), "#a0a69e", 1.15, ("#FFF6E4", 640))


PHAN2 = dict(tn_nen=tn_nen, tr_nen=tr_nen, vu_nen=vu_nen, ma_nen=ma_nen, gv_nen=gv_nen, tim1=lambda: tim_treo("tim-do", "#F0647E", "#C2304F"), tim2=lambda: tim_treo("tim-hong", "#FFC9C4", "#F294A0"), tim3=tim_roi,
             cc1=lambda: chong_chong("chong-do", [DO_, VANG_]), cc2=lambda: chong_chong("chong-xanh", [XANH_, ("#FFF6DA", "#F2D9A0")]), cc3=lambda: chong_chong("chong-hong", [HONG_, VANG_]), dieu=dieu,
             dang=hoa_dang_roi, doi=doi_bay, hac1=lambda: hac_roi("hac-trang", "#FFFDF4", "#EFDDB8"), hac2=lambda: hac_roi("hac-do", "#F59A7C", "#CC5236"))
if __name__ == "__main__":
    K_, MAU = float(sys.argv[2]), int(sys.argv[3])
    for m in (them, dip_le):
        m.K_, m.MAU = K_, MAU
    for p in sys.argv[1].split(","):
        PHAN2[p]()
