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
# ---- bốn dịp còn lại
DA = [(1, 1, 1.0), (1.48, .5, .7), (2.63, .28, .35), (3.9, .14, .18)]
def da(k, d=1.0, t=.8, seed=0):
    """đàn đá trầm: thanh đá dày, dùi bọc vải, tối hơn khánh"""
    f = hz(n(k)) if isinstance(k, str) else k; return put(modal(f, [(a, b, c * t) for a, b, c in DA], d, .0009, 220 + seed, .8), 0, click(.025, 500, 2200, .005, 221 + seed), .22)
def bo_gio_to():
    """trống đồng, cồng nhỏ, đàn đá trầm"""
    o = O(); td = lambda f=290, d=.4, k=.4, i=0: trong_dong(f, d, k, i); cg = lambda k, d, t, i=0: cong(hz(n(k)), d, t, i)
    o['tap'] = put(buf(.12), 0, da(1175, .115, .15, 1), 1); o['slider_tick'] = put(buf(.05), 0, da(1760, .045, .07, 2), 1)
    for ten, a, c in (('toggle_on', 'G4', 'D5'), ('toggle_off', 'D5', 'G4')): b = put(buf(.68), 0, da(a, .35, .35, 3), .7); o[ten] = room(put(b, .10, da(c, .55, .55, 4), 1), -18, .22)
    b = put(buf(.88), 0, sweep_noise(.66, 600, 1300, .8, 71, .4), .28)
    for i, t in enumerate((.03, .17, .30, .42, .53)): put(b, t, td(400 + 22 * i, .30, .22, 5 + i), .26 + .06 * i)                      # dùi lăn trên vành trống đồng
    o['curtain'] = room(b, -19, .22)
    b = put(put(buf(.55), 0, td(560, .16, .12, 6), .7), .10, td(440, .42, .26, 7), 1); o['lock'] = room(put(b, .10, wood(480, .16, .0007, 28), .7), -20)
    b = put(put(buf(.78), 0, td(392, .25, .2, 8), .5), .10, da('D5', .4, .35, 9), .65); o['unlock'] = room(put(b, .20, da('A5', .55, .55, 10), 1), -18, .2)
    b = put(buf(1.18), 0, td(392, .8, .5, 11), .5)
    for i, (t, k) in enumerate(((.02, 'G4'), (.14, 'D5'), (.26, 'G5'))): put(b, t, da(k, .85, .85, 12 + i), .55 + .12 * i)
    o['scene'] = room(b, -15, .3)
    b = put(put(buf(1.08), 0, da('D5', .5, .5, 15), .75), .14, da('G5', .9, .95, 16), 1); o['success'] = room(put(b, .14, cg('G4', .9, .6, 17), .45), -16, .28)
    b = put(put(buf(.48), 0, decay(da('C5', .2, .3, 18), .12), 1), .14, decay(da('B4', .28, .35, 19), .16), 1.05); o['error'] = put(put(b, 0, wood(470, .12, .0009, 21), .5), .14, wood(440, .14, .0009, 22), .55)
    b = put(buf(1.08), 0, cg('A5', 1.0, .7, 20), .8); o['notify'] = room(put(put(b, 0, da('A5', .8, .8, 21), .6), .13, da('D6', .8, .7, 22), .45), -15, .28)
    b = put(buf(2.45), 0, td(392, 1.2, .7, 23), .55); put(b, 0, da('G5', 1.2, 1.2, 24), 1); put(b, .58, td(349, 1.8, .9, 25), .6); o['doorbell'] = room(put(b, .58, da('D5', 1.6, 1.5, 26), 1.05), -13, .45)
    return them(o, lambda k, d, t: put(da(k, d, t, 27), 0, cg(k, d, t * .6, 28), .25) if t > .32 else da(k, d, t, 27), lambda k: put(decay(da(k, .22, .4, 29), .17), 0, wood(470, .12, .0012, 23), .3), (600, 1400, .8), -17, {'E5': 'F5', 'B5': 'A5', 'E6': 'F6'})
