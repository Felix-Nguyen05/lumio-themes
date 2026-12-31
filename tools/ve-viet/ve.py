"""Do ve chung cho tranh nen theme: hinh SVG dung bang ma, resvg ve o 2560x1440 roi thu con 1280x720. Khong dung anh ngoai."""
import io, math, random
import numpy as np
import resvg_py
import shapely
from shapely import affinity
from shapely.geometry import LineString, Polygon
from PIL import Image

W, H = 1280, 720


def so(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def duong(p, dong=True):
    return "M" + "L".join(f"{so(x)} {so(y)}" for x, y in p) + ("Z" if dong else "")


def cong(p, n=10, dong=False):
    """Duong cong Catmull-Rom qua cac diem."""
    p = [tuple(map(float, q)) for q in p]
    a = [p[-1], *p, p[0], p[1]] if dong else [p[0], *p, p[-1]]
    ra = []
    for i in range(1, len(a) - 2):
        p0, p1, p2, p3 = map(np.array, a[i - 1:i + 3])
        for k in range(n):
            t = k / n
            ra.append(tuple(.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)))
    return ra if dong else ra + [p[-1]]


def net(p, day):
    """Net but thanh dam: day(t) la nua be day o t = 0..1. Tra da giac."""
    p = np.array(p, float)
    d = np.gradient(p, axis=0)
    d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]
    n = np.stack([-d[:, 1], d[:, 0]], 1)
    b = np.array([day(i / (len(p) - 1)) for i in range(len(p))])[:, None]
    return [*map(tuple, p + n * b), *map(tuple, (p - n * b)[::-1])]


def hinh(g):
    """Path cua mot hinh shapely, ca lo."""
    ds = [g] if g.geom_type == "Polygon" else [x for x in getattr(g, "geoms", []) if x.geom_type == "Polygon"]
    return "".join(duong(list(v.coords)[:-1]) for q in ds if not q.is_empty for v in (q.exterior, *q.interiors))


def P(d, fill="none", **k):
    return f'<path d="{d}" fill="{fill}"' + "".join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items()) + "/>"


def ra(than, dinh, rac=3, hat=3):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W * 2}" height="{H * 2}"><defs>{dinh}</defs>{than}</svg>'
    im = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg)))).convert("RGB")
    a = np.asarray(im, np.float32).reshape(H, 2, W, 2, 3).mean((1, 3))
    a += np.random.default_rng(hat).uniform(-rac / 2, rac / 2, (H, W, 1))      # rac nhe mot muc: dai mau khong thanh vet
    return Image.fromarray(np.clip(a + .5, 0, 255).astype("uint8"))


def nen_doc(id, *moc):
    return f'<linearGradient id="{id}" x1="0" y1="0" x2="0" y2="1">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in moc) + "</linearGradient>"


def tam(id, *moc, **k):
    return f'<radialGradient id="{id}"' + "".join(f' {a}="{v}"' for a, v in k.items()) + ">" + "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in moc) + "</radialGradient>"


NEN = f'<rect width="{W}" height="{H}" fill="url(#nen)"/>'


# ---- Gach bong: o gach xi mang hoa, hoa van tu ve

