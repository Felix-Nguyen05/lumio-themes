"""24 món đồ của thẻ thiết bị, vẽ bằng số: mỗi món là danh sách nét, mỗi nét có một vai trò. kieu.py cho biết mỗi vai trò tô gì.

Ô vẽ 100 x 100 quanh 0, 0, y xuống dưới. Vai trò:
  than: thân món đồ    phu: mảng phụ    toi: mảng lõm, màn hình    sang: chỗ phát sáng khi máy đang chạy
  net: nét chi tiết trên thân    ngoai: nét chi tiết trên mặt thẻ    tru: cọc, chân, dây (có bề dày w)    song: nét động, chỉ hiện khi đang chạy    quang: quầng sáng (x, y, r)
  canh: cánh quạt, quay quanh truc    tam: trục quạt, núm
m: chỗ nét đi tới khi mức là 1 (rèm mở hết, sáng nhất, nóng nhất), xem C-036.
"""
from math import cos, radians, sin


def n(v):
    return f"{round(v, 2):g}"


def hop(x, y, w, h, r=0):
    """Hình chữ nhật bo góc."""
    r = min(r, w / 2, h / 2)
    if not r:
        return f"M{n(x)} {n(y)}H{n(x + w)}V{n(y + h)}H{n(x)}Z"
    a = f"A{n(r)} {n(r)} 0 0 1 "
    return (f"M{n(x + r)} {n(y)}H{n(x + w - r)}{a}{n(x + w)} {n(y + r)}V{n(y + h - r)}{a}{n(x + w - r)} {n(y + h)}"
            f"H{n(x + r)}{a}{n(x)} {n(y + h - r)}V{n(y + r)}{a}{n(x + r)} {n(y)}Z")


def tron(x, y, r, ry=None):
    ry = ry or r
    return f"M{n(x - r)} {n(y)}A{n(r)} {n(ry)} 0 0 1 {n(x + r)} {n(y)}A{n(r)} {n(ry)} 0 0 1 {n(x - r)} {n(y)}Z"


def cung(x, y, r, tu, den):
    """Cung tròn từ góc tu tới den, độ, 0 là bên phải, 90 là phía dưới."""
    a, b = radians(tu), radians(den)
    return f"M{n(x + r * cos(a))} {n(y + r * sin(a))}A{n(r)} {n(r)} 0 {int(den - tu > 180)} 1 {n(x + r * cos(b))} {n(y + r * sin(b))}"


def canh(x, y, dai, rong, so, lech=0, trong=5):
    """Cánh quạt: mỗi cánh một hình lá nghiêng."""
    out = []
    for i in range(so):
        a = radians(lech + 360 / so * i)

        def p(doc, ngang):
            return f"{n(x + doc * cos(a) - ngang * sin(a))} {n(y + doc * sin(a) + ngang * cos(a))}"
        out.append(f"M{p(trong, -rong * .18)}C{p(dai * .4, -rong * .5)} {p(dai * .8, -rong * .75)} {p(dai * .97, -rong * .3)}"
                   f"C{p(dai * 1.04, rong * .1)} {p(dai * .85, rong * .5)} {p(trong, rong * .22)}Z")
    return out


def v(vai, d=None, **k):
    return dict(vai=vai, d=d, **k)


def quang(x, y, r, a=1):
    return dict(vai="quang", g=[x, y, r], a=a)


GIOT = "M0 {t}C{a} {b} {c} {d} {c} {e}C{c} {f} {g} {h} 0 {h}C-{g} {h} -{c} {f} -{c} {e}C-{c} {d} -{a} {b} 0 {t}Z"


def giot(k=1, day=38):
    """Giọt nước, đáy ở y = day; k: cỡ."""
    y = {"t": -82, "b": -56, "d": -40, "e": -27, "f": -11, "h": 0}
    x = {"a": 10, "c": 27, "g": 15}
    return GIOT.format(**{key: n(day + k * value) for key, value in y.items()}, **{key: n(k * value) for key, value in x.items()})