def bo_quoc_khanh():
    """kèn cor, chuông ống, trống nhỏ"""
    o = O(); ken = lambda k, d, vao=.012: ngan('french-horn', n(k) - 12 if n(k) > 79 else k, d, vao, min(.16, d * .5), 4200)       # nốt cao thì kèn thổi thấp một quãng tám, chuông giữ nốt trên
    def cc(k, d, t, g=.55): x = put(buf(d), 0, ong(k, d, t), .7); return put(x, 0, ken(k, min(d, t * .9)), g)                       # chuông gõ, kèn đỡ
    o['tap'] = put(put(buf(.12), 0, decay(ong('G5', .11, .3), .10), 1), 0, click(.012, 1500, 5000, .002, 71), .3); o['slider_tick'] = put(put(buf(.05), 0, decay(ong('D6', .045, .2), .05), .8), 0, click(.006, 2500, 7000, .0012, 72), .3)
    for ten, a, c in (('toggle_on', 'G4', 'D5'), ('toggle_off', 'D5', 'G4')): b = put(put(buf(.62), 0, ken(a, .13), .75), 0, ong(a, .2, .15), .35); put(b, .11, ken(c, .34), 1); o[ten] = room(put(b, .11, ong(c, .45, .4), .35), -18, .22)
    b = put(buf(.88), 0, sweep_noise(.66, 900, 2600, .7, 73, .45), .30); o['curtain'] = room(put(b, 0, vuot(ngan('french-horn', 'G4', .68, .30, .30), 0, .1), .42), -18, .22)                # kèn dâng rồi hạ như kéo cờ
    put(o['curtain'], 0, click(.02, 1200, 4000, .003, 79), .25 * np.abs(o['curtain']).max())
    b = put(put(buf(.52), 0, trong(420, .14, .5, 1, .5, 31), .7), .10, trong(360, .28, .7, 1, .45, 32), 1); o['lock'] = room(put(b, .10, ken('G4', .2), .45), -20)
    b = put(put(buf(.75), 0, trong(420, .14, .5, 1, .5, 33), .6), .10, ken('D5', .10), .6); o['unlock'] = room(put(b, .20, cc('G5', .5, .45), 1), -18, .2)
    b = put(buf(1.18), 0, trong(400, .2, .6, 1, .5, 34), .5)
    for i, (t, k, d) in enumerate(((0, 'G4', .13), (.13, 'B4', .13), (.26, 'D5', .62))): put(b, t, ken(k, d), .7 + .12 * i)
    o['scene'] = room(put(put(b, .26, ong('G5', .85, .8), .5), .26, ken('G4', .6), .4), -15, .3)
    b = put(put(buf(1.08), 0, ken('D5', .13), .8), .13, cc('G5', .92, .85, .8), 1); o['success'] = room(put(b, .13, ken('G4', .55), .35), -16, .28)
    b = put(put(buf(.48), 0, ken('C5', .11), 1), .14, ken('B4', .18), 1.05); put(b, 0, trong(420, .1, .4, 1, .6, 35), .4); o['error'] = put(b, .14, trong(390, .12, .4, 1, .6, 36), .4)
    b = put(put(buf(1.08), 0, ong('B5', .5, .45), .7), .11, ong('D6', .92, .85), 1); o['notify'] = room(put(b, .11, ken('D5', .4), .4), -15, .3)
    b = put(buf(2.45), 0, ong('B5', 1.3, 1.3), 1); put(b, 0, ken('B4', .45), .55); put(b, .52, ong('G5', 1.85, 1.6), 1.05); put(b, .52, ken('G4', 1.0), .6); o['doorbell'] = room(put(b, .52, ken('D5', 1.0), .4), -14, .42)
    return them(o, lambda k, d, t: cc(k, d, t) if t > .32 else ong(k, d, t), lambda k: put(ken(k, .13), 0, trong(420, .1, .4, 1, .6, 37), .4), (900, 2600, .7), -17)
