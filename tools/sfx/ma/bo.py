"""Các bộ SFX. Mỗi bộ là một hàm trả về {mã tiếng: sóng}. Cùng một nét nhạc, khác chất liệu:
bật đi lên, tắt đi xuống, cảnh ba nốt đi lên, xong là Rê Sol, lỗi là hai tiếng cụt đi xuống nửa cung, chuông cửa đi xuống."""
import os
from pathlib import Path
from functools import lru_cache
from dsp import *

SRC = Path(__file__).resolve().parent.parent / 'nguon'
MA = ['tap', 'key', 'back', 'slider_tick', 'toggle_on', 'toggle_off', 'curtain', 'fan_step', 'ac_beep', 'lock', 'unlock', 'scene', 'success', 'error', 'notify', 'doorbell',
      'pairing', 'wake', 'welcome', 'link_lost', 'link_back', 'update_start', 'update_done', 'update_error', 'listen_start', 'listen_end', 'assist_error', 'announce']

def them(o, nốt, cụt, gió, phòng, đổi={}):
    """16 tiếng còn lại, cùng một bản nhạc cho mọi bộ. nốt(tên, dài, tắt sau), cụt(tên): tiếng bịt; gió: (tần số đầu, cuối, độ hẹp); đổi: nốt thay cho thang âm khác."""
    n_ = lambda k, d, t: nốt(đổi.get(k, k), d, t)
    def nối(dài, *các):                              # (lúc, nốt, tắt sau, mức)
        b = buf(dài)
        for lúc, k, t, g in các: put(b, lúc, n_(k, min(dài - lúc, t * 1.4 + .05), t), g)
        return b
    r = lambda b, g=0: room(b, phòng + g, .25)
    o['key'] = decay(shift(o['tap'], 4)[:N(.07)], .07)
    o['back'] = put(nối(.23, (0, 'A5', .1, .35), (.055, 'E5', .15, .55)), 0, shift(o['tap'], -4), .8)
    b = nối(.42, (0, 'G5', .2, .4)); put(b, .0, sweep_noise(.32, gió[0], gió[1], gió[2], 71, .35), .6); o['fan_step'] = put(b, 0, o['tap'], .4)      # một luồng gió ngắn
    o['ac_beep'] = nối(.42, (0, 'C6', .3, 1))
    o['pairing'] = r(nối(1.1, (0, 'C5', .5, .8), (.17, 'G5', .5, .8), (.34, 'D6', .7, .7)), 2)                                 # hai quãng năm, nghe còn mở, chưa xong
    o['wake'] = nối(.46, (0, 'G5', .35, 1), (.06, 'D6', .3, .4))
    o['welcome'] = r(nối(2.9, (0, 'C5', 1.8, .9), (.15, 'E5', 1.6, .8), (.30, 'G5', 1.6, .85), (.50, 'C6', 1.9, .8), (.50, 'G5', 1.5, .3)), 3)       # Đô Mi Sol của Lumio
    o['link_lost'] = r(nối(.75, (0, 'A5', .3, .85), (.13, 'D5', .5, 1)))
    o['link_back'] = r(nối(.8, (0, 'D5', .3, .85), (.13, 'A5', .55, 1)))
    o['update_start'] = r(nối(.85, (0, 'C5', .3, .8), (.10, 'D5', .3, .85), (.20, 'G5', .5, 1)))
    o['update_done'] = r(nối(1.15, (0, 'D5', .4, .8), (.11, 'G5', .6, .9), (.24, 'B5', .6, .8), (.37, 'D6', .7, .8)), 1)         # tiếng Xong kéo dài thêm
    b = buf(.7)
    for i, k in enumerate(('C5', 'B4', 'A4')): put(b, .14 * i, cụt(k), 1)
    o['update_error'] = b; o['assist_error'] = put(put(buf(.45), 0, cụt('E5'), .9), .11, cụt('D5'), 1)
    o['listen_start'] = nối(.42, (0, 'A5', .15, .7), (.07, 'E6', .28, .9)); o['listen_end'] = nối(.42, (0, 'E6', .15, .7), (.07, 'A5', .28, .9))
    o['announce'] = r(nối(1.15, (0, 'G5', .4, .9), (.14, 'E5', .4, .8), (.28, 'C6', .8, 1)), 1)
    return o

