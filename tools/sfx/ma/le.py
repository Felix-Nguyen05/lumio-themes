"""Bốn bộ 28 tiếng theo dịp lễ, cùng chất liệu với đoạn giới thiệu của theme đó. Cùng luật với chín bộ đầu: bật đi lên, tắt đi xuống, xong là Rê Sol."""
from nhac_cu import *
mo = lambda f, d=.16, seed=0: wood(f, d, .0006, seed)                                          # mõ gỗ nhỏ
def bo_tet():
    """khánh đá, đàn tranh, mõ gỗ"""
    o = O()
    o['tap'] = put(buf(.12), 0, khanh(1760, .11, .10, 1), 1); o['slider_tick'] = put(buf(.05), 0, khanh(2640, .045, .05, 2), 1)
    for ten, a, c in (('toggle_on', 'G5', 'D6'), ('toggle_off', 'D6', 'G5')): b = put(buf(.65), 0, khanh(a, .3, .3, 3), .6); put(b, .085, tranh(c, .5, .45, seed=4), .8); o[ten] = room(put(b, .085, khanh(c, .4, .35, 5), .35), -18, .2)
    b = put(buf(.88), 0, sweep_noise(.6, 900, 2200, .7, 61, .4), .18)
    for i, k in enumerate(('D5', 'F5', 'G5', 'A5', 'C6', 'D6', 'F6', 'G6')): put(b, .02 + .062 * i, tranh(k, .4, .32, 0, 10 + i), .34 + .03 * i)          # vuốt dây đàn tranh
    o['curtain'] = room(b, -19, .2)
    b = put(put(buf(.5), 0, mo(700, .15, 1), .8), .09, mo(470, .2, 2), 1.1); o['lock'] = room(put(b, .09, tranh('G4', .4, .3, seed=5), .5), -20)
    b = put(buf(.78), 0, mo(700, .15, 3), .8); put(b, .09, tranh('D5', .5, .4, seed=1), .55); o['unlock'] = room(put(b, .18, khanh('G5', .55, .5, 6), .75), -18, .2)
    b = buf(1.18)
    for i, k in enumerate(('D5', 'F5', 'G5', 'A5', 'C6', 'D6')): put(b, i * .05 + .004 * (i % 2), tranh(k, 1.0, .75, .2 if i == 5 else 0, i), .46 + .06 * i)
    o['scene'] = room(put(put(b, .25, khanh('D6', .85, .7, 7), .4), .27, rac(.8, 3000, 5600, 3, 9), .07), -16, .28)
    b = put(put(buf(1.08), 0, tranh('D5', .5, .45, seed=7), .7), .12, tranh('G5', .95, .9, .28, 8, .9), .9); o['success'] = room(put(b, .12, khanh('G5', .8, .7, 8), .45), -17, .25)
    b = put(put(buf(.45), 0, mo(523, .16, 4), .9), .13, mo(494, .2, 5), 1); put(b, 0, decay(tranh('C5', .16, .2, seed=9), .12), .5); o['error'] = put(b, .13, decay(tranh('B4', .2, .2, seed=9), .15), .55)
    b = put(put(buf(1.08), 0, khanh('A5', .5, .5, 9), .55), .07, khanh('D6', 1.0, .9, 9), 1); o['notify'] = room(put(b, .07, tranh('D5', .8, .7, .2, 12), .4), -16, .26)
    b = put(buf(2.45), 0, khanh('G5', 1.4, 1.4, 10), 1); put(b, 0, tranh('G4', 1.0, .9, seed=13), .35); put(b, .5, khanh('D5', 1.9, 1.7, 11), 1.1); o['doorbell'] = room(put(b, .5, tranh('D5', 1.5, 1.3, .25, 14, .6), .5), -14, .4)
    return them(o, lambda k, d, t: put(tranh(k, d, t, .2 if t > .45 else 0, 5), 0, khanh(k, d, t, 12), .35) if t > .32 else khanh(k, d, t, 12), lambda k: mo(hz(n(k)) * 1.0, .17, 6), (900, 2200, .7), -18, {'E5': 'F5', 'B5': 'A5', 'E6': 'F6'})