def gach_bong(m):
    c = 160
    def canh(r0, r1, b, goc, mau, **k):
        g = affinity.rotate(Polygon(cong([(r0, 0), ((r0 + r1) * .45, b), (r1, 0), ((r0 + r1) * .45, -b)], 10, True)), goc, origin=(0, 0))
        return P(hinh(g), mau, **k)
    # huy hieu o goc bon vien gach
    huy = f'<circle r="58" fill="{m["b"]}"/><circle r="51" fill="none" stroke="{m["a"]}" stroke-width="3"/>'
    huy += "".join(canh(9, 45, 9.5, g, m["c"]) for g in range(0, 360, 45)) + "".join(canh(24, 47, 4, g + 22.5, m["d"]) for g in range(0, 360, 45))
    huy += f'<circle r="10" fill="{m["d"]}"/><circle r="4" fill="{m["a"]}"/>'
    # giua vien gach
    giua = "".join(P(hinh(affinity.rotate(Polygon(cong([(12, 0), (34, 17), (70, 0), (34, -17)], 10, True)), g, origin=(0, 0))), m["c"]) for g in range(0, 360, 90))
    giua += "".join(canh(24, 58, 6, g, m["a"]) for g in range(0, 360, 90))
    giua += "".join(canh(10, 40, 7, g, m["d"]) for g in range(45, 360, 90))
    giua += f'<rect x="-9" y="-9" width="18" height="18" transform="rotate(45)" fill="{m["b"]}"/>'
    vien = f'<rect x="{-c / 2}" y="{-c / 2}" width="{c}" height="{c}" fill="none" stroke="{m["v"]}" stroke-width="1.6"/>'
    d = nen_doc("nen", (0, m["a"]), (1, m["a"])) + f'<g id="h">{huy}</g><g id="g">{giua}</g><g id="v">{vien}</g>'
    d += tam("s", (0, m["s"], m["so"]), (1, m["s"], 0), cx=.72, cy=.1, r=.95) + tam("t", (.45, m["t"], 0), (1, m["t"], m["to"]), cx=.62, cy=.4, r=.85)
    r = random.Random(4)
    t = NEN
    for i in range(-1, 10):         # moi vien lech mau mot chut nhu gach that
        for j in range(-1, 6):
            t += f'<rect x="{i * c + 20}" y="{j * c - 40}" width="{c}" height="{c}" fill="{r.choice((m["s"], m["t"]))}" opacity="{r.uniform(0, m["lech"]):.3f}"/>'
    for i in range(-1, 10):
        for j in range(-1, 6):
            x, y = i * c + 20, j * c - 40
            t += f'<use xlink:href="#g" x="{x + c / 2}" y="{y + c / 2}"/><use xlink:href="#v" x="{x + c / 2}" y="{y + c / 2}"/>'
    for i in range(-1, 10):
        for j in range(-1, 6):
            t += f'<use xlink:href="#h" x="{i * c + 20}" y="{j * c - 40}"/>'
    return ra(t + f'<rect width="{W}" height="{H}" fill="url(#s)"/><rect width="{W}" height="{H}" fill="url(#t)"/>', d)


# ---- Gom xanh: sen ve mau lam tren men trang

