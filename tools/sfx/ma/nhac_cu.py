"""Nhạc cụ và vật liệu cho đoạn giới thiệu theme và bốn bộ tiếng dịp lễ. Dựng bằng mã, hoặc mẫu thu CC0 (VCSL, VSCO-2-CE, FreePats, Karoryfer)."""
from bo import *
import bo as _bo

DUNG = set()                                                                                   # nhạc cụ thu thật đã dùng, để tự ghi nguồn từng tệp
_lay = _bo.inst
def inst(folder, note, dur): DUNG.add(folder); return _lay(folder, note, dur)
_bo.inst = inst                                                                                # mar, vib, ong, nỉ trong bo.py cũng đi qua đây
class O(dict):
    """bộ tiếng tự nhớ mỗi tiếng dùng mẫu thu nào"""
    def __init__(s): super().__init__(); s.nguon = {}
    def __setitem__(s, k, v): super().__setitem__(k, v); s.nguon[k] = sorted(DUNG); DUNG.clear()
    def __getitem__(s, k): DUNG.update(s.nguon.get(k, ())); return super().__getitem__(k)
def vuot(x, vao=.0, ra=.0):
    x = x.copy(); a, b = N(vao), N(ra)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x
def sanh(x, t60=1.4, wet=-15, seed=19, lo=350, hi=6000, tre=.018):
    """phòng rộng, tiếng cao tắt nhanh hơn tiếng trầm; giữ nguyên độ dài đầu vào"""
    m = N(t60); t = np.arange(m) / SR; r = rng(seed); ir = np.zeros(m)
    for a, b, k in ((lo, 1200, 1.0), (1200, min(3000, hi), .75), (3000, hi, .5)):
        if b > a: ir += bp(r.standard_normal(m), a, b, 1) * np.exp(-6.91 * t / (t60 * k))
    ir[:N(tre)] = 0; ir[N(tre):N(tre) + N(.02)] *= np.linspace(0, 1, N(.02)); ir /= np.sqrt((ir ** 2).sum())
    return x + db(wet) * signal.fftconvolve(x, ir)[:len(x)]
def xa(x, tan=2200, t60=1.6): return lp(sanh(lp(x, tan, 1), t60, 0, 23, 300, tan) , tan * 1.3, 1)      # nghe từ xa: mất tiếng cao, gần như chỉ còn phòng

# ---- mẫu thu
def mau(folder, note, dur, t60=None, tone=9000, vao=0.0):
    x = lp(inst(folder, note, dur), tone); x = decay(x, t60, .03) if t60 else x; return vuot(x, vao, min(.05, len(x) / SR / 4))
harp = lambda k, d=1.6, t=1.4, tone=7000: mau('harp', k, d, t, tone)
dan_ghi = lambda k, d=1.6, t=1.5, tone=6000: mau('nylon-guitar', k, d, t, tone)
def ngan(folder, k, dur, vao=.3, ra=.6, tone=3500):
    """tiếng ngân (kèn, dây, hợp xướng): mẫu chỉ dài 3 giây nên cắt và vuốt hai đầu"""
    x = lp(inst(folder, k, dur), tone); return vuot(x, min(vao, len(x) / SR / 2), min(ra, len(x) / SR / 2))
def sao(k, dur, vao=.05, ra=.25, luyen=-1.2, hoi=.16, rung=.18, seed=0):
    """sáo trúc: mẫu sáo thật, thêm luyến vào nốt, rung chậm dần rõ, hơi thổi quanh nốt"""
    x = inst('flute', k, dur + .25); m = min(N(dur), len(x) - N(.1)); t = np.arange(m) / SR
    c = luyen * np.exp(-t / .045) + rung * np.sin(2 * np.pi * 5.1 * t) * np.clip((t - .25) / .4, 0, 1)          # số nửa cung lệch theo thời gian
    p = np.cumsum(2 ** (c / 12)); x = np.interp(p, np.arange(len(x)), x); f = hz(n(k))
    e = signal.fftconvolve(np.abs(x), np.hanning(N(.09)) / np.hanning(N(.09)).sum(), 'same'); x *= (e.max() / np.maximum(e, e.max() * .05)) ** .8          # mẫu thu rung mạnh sẵn: san bớt chỗ to chỗ nhỏ
    h = bp(rng(70 + seed).standard_normal(m), f * .85, min(f * 3.2, 9000), 1); h *= .35 + .65 * np.exp(-t / .07); h /= np.abs(h).max() + 1e-9
    return vuot(lp(x, 5500) + hoi * h, vao, min(ra, dur / 2))