@lru_cache(None)
def _inst(folder):
    return {int(p.stem): onset(load(p)) for p in sorted((SRC / folder).glob('*.mp3'))}
def inst(folder, note, dur):
    s = _inst(folder); m = n(note) if isinstance(note, str) else note; k = min(s, key=lambda q: abs(q - m)); x = shift(s[k], m - k)[:N(dur)].copy()
    return x / (np.abs(x).max() + 1e-9)

# ---------- 1. Gỗ ấm: phím marimba thu thật, thêm tiếng gõ gỗ dựng bằng mô hình
WOOD = [(1, 1, .16), (2.57, .55, .08), (4.3, .35, .05), (6.8, .2, .03)]
def wood(f, dur=.18, soft=.00025, seed=0): return modal(f, WOOD, dur, soft, seed)
def mar(note, dur=.5, t60=.45, tone=4200): return decay(lp(inst('marimba', note, dur), tone), t60, .01)
def go_am():
    o = {}
    b = put(buf(.1), 0, wood(980, .09, .0003), 1); o['tap'] = put(b, 0, click(.012, 1500, 5000, .002, 4), .25)
    o['slider_tick'] = put(put(buf(.05), 0, wood(1650, .045, .0002), 1), 0, click(.006, 2500, 7000, .0012, 5), .2)
    b = put(put(buf(.6), 0, mar('E5', .3, .22), .75), .085, mar('B5', .5, .42), 1); o['toggle_on'] = room(put(b, 0, click(.008, 1200, 4000, .002, 6), .12))
    b = put(put(buf(.6), 0, mar('B5', .3, .2), .8), .085, mar('E5', .5, .4), 1); o['toggle_off'] = room(put(b, 0, click(.008, 1200, 4000, .002, 7), .1))
    b = put(buf(.75), 0, sweep_noise(.62, 700, 1500, .8, 11, .4), .5)
    for i, t in enumerate((.05, .15, .235, .31, .375, .435, .49)): put(b, t, wood(1250 + 90 * i, .05, .0004, i), .28 + .03 * i)      # khoen gỗ chạy trên thanh
    o['curtain'] = room(b, -22)
    b = put(put(buf(.5), 0, wood(620, .2, .0006, 1), .8), .095, wood(430, .28, .0007, 2), 1.2); put(b, .095, click(.02, 900, 3000, .004, 8), .3); o['lock'] = room(put(b, .1, mar('G4', .35, .25), .5))
    b = put(buf(.65), 0, wood(620, .2, .0005, 1), .7); put(b, 0, click(.015, 1200, 4000, .003, 9), .25); put(b, .09, mar('C5', .4, .3), .7); o['unlock'] = room(put(b, .175, mar('G5', .45, .4), .9))
    b = buf(1.0)
    for i, k in enumerate(('C5', 'E5', 'G5')): put(b, i * .075, mar(k, .8, .45 + .12 * i), .8 + .1 * i)
    o['scene'] = room(put(b, .225, mar('C6', .7, .5), .5), -18, .22)
    b = put(put(buf(.9), 0, mar('D5', .4, .3), .8), .11, mar('G5', .75, .65), 1); o['success'] = room(put(b, .11, mar('G6', .5, .35), .22), -18, .2)
    b = put(put(buf(.45), 0, decay(lp(mar('C5', .2, .1), 1800), .12), 1), .13, decay(lp(mar('B4', .25, .13), 1800), .16), 1.05); put(b, 0, wood(520, .1, .0008, 3), .5); o['error'] = put(b, .13, wood(490, .12, .0008, 4), .55)
    b = put(buf(1.0), 0, mar('E6', .9, .6, 7000), 1); put(b, 0, mar('E5', .7, .45), .45); o['notify'] = room(put(b, .12, mar('B6', .5, .3, 7000), .18), -17, .24)
    b = buf(1.9); put(b, 0, mar('E5', .9, .9, 6000), 1); put(b, 0, mar('E6', .7, .5, 7000), .4); put(b, .42, mar('C5', 1.3, 1.2, 6000), 1.1); o['doorbell'] = room(put(b, .42, mar('C6', .9, .7, 7000), .45), -15, .32)
    return them(o, lambda k, d, t: mar(k, d, t, 5000), lambda k: put(decay(lp(mar(k, .22, .11), 1800), .13), 0, wood(500, .1, .0008, 3), .5), (600, 1500, .8), -19)

