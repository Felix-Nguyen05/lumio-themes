"""Trung thu, Giáng sinh, Năm mới."""
from do_vat import *


def hang_lop(cx, cy, mau, r0, buoc, hat, z0=-1.72, dz=.36, meo=(1.15, .95), do=.045, kim=None, vien=None):
    """Các lớp giấy khoét lỗ lồng nhau, sáng dần về tâm. Trả z của từng lớp."""
    n = box(-80, -80, 1360, 800)
    zs = []
    for i, m in enumerate(mau):
        r = r0 + i * buoc
        lo = lo_huu_co(cx, cy, r * meo[0], r * meo[1], hat + i, do, 4, 1.0)
        z = z0 + i * dz
        tam(n.difference(lo), z, giay(m, mau[min(len(mau) - 1, i + 1)], tam_=(cx, cy), tu=r * .86, den=r * 1.75, xuyen=.1, van=.3), day=.018)
        if vien and i < 2:
            tam(lo.buffer(3).difference(lo.buffer(-.5)), z + .03, vien, day=.004, vat=.002)
        zs.append(z)
    return zs


def lop_dat(i, y, bien, hat, z, m, sau, cx, cy, r, them=(), n=4, mem=1.0, van=.3, xuyen=.1, nhon=0):
    g = nui(y, bien, hat, n=n, mem=mem, nhon=nhon)
    for t in them:
        g = g.union(t)
    return tam(g.buffer(6).buffer(-6), z, giay(m, sau, tam_=(cx, cy), tu=r * .8, den=r * 1.8, xuyen=xuyen, van=van), day=.018)


def mat_trang(cx, cy, r, z, mau="#FFE9B0", mau2="#FFC766", sang=.75, hat=3):
    """Trăng giấy: đĩa sáng và vài mảng dán nổi rất nhẹ."""
    tam(Point(cx, cy).buffer(r, 96), z, giay(mau, mau2, tam_=(cx - r * .2, cy - r * .2), tu=0, den=r * 1.15, sang=sang, van=.2))
    rr = random.Random(hat)
    d = Point(cx, cy).buffer(r - 4, 64)
    for k in range(9):
        a, q = rr.uniform(0, 6.28), r * rr.uniform(.1, .8)
        lo = lo_huu_co(cx + q * math.cos(a), cy + q * math.sin(a), r * rr.uniform(.08, .26), r * rr.uniform(.06, .2), hat * 9 + k, .12, 4, .8)
        tam(lo.intersection(d), z + .02, giay(mau2, xuyen=.1, sang=sang * .62), day=.004, vat=.002)


def sao5(cx, cy, r, r2=None, xoay=-90):
    r2 = r2 or r * .42
    return Polygon([(cx + (r if k % 2 == 0 else r2) * math.cos(math.radians(xoay + 36 * k)), cy + (r if k % 2 == 0 else r2) * math.sin(math.radians(xoay + 36 * k))) for k in range(10)])


# ---------------------------------------------------------------- Trung thu
TX, TY = 420, 300
XANH = ["#2F56A8", "#234488", "#1A346D", "#132755", "#0E1C40", "#0A1530"]


def cay_da(x, y, h):
    """Cây đa cổ thụ: tán nhiều cụm, rễ phụ."""
    r = random.Random(4)
    g = [Polygon([(x - h * .10, y), (x - h * .045, y - h * .42), (x + h * .05, y - h * .42), (x + h * .12, y)])]
    for a, l in ((-1.05, .50), (-.45, .46), (.2, .42), (.8, .52), (1.25, .42)):
        p = [(x, y - h * .36), (x + math.sin(a) * h * l * .5, y - h * .36 - math.cos(a) * h * l * .55), (x + math.sin(a) * h * l, y - h * .36 - math.cos(a) * h * l * .8)]
        g.append(LineString(p).buffer(h * .022))
    for k in range(30):
        a = r.uniform(-1.5, 1.5)
        q = r.uniform(.25, .62) * h
        g.append(lo_huu_co(x + math.sin(a) * q * 1.12, y - h * .40 - math.cos(a) * q * .82, h * r.uniform(.09, .15), h * r.uniform(.06, .095), k, .10, 7, .4))
    for k in range(9):
        xx = x + r.uniform(-.46, .46) * h
        if abs(xx - x) > h * .1:
            g.append(LineString([(xx, y - h * .5), (xx + r.uniform(-3, 3), y - r.uniform(.05, .3) * h)]).buffer(h * .006))
    return unary_union(g)