def gom_xanh(m):
    r = random.Random(9)
    dn, t = [], []
    def canh_sen(x, y, goc, dai, rong, cong_=0., do=1.):
        """Mot canh sen: mut dam, cuong nhat, vien net but va ba gan."""
        i = f"c{len(dn)}"
        p = [(0, 0), (rong * .62, -dai * .3), (rong * .92, -dai * .62), (rong * .42, -dai * .9), (0, -dai), (-rong * .42, -dai * .9), (-rong * .92, -dai * .62), (-rong * .62, -dai * .3)]
        p = [(a + cong_ * (b / dai) ** 2 * dai * .3, b) for a, b in cong(p, 8, True)]
        a = math.radians(goc)
        def xoay(q):
            return [(x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)) for u, v in q]
        dinh = xoay([(cong_ * dai * .3, -dai)])[0]
        dn.append(f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{so(x)}" y1="{so(y)}" x2="{so(dinh[0])}" y2="{so(dinh[1])}"><stop offset=".12" stop-color="{m["muc"]}" stop-opacity="{.05 * do * m["dam"]}"/><stop offset=".62" stop-color="{m["muc"]}" stop-opacity="{.22 * do * m["dam"]}"/><stop offset="1" stop-color="{m["muc"]}" stop-opacity="{.78 * do * m["dam"]}"/></linearGradient>')
        q = xoay(p)
        s = P(duong(q), m["men"]) + P(duong(q), f"url(#{i})")
        nua = len(q) // 2
        s += P(duong(net(q[:nua + 1], lambda t: .5 + 1.5 * t)), m["muc"], opacity=.85 * do) + P(duong(net(q[nua:] + q[:1], lambda t: 2 - 1.6 * t)), m["muc"], opacity=.85 * do)
        for k in (-.42, -.14, .14, .42):
            g = xoay([(k * rong * math.sin(math.pi * min(1, .15 + u * .8)) + cong_ * u * u * dai * .3, -dai * u) for u in np.linspace(.3, .93, 12)])
            s += P(duong(net(g, lambda t: .2 + .75 * t)), m["muc"], opacity=.42 * do)
        return s
    def bong(x, y, z, do=1.):
        s = ""
        for g, d, w, c in ((0, 178, 44, 0), (-78, 128, 34, -.5), (78, 128, 34, .5), (-58, 150, 40, -.35), (58, 150, 40, .35), (-36, 166, 42, -.2), (36, 166, 42, .2), (-14, 176, 42, 0), (15, 174, 42, 0)):
            s += canh_sen(x, y, g, d * z, w * z, c, do)
        for g, d, w, c in ((-66, 104, 36, .35), (66, 104, 36, -.35), (-42, 122, 40, .25), (42, 122, 40, -.25), (-20, 132, 40, .1), (20, 132, 40, -.1), (0, 126, 42, 0)):
            s += canh_sen(x, y + 8 * z, g, d * z, w * z, c, do)
        return s
    def nu(x, y, z, g0, do=1.):
        return "".join(canh_sen(x, y, g0 + g, d * z, w * z, 0, do) for g, d, w in ((-20, 104, 25), (20, 104, 25), (-7, 116, 28), (8, 112, 27)))
    def cuong(p, day):
        q = cong(p, 14)
        s = P(duong(net(q, lambda t: day * (.75 + .35 * t))), m["men"]) + P(duong(net(q, lambda t: day * (.75 + .35 * t))), m["muc"], opacity=.5)
        for i in range(6, len(q) - 4, 5):          # gai nho cua cuong sen
            s += f'<circle cx="{so(q[i][0] + (day + .5) * (1 if i % 2 else -1))}" cy="{so(q[i][1])}" r="1" fill="{m["muc"]}" opacity=".6"/>'
        return s
    def la(x, y, rx, ry, goc, do=1.):
        """La sen nhin nghieng: mep luon, gan toa tu tam, dam dan ra mep."""
        i = f"l{len(dn)}"
        dn.append(f'<radialGradient id="{i}" cx=".5" cy=".42" r=".62"><stop offset="0" stop-color="{m["muc"]}" stop-opacity="{.08 * do * m["dam"]}"/><stop offset=".6" stop-color="{m["muc"]}" stop-opacity="{.3 * do * m["dam"]}"/><stop offset="1" stop-color="{m["muc"]}" stop-opacity="{.74 * do * m["dam"]}"/></radialGradient>')
        ph = r.uniform(0, 6)
        mep = [(rx * math.cos(u) * (1 + .035 * math.sin(7 * u + ph)), ry * math.sin(u) * (1 + .06 * math.sin(5 * u + ph)) + 5 * math.sin(3 * u + ph)) for u in np.linspace(0, 2 * math.pi, 120, False)]
        s = P(duong(mep), m["men"]) + P(duong(mep), f"url(#{i})") + P(duong(net(mep + mep[:2], lambda t: 1.3 + .8 * math.sin(9 * t + ph))), m["muc"], opacity=.8 * do)
        for k in range(17):
            u = 2 * math.pi * k / 17 + .1
            e = (rx * .93 * math.cos(u), ry * .93 * math.sin(u))
            q = cong([(rx * .05 * math.cos(u), -ry * .12 + ry * .05 * math.sin(u)), (e[0] * .5 + 5 * math.sin(k), e[1] * .5 - ry * .1), e], 10)
            s += P(duong(net(q, lambda t: 1.2 - .85 * t)), m["muc"], opacity=.5 * do)
        s += f'<ellipse cx="0" cy="{so(-ry * .12)}" rx="{so(rx * .07)}" ry="{so(ry * .08)}" fill="{m["muc"]}" opacity="{.55 * do}"/>'
        return f'<g transform="translate({x} {y}) rotate({goc})">{s}</g>'
    # mat nuoc: vai net but ngang
    for y, x0, x1, o in ((676, 180, 520, .3), (694, 250, 640, .22), (660, 880, 1260, .26), (700, 860, 1190, .3), (640, 1130, 1290, .2)):
        t.append(P(duong(net(cong([(x0, y), ((x0 * 2 + x1) / 3, y - 4), ((x0 + x1 * 2) / 3, y + 4), (x1, y)], 12), lambda u: .2 + 1.5 * math.sin(math.pi * u))), m["muc"], opacity=o))
    t.append(cuong([(1168, 740), (1186, 560), (1172, 380), (1196, 236)], 3.2))
    t.append(cuong([(980, 740), (962, 640), (972, 500)], 4))
    t.append(cuong([(560, 740), (590, 640), (560, 540)], 3.4))
    t.append(cuong([(300, 740), (286, 560), (330, 420)], 2.6))
    t.append(la(1120, 640, 196, 62, -4, .8))
    t.append(la(560, 566, 206, 74, 5))
    t.append(la(800, 690, 150, 44, -3, .7))
    t.append(nu(1196, 240, 1.05, 8))
    t.append(nu(330, 424, .8, 12, .8))
    t.append(bong(968, 486, 1.42))
    d = nen_doc("nen", (0, m["nen"][0]), (.55, m["nen"][1]), (1, m["nen"][2])) + "".join(dn)
    d += tam("s", (0, m["s"], m["so"]), (1, m["s"], 0), cx=.3, cy=.06, r=.6) + tam("q", (0, m["men"], .9), (1, m["men"], 0))
    return ra(NEN + f'<rect width="{W}" height="{H}" fill="url(#s)"/>' + "".join(t), d)


# ---- Vuon la: trau ba, la chuoi, la co

def _la_trau_ba():
    """Hai nua la trau ba cao 100, cuong o (0, 0), chop o (0, -100)."""
    p = cong([(0, 4), (20, 17), (43, 10), (57, -14), (56, -42), (40, -70), (18, -90), (0, -104), (-18, -90), (-40, -70), (-56, -42), (-57, -14), (-43, 10), (-20, 17)], 10, True)
    la = Polygon(p).buffer(0)
    for y, g, dai, z in ((-4, 8, 70, 4.6), (-19, -6, 70, 5), (-34, -18, 68, 5), (-49, -30, 62, 4.6), (-63, -42, 52, 4)):
        for h in (1, -1):
            a = math.radians(g)
            q = [(h * u * math.cos(a), y + u * math.sin(a)) for u in np.linspace(17, dai, 12)]
            la = la.difference(Polygon(net(q, lambda t: .7 + z * t ** 1.25)).buffer(0))
    for y, g, u in ((-12, 2, 13), (-28, -12, 15), (-43, -24, 14), (-57, -36, 11)):       # lo nho sat gan giua
        for h in (1, -1):
            a = math.radians(g)
            la = la.difference(affinity.translate(affinity.rotate(affinity.scale(shapely.Point(0, 0).buffer(1), 4.4, 1.5), h * g), h * u * math.cos(a), y + u * math.sin(a)))
    return la


def _la_chuoi(cong_, rach):
    """La chuoi dai 100, uon theo cong_."""
    r = random.Random(rach)
    p = [(0, 0), (9, -8), (15, -30), (16, -55), (12, -80), (0, -100), (-12, -80), (-16, -55), (-15, -30), (-9, -8)]
    la = Polygon(cong(p, 10, True)).buffer(0)
    for _ in range(9):
        y, h, d = r.uniform(-86, -20), r.choice((1, -1)), r.uniform(6, 14)
        q = [(h * u, y - (u - 3) * .55) for u in np.linspace(18 - d, 20, 8)]
        la = la.difference(Polygon(net(q, lambda t: .15 + .9 * t)).buffer(0))
    return shapely.transform(la, lambda a: np.stack([a[:, 0] + cong_ * (a[:, 1] / 100) ** 2, a[:, 1] + .1 * abs(cong_) * (a[:, 1] / 100) ** 2], 1))


def vuon_la(m):
    dn, t = [], []
    def dat(la, x, y, z, goc, tong, gan, cong_=0.):
        """Hai nua la hai sac do, gan giua sang, bong mo phia duoi."""
        a, b, g = m["tong"][tong]
        n = len(dn)
        dn.append(f'<linearGradient id="a{n}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{b}"/><stop offset="1" stop-color="{a}"/></linearGradient>')
        song = LineString([(cong_ * u * u, -(100 - .1 * abs(cong_) * u) * u) for u in np.linspace(-.3, 1.15, 30)])
        nua = Polygon([*song.coords, (300, -120), (300, 60)]).buffer(0)
        s = f'<g filter="url(#bong)" opacity="{m["bong"]}">{P(hinh(la), m["den"])}</g>'
        s += P(hinh(la), f"url(#a{n})") + P(hinh(la.intersection(nua)), g, opacity=m["nua"])
        for q, w in gan:
            s += P(duong(net(q, lambda t, w=w: w * (1.15 - t))), m["gan"], opacity=m["go"])
        t.append(f'<g transform="translate({x} {y}) rotate({goc}) scale({z})">{s}</g>')
    trau = _la_trau_ba()
    gan_trau = [([(0, -100 * u) for u in np.linspace(-.04, .98, 20)], .95)] + [([(h * u * math.cos(math.radians(g)), y + u * math.sin(math.radians(g))) for u in np.linspace(0, d, 10)], .42)
        for y, g, d in ((2, 14, 40), (-11, 1, 50), (-26, -12, 50), (-41, -24, 47), (-56, -36, 40), (-71, -48, 24)) for h in (1, -1)]
    def chuoi(c, rach):
        gan = [([(c * u * u, -(100 - .1 * abs(c) * u) * u) for u in np.linspace(0, .98, 24)], .9)]
        for k in range(1, 15):
            u = k / 15.5
            x0, y0 = c * u * u, -(100 - .1 * abs(c) * u) * u
            r = 14.5 * math.sin(math.pi * min(.93, u * .82 + .16)) ** .6
            gan += [([(x0 + h * r * v, y0 - r * v * .55) for v in np.linspace(0, .95, 6)], .16) for h in (1, -1)]
        return _la_chuoi(c, rach), gan
    def co(x, y, z, goc, tong, c):
        """La co: hai hang la chet nhon doc song la cong."""
        ds, gan = [], [([(c * u * u, -100 * u) for u in np.linspace(0, 1, 24)], .8)]
        for k in range(19):
            u = .16 + k / 19 * .84
            x0, y0 = c * u * u, -100 * u
            d = 46 * math.sin(math.pi * (.2 + .7 * u)) ** .7
            for h in (1, -1):
                g = math.radians(-90 + h * (58 - 36 * u) + math.degrees(math.atan2(2 * c * u, 100)))
                q = [(x0 + d * v * math.cos(g), y0 + d * v * math.sin(g) + 6 * v * v) for v in np.linspace(0, 1, 10)]
                ds.append(Polygon(net(q, lambda w: 1.55 * math.sin(math.pi * (.05 + .95 * w) ** .62) + .02)).buffer(0))
        dat(shapely.unary_union(ds), x, y, z, goc, tong, gan, c)
    # sau ra truoc; giua man de trong cho the
    co(1330, 760, 6.4, -46, 0, -26)
    co(-60, 800, 5.4, 44, 0, 24)
    la, gan = chuoi(20, 3); dat(la, 1060, 800, 6.2, -14, 0, gan, 20)
    la, gan = chuoi(-26, 5); dat(la, 1290, 420, 5.6, -58, 1, gan, -26)
    la, gan = chuoi(22, 8); dat(la, 470, 830, 4.6, 14, 0, gan, 22)
    co(1340, 60, 4.6, -112, 1, 22)
    dat(trau, 1190, 690, 3.5, -34, 2, gan_trau)
    dat(trau, 700, 800, 2.5, -10, 1, gan_trau)
    dat(trau, 1290, 330, 2.4, -78, 2, gan_trau)
    dat(trau, 930, 770, 2.0, 18, 2, gan_trau)
    d = nen_doc("nen", *zip((0, .6, 1), m["nen"])) + "".join(dn) + '<filter id="bong" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.6"/></filter>'
    d += tam("s", (0, m["s"], m["so"]), (1, m["s"], 0), cx=.5, cy=.02, r=.75) + tam("t", (.5, m["den"], 0), (1, m["den"], m["to"]), cx=.45, cy=.3, r=.95)
    return ra(NEN + f'<rect width="{W}" height="{H}" fill="url(#s)"/>' + "".join(t) + f'<rect width="{W}" height="{H}" fill="url(#t)"/>', d)


# ---- Den long pho co

def den_long(m):
    dn, t, ds = [], [], []
    def den(x, y, w, h, kieu, mau, day=0):
        """Den long: thang tren, nan cong theo dang den, thang duoi, tua."""
        a, b, c = mau      # sang giua, mau vai, mep toi
        n = len(dn)
        dang = {"tron": lambda v: math.sin(math.pi * (.1 + .8 * v)) ** .72, "toi": lambda v: (math.sin(math.pi * (.13 + .8 * v ** .72))) ** .95 * (1 - .12 * v),
                "tram": lambda v: 1 - abs(2 * v - .86) ** 1.7 * .62 if v < .43 else 1 - abs((v - .43) / .57) ** 1.35 * .62, "ong": lambda v: .74 + .26 * math.sin(math.pi * v) ** .5}[kieu]
        v = np.linspace(0, 1, 40)
        R = [w / 2 * max(.2, dang(u)) for u in v]
        vien = [(x + q, y + h * u) for u, q in zip(v, R)] + [(x - q, y + h * u) for u, q in zip(v[::-1], R[::-1])]
        dn.append(f'<radialGradient id="d{n}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y + h * .55}" r="{max(w, h) * .62}"><stop offset="0" stop-color="{a}"/><stop offset=".5" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient>')
        if m["sang"]:
            q = max(w, h) * 1.75
            dn.append(f'<radialGradient id="q{n}"><stop offset="0" stop-color="{b}" stop-opacity="{m["sang"]}"/><stop offset=".45" stop-color="{b}" stop-opacity="{m["sang"] * .3}"/><stop offset="1" stop-color="{b}" stop-opacity="0"/></radialGradient>')
            t.append(f'<circle cx="{x}" cy="{y + h / 2}" r="{q}" fill="url(#q{n})"/>')
        else:
            t.append(f'<g filter="url(#mo)" opacity="{m["bong"]}" transform="translate(26 22)">{P(duong(vien), m["den"])}</g>')
        ds.append(f'<rect x="{x - .9}" y="{day}" width="1.8" height="{y - day}" fill="{m["day"]}"/>')
        s = P(duong(vien), f"url(#d{n})")
        for k in (-.86, -.58, -.2, .2, .58, .86):                                    # nan
            s += P(duong(net([(x + q * k, y + h * u) for u, q in zip(v, R)], lambda _: w * .0045 + .25)), c, opacity=.75)
        s += P(duong(net([(x - R[i] * .62, y + h * v[i]) for i in range(6, 26)], lambda u: w * .03 * math.sin(math.pi * u))), "#FFFFFF", opacity=.2)   # vet bong vai lua
        ct, cb = R[0] * 1.12, R[-1] * 1.12
        s += f'<rect x="{x - ct}" y="{y - h * .035}" width="{2 * ct}" height="{h * .06}" rx="2.5" fill="{m["go"]}"/><rect x="{x - cb}" y="{y + h * .975}" width="{2 * cb}" height="{h * .06}" rx="2.5" fill="{m["go"]}"/>'
        s += f'<rect x="{x - w * .05}" y="{y - h * .035 - w * .07}" width="{w * .1}" height="{w * .075}" rx="1.5" fill="{m["go"]}"/>'
        y1, l = y + h * 1.035, w * .5
        s += f'<rect x="{x - .8}" y="{y1}" width="1.6" height="{l * .3}" fill="{m["tua"]}"/><circle cx="{x}" cy="{y1 + l * .3}" r="{w * .042}" fill="{m["go"]}"/><circle cx="{x}" cy="{y1 + l * .3}" r="{w * .024}" fill="{b}"/>'
        for k in range(9):
            e = (k - 4) / 4
            s += P(duong(net([(x + e * w * .03, y1 + l * .33), (x + e * w * .055, y1 + l * .7), (x + e * w * .062, y1 + l * (1.16 - .1 * abs(e)))], lambda u: w * .008 + .25)), m["tua"], opacity=.95)
        t.append(s)
    c = m["mau"]
    for x, y, q, o in m["xa"]:            # den xa, nhoe
        t.append(f'<circle cx="{x}" cy="{y}" r="{q}" fill="{c[(x + y) % len(c)][1]}" opacity="{o}" filter="url(#mo2)"/>')
    # day treo vat ngang
    for p in ([(120, 30), (520, 74), (900, 52), (1300, -20)], [(560, -20), (860, 150), (1120, 176), (1300, 130)]):
        t.append(P(duong(net(cong(p, 16), lambda _: .9)), m["day"]))
    xa, t[:] = "".join(t), []
    den(672, 118, 96, 104, "tron", c[3], 68)
    den(1040, 30, 80, 108, "ong", c[2], 30)
    den(476, 112, 74, 92, "toi", c[1], 71)
    den(566, 92, 52, 58, "tron", c[2], 72)
    den(1206, 206, 124, 120, "tron", c[0], 158)
    den(842, 226, 112, 150, "toi", c[1], 143)
    den(1064, 356, 156, 172, "tram", c[4], 174)
    den(934, 540, 96, 92, "tron", c[3], 160)
    den(1240, 486, 84, 118, "ong", c[2], 150)
    d = nen_doc("nen", *zip((0, .55, 1), m["nen"])) + "".join(dn) + '<filter id="mo" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="9"/></filter><filter id="mo2" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="5"/></filter>'
    d += tam("s", (0, m["s"], m["so"]), (1, m["s"], 0), cx=.8, cy=.45, r=.8) + tam("t", (.5, m["den"], 0), (1, m["den"], m["to"]), cx=.6, cy=.4, r=.95)
    return ra(NEN + f'<rect width="{W}" height="{H}" fill="url(#s)"/>' + xa + "".join(ds) + "".join(t) + f'<rect width="{W}" height="{H}" fill="url(#t)"/>', d)


# ---- Hoa dao

MAM = 13

def hoa_dao(m):
    dn, sau, truoc, r = [], [], [], random.Random(MAM)
    for i, (a, b, c) in enumerate(m["canh"]):
        dn.append(f'<radialGradient id="k{i}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="50"><stop offset="0" stop-color="{a}"/><stop offset=".38" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient>')
    canh = duong(cong([(0, 0), (9, -9), (21, -22), (23, -38), (12, -49), (3, -47), (0, -43.5), (-3, -47), (-12, -49), (-23, -38), (-21, -22), (-9, -9)], 6, True))
    def hoa(x, y, z, nghieng=1.):
        g0, k = r.uniform(0, 72), r.randrange(len(m["canh"]))
        s = ""
        for lop in ((0, 144, 216), (72, 288)):
            for g in lop:
                q = r.uniform(.94, 1.06)
                s += f'<g transform="rotate({g0 + g + r.uniform(-4, 4):.1f}) scale({q:.2f})">' + P(canh, f"url(#k{k})", stroke=m["vien"], stroke_width=.7, stroke_opacity=m["vo"])
                s += "".join(P(duong(net([(e * 2, -14), (e * 7, -28), (e * 10, -38)], lambda u: .55 * (1 - u) + .1)), m["tim"], opacity=.3) for e in (-1, 0, 1)) + "</g>"
        s += f'<circle r="6" fill="{m["tim"]}" opacity=".55"/>'
        for j in range(15):
            g, d = j * 24 + r.uniform(-7, 7), r.uniform(13, 22)
            u, v = d * math.cos(math.radians(g)), d * math.sin(math.radians(g))
            s += P(duong(net([(0, 0), (u * .5, v * .5), (u, v)], lambda _: .42)), m["nhi"], opacity=.9) + f'<circle cx="{u:.1f}" cy="{v:.1f}" r="1.7" fill="{m["phan"]}"/>'
        return f'<g transform="translate({x:.1f} {y:.1f}) rotate({r.uniform(-30, 30):.0f}) scale({z:.2f} {z * nghieng:.2f})">{s}</g>'
    def nu(x, y, z, goc):
        k = r.randrange(len(m["canh"]))
        q = duong(cong([(0, 0), (8, -8), (9, -20), (0, -29), (-9, -20), (-8, -8)], 6, True))
        return f'<g transform="translate({x:.1f} {y:.1f}) rotate({goc:.0f}) scale({z:.2f})">' + P(q, m["canh"][k][0]) + P(duong(cong([(0, -29), (6, -19), (3, -7), (-3, -9), (-2, -20)], 6, True)), m["canh"][k][1]) + P(duong(cong([(0, 3), (8, -3), (7, -11), (0, -6), (-7, -11), (-8, -3)], 6, True)), m["dai"]) + "</g>"
    def la(x, y, z, goc):
        q = cong([(0, 0), (6, -14), (4, -32), (0, -44), (-4, -30), (-5, -14)], 6, True)
        return f'<g transform="translate({x:.1f} {y:.1f}) rotate({goc:.0f}) scale({z:.2f})">' + P(duong(q), m["la"]) + P(duong(net([(0, 0), (0, -22), (0, -42)], lambda u: .8 - .6 * u)), m["lag"]) + "</g>"
    def canh_cay(p, d0, d1, con):
        """Canh gay khuc co mau mat; tra cac diem de gan hoa."""
        q = cong(p, 16)
        q = [(x + 1.6 * math.sin(i * .9), y + 1.4 * math.cos(i * 1.3)) for i, (x, y) in enumerate(q)]
        mat = {r.randrange(4, len(q) - 4) for _ in range(5)}
        def day(u):
            i = u * (len(q) - 1)
            return d0 + (d1 - d0) * u + sum(max(0, 1 - abs(i - k) / 2.2) for k in mat) * d0 * .22
        sau.append(P(duong(net(q, day)), m["go"]))
        sau.append(P(duong(net([(x - .2 * d0, y - .45 * d0 * (1 - i / len(q))) for i, (x, y) in enumerate(q)], lambda u: day(u) * .26)), m["gos"], opacity=.65))
        for i in range(con[0], len(q) - 2, con[1]):
            yield i / len(q), *q[i], math.degrees(math.atan2(q[i + 1][1] - q[i - 1][1], q[i + 1][0] - q[i - 1][0]))
        yield 1., *q[-1], math.degrees(math.atan2(q[-1][1] - q[-3][1], q[-1][0] - q[-3][0]))
    goc = [([(1330, 90), (1190, 128), (1050, 96), (900, 142), (760, 120), (640, 160)], 12, 2.4, (10, 6)), ([(1196, 126), (1130, 220), (1010, 262), (930, 340), (860, 356)], 6.5, 1.6, (12, 6)),
           ([(1340, 330), (1250, 372), (1180, 470), (1080, 520), (1010, 610), (930, 640)], 9.5, 1.8, (14, 6)), ([(1056, 98), (980, 50), (890, 36), (820, -4)], 4.6, 1.4, (12, 7)),
           ([(1180, 470), (1230, 560), (1216, 640), (1250, 700)], 5, 1.6, (12, 7)), ([(764, 120), (700, 70), (610, 62), (540, 30)], 3.4, 1.1, (12, 8)), ([(1012, 262), (1070, 330), (1060, 390)], 3.6, 1.2, (12, 9))]
    for p, a, b, con in goc:
        for u, x, y, g in canh_cay(p, a, b, con):
            k = r.random()
            if u < 1 and k < .46:
                truoc.append((r.random(), hoa(x + r.uniform(-12, 12), y + r.uniform(-15, 15), r.uniform(.5, 1.02), r.choice((1, .95, .72, .6)))))
            elif k < .84 or u == 1:
                h = r.choice((-1, 1))
                sau.append(nu(x, y, r.uniform(.72, 1), g + 90 + h * r.uniform(20, 70) if u < 1 else g + 90))
                if u == 1 or r.random() < .5:
                    sau.append(la(x, y, r.uniform(.6, .9), g + 90 - h * r.uniform(30, 60)))
    truoc.sort(key=lambda v: v[0])
    roi = "".join(f'<g transform="translate({x} {y}) rotate({g}) scale({z} {z * .7})" opacity=".85">' + P(canh, f"url(#k{k % len(m['canh'])})") + "</g>" for k, (x, y, g, z) in enumerate(((560, 330, 40, .5), (420, 520, 110, .44), (720, 470, 200, .5), (640, 640, 300, .46), (300, 250, 70, .36), (830, 560, 150, .4), (250, 650, 20, .42), (1000, 690, 250, .42))))
    d = nen_doc("nen", *zip((0, .55, 1), m["nen"])) + "".join(dn) + tam("s", (0, m["s"], m["so"]), (1, m["s"], 0), cx=.78, cy=.3, r=.7) + tam("t", (.55, m["den"], 0), (1, m["den"], m["to"]), cx=.6, cy=.4, r=.95)
    d += '<filter id="bong" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="7"/></filter>'
    bong = f'<g filter="url(#bong)" opacity="{m["bong"]}" transform="translate(10 16)">' + "".join(sau[:14]).replace(m["go"], m["den"]).replace(m["gos"], m["den"]) + "</g>"
    return ra(NEN + f'<rect width="{W}" height="{H}" fill="url(#s)"/>' + bong + "".join(sau) + "".join(v for _, v in truoc) + roi + f'<rect width="{W}" height="{H}" fill="url(#t)"/>', d)


# ---- Diu tranh: trang chi tiet cua app dat chu thang len tranh, nen khong diem nao duoc sang (toi) qua muc doc duoc

def _tuyen(a):
    a = np.asarray(a, float) / 255
    return np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)