# ---- dựng bằng mã
def khanh(k, dur=1.6, t=1.0, seed=0):
    """khánh đá: phiến đá treo, gõ bằng dùi gỗ; sáng, gọn, hơi lệch nhau"""
    f = hz(n(k)) if isinstance(k, str) else k; x = modal(f, [(1, 1, 1.1 * t), (1.503, .28, .6 * t), (2.71, .34, .45 * t), (4.18, .16, .25 * t), (5.9, .08, .14 * t)], dur, .0004, 80 + seed, 1.1)
    return put(x, 0, click(.012, 1500, 6000, .002, 81 + seed), .16)
CEL = [(1, 1, .9), (2.0, .10, .45), (3.98, .16, .16), (6.9, .05, .07)]
def celesta(k, dur=1.2, t=1.0, seed=0): return put(modal(hz(n(k)), [(a, b, c * t) for a, b, c in CEL], dur, .0007, 90 + seed, .5), 0, click(.012, 700, 2600, .003, 91 + seed), .07)
def hop_nhac(k, dur=1.2, t=1.0, seed=0):
    x = modal(hz(n(k)), [(1, 1, .95 * t), (2.01, .12, .5 * t), (6.27, .16, .12 * t), (9.4, .05, .06 * t)], dur, .00025, 95 + seed, .7); return put(x, 0, click(.008, 3000, 9000, .0012, 96 + seed), .14)
def chuong_gio(dur, dens=9, lo=1500, hi=4200, seed=0, vao=.3):
    """dải chuông gió nhỏ, va chạm thưa ngẫu nhiên; cao độ theo thang năm âm để không chọi với nhạc"""
    r = rng(100 + seed); b = buf(dur); ds = [m for m in range(60, 108) if m % 12 in (0, 2, 4, 7, 9) and lo < hz(m) < hi]; t = .02
    while t < dur - .25:
        k = min(1, t / vao + .15); put(b, t, modal(hz(r.choice(ds)) * 2 ** (r.uniform(-.12, .12) / 12), [(1, 1, .8), (2.756, .35, .4), (5.40, .1, .18)], min(1.2, dur - t), .0002, int(r.integers(1e6)), 1.5), k * r.uniform(.25, 1)); t += r.exponential(1 / dens) + .03
    return b
MANG = [(1, 1, .32), (1.594, .55, .20), (2.136, .42, .15), (2.296, .3, .13), (2.653, .28, .11), (2.918, .22, .10), (3.6, .15, .07)]
def trong(f, dur=.4, k=1.0, sut=1.2, da=.35, seed=0):
    """mặt trống da: các mode của màng tròn, cao độ tụt nhẹ sau cú gõ, kèm tiếng tay chạm da"""
    m = N(dur); t = np.arange(m) / SR; q = np.cumsum(2 ** (sut * np.exp(-t / .035) / 12)) / SR; y = np.zeros(m)
    for a, b, c in MANG: y += b * np.exp(-6.91 * t / (c * k)) * np.sin(2 * np.pi * f * a * q)
    y[:N(.0012)] *= np.linspace(0, 1, N(.0012)); return put(vuot(y, 0, .02), 0, click(.03, 500, 3200, .007, 110 + seed), da * 2)
DONG = [(1, 1, 1.5), (1.47, .7, 1.2), (2.09, .75, 1.0), (2.56, .5, .8), (3.39, .45, .65), (4.08, .3, .5), (5.21, .2, .35), (6.7, .12, .22)]
def trong_dong(f=196, dur=2.4, k=1.0, seed=0):
    """trống đồng: thân đồng ngân nhiều mode lệch nhau, cú gõ trầm và tối"""
    x = modal(f, [(a, b, c * k) for a, b, c in DONG], dur, .0013, 120 + seed, 2.6); return put(x, 0, click(.05, 350, 1600, .012, 121 + seed), .8)
def ly_cham(f=1480, dur=1.6, t=1.0, seed=0):
    """hai ly thủy tinh chạm nhau: hai vật ngân lệch nhau một chút, cách vài phần nghìn giây"""
    a = glass(f, dur, 1.1 * t, .00015, 130 + seed, 3.2); b = glass(f * 1.122, dur - .01, .9 * t, .00015, 131 + seed, 2.4)
    return put(put(a, .0035, b, .7), 0, click(.006, 3500, 11000, .0011, 132 + seed), .3)