def bo_hoa():
    """dương cầm nỉ, dàn dây gảy và kéo khẽ"""
    o = O(); gay = lambda k, d=.3, t=.3: mau('pizzicato-strings', k, d, t, 5500); pn = lambda k, d, t, i=0: nỉ(k, d, t, 3400, .15, i); day = lambda k, d, vao=.05: ngan('strings', k, d, vao, min(.25, d * .5), 4200)
    o['tap'] = put(buf(.12), 0, gay('B5', .115, .12), 1); o['slider_tick'] = put(buf(.05), 0, gay('D6', .045, .06), 1)
    for ten, a, c in (('toggle_on', 'G4', 'D5'), ('toggle_off', 'D5', 'G4')): b = put(buf(.68), 0, gay(a, .3, .25), .7); put(b, .09, pn(c, .55, .5, 1), 1); o[ten] = room(put(b, .09, gay(c, .4, .3), .4), -18, .22)
    b = put(buf(.88), 0, sweep_noise(.66, 700, 1700, .8, 74, .45), .16)
    for i, k in enumerate(('G4', 'B4', 'D5', 'E5', 'G5', 'B5')): put(b, .02 + .085 * i, gay(k, .35, .28), .5 + .05 * i)
    o['curtain'] = room(put(b, 0, vuot(day('G4', .8, .25), 0, .2), .22), -17, .22)
    b = put(put(buf(.52), 0, wood(660, .13, .0007, 27), .7), .09, gay('G4', .3, .22), .9); o['lock'] = room(put(b, .09, wood(430, .2, .0007, 24), 1), -20)
    b = put(put(buf(.78), 0, gay('G4', .2, .15), .6), .10, gay('B4', .25, .2), .7); o['unlock'] = room(put(put(b, .20, pn('E5', .55, .5, 3), 1), .20, gay('E5', .4, .3), .35), -18, .2)
    b = buf(1.18)
    for i, k in enumerate(('G4', 'D5', 'G5', 'B5')): put(b, i * .085, pn(k, .85, .8, 4 + i), .7 + .08 * i)
    o['scene'] = room(put(put(b, .05, day('G4', 1.05, .25), .22), .28, rac(.8, 4400, 2600, 31, 8), .07), -15, .3)
    b = put(put(buf(1.08), 0, pn('D5', .5, .45, 8), .75), .13, pn('G5', .92, .9, 9), 1); o['success'] = room(put(put(b, .13, day('B4', .8, .12), .22), .13, gay('G5', .5, .4), .3), -16, .28)
    b = put(put(buf(.48), 0, gay('C5', .2, .13), 1), .12, gay('B4', .28, .17), 1.05); put(b, 0, decay(pn('C5', .2, .3, 10), .12), .8); o['error'] = put(b, .12, decay(pn('B4', .26, .3, 10), .17), .8)
    b = put(put(buf(1.08), 0, pn('B5', .9, .7, 11), .9), .14, pn('D6', .85, .7, 12), .8); o['notify'] = room(put(put(b, 0, gay('B5', .4, .3), .4), 0, day('G5', .8, .15), .12), -15, .3)
    b = put(buf(2.45), 0, pn('B5', 1.3, 1.2, 13), 1); put(b, 0, pn('G5', 1.2, 1.1, 14), .55); put(b, .55, pn('G5', 1.8, 1.6, 15), 1.05); put(b, .55, pn('D5', 1.7, 1.5, 16), .6); o['doorbell'] = room(put(b, .5, day('G4', 1.6, .2), .26), -14, .42)
    return them(o, lambda k, d, t: put(pn(k, d, t, 17), 0, gay(k, min(d, .4), .3), .3) if t > .32 else gay(k, d, t * 1.2), lambda k: put(gay(k, .2, .14), 0, wood(420, .12, .001, 25), .3), (700, 1800, .8), -17)