def _sang(m):
    return float(_tuyen([int(m[-6:][i:i + 2], 16) for i in (0, 2, 4)]) @ [.2126, .7152, .0722])


def diu(im, mau, chinh=4.6, phu=2.9):
    """Nen muot do sang o phia chu: moi diem giu it nhat chinh:1 voi chu chinh, phu:1 voi chu phu. Giu sac mau."""
    a = _tuyen(np.asarray(im))
    y = a @ [.2126, .7152, .0722]
    t, p, n = (_sang(mau[k]) for k in ("text", "textDim", "bg"))
    if t > n:                                   # chu sang: ha dinh sang, giu ti le mau
        cao = min((t + .05) / chinh - .05, (p + .05) / phu - .05)
        g = n + (cao - n) * .55                 # duoi nguong nay khong doi
        y2 = np.where(y > g, g + (cao - g) * (1 - np.exp(-(y - g) / (cao - g))), y)
        a = a * (y2 / np.maximum(y, 1e-6))[..., None]
    else:                                       # chu toi: keo diem toi ve phia nen
        thap = max((t + .05) * chinh - .05, (p + .05) * phu - .05)
        g = n - (n - thap) * .55
        y2 = np.where(y < g, g - (g - thap) * (1 - np.exp(-(g - y) / (g - thap))), y)
        nen = _tuyen([int(mau["bg"][i:i + 2], 16) for i in (1, 3, 5)])
        k = np.where(y < g, (y2 - y) / np.maximum(n - y, 1e-6), 0)[..., None]
        a = a + (nen - a) * k
    s = np.where(a <= .0031308, a * 12.92, 1.055 * np.clip(a, 0, 1) ** (1 / 2.4) - .055) * 255
    return Image.fromarray(np.clip(s + np.random.default_rng(1).uniform(0, 1, s.shape[:2])[..., None], 0, 255).astype("uint8"))