def phao_hoa(dur=2.6, no=(.0,), seed=0, tan=2600):
    """pháo hoa rất xa: tiếng nở mềm rồi lách tách rơi thưa dần, chỉ còn tiếng vọng"""
    b = buf(dur); r = rng(140 + seed)
    for j, t0 in enumerate(no):
        x = bp(rng(141 + seed + j).standard_normal(N(.5)), 260, 1100, 1) * np.exp(-np.arange(N(.5)) / SR / .07); put(b, t0, vuot(x, .004), 1.0 / (np.abs(x).max()))
        for _ in range(70):
            t = t0 + .12 + r.exponential(.42)
            if t < dur - .05: put(b, t, click(.012, 1800, 6500, .0018, int(r.integers(1e6))), .30 * np.exp(-(t - t0) / .7) * r.uniform(.2, 1))
    return nm(xa(b, tan, 1.5))
def rac(dur, f0=2500, f1=6500, seed=0, day=26):
    """bụi sáng: hạt thủy tinh li ti đi lên hoặc xuống"""
    b = buf(dur); r = rng(150 + seed)
    for i in range(day):
        u = (i + r.uniform(-.3, .3)) / day; t = max(0, u * (dur - .3)); f = f0 * (f1 / f0) ** max(0, u); m = round(69 + 12 * np.log2(f / 440)); m = min((q for q in range(m - 3, m + 4) if q % 12 in (0, 2, 4, 7, 9)), key=lambda q: abs(q - m))
        put(b, t, modal(hz(m), [(1, 1, .28), (2.7, .2, .12)], .3, .0002, int(r.integers(1e6)), 1), r.uniform(.3, 1))
    return b
def gio(dur, f0, f1, w=.8, seed=0, rise=.6): return sweep_noise(dur, f0, f1, w, 160 + seed, rise)
def la(dur, seed=0):
    """lá xào xạc: nhiều cú cọ rất ngắn, dày rồi thưa"""
    b = buf(dur); r = rng(170 + seed)
    for _ in range(int(120 * dur)):
        u = r.beta(1.6, 2.2); put(b, u * (dur - .05), click(r.uniform(.008, .03), 2000, 8000, r.uniform(.002, .007), int(r.integers(1e6))), r.uniform(.05, .5) * np.sin(np.pi * min(1, u * 1.1 + .05)))
    return b
def chim(k=3400, seed=0):
    """một tiếng chim ngắn: hai ba cú luyến"""
    r = rng(180 + seed); b = buf(.5); t = 0
    for i in range(3):
        d = r.uniform(.05, .09); m = N(d); q = np.linspace(0, 1, m); f = k * 2 ** ((r.uniform(1, 4) * np.sin(np.pi * q * r.uniform(.6, 1.1)) + i) / 12); put(b, t, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * q) ** 1.3, r.uniform(.6, 1)); t += d + r.uniform(.02, .06)
    return b
def de(dur, f=4300, seed=0):
    """dế kêu xa"""
    t = np.arange(N(dur)) / SR; g = np.clip(np.sin(2 * np.pi * 31 * t), 0, 1) ** 1.5 * (np.sin(2 * np.pi * 1.55 * t + 1) > -.1); g = lp(g, 90, 1); return np.sin(2 * np.pi * f * t) * g
def giot(k=900, seed=0):
    """giọt nước: cao độ vút lên rồi tắt"""
    m = N(.16); t = np.arange(m) / SR; f = k * (1 + 1.1 * (1 - np.exp(-t / .03))); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .032) * np.minimum(1, t / .003)
def su(k, dur=1.2, t=1.0, seed=0):
    """bát sứ: nhiều mode cao lệch nhau, ngân vừa"""
    f = hz(n(k)) if isinstance(k, str) else k; x = modal(f, [(1, 1, 1.0 * t), (1.02, .4, .9 * t), (2.68, .42, .5 * t), (4.95, .2, .25 * t), (7.7, .08, .12 * t)], dur, .0003, 190 + seed, 1.9); return put(x, 0, click(.007, 2500, 8000, .0013, 191 + seed), .14)
def gom(f=1700, seed=0): return put(modal(f, [(1, 1, .07), (2.3, .5, .04), (3.9, .3, .025)], .1, .0002, 200 + seed), 0, click(.01, 1800, 7000, .0018, 201 + seed), .4)       # viên gạch đặt xuống
def lac(dur=.12, seed=0): return click(dur, 4500, 12000, dur / 4, 210 + seed)            # lục lạc
def dien(k, dur=.8, t=.6, sang=.25): return modal(hz(n(k)), [(1, 1, t), (2, sang, t * .6), (3, sang * .35, t * .35)], dur, .0012)        # nốt điện tử sạch