vanh = lambda f=1150, d=.09, seed=0: put(wood(f, d, .0003, seed), 0, click(.012, 1800, 5500, .002, 30 + seed), .3)          # gõ vành trống: "cắc"
ech = lambda f=440, d=.22, seed=0, k=.7: trong(f, d, k, 1.4, .32, seed)                                                         # trống ếch: "tùng"
ngan_ = lambda k, d, seed=0, vao=.012: sao(k, d, vao, min(.16, d * .5), -.5, .22, .0 if d < .5 else .06, seed)                 # sáo ngắt hoặc ngân
def bo_trung_thu():
    """trống ếch, vành trống, sáo trúc"""
    o = O()
    o['tap'] = put(buf(.11), 0, vanh(1150, .09, 1), 1); o['slider_tick'] = put(buf(.05), 0, vanh(1750, .045, 2), 1)
    for ten, a, c in (('toggle_on', 'G5', 'D6'), ('toggle_off', 'D6', 'G5')): b = put(buf(.62), 0, ech(520 if ten == 'toggle_on' else 640, .16, 3), .5); put(b, .02, ngan_(a, .13, 1), .55); o[ten] = room(put(put(b, .12, ngan_(c, .34, 2), .8), .12, vanh(1300, .08, 4), .25), -19, .2)
    b = put(buf(.85), 0, sweep_noise(.62, 800, 2000, .7, 62, .4), .22)
    for i, t in enumerate((.03, .13, .22, .30, .37, .43, .49, .54)): put(b, t, ech(400 + 45 * i, .14, 5 + i, .5), .22 + .05 * i)                    # vê trống nhanh dần
    o['curtain'] = room(b, -20, .2)
    b = put(put(buf(.5), 0, vanh(980, .12, 5), .7), .10, ech(470, .30, 6, .8), .8); o['lock'] = room(b, -20)
    b = put(put(buf(.75), 0, ech(330, .2, 7), .6), .10, vanh(1150, .1, 8), .55); o['unlock'] = room(put(put(b, .18, ngan_('E5', .09, 3), .55), .25, ngan_('A5', .36, 3), .85), -18, .2)
    b = buf(1.18); put(b, 0, ech(360, .25, 9), .55)
    for i, (t, k, d) in enumerate(((0, 'D5', .12), (.10, 'G5', .12), (.20, 'A5', .12), (.30, 'D6', .62))): put(b, t, ngan_(k, d, 4 + i), .62 + .09 * i)
    put(b, .20, ech(440, .18, 10), .28); o['scene'] = room(put(b, .30, ech(520, .3, 11), .5), -16, .28)
    b = put(put(buf(1.08), 0, ngan_('D5', .15, 8), .75), .12, ngan_('G5', .72, 9), 1); o['success'] = room(put(put(b, .12, ech(392, .3, 12), .42), .12, celesta('G5', .8, .8), .3), -17, .25)
    b = put(put(buf(.45), 0, ech(560, .16, 13, .5), .8), .13, ech(440, .22, 14, .6), .9); put(b, 0, vanh(700, .1, 15), .5); o['error'] = put(b, .13, vanh(640, .1, 16), .5)
    b = put(put(buf(1.08), 0, ngan_('A5', .10, 10), .6), .085, ngan_('D6', .62, 11), 1); o['notify'] = room(put(b, .085, celesta('D6', .9, .9, 1), .35), -16, .28)
    b = buf(2.45)
    for t, f, g in ((0, 392, .7), (.13, 392, .35), (.24, 520, .6)): put(b, t, ech(f, .3, 17, .9), g)
    put(b, .24, ngan_('G5', .42, 12), .8); put(b, .68, ngan_('D5', 1.05, 13), 1.0); o['doorbell'] = room(put(put(b, .68, ech(330, .4, 18, 1.1), .8), .68, celesta('D5', 1.4, 1.3, 2), .4), -14, .4)
    return them(o, lambda k, d, t: ngan_(k, min(d, t * .95), 14) if t > .32 else put(celesta(k, d, t, 3), 0, ngan_(k, min(d, .12), 15), .35), lambda k: put(.8 * ech(hz(n(k)), .2, 19, .5), 0, vanh(640, .1, 20), .55), (800, 2000, .7), -18, {'E5': 'F5', 'B5': 'A5', 'E6': 'F6'})
