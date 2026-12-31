"""Đồ vật giấy dùng chung cho các tranh."""
from giay import *


class Mai:
    """Hoa năm cánh: mai vàng hoặc đào hồng, chung vật liệu để dựng nhanh."""
    def __init__(self, canh="#FFC21F", canh2="#FFD750", nhuy="#F08A1E", dau="#B5341A", dai_="#5C7A2B", go="#4A2A1A"):
        self.vl = [giay(canh, van=.35, xuyen=.35, nham=.6), giay(canh2, van=.35, xuyen=.35, nham=.6)]
        self.nhuy, self.dau, self.dai, self.go = giay(nhuy, xuyen=0), giay(dau, xuyen=0), giay(dai_, xuyen=.1), giay(go, xuyen=0, van=.8)

    def hoa(self, x, y, z, r, nghieng=(0, 0), xoay=0, hat=0, no=1.0, canh=5):
        rr = random.Random(hat)
        rot = (nghieng[0], nghieng[1], 0)
        for k in range(canh):
            g = 2 * math.pi * k / canh + math.radians(xoay) + rr.uniform(-.06, .06)
            P = canh_hoa(g, r * rr.uniform(.95, 1.05), r * 1.06 * (no * .3 + .7), cong=.20 + (1 - no) * .9, khum=.55, xe=.05, hat=hat * 9 + k)
            P[..., 2] += (k % 2) * r * .035
            luoi(dat(P, x, y, z, rot), self.vl[rr.random() < .35], .010)
        n = 14
        for k in range(n):
            g = 2 * math.pi * k / n + rr.uniform(-.15, .15)
            d = r * rr.uniform(.26, .42)
            P = np.array([[0, 0, r * .04], [d * .55 * math.cos(g), d * .55 * math.sin(g), r * .16], [d * math.cos(g), d * math.sin(g), r * rr.uniform(.17, .25)]])
            Q = dat(P, x, y, z, rot)
            pts = [((q[0] * 100 + W / 2), (H / 2 - q[1] * 100), q[2]) for q in Q]
            day_to(pts, max(.45, r * .013), self.nhuy)
            cau(*pts[-1], max(.8, r * .034), self.dau, 6)
        q = dat(np.array([[0, 0, r * .06]]), x, y, z, rot)[0]
        cau(q[0] * 100 + W / 2, H / 2 - q[1] * 100, q[2], r * .085, self.dai, 8)

    def nu(self, x, y, z, r, huong, hat=0):
        """Nụ: ba cánh khép và đài."""
        for k in range(3):
            P = canh_hoa(0, r * 1.5, r * 1.15, cong=.12, khum=1.6, xe=0, cuong=.25, hat=hat + k)
            luoi(dat(P, x, y, z + .02 * k, (-55 + 55 * k, 0, 0)) if False else _quay(P, x, y, z, huong, (k - 1) * 62), self.vl[k % 2], .010)
        for k in range(3):
            P = canh_hoa(0, r * .6, r * .5, cong=.3, khum=1, xe=0, cuong=.4, hat=hat + 7 + k)
            luoi(_quay(P, x, y, z + .03, huong, (k - 1) * 70), self.dai, .010)

    def canh(self, diem, r0, r1, z, hat=0, nhanh=7, day_nhanh=70):
        """Cành gầy, gấp khúc; trả các đầu nhánh (x, y, hướng)."""
        rr = random.Random(hat)
        d = np.array(diem, float)
        t = np.linspace(0, 1, 60)
        i = np.linspace(0, 1, len(d))
        x, y = np.interp(t, i, d[:, 0]), np.interp(t, i, d[:, 1])
        for a in (x, y):                                    # bo góc nhẹ
            a[1:-1] = (a[:-2] + 2 * a[1:-1] + a[2:]) / 4
        g = np.array([rr.uniform(-1, 1) for _ in t])
        r = r0 + (r1 - r0) * t ** .8 + g * r0 * .10
        day_to([(a, b, z + .03 * math.sin(c * 9)) for a, b, c in zip(x, y, t)], list(r), self.go)
        dau = []
        for k in range(nhanh):
            j = int((.16 + .80 * k / nhanh) * 59) + rr.randint(-1, 1)
            dx, dy = x[min(59, j + 2)] - x[j - 2], y[min(59, j + 2)] - y[j - 2]
            h = math.atan2(dy, dx) + (1 if k % 2 else -1) * rr.uniform(.6, 1.05)
            dl = day_nhanh * rr.uniform(.6, 1.25) * (1.1 - .5 * j / 59)
            p = [(x[j], y[j])]
            for q in range(4):
                h += rr.uniform(-.32, .32)
                p.append((p[-1][0] + dl / 4 * math.cos(h), p[-1][1] + dl / 4 * math.sin(h)))
            day_to([(a, b, z + .02 * q) for q, (a, b) in enumerate(p)], list(np.linspace(r[j] * .55, r1 * .7, 5)), self.go)
            dau.append((*p[-1], h, p[2]))
        dau.append((x[-1], y[-1], math.atan2(y[-1] - y[-3], x[-1] - x[-3]), (x[-5], y[-5])))
        return dau