def tt_nen():
    moi(MAU, the_gioi="#1a2a55", manh=.5)
    khung(0, 0, W, H, K_)
    kim = vang("#F2C46A")
    tam(box(-80, -80, 1360, 800), -2.2, giay("#8FB2E8", "#2C4F9E", tam_=(TX, TY), tu=150, den=520, sang=.30))
    mat_trang(TX, TY, 176, -2.0)
    tam(Point(TX, TY).buffer(196, 96).difference(Point(TX, TY).buffer(193, 96)), -1.98, kim, day=.01)
    hang_lop(TX, TY, XANH, 238, 70, 51)
    cx, cy = TX, TY
    # cây đa trước trăng
    tam(cay_da(TX + 72, TY + 168, 250), -1.50, giay("#16305F", "#22468A", tu=TY + 180, den=TY - 90, xuyen=.05), day=.02)
    tho = tho_ngoi(TX - 84, TY + 170, .74)
    tam(tho, -1.42, giay("#16305F", "#2A519A", tu=TY + 180, den=TY + 60, xuyen=.05), day=.03)
    MAYT = [[(-190, 170, -1), (210, 160, 1)], [(-20, 210, -1), (380, 230, 1)], [(-300, 260, 1), (190, 230, -1), (620, 260, 1)], [(-90, 280, -1), (420, 290, 1)], [(-330, 300, 1), (160, 320, 1), (700, 300, -1)]]
    for i in range(5):
        y = TY + 182 + i * 56
        th, xs = [], []
        for dx, w, lat in MAYT[i]:
            a, b = may_cuon(TX + dx, y - w * .12, w, i * 7 + int(dx), lat)
            th.append(a)
            xs += b
        z = -1.72 + i * .36 + .16
        lop_dat(i, y, 11, 80 + i, z, XANH[i], XANH[i + 1], TX, TY + 40, 238 + i * 70, th)
        for q in xs:
            day_to([(a, b, z + .028) for a, b in q], np.linspace(2.1, .8, len(q)).tolist(), kim)
    r = random.Random(8)
    for k in range(46):                                             # sao dập nổi vàng
        x, y = r.uniform(20, 1260), r.uniform(14, 420)
        if math.hypot(x - TX, y - TY) > 330:
            tam(sao5(x, y, r.choice((2.6, 3.4, 5.2)), None, r.uniform(0, 72)), .35, kim, day=.006, vat=.002)
    den_dien(TX + 620, -160, 8, 200, 200, "#DDE8FF", 620, (-.5, -.42, -1))
    den_dien(TX, TY, -.2, 300, 300, "#FFD58A", 20, (0, 0, -1))
    dung("trung-thu-nen")


def tho_ngoi(x, y, k):
    """Thỏ ngồi ngẩng nhìn trăng, quay mặt sang phải."""
    from de import muot, _thon
    g = [muot([(-34, -4), (-40, -22), (-32, -42), (-14, -52), (2, -56), (12, -66), (20, -78), (33, -80), (43, -72), (44, -62), (36, -55), (27, -50), (24, -36), (24, -18), (24, -2), (4, 0), (-18, 0)]),
         _thon([(22, -74), (12, -92), (2, -112), (-2, -122)], 6.2, 2.2), _thon([(28, -76), (24, -98), (22, -116), (24, -126)], 6.0, 2.2),
         Point(-40, -16).buffer(8), box(16, -6, 34, 0).buffer(2.5), box(-26, -6, 6, 0).buffer(3)]
    return affinity.translate(affinity.scale(unary_union(g).buffer(1).buffer(-1), k, k, origin=(0, 0)), x, y)