# ---------- 2. Pha lê: ly thủy tinh gõ nhẹ, dựng hoàn toàn bằng mô hình
GLASS = [(1, 1, 1.0), (2.32, .32, .55), (4.25, .11, .3), (6.63, .04, .16)]
def glass(note, dur=1.0, k=1.0, soft=.0003, seed=0, split=1.6):
    f = hz(n(note)) if isinstance(note, str) else note; return modal(f, [(a, b, c * k) for a, b, c in GLASS], dur, soft, seed, split)
def pha_le():
    o = {}
    b = put(buf(.12), 0, glass(1568, .11, .11, .0002), 1); o['tap'] = put(b, 0, click(.006, 3000, 9000, .001, 21), .12)
    o['slider_tick'] = put(buf(.05), 0, glass(2350, .045, .05, .00015), 1)
    b = put(put(buf(.8), 0, glass('E5', .35, .3), .7), .08, glass('B5', .7, .55, seed=1), 1); o['toggle_on'] = room(b, -17, .2)
    b = put(put(buf(.8), 0, glass('B5', .3, .25), .7), .08, glass('E5', .7, .5, seed=2), 1); o['toggle_off'] = room(b, -17, .2)
    b = put(buf(.9), 0, sweep_noise(.7, 1400, 4200, .55, 22, .5), .32); r = rng(5)
    for i, k in enumerate(('G5', 'A5', 'C6', 'D6', 'E6', 'G6')): put(b, .06 + i * .085, glass(k, .35, .25, .0009, i), .2 + .02 * i)
    o['curtain'] = room(b, -14, .3)
    b = put(buf(.55), 0, click(.02, 1800, 6000, .003, 23), .35); put(b, .085, click(.03, 900, 3500, .005, 24), .5); put(b, 0, glass('G5', .3, .15), .5); o['lock'] = room(put(b, .085, glass('C5', .45, .3, .0009), 1), -18)
    b = put(buf(.8), 0, click(.02, 1800, 6000, .003, 25), .35); put(b, .06, glass('C5', .4, .25), .8); o['unlock'] = room(put(b, .145, glass('G5', .6, .5), 1), -17, .2)
    b = buf(1.5)
    for i, k in enumerate(('C5', 'E5', 'G5', 'C6')): put(b, i * .07, glass(k, 1.2, .6 + .15 * i, .0004, i), .8 - .1 * (i == 3))
    o['scene'] = room(b, -14, .35)
    b = put(put(buf(1.2), 0, glass('D5', .5, .4), .75), .11, glass('G5', 1.0, .8), 1); o['success'] = room(put(b, .11, glass('D6', .8, .5), .25), -15, .3)
    b = put(put(buf(.5), 0, glass('C5', .22, .11, .0011), 1), .13, glass('B4', .3, .15, .0011), 1.05); o['error'] = put(put(b, 0, click(.02, 700, 2400, .004, 26), .25), .13, click(.02, 700, 2400, .004, 27), .25)
    b = put(buf(1.5), 0, glass('E6', 1.4, 1.0), 1); o['notify'] = room(put(b, .0, glass('E5', 1.0, .7), .5), -14, .35)
    b = buf(2.4); put(b, 0, glass('E5', 1.4, 1.3, .0004), 1); put(b, 0, glass('E6', 1.0, .8), .35); put(b, .46, glass('C5', 1.9, 1.7, .0004), 1.1); o['doorbell'] = room(put(b, .46, glass('C6', 1.4, 1.1), .4), -13, .45)
    return them(o, lambda k, d, t: glass(k, d, t, .0004), lambda k: glass(k, .24, .12, .0011), (1400, 3800, .55), -17)