def _quay(P, x, y, z, huong, lan):
    """Quay quanh trục dài của cánh rồi hướng theo góc trên mặt tranh (y xuống)."""
    a = math.radians(lan)
    Q = P.copy()
    Q[..., 1], Q[..., 2] = P[..., 1] * math.cos(a) - P[..., 2] * math.sin(a), P[..., 1] * math.sin(a) + P[..., 2] * math.cos(a)
    return dat(Q, x, y, z, (0, 0, -math.degrees(huong)))


def tron_xoay(ho, vl, x, y, z, mui=48, day=.008, gan=0, sau=0.0):
    """Mặt tròn xoay quanh trục đứng: ho = [(bán kính, cao)], điểm ảnh, cao tính lên trên. gan: số múi, sau: độ phồng múi."""
    a = np.linspace(0, 2 * math.pi, mui * 4 + 1)[None, :]
    ho = np.array(ho, float)
    R, C = ho[:, :1], ho[:, 1:]
    k = 1 + (sau * (np.abs(np.sin(a * gan / 2)) - .6) if gan else 0)
    P = np.stack(np.broadcast_arrays(R * np.sin(a) * k, C, R * np.cos(a) * k), -1)
    return luoi(dat(P, x, y, z), vl, day)


def long_den(x, y, z, r, cao=.82, than="#D3201C", sang=.85, mau_sang="#FF8A35", kim=None, day_len=0, tua=1.0, gan=16):
    """Đèn lồng tròn múi khế: thân giấy sáng từ trong, đai và tua vàng. y là tâm thân."""
    kim = kim or vang()
    t = np.linspace(-1, 1, 25)
    ho = [(r * math.sqrt(max(.0, 1 - (.93 * v) ** 2)) ** .9, r * cao * v) for v in t]
    th = den_giay(than, mau_sang, sang)
    tron_xoay(ho, th, x, y, z, 32, .006, gan, .07)
    for s in (1, -1):
        c = r * cao
        tron_xoay([(r * .02, s * c * 1.13), (r * .36, s * c * 1.13), (r * .40, s * c * 1.06), (r * .40, s * c * .97), (r * .34, s * c * .92)], kim, x, y, z, 24, .01)
    for g in range(gan):                                      # nan vàng mảnh
        a = 2 * math.pi * g / gan
        if math.cos(a) < -.05:
            continue
        p = [(x + q[0] * 1.0 * math.sin(a) * .985, y - q[1], z + q[0] * math.cos(a) / 100 * .985 + .004) for q in ho[1:-1]]
        day_to(p, max(.5, r * .009), kim)
    if day_len:
        day_to([(x, y - r * cao * 1.1, z), (x, y - r * cao - day_len, z)], max(.8, r * .014), kim)
        cau(x, y - r * cao * 1.22, z, r * .07, kim, 10)
    if tua:
        y0 = y + r * cao * 1.13
        cau(x, y0 + r * .10, z, r * .095, kim, 12)
        tu = giay("#F2B23C", xuyen=.2, van=.4, sang=.15)
        rr = random.Random(int(x))
        for k in range(26):
            a = 2 * math.pi * k / 26
            q = r * .085
            L = r * tua * rr.uniform(.86, 1.0)
            day_to([(x + q * .6 * math.sin(a), y0 + r * .17, z + q * .6 * math.cos(a) / 100), (x + q * 1.05 * math.sin(a), y0 + r * .17 + L * .5, z + q * math.cos(a) / 100),
                    (x + q * 1.3 * math.sin(a), y0 + r * .17 + L, z + q * 1.2 * math.cos(a) / 100)], max(.5, r * .013), tu)


def may_cuon(x, y, w, hat=0, lat=1):
    """Mây cuộn kiểu chạm đình: ba cụm cung tròn chồng nhau, đuôi kéo dài. Trả hình phẳng và các đường xoắn."""
    r = random.Random(hat)
    ds = [(0, 0, .20), (-.20, .055, .145), (.21, .05, .155), (.37, .10, .10), (-.36, .105, .095), (.02, .10, .17)]
    g = [Point(x + lat * a * w, y + b * w).buffer(c * w * r.uniform(.93, 1.05), 48) for a, b, c in ds]
    duoi = LineString([(x - lat * .56 * w, y + .175 * w), (x + lat * .62 * w, y + .175 * w)]).buffer(.028 * w, 24)
    than = unary_union([*g, duoi]).difference(box(x - 2 * w, y + .203 * w, x + 2 * w, y + 2 * w))
    than = than.buffer(-.012 * w, 24).buffer(.024 * w, 24).buffer(-.012 * w, 24)
    xoan = []
    for a, b, c in ds[:3]:
        cx, cy, R = x + lat * a * w, y + b * w, c * w * .80
        t = np.linspace(0, 2.35 * math.pi, 70)
        q = R * (1 - t / t[-1]) ** .85 + R * .10
        xoan.append(np.c_[cx - lat * q * np.cos(t + .3), cy - q * np.sin(t + .3)])
    return than, xoan