def tt_sao():
    """Đèn ông sao, khung 300x430, tâm sao (150, 180)."""
    moi(MAU, True, "#2a3a66", .6)
    khung(0, 0, 300, 430, K_)
    c = (150, 180)
    kim = vang("#F2C46A")
    R = 104
    mau = ["#F0342B", "#FF9A1F", "#F0342B", "#FF9A1F", "#F0342B"]
    tamz = .34
    for k in range(5):                                             # mười mặt bóng kính, gờ nổi giữa
        a = math.radians(-90 + 72 * k)
        d = (c[0] + R * math.cos(a), c[1] + R * math.sin(a))
        for s in (-1, 1):
            b = a + s * math.radians(36)
            e = (c[0] + R * .42 * math.cos(b), c[1] + R * .42 * math.sin(b))
            t = np.linspace(0, 1, 9)[:, None, None]
            u = np.linspace(0, 1, 9)[None, :, None]
            A, B, C = (np.array([X(q[0]), Y(q[1]), zz]) for q, zz in ((c, tamz), (d, 0), (e, 0)))
            P = A + (B - A) * t + (C - B) * t * u
            luoi(P, den_giay(mau[k], "#FFC24A" if s < 0 else "#FF7A3A", 1.0 if s < 0 else .62, .35), .004)
        day_to([(*c, tamz + .01), (*d, .01)], 1.5, kim)
        for s in (-1, 1):
            b = a + s * math.radians(36)
            day_to([(*d, .01), (c[0] + R * .42 * math.cos(b), c[1] + R * .42 * math.sin(b), .01)], 1.9, kim)
    v = Point(*c).buffer(R + 15, 96)
    day_to([(c[0] + (R + 13) * math.cos(t), c[1] + (R + 13) * math.sin(t), 0) for t in np.linspace(0, 2 * math.pi, 120)], 2.0, kim)
    tua = giay("#FF7A5A", "#FFD27A", tu=c[1] + R, den=c[1] + R + 90, xuyen=.3, van=.4, sang=.25)
    r = random.Random(3)
    for k in range(5):                                             # tua giấy ở đỉnh sao
        a = math.radians(-90 + 72 * k)
        for q in range(9):
            b = a + r.uniform(-.55, .55)
            L = r.uniform(14, 24)
            p = (c[0] + (R + 13) * math.cos(a), c[1] + (R + 13) * math.sin(a))
            day_to([(*p, .02), (p[0] + L * .6 * math.cos(b), p[1] + L * .6 * math.sin(b), .05), (p[0] + L * math.cos(b), p[1] + L * math.sin(b) + 3, .03)], [1.5, 1.2, .5], tua)
    for s in (-1, 1):
        a = math.radians(90 + 36 * s)
        x0, y0 = c[0] + (R + 13) * math.cos(a), c[1] + (R + 13) * math.sin(a)
        for q in range(12):
            dx = r.uniform(-7, 7)
            L = r.uniform(66, 84)
            day_to([(x0, y0 + 4, .02), (x0 + dx * .5, y0 + L * .5, .04), (x0 + dx, y0 + L, .02)], [1.3, 1.1, .6], tua)
    day_to([(c[0], 0, 0), (c[0], c[1] - R - 12, 0)], 1.1, kim)
    den_dien(520, -160, 7, 200, 200, "#EAF0FF", 420, (-.5, -.42, -1))
    dung("trung-thu-sao")


# ---------------------------------------------------------------- Giáng sinh
GX, GY = 880, 330
THONG = ["#4E8C82", "#33706A", "#225652", "#16403E", "#0E2D2C", "#081E1E"]


def thong(x, y, h, hat):
    """Cây thông cắt giấy: năm tầng, mép răng cưa rủ."""
    r = random.Random(hat)
    g = [box(x - h * .03, y - h * .12, x + h * .03, y)]
    n = 6
    for t in range(n):
        d = y - h * (.10 + .80 * t / n)
        rong = h * (.27 - .036 * t)
        cao = h * (.30 - .012 * t)
        p = [(x, d - cao)]
        for s in (1, -1):
            ds = np.linspace(0, 1, 5)
            q = []
            for k, a in enumerate(ds[1:]):
                q.append((x + s * rong * a * .86, d - cao * (1 - a) ** 1.25 - h * .004))
                q.append((x + s * rong * a, d - cao * (1 - a) ** 1.25 + h * .020 + r.uniform(0, h * .008)))
            p = p + q if s == 1 else p[:1] + p[1:] + [(x, d + h * .012)] + q[::-1]
        g.append(Polygon(p).buffer(0))
    return unary_union(g).buffer(h * .003)