def bo_giang_sinh():
    """celesta, lục lạc, chuông ống, chuông gió"""
    o = O()
    o['tap'] = put(put(buf(.12), 0, celesta('G6', .11, .14, 1), 1), 0, lac(.05, 1), .22); o['slider_tick'] = put(put(buf(.05), 0, celesta('D7', .045, .07, 2), .8), 0, lac(.03, 2), .3)
    for ten, a, c in (('toggle_on', 'G5', 'D6'), ('toggle_off', 'D6', 'G5')): b = put(put(buf(.68), 0, celesta(a, .35, .3, 3), .7), .085, celesta(c, .55, .5, 4), 1); o[ten] = room(put(b, .085, lac(.10, 3), .16), -18, .2)
    b = put(buf(.88), 0, vuot(chuong_gio(.75, 22, 1600, 4200, 5, .1), 0, .3), .32)
    for i, t in enumerate((.02, .12, .21, .29, .37, .45, .53)): put(b, t, lac(.09, 10 + i), .26 + .05 * i)                              # xe trượt chạy qua
    o['curtain'] = room(b, -18, .2)
    b = put(put(buf(.52), 0, wood(700, .14, .0005, 6), .65), .09, celesta('G4', .4, .4, 5), 1); o['lock'] = room(put(b, .09, wood(480, .18, .0006, 7), .7), -20)
    b = put(put(buf(.75), 0, wood(700, .14, .0005, 8), .6), .09, celesta('D5', .45, .4, 6), .7); o['unlock'] = room(put(put(b, .18, celesta('G5', .52, .5, 7), 1), .18, lac(.1, 4), .14), -18, .2)
    b = buf(1.18)
    for i, k in enumerate(('G4', 'B4', 'D5', 'G5', 'B5', 'D6')): put(b, i * .06, celesta(k, .85, .8, 8 + i), .55 + .06 * i)
    o['scene'] = room(put(put(b, .30, lac(.2, 5), .16), .32, vuot(chuong_gio(.8, 10, 2000, 4200, 6, .05), 0, .5), .16), -15, .3)
    b = put(put(buf(1.08), 0, celesta('D5', .5, .5, 14), .75), .12, celesta('G5', .92, .95, 15), 1); o['success'] = room(put(put(b, .12, celesta('B5', .8, .7, 16), .3), .12, lac(.16, 6), .13), -16, .28)
    b = put(put(buf(.45), 0, decay(celesta('C5', .2, .25, 17), .12), 1), .13, decay(celesta('B4', .26, .3, 17), .15), 1.05); put(b, 0, wood(520, .1, .0008, 9), .5); o['error'] = put(b, .13, wood(490, .12, .0008, 10), .5)
    b = put(put(buf(1.08), 0, lac(.12, 7), .3), .0, celesta('B5', .5, .45, 18), .7); o['notify'] = room(put(put(b, .10, celesta('D6', .92, .95, 19), 1), .10, lac(.14, 8), .26), -15, .3)
    b = put(buf(2.45), 0, ong('G5', 1.3, 1.3), 1); put(b, 0, celesta('G5', 1.0, 1.0, 20), .4); put(b, .5, ong('D5', 1.85, 1.6), 1.05); put(b, .5, celesta('D5', 1.2, 1.2, 21), .4); o['doorbell'] = room(put(b, .0, lac(.25, 9), .16), -14, .4)
    return them(o, lambda k, d, t: celesta(k, d, t, 22), lambda k: put(decay(celesta(k, .2, .25, 23), .12), 0, wood(500, .1, .0008, 11), .5), (1500, 4000, .6), -17)