def do_vat():
    ra = {}
    ra["lamp"] = [
        quang(0, -12, 56), v("tru", "M0 2V36", w=5), v("than", hop(-18, 34, 36, 8, 4)),
        v("sang", "M-12 -40H12Q16 -40 17.4 -36L29 0Q30 5 25 5H-25Q-30 5 -29 0L-17.4 -36Q-16 -40 -12 -40Z"), v("ngoai", "M12 12V20", w=2)]
    ra["lamp_ceiling"] = [
        quang(0, 14, 56), v("tru", "M0 -50V-30", w=3), v("sang", "M-15 8A15 15 0 0 0 15 8Z"), v("phu", hop(-7, -34, 14, 9, 3)),
        v("than", "M-36 8A36 34 0 0 1 36 8Q36 10 34 10H-34Q-36 10 -36 8Z"), v("net", "M-24 -2A25 24 0 0 1 -10 -17")]
    day = "M-44 24C-22 24 -24 -20 0 -20C24 -20 22 24 44 24"
    ra["lamp_strip"] = [quang(-24, 8, 30, .8), quang(0, -20, 34, .8), quang(24, 8, 30, .8), v("tru", day, w=12),
        v("sang", "".join(tron(x, y, 3.6) for x, y in ((-40, 23.8), (-24.5, 12), (-14.5, -9), (0, -20), (14.5, -9), (24.5, 12), (40, 23.8))))]
    ra["fan"] = [
        v("tru", "M0 20V38", w=5), v("than", hop(-19, 36, 38, 8, 4)), v("toi", tron(0, -12, 33), long=True), v("vong", tron(0, -12, 33)),
        *[v("canh", d, spin=[0, -12, 1]) for d in canh(0, -12, 28, 22, 4)], v("tam", tron(0, -12, 5.5)), v("ngoai", cung(0, -12, 38, 200, 235), w=2)]
    ra["fan_ceiling"] = [
        v("tru", "M0 -44V-18", w=4), v("phu", hop(-10, -50, 20, 8, 3)),
        *[v("canh", d, spin=[0, -8, .34]) for d in canh(0, -8, 50, 20, 4, 20, 8)],
        v("than", hop(-13, -18, 26, 14, 6)), v("sang", "M-11 -4H11A11 10 0 0 1 -11 -4Z")]
    gio = [v("song", f"M{x} 17C{x - 5} 23 {x + 5} 29 {x} 36") for x in (-24, 0, 24)]
    ra["ac"] = [v("than", hop(-47, -30, 94, 36, 10)), v("toi", hop(-37, -4, 74, 5, 2.5)), v("net", "M-37 -13H20"), v("sang", tron(35, -18, 3)), *gio]
    ra["purifier"] = [
        v("than", hop(-22, -36, 44, 76, 13)), v("toi", tron(0, -13, 12)), v("sang", tron(0, -13, 7)), v("net", "M-12 13H12M-12 21H12M-12 29H12"),
        *[v("song", f"M{x} -41C{x - 3} -44 {x + 3} -47 {x} -50") for x in (-11, 0, 11)]]
    thu = dict(sx=.26, cx=-42)
    phai = dict(sx=.26, cx=42)
    ra["curtain"] = [
        v("troi", hop(-34, -32, 68, 62, 3)), v("net", "M0 -32V30M-34 -2H34"),
        v("than", "M-42 -36H0V38Q-5 41 -10 38Q-16 35 -21 38Q-26 41 -32 38Q-37 35 -42 38Z", m=thu), v("net", "M-31 -30V31M-21 -30V31M-10 -30V31", m=thu),
        v("than", "M42 -36H0V38Q5 41 10 38Q16 35 21 38Q26 41 32 38Q37 35 42 38Z", m=phai), v("net", "M31 -30V31M21 -30V31M10 -30V31", m=phai),
        v("tru", "M-47 -38H47", w=5)]
    ra["blind"] = [v("troi", hop(-36, -34, 72, 68, 2))] + [
        v("than", hop(-40, -32 + 11 * i, 80, 9, 2.5), m=dict(y=-8.6 * i)) for i in range(6)] + [
        v("phu", hop(-43, -42, 86, 9, 3)), v("ngoai", "M34 -32V20", w=2), v("tam", tron(34, 23, 3))]
    ke = dict(sy=.14, cy=-10)
    ra["garage"] = [
        v("phu", "M-46 40V-13Q-46 -16 -43.5 -17.5L-3 -42Q0 -43.6 3 -42L43.5 -17.5Q46 -16 46 -13V40Z"), v("toi", hop(-35, -10, 70, 50)),
        v("xe", "M-24 38V25Q-24 21 -20 20L-15 9Q-14 6 -10 6H10Q14 6 15 9L20 20Q24 21 24 25V38Z"), v("sang", tron(-17, 27, 3)), v("sang", tron(17, 27, 3)),
        v("than", hop(-35, -10, 70, 50), m=ke), v("net", "M-35 2.5H35M-35 15H35M-35 27.5H35", m=ke), v("tru", "M-49 40H49", w=3)]
    ra["gate"] = [
        v("song", "M-22 41L-14 24M22 41L14 24"), v("tru", "M-48 40H48", w=3)]
    for ben in (-1, 1):
        mo = dict(sx=.24, cx=36 * ben)
        ra["gate"] += [v("than", f"M{36 * ben} -12Q{16 * ben} -14 {1.5 * ben} -26V35H{36 * ben}Z", m=mo, mong=True),
                       v("net", "".join(f"M{x * ben} {y}V35" for x, y in ((29, -12), (22, -13), (15, -16), (8, -20))), m=mo, w=2.6)]
    ra["gate"] += [v("phu", hop(x, -22, 10, 62, 2)) for x in (-46, 36)] + [v("sang", tron(x, -29, 5.5)) for x in (-41, 41)]
    ra["outlet"] = [
        v("than", hop(-35, -35, 70, 70, 15)), v("phu", tron(0, 0, 23)), v("song", tron(0, 0, 28), w=3), v("toi", tron(-9, 0, 3.8)), v("toi", tron(9, 0, 3.8)),
        v("net", "M0 -20V-15M0 15V20")]
    ra["switch"] = [
        v("than", hop(-31, -40, 62, 80, 13)), v("phu", hop(-19, -28, 38, 56, 9)), v("sang", hop(-9, -20, 18, 6, 3)), v("net", "M-8 16H8")]
    ra["tv"] = [
        quang(0, -4, 60, .5), v("tru", "M0 26V36", w=5), v("tru", "M-16 37H16", w=5), v("than", hop(-47, -34, 94, 60, 8)), v("toi", hop(-42, -29, 84, 50, 4)),
        v("sang", hop(-42, -29, 84, 50, 4), khi="on"), v("nui", "M-42 17V10L-22 -8L-6 7L10 -13L42 14V17Q42 21 38 21H-38Q-42 21 -42 17Z", khi="on"), v("nui", tron(26, -17, 5), khi="on")]
    ra["speaker"] = [
        v("than", hop(-25, -42, 50, 84, 15)), v("toi", tron(0, -20, 9)), v("toi", tron(0, 13, 18)), v("sang", tron(0, 13, 8)), v("tam", tron(0, -20, 3.4)),
        *[v("song", cung(0, 13, r, t, t + 50)) for r in (33, 42) for t in (-25, 155)]]
    ra["door"] = [
        v("phu", hop(-29, -44, 58, 85, 5)), v("toi", hop(-22, -37, 44, 78)), v("sang", hop(-22, -37, 44, 78), khi="on"),
        v("than", hop(-22, -37, 44, 78, 0), m=dict(sx=.42, cx=-22)), v("net", "M-14 -29H14V-6H-14ZM-14 4H14V31H-14Z", m=dict(sx=.42, cx=-22)),
        v("tam", tron(16, 1, 2.8), m=dict(sx=.42, cx=-22)), v("tru", "M-44 41H44", w=3)]
    ra["person"] = [
        quang(0, 0, 52, .6), *[v("song", cung(0, 0, r, t, t + 56)) for r in (36, 46) for t in (-28, 152)],
        v("than", "M-23 38V24C-23 8 -14 -2 0 -2C14 -2 23 8 23 24V38Q23 40 21 40H-21Q-23 40 -23 38Z"), v("sang", tron(0, -22, 13))]
    ra["thermometer"] = [
        v("than", "M-11 -35A11 11 0 0 1 11 -35V11.6A18 18 0 1 1 -11 11.6Z"), v("toi", hop(-5, -39, 10, 60, 5)), v("day", tron(0, 26, 11)),
        v("day", hop(-5, 13, 10, 8), m=dict(sy=6.2, cy=21)), v("ngoai", "M18 -34H27M18 -22H24M18 -10H27M18 2H24")]
    ra["drop"] = [
        v("than", giot(1, 40)), v("day", giot(.34, 35), m=dict(sx=2.5, sy=2.5, cy=35)), v("net", "M-18 10C-18 18 -14 25 -8 28")]
    may = "M-26 22A15 15 0 0 1 -28 -7A21 21 0 0 1 11 -18A17 17 0 0 1 32 4A10 10 0 0 1 28 22Z"
    ra["dust"] = [v("than", may), *[
        v("day", tron(x, y, r), m=dict(x=dx, y=dy, sx=k, sy=k, cx=x, cy=y)) for x, y, r, dx, dy, k in
        ((-14, 2, 3, -4, -2, 1.7), (2, -5, 3.6, 0, -4, 1.6), (15, 5, 3, 5, 0, 1.8), (-1, 11, 2.6, 0, 2, 1.8), (-20, 32, 2.6, -6, 4, 1.7), (4, 34, 3.2, 0, 5, 1.6), (24, 32, 2.4, 7, 3, 1.9))]]
    ra["robot"] = [
        quang(0, 0, 56, .5), v("ngoai", "M-30 -24L-42 -34M-27 -28L-34 -42M30 -24L42 -34M27 -28L34 -42", w=2), v("than", tron(0, 2, 37)),
        v("phu", "M-35.8 -7A37 37 0 0 1 35.8 -7L25 -3A26 26 0 0 0 -25 -3Z"), v("toi", tron(0, 6, 13)), v("sang", tron(0, 6, 7)), v("net", "M-9 28H9", w=3)]
    ra["boiler"] = [
        v("tru", "M-17 20V42", w=5), v("tru", "M17 20V42", w=5), v("than", hop(-47, -32, 94, 54, 25)), v("net", "M-26 -31V21M26 -31V21"),
        v("toi", hop(-18, -10, 36, 9, 4.5)), v("day", hop(-18, -10, 5, 9, 0), m=dict(sx=7.2, cx=-18), khung=(-18, -10, 36, 9)), v("sang", tron(0, 9, 3.4))]
    ra["valve"] = [
        v("than", hop(-49, 4, 98, 20, 3)), v("sang", hop(-44, 10, 88, 8, 4)), v("phu", hop(-33, -2, 9, 32, 3)), v("phu", hop(24, -2, 9, 32, 3)), v("phu", tron(0, 14, 17)),
        v("tru", "M0 0V-10", w=7), v("than", hop(-6, -47, 12, 43, 6), m=dict(r=90, cx=0, cy=-10)), v("tam", tron(0, -10, 4.4))]
    ra["meter"] = [
        v("than", tron(0, 0, 41)), v("toi", tron(0, 0, 33)), v("net", cung(0, 0, 26, 140, 400), w=3),
        v("net", "".join(f"M{n(29 * cos(radians(a)))} {n(29 * sin(radians(a)))}L{n(33 * cos(radians(a)))} {n(33 * sin(radians(a)))}" for a in range(140, 401, 52)), w=1.6),
        v("day", "M-3 0L0 -25L3 0Z", m=dict(r=250, cx=0, cy=0), dau=-125), v("tam", tron(0, 0, 4.6)), v("sang", "M2 12L-6 23H-1L-3 32L6 20H1L4 12Z")]
    kim = radians(-125)     # kim chỉ mức 0 ở phía dưới bên trái
    ra["meter"][4] = v("day", "M" + "L".join(f"{n(x * cos(kim) - y * sin(kim))} {n(x * sin(kim) + y * cos(kim))}" for x, y in ((-3, 0), (0, -25), (3, 0))) + "Z", m=dict(r=250))
    return ra