def bo_sinh_nhat():
    """hộp nhạc, dây cót, nút chai bật, giấy màu"""
    o = O(); hn = hop_nhac; cot = lambda i=0, g=1.0: g * click(.022, 1600, 5200, .003, 250 + i); bat = lambda f=620, i=0: put(giot(f, i), 0, click(.012, 900, 3500, .0025, 260 + i), .5)        # nút chai bật "bốp"
    o['tap'] = put(put(buf(.12), 0, bat(760, 1)[:N(.10)], .8), 0, hn('G6', .11, .12, 1), .35); o['slider_tick'] = put(buf(.05), 0, cot(2), 1)
    for ten, a, c in (('toggle_on', 'G5', 'E6'), ('toggle_off', 'E6', 'G5')): b = put(put(buf(.65), 0, hn(a, .3, .25, 3), .75), .08, hn(c, .55, .5, 4), 1); o[ten] = room(put(b, 0, bat(700 if ten == 'toggle_on' else 560, 5), .28), -19, .2)
    b = buf(.88)
    for i in range(9): put(b, .02 + .055 * i, cot(6 + i), .26 + .02 * i)                                                     # quay dây cót
    for i, k in enumerate(('G5', 'A5', 'B5', 'D6')): put(b, .10 + .12 * i, hn(k, .35, .3, 15 + i), .45 + .06 * i)
    o['curtain'] = room(b, -19, .2)
    b = put(put(buf(.52), 0, cot(20), .6), .05, cot(21), .7); put(b, .11, hn('G4', .38, .35, 22), 1); o['lock'] = room(put(b, .11, wood(520, .15, .0006, 26), .6), -20)
    b = put(put(buf(.75), 0, cot(23), .6), .05, cot(24), .6); put(b, .10, hn('B4', .4, .3, 25), .65); o['unlock'] = room(put(put(b, .19, hn('G5', .52, .5, 26), 1), .19, bat(820, 27), .35), -18, .2)
    b = buf(1.18)
    for i, (t, k) in enumerate(((0, 'G5'), (.075, 'D6'), (.15, 'B5'), (.225, 'G6'))): put(b, t, hn(k, .9, .8, 28 + i), .62 + .08 * i)                 # nhảy quãng, không phải bài hát nào
    o['scene'] = room(put(put(b, .225, bat(900, 32), .4), .25, rac(.8, 3200, 6000, 33, 12), .12), -15, .28)
    b = put(put(buf(1.08), 0, hn('D5', .5, .45, 34), .75), .115, hn('G5', .92, .95, 35), 1); o['success'] = room(put(put(b, .115, hn('G6', .7, .5, 36), .3), .14, rac(.5, 3600, 6000, 37, 6), .08), -16, .26)
    b = put(put(buf(.45), 0, decay(hn('C5', .2, .25, 38), .11), 1), .13, decay(hn('B4', .26, .3, 38), .15), 1.05); put(b, 0, bat(420, 39), .4); o['error'] = put(b, .13, bat(380, 40), .45)
    b = put(put(put(buf(1.08), 0, hn('D6', .4, .35, 41), .7), .08, hn('B5', .4, .35, 42), .7), .16, hn('E6', .9, .85, 43), 1); o['notify'] = room(b, -16, .28)
    b = put(put(buf(2.45), 0, hn('D6', 1.0, .9, 44), .9), .14, hn('G6', .9, .8, 45), .45); put(b, .46, hn('B5', 1.2, 1.1, 46), .95); put(b, .46, hn('G5', 1.4, 1.3, 47), .5); put(b, .92, hn('G5', 1.45, 1.4, 48), 1.0); o['doorbell'] = room(put(b, 0, bat(760, 49), .25), -15, .38)
    return them(o, lambda k, d, t: hn(k, d, t, 50), lambda k: put(decay(hn(k, .2, .25, 51), .11), 0, bat(420, 52), .4), (1200, 3400, .6), -18)
BO_LE = [('sfx-tet', 'Tết', 'Lunar New Year', bo_tet, 'le'), ('sfx-trung-thu', 'Trung thu', 'Mid-Autumn', bo_trung_thu, 'le'), ('sfx-giang-sinh', 'Giáng sinh', 'Christmas', bo_giang_sinh, 'le'), ('sfx-nam-moi', 'Năm mới', 'New Year', bo_nam_moi, 'le'),
         ('sfx-gio-to', 'Giỗ Tổ', 'Hùng Kings’ Day', bo_gio_to, 'le'), ('sfx-quoc-khanh', 'Quốc khánh', 'National Day', bo_quoc_khanh, 'le'), ('sfx-hoa', 'Ngày của hoa', 'Flower day', bo_hoa, 'le'), ('sfx-sinh-nhat', 'Sinh nhật', 'Birthday', bo_sinh_nhat, 'le')]