def bo_nam_moi():
    """ly chạm, nốt điện tử sạch, bọt li ti"""
    o = O(); sg = lambda k, d, t, i=0: put(dien(k, d, t, .3), 0, glass(k, d, t * .8, .0003, i), .45)                           # nốt sáng: lõi điện tử, viền thủy tinh
    o['tap'] = put(buf(.12), 0, giot(1150, 1)[:N(.11)], 1); put(o['tap'], 0, click(.006, 3000, 9000, .001, 63), .15); o['slider_tick'] = put(buf(.05), 0, giot(2100, 2)[:N(.045)], 1)
    for ten, a, c in (('toggle_on', 'G5', 'D6'), ('toggle_off', 'D6', 'G5')): o[ten] = room(put(put(buf(.65), 0, sg(a, .3, .22, 1), .7), .08, sg(c, .5, .42, 2), 1), -19, .2)
    b = put(buf(.88), 0, vuot(sweep_noise(.68, 900, 4800, .6, 64, .7), .1, .08), .42); put(b, 0, dien('G5', .3, .2, .3), .30); o['curtain'] = room(put(b, .1, rac(.7, 1400, 5000, 21, 16), .30), -18, .2)
    b = put(put(buf(.5), 0, click(.02, 1500, 5000, .003, 65), .4), .085, dien('G4', .35, .28, .35), 1); o['lock'] = room(put(b, .085, wood(520, .15, .0006, 12), .6), -20)
    b = put(put(buf(.78), 0, click(.02, 1500, 5000, .003, 66), .4), .07, sg('D5', .4, .3, 3), .7); o['unlock'] = room(put(b, .16, sg('G5', .55, .5, 4), 1), -18, .2)
    b = put(buf(1.18), 0, vuot(sweep_noise(.40, 900, 4500, .7, 67, .92), .1, .02), .16)
    for i, k in enumerate(('G4', 'B4', 'D5', 'G5')): put(b, i * .085, dien(k, .7, .5, .3), .5 + .06 * i)
    o['scene'] = room(put(put(b, .34, ly_cham(hz(n('G6')), .8, .9, 5), .42), .34, dien('D6', .8, .6, .2), .5), -15, .3)
    b = put(put(buf(1.08), 0, sg('D5', .45, .4, 6), .75), .12, sg('G5', .92, .9, 7), 1); o['success'] = room(put(b, .12, ly_cham(hz(n('G6')), .8, .8, 8), .18), -16, .28)
    b = put(put(buf(.45), 0, dien('C5', .14, .13, .5), 1), .13, dien('B4', .2, .16, .5), 1.05); put(b, 0, click(.02, 700, 2400, .004, 68), .25); o['error'] = put(b, .13, click(.02, 700, 2400, .004, 69), .25)
    b = put(buf(1.08), 0, ly_cham(hz(n('D6')), 1.0, 1.0, 9), 1); o['notify'] = room(put(b, .0, dien('D5', .8, .6, .3), .5), -15, .3)
    b = put(buf(2.45), 0, ly_cham(hz(n('G5')), 1.4, 1.5, 10), 1); put(b, 0, dien('G4', 1.0, .9, .4), .45); put(b, .48, ly_cham(hz(n('D5')), 1.9, 1.8, 11), 1.15); o['doorbell'] = room(put(b, .48, dien('D5', 1.4, 1.2, .3), .55), -14, .4)
    return them(o, lambda k, d, t: sg(k, d, t, 12), lambda k: put(dien(k, .16, .14, .5), 0, click(.02, 700, 2400, .004, 70), .25), (1000, 4200, .6), -18)
BO_LE = [('sfx-tet', 'Tết', 'Lunar New Year', bo_tet, 'le'), ('sfx-trung-thu', 'Trung thu', 'Mid-Autumn', bo_trung_thu, 'le'), ('sfx-giang-sinh', 'Giáng sinh', 'Christmas', bo_giang_sinh, 'le'), ('sfx-nam-moi', 'Năm mới', 'New Year', bo_nam_moi, 'le')]
