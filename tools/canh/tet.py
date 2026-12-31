"""Bộ Tết: hộp giấy đỏ, mặt trời vàng, mai vàng, đèn lồng, mây cuộn."""
from do_vat import *
from de import de
CX, CY = 850, 318
DO = ["#F0512F", "#D63A2A", "#B32325", "#8E1822", "#68101C", "#430A14"]


MAY = [[(-150, 150, 1), (175, 176, -1)], [(-330, 190, -1), (20, 150, 1), (330, 210, 1)], [(-480, 170, 1), (-120, 230, -1), (250, 180, 1)],
       [(-300, 240, 1), (120, 250, -1), (430, 220, -1)], [(-560, 230, -1), (-60, 270, 1), (330, 290, 1)]]


def nen(k=1.0, mau=48, ten_="tet-nen", do=True):
    moi(mau, the_gioi="#4a1f18", manh=.42)
    khung(0, 0, W, H, k)
    nen_ = box(-80, -80, 1360, 800)
    tam(nen_, -2.2, giay("#FFC469", "#E7502C", tam_=(CX, CY), tu=120, den=430, sang=.5))
    tam(Point(CX, CY).buffer(148, 96), -2.0, giay("#FFD98A", "#FFB648", tam_=(CX - 20, CY - 20), tu=0, den=160, sang=.62))
    kim = vang()
    for q in (166, 178):
        tam(Point(CX, CY).buffer(q, 96).difference(Point(CX, CY).buffer(q - (3 if q > 170 else 5), 96)), -1.98, kim, day=.012)
    for i, m in enumerate(DO):
        r = 224 + i * 64
        lo = lo_huu_co(CX - i * 10, CY + i * 4, r * 1.15, r * .95, 21 + i, .045, 4, 1.0)
        z = -1.72 + i * .36
        sau = DO[min(5, i + 1)]
        vl = giay(m, sau, tam_=(CX, CY), tu=r * .86, den=r * 1.75, xuyen=.10, van=.3)
        tam(nen_.difference(lo), z, vl, day=.018)
        if do and i < 5:
            mat_dat = nui(CY + 176 + i * 58, 13, 60 + i, n=4, mem=1.0)
            g, xoans = mat_dat, []
            for dx, w, lat in MAY[i]:
                th, xo = may_cuon(CX + dx, CY + 176 + i * 58 - w * .13, w, i * 5 + int(dx), lat)
                g = g.union(th)
                xoans += xo
            zz = z + .14
            tam(g.buffer(14).buffer(-14), zz, giay(m, sau, tam_=(CX, CY + 40), tu=r * .8, den=r * 1.7 + 60, xuyen=.10, van=.3), day=.018)
            for q in xoans:
                day_to([(a, b, zz + .028) for a, b in q], np.linspace(2.1, .8, len(q)).tolist(), kim)
    con = affinity.translate(affinity.scale(de(), 1.62, 1.62, origin=(0, 0)), CX + 4, CY + 158)
    tam(con, -1.44, giay("#7E1320", "#A8262A", tu=CY + 150, den=CY - 40, xuyen=.05, van=.3), day=.03, vat=.012)
    den_dien(CX - 520, -120, 8, 200, 200, "#FFE2C4", 560, (.52, -.42, -1))
    den_dien(CX, CY, -.2, 300, 300, "#FFB45E", 16, (0, 0, -1))
    dung(ten_)



def canh_mai(k=1.0, mau=48, ten_="tet-canh", vung=(560, -40, 760, 420)):
    """Cành mai vàng từ góc trên phải, nền trong."""
    moi(mau, True, "#6a3a24", .55)
    khung(*vung, k)
    m = Mai()
    rr = random.Random(5)
    z = 1.2
    dau = m.canh([(1330, 20), (1215, 58), (1130, 50), (1040, 96), (950, 92), (868, 130), (800, 122)], 11, 2.6, z, 3, 9, 92)
    dau += m.canh([(1330, 150), (1262, 176), (1212, 236), (1150, 262), (1120, 330)], 8, 2.2, z + .1, 8, 6, 74)
    for i, (x, y, h, g) in enumerate(dau):
        if i % 4 == 3:
            m.nu(x, y, z + .1, rr.uniform(10, 13), h, i * 31)
        else:
            m.hoa(x, y, z + .22 + .05 * (i % 3), rr.uniform(27, 38), (rr.uniform(-34, 34), rr.uniform(-34, 34)), rr.uniform(0, 72), i * 17, rr.uniform(.75, 1))
        if i % 2 == 0:
            m.nu(g[0], g[1], z + .1, rr.uniform(7, 10), h + rr.uniform(-1.4, 1.4), i * 13)
    for i, (x, y) in enumerate([(1128, 56), (1004, 88), (1236, 60), (1208, 226), (1166, 268), (916, 112), (1086, 92), (1262, 34), (1248, 186)]):
        m.hoa(x + rr.uniform(-8, 8), y + rr.uniform(-10, 10), z + .30 + .05 * (i % 3), rr.uniform(30, 42), (rr.uniform(-24, 24), rr.uniform(-24, 24)), rr.uniform(0, 72), 200 + i * 7)
    den_dien(CX - 420, -160, 8, 220, 220, "#FFF0DC", 1150, (.5, -.42, -1))
    den_dien(CX, CY + 40, -1.5, 300, 300, "#FFB45E", 130, (.3, .2, 1))
    dung(ten_)


def den(k=1.0, mau=64, ten_="tet-den", r=74):
    """Một chiếc đèn lồng, khung 260x420, tâm thân ở (130, 170)."""
    moi(mau, True, "#6a3020", .5)
    khung(0, 0, 260, 420, k)
    long_den(130, 170, 0, r, day_len=60, tua=1.15)
    den_dien(-200, -160, 7, 200, 200, "#FFF0DC", 700, (.5, -.42, -1))
    dung(ten_)


if __name__ == "__main__":
    globals()[sys.argv[1]](float(sys.argv[2]), int(sys.argv[3]))