def gs_nen():
    moi(MAU, the_gioi="#1c3a44", manh=.55)
    khung(0, 0, W, H, K_)
    kim = vang("#F2D08A")
    tam(box(-80, -80, 1360, 800), -2.2, giay("#F6E3B4", "#5FA095", tam_=(GX, GY - 60), tu=60, den=420, sang=.42))
    tam(Point(GX, GY - 70).buffer(96, 96), -2.05, giay("#FFF3CF", "#FFE2A0", tam_=(GX, GY - 70), tu=0, den=110, sang=.75))
    hang_lop(GX, GY, THONG, 236, 68, 131)
    tuyet = giay("#FFFFFF", "#CFE6E6", tam_=(GX, GY + 100), tu=60, den=620, xuyen=.2, van=.25)
    tuyet2 = giay("#E6F4F3", "#7FB0AF", tam_=(GX, GY + 100), tu=100, den=640, xuyen=.2, van=.25)
    r = random.Random(12)
    for i in range(5):
        y = GY + 118 + i * 62
        z = -1.72 + i * .36 + .12
        cay = []
        for k in range((9, 8, 6, 4, 3)[i]):
            x = GX + (k - 4) * (92 + 46 * i) + r.uniform(-24, 24) + (40 if i % 2 else 0)
            h = (104 + i * 52) * r.uniform(.78, 1.18)
            R, sau = 236 + 68 * (i + 1), 118 + i * 62   # chỉ đứng trong lòng lỗ giấy, không chọc qua lớp trước
            if abs(x - GX) < 46 + i * 58 or abs(x - GX) + h * .24 > math.sqrt(max(0, R * R * 1.2 - sau * sau)):
                continue
            cay.append(thong(x, y + 24, h, k + i * 11))
        if cay:
            tam(unary_union(cay), z, giay(THONG[i], THONG[i + 1], tam_=(GX, GY + 30), tu=150 + 40 * i, den=420 + 90 * i, xuyen=.08), day=.02)
        tam(nui(y + 14, 13, 140 + i, n=3).buffer(0), z + .11, tuyet if i < 3 else tuyet2, day=.03, vat=.012)
        if i == 1:
            nha_go(GX + 4, y + 22, 1.0, z + .16)
    # ngôi sao trên trời
    tam(sao5(GX, GY - 70, 34, 12), -1.95, kim, day=.03, vat=.012)
    # vòng lá thông mép trên
    la = giay("#1B4A40", "#0F302B", tu=0, den=130, xuyen=.1, van=.4)
    la2 = giay("#2C6A58", "#164036", tu=0, den=130, xuyen=.1, van=.4)
    for k in range(560):
        t = r.random()
        x = -30 + t * 1350
        y = 6 + 34 * math.sin(t * math.pi * 3) ** 2 + r.uniform(-10, 16)
        a = r.uniform(.15, math.pi - .15)
        L = r.uniform(26, 52)
        day_to([(x, y, 1.0 + r.uniform(0, .25)), (x + L * .5 * math.cos(a), y + L * .5 * math.sin(a), 1.2), (x + L * math.cos(a) * 1.05, y + L * math.sin(a), 1.15)], [1.7, 1.4, .4], la if r.random() < .6 else la2)
    den_dien(GX - 560, -160, 8, 200, 200, "#FFF2DC", 640, (.5, -.42, -1))
    den_dien(GX, GY - 40, -.2, 300, 300, "#FFE0A0", 20, (0, 0, -1))
    dung("giang-sinh-nen")