# ---------- 3. Phím nỉ: đàn piano thu thật, lót nỉ cho tiếng búa mềm
def nỉ(note, dur=.8, t60=.7, tone=2600, felt=.3, seed=0):
    x = lp(inst('grand-piano', note, dur), tone, 2); a = N(.004); x[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2; x = decay(x, t60, .03)
    return put(x, 0, lp(click(.04, 250, 1100, .009, 30 + seed), 1500), felt)
def phim_ni():
    o = {}
    b = put(buf(.12), 0, click(.09, 320, 1300, .011, 31, 1), 1); o['tap'] = put(b, 0, nỉ('G5', .1, .06, 2200, 0), .5)
    o['slider_tick'] = put(buf(.05), 0, click(.04, 700, 2600, .005, 32, 1), 1)
    b = put(put(buf(.9), 0, nỉ('E5', .4, .35), .75), .1, nỉ('B5', .8, .7, seed=1), 1); o['toggle_on'] = room(b, -19, .2)
    b = put(put(buf(.9), 0, nỉ('B5', .35, .3), .75), .1, nỉ('E5', .8, .65, seed=1), 1); o['toggle_off'] = room(b, -19, .2)
    b = put(buf(1.0), 0, sweep_noise(.75, 500, 1100, .8, 33, .45), .4)
    for i, k in enumerate(('C5', 'D5', 'E5', 'G5', 'A5')): put(b, .08 + .1 * i, nỉ(k, .4, .35, 1900, .1, i), .3 + .04 * i)
    o['curtain'] = room(b, -17, .25)
    b = put(put(buf(.6), 0, click(.06, 350, 1500, .008, 34, 1), .7), .1, click(.09, 260, 1000, .016, 35, 1), 1); o['lock'] = room(put(b, .1, nỉ('G4', .45, .35), .8), -20)
    b = put(buf(.9), 0, click(.06, 350, 1500, .008, 36, 1), .7); put(b, .08, nỉ('C5', .5, .4), .8); o['unlock'] = room(put(b, .18, nỉ('G5', .7, .6), 1), -19, .2)
    b = buf(1.7)
    for i, k in enumerate(('C5', 'E5', 'G5', 'C6')): put(b, i * .085, nỉ(k, 1.4, 1.2, seed=i), .85)
    o['scene'] = room(b, -16, .3)
    b = put(put(buf(1.3), 0, nỉ('D5', .6, .5), .8), .12, nỉ('G5', 1.1, 1.0), 1); o['success'] = room(put(b, .12, nỉ('B4', 1.0, .8), .4), -17, .3)
    b = put(put(buf(.6), 0, nỉ('C5', .2, .13, 1700, .6), 1), .15, nỉ('B4', .3, .2, 1700, .6), 1.05); o['error'] = put(b, .15, nỉ('F4', .3, .2, 1700, 0), .5)
    b = put(buf(1.6), 0, nỉ('E6', 1.4, 1.2, 4200, .15), 1); o['notify'] = room(put(b, 0, nỉ('B5', 1.2, 1.0, 3500, 0), .55), -16, .3)
    b = buf(2.6); put(b, 0, nỉ('E5', 1.3, 1.3, 4200), 1); put(b, 0, nỉ('B5', 1.2, 1.1, 4200, 0), .45); put(b, .5, nỉ('C5', 2.0, 1.9, 4200), 1.05); o['doorbell'] = room(put(b, .5, nỉ('G5', 1.6, 1.5, 4200, 0), .5), -14, .4)
    return them(o, lambda k, d, t: nỉ(k, d, t), lambda k: nỉ(k, .22, .14, 1700, .6), (500, 1100, .8), -19)

# ---------- 4. Tre Việt: đàn t'rưng, đàn tranh, cồng, dựng bằng mô hình; thang năm âm Đô Rê Fa Sol La
TRE = [(1, 1, .3), (2.02, .16, .16), (2.86, .38, .1), (5.35, .2, .05), (8.1, .1, .03)]
def tre(note, dur=.4, k=1.0, soft=.0004, seed=0):
    f = hz(n(note)) if isinstance(note, str) else note; x = modal(f, [(a, b, c * k) for a, b, c in TRE], dur, soft, seed)
    h = bp(rng(40 + seed).standard_normal(N(.06)), f * .9, f * 1.12, 1) * np.exp(-np.arange(N(.06)) / SR / .012)        # hơi trong ống tre
    put(x, 0, h / (np.abs(h).max() + 1e-9), .18); return put(x, 0, click(.01, 1800, 6000, .0016, 50 + seed), .14)
@lru_cache(None)
def tranh(note, dur=1.0, t60=.9, vib=0.0, seed=0, nhan=0.0):
    f = hz(n(note)); d = np.exp(-6.91 / (t60 * f)); g = (lambda t: -nhan * np.exp(-t / .05) + vib * np.sin(2 * np.pi * 5.6 * max(0, t - .16)) * min(1, max(0, t - .16) / .12)) if vib or nhan else None
    return peq(pluck(f, dur, .72, d, .12, 60 + seed, g), 2600, 3, 1)
CONG = [(1, 1, 1.5), (1.52, .55, 1.1), (2.0, .6, 1.0), (2.74, .32, .6), (3.4, .22, .45), (4.2, .16, .3), (5.4, .08, .2)]
def cong(f, dur=1.6, k=1.0, seed=0): return modal(f, [(a, b, c * k) for a, b, c in CONG], dur, .0011, seed, 2.2)
def tre_viet():
    o = {}
    o['tap'] = put(buf(.1), 0, tre(1175, .09, .28, .0003), 1)
    o['slider_tick'] = put(buf(.05), 0, tre(1760, .045, .14, .0002, 1), 1)
    b = put(put(buf(.6), 0, tre('F5', .3, .7), .8), .08, tre('C6', .5, 1.2, seed=1), 1); o['toggle_on'] = room(b, -19)
    b = put(put(buf(.6), 0, tre('C6', .3, .7), .8), .08, tre('F5', .5, 1.2, seed=1), 1); o['toggle_off'] = room(b, -19)
    b = put(buf(.8), 0, sweep_noise(.62, 800, 1800, .7, 41, .4), .25)
    for i, k in enumerate(('C5', 'D5', 'F5', 'G5', 'A5', 'C6', 'D6')): put(b, .03 + .068 * i, tre(k, .25, .55, .0005, i), .45 + .05 * i)   # vuốt dàn ống tre
    o['curtain'] = room(b, -19)
    b = put(put(buf(.5), 0, tre(740, .15, .35, .0005, 2), .8), .09, tre('G4', .35, .7, .0006, 3), 1.15); o['lock'] = room(put(b, .09, click(.03, 500, 1800, .006, 42), .35), -20)
    b = put(buf(1.0), 0, tre(740, .15, .35, .0005, 4), .8); put(b, .09, tranh('C5', .6, .5, seed=1), .55); o['unlock'] = room(put(b, .18, tranh('G5', .8, .7, .25, 2, 1.0), .7), -18, .2)
    b = buf(1.7)
    for i, k in enumerate(('C5', 'D5', 'F5', 'G5', 'A5', 'C6')): put(b, i * .048 + .004 * (i % 2), tranh(k, 1.3, .9, .22 if i == 5 else 0, i), .5 + .06 * i)      # á đàn tranh
    o['scene'] = room(b, -16, .3)
    b = put(put(buf(1.3), 0, tranh('D5', .6, .5, seed=7), .75), .12, tranh('G5', 1.1, 1.0, .3, 8, 1.0), 1); o['success'] = room(put(b, .12, tre('G5', .4, .8, seed=5), .35), -17, .25)
    b = put(put(buf(.45), 0, tre('C5', .15, .28, .0009, 6), 1), .13, tre('B4', .2, .36, .0009, 7), 1.05); o['error'] = put(put(b, 0, click(.03, 400, 1500, .007, 43), .3), .13, click(.03, 400, 1500, .007, 44), .3)
    b = put(buf(1.4), 0, tranh('D6', 1.2, 1.0, .25, 9, 1.0), .9); o['notify'] = room(put(b, 0, tre('D6', .5, 1.0, seed=8), .5), -16, .28)
    b = buf(2.8); put(b, 0, cong(698.5, 1.6, .9, 1), 1); put(b, 0, tre('F5', .4, .9, seed=9), .4); put(b, .5, cong(523.3, 2.2, 1.15, 2), 1.15); o['doorbell'] = room(put(b, .5, tre('C5', .4, .9, seed=10), .4), -15, .4)
    return them(o, lambda k, d, t: tranh(k, d, t, .2 if t > .45 else 0, 5) if t > .32 else tre(k, d, 2.4 * t, .0004, 3), lambda k: put(tre(k, .17, .3, .0009, 6), 0, click(.03, 400, 1500, .007, 43), .3), (800, 1800, .7), -18, {'E5': 'F5', 'B5': 'A5', 'E6': 'F6', 'A5': 'A5'})

# ---------- 5. Đồ thật: công tắc, chốt cửa, vải thu âm thật; nốt nhạc là vibraphone và chuông ống thật
@lru_cache(None)
def tep(p): return onset(load(SRC / p))
def vib(note, dur=1.0, t60=.9): return decay(lp(inst('vibraphone', note, dur), 6000), t60, .02)
def ong(note, dur=2.0, t60=1.8): return decay(inst('tubular-bells', note, dur), t60, .02)
nm = lambda x: x / (np.abs(x).max() + 1e-9)
def do_that():
    o = {}; ct = nm(tep('khac/067-toggle.wav')); cb = nm(tep('freesound/Switch-Breaker-Household.ogg'))[:N(.3)]; chot = nm(tep('kenney/metal-latch.mp3')); phim = nm(tep('khac/061-typing.wav'))
    o['tap'] = put(buf(.14), 0, decay(nm(tep('kenney/switch-9.mp3'))[N(.008):], .12), 1)
    o['slider_tick'] = nm(tep('kenney/switch-13.mp3'))
    o['toggle_on'] = put(put(buf(.4), 0, shift(ct, 2), 1), 0, vib('B5', .35, .22), .16)
    o['toggle_off'] = put(put(buf(.42), 0, shift(ct, -2), 1), 0, vib('E5', .35, .2), .16)
    b = put(buf(.75), 0, nm(tep('khac/008-swish.wav')), .9); o['curtain'] = put(b, .1, hp(nm(shift(tep('kenney/cloth-1.mp3'), 7)), 400), .5)
    o['lock'] = put(put(buf(.45), 0, shift(chot, -2), .7), .1, lp(shift(cb, 1), 5000), 1)
    o['unlock'] = put(put(buf(.7), 0, onset(lp(shift(cb, 3), 5000))[N(.052):], 1.1), .11, shift(chot, 1), .5); put(o['unlock'], .16, vib('G5', .5, .4), .35)
    b = buf(1.5)
    for i, k in enumerate(('C5', 'E5', 'G5')): put(b, i * .085, shift(ct, 2 * i), .5); put(b, i * .085, vib(k, 1.2, .9), .6)
    o['scene'] = b
    o['success'] = put(put(buf(1.2), 0, vib('D5', .5, .45), .8), .11, vib('G5', 1.0, .9), 1)
    b = put(put(buf(.5), 0, shift(phim, 5), .45), .13, shift(phim, 3), .45); o['error'] = put(put(b, 0, decay(vib('C5', .2, .1), .1), .9), .13, decay(vib('B4', .25, .14), .14), 1)
    o['notify'] = put(put(buf(1.5), 0, vib('E6', 1.4, 1.1), 1), 0, vib('E5', 1.2, .8), .35)
    b = put(buf(2.8), 0, ong('E5', 1.6, 1.6), 1); o['doorbell'] = put(b, .5, ong('C5', 2.2, 2.0), 1.05)
    them(o, lambda k, d, t: vib(k, d, t), lambda k: put(decay(vib(k, .22, .11), .12), 0, shift(phim, 4), .4), (700, 1700, .7), -20)
    o['key'] = decay(shift(phim, 3)[:N(.09)], .09); o['back'] = put(decay(shift(nm(tep('kenney/switch-9.mp3'))[N(.008):], -6), .18), .0, vib('E5', .18, .12), .25)
    o['fan_step'] = put(put(buf(.36), 0, decay(nm(tep('khac/008-swish.wav'))[N(.05):N(.35)], .35), 1), 0, shift(ct, 5), .35)
    o['ac_beep'] = put(o['ac_beep'], 0, shift(ct, 6), .3)
    return o

# ---------- 6 tới 9. Bộ CC0 trên internet, chỉ sửa cho hợp loa nhỏ
def cho_loa_nho(x):
    """tiếng nằm quá trầm thì kéo cao lên đúng một phần tám hoặc năm nửa cung cho loa nhỏ phát được; trả về (sóng, số nửa cung)"""
    for s in (0, 5, 7, 12, 17, 19, 24):
        y = shift(x, s); X = np.abs(np.fft.rfft(y)) ** 2; f = np.fft.rfftfreq(len(y), 1 / SR)
        if X[f < 380].sum() / X.sum() < .35: break
    return y, s
DOI = {}
def _uisfx(ten):
    o = {}; g = lambda k: tep(f'uisfx/{ten}/{k}.ogg')
    for ma, k in dict(tap='press', slider_tick='seek', toggle_on='toggle-on', toggle_off='toggle-off', curtain='swipe', lock='lock', unlock='unlock', scene='complete', success='success', error='error', notify='notification', key='typing', back='back', fan_step='snap', ac_beep='select', pairing='scanning', wake='wake', welcome='level-up',
                      link_lost='disconnect', link_back='connect', update_start='start', update_done='achievement', update_error='warning', listen_start='check', listen_end='uncheck', assist_error='invalid-drop', announce='info').items():
        o[ma], DOI[ten, ma] = cho_loa_nho(g(k))
    o['slider_tick'] = decay(o['slider_tick'], .07); o['tap'] = decay(o['tap'], .16)
    m, DOI[ten, 'doorbell'] = cho_loa_nho(g('mention')); o['doorbell'] = put(put(buf(1.6), 0, m), .48, shift(m, -4), 1.05); return o
def toi_gian(): return _uisfx('minimal')
def vien_tuong(): return _uisfx('scifi')
def tro_choi(): return _uisfx('arcade')
def kenney():
    g = lambda k: tep(f'kenney/{k}.ogg'); o = dict(tap=g('select_002'), slider_tick=g('tick_004'), toggle_on=g('maximize_009'), toggle_off=g('minimize_009')[N(.03):], curtain=decay(g('scroll_003')[:N(.6)], 1.2), lock=g('drop_003'), unlock=g('select_005'),
        scene=g('confirmation_002'), success=g('confirmation_001'), error=g('error_004'), notify=g('glass_001'))
    o['error'] = put(put(buf(.4), 0, o['error']), .13, shift(o['error'], -2)); m = g('confirmation_004'); o['doorbell'] = put(put(buf(1.5), 0, m), .5, shift(m, -4), 1.05)
    for ma, k in dict(key='select_001', back='glass_006', fan_step='toggle_001', ac_beep='select_004', pairing='question_002', wake='select_006', link_lost='minimize_007', link_back='maximize_007', update_start='question_001',
                      update_done='confirmation_003', update_error='error_003', assist_error='error_001', announce='question_003').items(): o[ma], DOI['kenney', ma] = cho_loa_nho(g(k))
    o['assist_error'] = shift(o['assist_error'], -5); v = g('glass_002'); o['listen_start'] = put(put(buf(.4), 0, v, .8), .08, shift(v, 5)); o['listen_end'] = put(put(buf(.4), 0, shift(v, 5), .8), .08, v)
    o['welcome'] = put(put(buf(1.6), 0, shift(g('confirmation_001'), 12), .8), .32, g('confirmation_004')); return o
def hien_tai():
    return {k: load(Path(os.environ.get('LUMIO_PANEL', '../lumio-panel')) / 'design/sfx/pack' / f'sfx_{k}.ogg') for k in MA}

BO = [  # mã gói, tên Việt, tên Anh, hàm, nhóm, mô tả
    ('sfx-go-am', 'Gỗ ấm', 'Warm wood', go_am, 'lam'),
    ('sfx-pha-le', 'Pha lê', 'Crystal', pha_le, 'lam'),
    ('sfx-phim-ni', 'Phím nỉ', 'Felt keys', phim_ni, 'lam'),
    ('sfx-tre-viet', 'Tre Việt', 'Vietnamese bamboo', tre_viet, 'lam'),
    ('sfx-do-that', 'Đồ thật', 'Real things', do_that, 'net'),
    ('sfx-toi-gian', 'Tối giản', 'Minimal', toi_gian, 'net'),
    ('sfx-vien-tuong', 'Viễn tưởng', 'Sci-fi', vien_tuong, 'net'),
    ('sfx-tro-choi', 'Trò chơi', 'Arcade', tro_choi, 'net'),
    ('sfx-dien-tu', 'Điện tử', 'Digital', kenney, 'net'),
]