def nha_go(x, y, k, z):
    """Nhà gỗ nhỏ, cửa sổ sáng, mái phủ tuyết."""
    b = lambda a, c, d, e: affinity.translate(affinity.scale(box(a, c, d, e), k, k, origin=(0, 0)), x, y)
    cua = unary_union([b(-34, -44, -16, -22), b(16, -44, 34, -22)])
    ra = b(-7, -38, 7, 0)
    than = b(-46, -56, 46, 4)
    tam(than.difference(cua).difference(ra), z + .06, giay("#7A3B26", "#4A2118", tu=y - 60, den=y, xuyen=.05), day=.03)
    tam(cua.buffer(3), z + .02, giay("#FFD27A", sang=1.5), day=.004)
    tam(ra.buffer(1), z + .03, giay("#C4472E", xuyen=.05, sang=.1), day=.006)
    for q in (b(-26, -44, -24, -22), b(24, -44, 26, -22), b(-34, -34, -16, -32), b(16, -34, 34, -32)):
        tam(q, z + .10, giay("#4A2118", xuyen=0), day=.008, vat=.002)
    mai = affinity.translate(affinity.scale(Polygon([(-62, -50), (-6, -98), (6, -98), (62, -50), (56, -44), (0, -88), (-56, -44)]), k, k, origin=(0, 0)), x, y)
    tam(affinity.translate(affinity.scale(Polygon([(-46, -55), (0, -92), (46, -55)]), k, k, origin=(0, 0)), x, y), z + .05, giay("#6A3020", xuyen=.05), day=.03)
    tam(affinity.translate(affinity.scale(box(24, -104, 36, -74), k, k, origin=(0, 0)), x, y), z + .03, giay("#5A2A1E", xuyen=.05), day=.02)
    tam(mai.buffer(4), z + .14, giay("#F2F8F7", "#CFE2E1", tu=y - 100, den=y - 44), day=.05, vat=.02)


def gs_cau(ten_, mau, mau2, chu=0):
    """Quả châu, khung 150x250, tâm (75, 170) bán kính 48."""
    moi(MAU, True, "#4a5a5a", .7)
    khung(0, 0, 150, 250, K_)
    kim = vang("#F2D08A")
    x, y, r = 75, 170, 48
    t = np.linspace(0, math.pi, 25)
    m = giay(mau, mau2, tu=y - r, den=y + r, xuyen=0, nham=.28, van=.12)
    m.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = .7
    tron_xoay([(r * math.sin(a), r * math.cos(a)) for a in t], m, x, y, 0, 32, 0)
    tron_xoay([(r * .17, r * .96), (r * .19, r * 1.0), (r * .19, r * 1.16), (r * .02, r * 1.18)], kim, x, y, 0, 24, .004)
    for q in range(12):
        a = 2 * math.pi * q / 12
        if math.cos(a) > 0:
            tam(sao5(x + r * .72 * math.sin(a), y, 5.2, 2), r / 100 * math.cos(a) * .72 + .34, kim, day=.004, vat=.001)
    for dy in (-12, 12):
        rr = math.sqrt(r * r - dy * dy) + .6
        day_to([(x + rr * math.sin(a), y + dy, rr / 100 * math.cos(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, 40)], 1.1, kim)
    day_to([(x, 0, 0), (x, y - r * 1.16, 0)], .9, kim)
    den_dien(-240, -160, 7, 220, 220, "#FFF2DC", 420, (.5, -.42, -1))
    dung("giang-sinh-" + ten_)


# ---------------------------------------------------------------- Năm mới
NX, NY = 470, 330
THAN = ["#4A4456", "#35313F", "#26242F", "#1B1A23", "#13131A", "#0C0C12"]


def pho(y, hat, w0, h0, h1, x0=-40, x1=1320, dac=()):
    """Dãy nhà cao tầng; trả khối và các ô cửa sáng."""
    r = random.Random(hat)
    g, cua = [box(x0, y, x1, 760)], []
    x = x0
    while x < x1:
        w = w0 * r.uniform(.7, 1.5)
        h = r.uniform(h0, h1)
        k = r.random()
        g.append(box(x, y - h, x + w, y + 2))
        if k < .25:
            g.append(box(x + w * .2, y - h - h * .10, x + w * .8, y - h + 1))
        elif k < .4:
            g.append(Polygon([(x, y - h + 1), (x + w, y - h + 1), (x + w, y - h - h * .16)]))
        elif k < .5:
            g.append(box(x + w * .47, y - h - h * .22, x + w * .53, y - h + 1))
        o = max(2.4, w0 * .055)
        for a in np.arange(x + o * 1.6, x + w - o * 2, o * 2.6):
            for b in np.arange(y - h + o * 1.6, min(y, 720) - o, o * 3.1):
                if r.random() < .26:
                    cua.append(box(a, b, a + o, b + o * 1.25))
        x += w + r.uniform(1, w0 * .25)
    return unary_union(g + list(dac)), MultiPolygon(cua)


def nm_nen():
    moi(MAU, the_gioi="#3a3442", manh=.5)
    khung(0, 0, W, H, K_)
    kim = vang("#F0CE8C")
    tam(box(-80, -80, 1360, 800), -2.2, giay("#FFE2AE", "#6A5064", tam_=(NX, NY + 60), tu=60, den=440, sang=.40))
    hang_lop(NX, NY, THAN, 246, 70, 171, meo=(1.22, .92), vien=kim)
    # tháp sen và tháp cao giữa vầng sáng
    tb = Polygon([(NX + 40, NY + 190), (NX + 30, NY + 60), (NX + 36, NY - 30), (NX + 52, NY - 96), (NX + 60, NY - 126), (NX + 66, NY - 96), (NX + 82, NY - 24), (NX + 86, NY + 60), (NX + 80, NY + 190)]).buffer(2)
    dia = affinity.rotate(Point(NX + 92, NY - 12).buffer(17).intersection(box(0, NY - 30, 2000, NY - 9)), 0)
    lm = [box(NX - 90 + d, NY + 190 - h, NX - 90 + d + 13, NY + 200) for d, h in ((0, 150), (14, 210), (28, 262), (42, 236), (56, 184), (70, 140))]
    lm.append(box(NX - 58, NY - 120, NX - 55, NY - 60))
    khoi, cua = pho(NY + 190, 5, 34, 26, 88, NX - 330, NX + 360)
    vien_ = Point(NX, NY).buffer(330, 64)
    for g, z, m1, m2 in ((unary_union([tb, dia, *lm]).union(khoi), -1.50, "#5C4F62", "#2C2834"),):
        tam(g, z, giay(m1, m2, tu=NY - 60, den=NY + 210, xuyen=.05), day=.02)
        tam(cua, z + .025, giay("#FFD27A", sang=1.2), day=.004, vat=.001)
    for i in range(1, 4):
        y = NY + 176 + i * 66
        khoi, cua = pho(y, 30 + i, 42 + i * 20, 20 + i * 10, 74 + i * 24)
        z = -1.72 + i * .36 + .12
        tam(khoi, z, giay(THAN[i], THAN[i + 1], tam_=(NX, NY + 60), tu=160 + 50 * i, den=460 + 90 * i, xuyen=.05), day=.02)
        cs = [c for c in cua.geoms if random.Random(int(c.bounds[0] * 7 + c.bounds[1])).random() < (.75 if abs(c.bounds[0] - NX) < 420 else .35)]
        tam(MultiPolygon(cs), z + .025, giay("#FFC468", sang=.95), day=.004, vat=.001)
    r = random.Random(4)
    for k in range(70):                                             # giấy vụn dát vàng
        x, y = r.uniform(0, 1280), r.uniform(0, 300)
        if math.hypot((x - NX) / 1.2, y - NY) > 300:
            q = affinity.rotate(box(x - 3, y - 1.4, x + 3, y + 1.4) if k % 2 else Point(x, y).buffer(2.1), r.uniform(0, 180))
            tam(q, .34, kim, day=.004, vat=.001)
    den_dien(NX + 620, -160, 8, 200, 200, "#FFF0DC", 560, (-.5, -.42, -1))
    den_dien(NX, NY, -.2, 300, 300, "#FFD58A", 18, (0, 0, -1))
    dung("nam-moi-nen")


PHAN = dict(tt_nen=tt_nen, tt_sao=tt_sao, gs_nen=gs_nen, gs_do=lambda: gs_cau("do", "#D6302C", "#8E1420"), gs_vang=lambda: gs_cau("vang", "#F0C878", "#B0813A"),
            nm_nen=nm_nen)
if __name__ == "__main__":
    K_, MAU = float(sys.argv[2]), int(sys.argv[3])
    for p in sys.argv[1].split(","):
        PHAN[p]()
