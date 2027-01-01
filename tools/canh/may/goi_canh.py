#!/usr/bin/env python3
"""Đóng thư mục nguồn của gói màn chờ (scene-*) và đoạn giới thiệu (intro-*) từ hình đã dựng.

goi_canh.py <thư mục nguồn ra> [tên…]   Hình lấy ở ra/, tiếng ở TIENG/intro/<tên>/. Đo bằng pixel của 1280x720.
"""
import json, sys, os, io, shutil
from pathlib import Path
from PIL import Image, ImageFilter
import numpy as np
RA, PNG = Path(__file__).resolve().parents[1] / 'ra', Path(__file__).resolve().parents[1] / 'png'
TIENG = Path(os.environ.get('TIENG', Path(__file__).resolve().parents[1] / 'tieng'))        # intro.ogg của từng theme

def S(file, at, pivot, **k): return dict(kind='sprite', file=file, at=list(at), pivot=list(pivot), **k)
def bay(file, n, size, ms, drift, seed, area=(-120, -80, 1520, 880), spin=.8, tumble=True, alpha=.95):
    return dict(kind='swarm', file=file, count=n, area=list(area), size=list(size), ms=list(ms), drift=list(drift), spin=spin, tumble=tumble, alpha=alpha, seed=seed)
def sao(n, area, seed, color='#FFF3D0', size=(.9, 2.4), ms=5200): return dict(kind='stars', count=n, area=list(area), size=list(size), color=color, ms=ms, seed=seed)
def den(at, size, color, fade): return dict(kind='glow', at=list(at), size=size, color=color, fade=list(fade))
def nuoc(n, area, color, seed): return dict(kind='glitter', count=n, area=list(area), size=[14, 90], color=color, ms=4200, seed=seed)
def phao(area, colors, ms, seed, size=150, n=34): return dict(kind='burst', count=n, area=list(area), size=size, colors=colors, ms=ms, seed=seed)

T, P = 'left', 'right'
L = {}
def canh(ten, vi, en, goc, ben, muc, lop, y=360, wide=470, mo='#000000', toi=0, vao=None, them=None, md=('', ''), hang=1):
    """goc: tâm nguồn sáng; muc: (chữ, chữ phụ, nhấn); mo: màu lúc đoạn giới thiệu mở; toi: phủ tối thêm bên có đồng hồ;
    vao: {số lớp: enter} trong đoạn giới thiệu; them: lớp chỉ có trong đoạn giới thiệu."""
    L[ten] = dict(vi=vi, en=en, goc=goc, ben=ben, muc=muc, lop=lop, y=y, wide=wide, mo=mo, toi=toi, vao=vao or {}, them=them or [], md=md, hang=hang)

canh('tet', 'Tết', 'Lunar New Year', (850, 318), T, ('#FFF1DC', '#F0C9A4', '#F6C667'), [
    den((850, 318), 360, '#FFC56B', (0, .20, 9000, 0)),
    S('tet-den', (640, -14), (130, 48), scale=.86, sway=[2.6, 5600, 0]),
    S('tet-den', (742, -40), (130, 48), scale=.56, sway=[3.4, 4700, .3]),
    S('tet-canh', (1285, 40), (725, 80), sway=[.7, 11000, .1]),
    bay('canh-mai', 13, (.2, .5), (15000, 26000), (-190, 42), 7)], mo='#240A0D',
    vao={1: [300, 1300, 0, -330, 1, 9], 2: [650, 1300, 0, -330, 1, -9], 3: [900, 1700, 330, -90, 1, 5]},
    md=('Dê giấy đỏ trong vầng trăng, cành mai và lồng đèn đung đưa, cánh mai rơi.', 'A red paper goat in the full moon, apricot blossom and lanterns swaying, petals falling.'))
canh('trung-thu', 'Trung thu', 'Mid-Autumn', (420, 300), P, ('#FFF6DF', '#C9D3F2', '#FFD27A'), [
    den((420, 300), 330, '#FFE3A0', (0, .20, 10000, 0)),
    sao(22, (720, 20, 540, 300), 3),
    S('trung-thu-sao', (640, -14), (150, 0), scale=.62, sway=[3.2, 6200, 0]),
    S('trung-thu-sao', (70, -40), (150, 0), scale=.5, sway=[4, 5300, .4]),
    bay('dom', 12, (.25, .7), (16000, 30000), (60, 70), 5, area=(0, 260, 1280, 420), spin=0, tumble=False, alpha=.8)], mo='#0B1433',
    vao={2: [500, 1400, 0, -300, 1, 10], 3: [800, 1400, 0, -300, 1, -10]},
    md=('Trăng rằm sau gốc đa và thỏ ngọc, đèn ông sao, đom đóm bay.', 'The full moon behind the banyan and the jade rabbit, star lanterns, fireflies.'))
canh('giang-sinh', 'Giáng sinh', 'Christmas', (880, 330), T, ('#F4FBF5', '#BFD9CC', '#F3CE7A'), [
    den((880, 300), 320, '#FFE9B0', (0, .16, 9000, 0)),
    den((872, 512), 90, '#FFB547', (.12, .38, 4300, 0)),
    S('giang-sinh-do', (668, -30), (75, 0), scale=.95, sway=[1.8, 5400, 0]),
    S('giang-sinh-vang', (1148, -20), (75, 0), scale=.85, sway=[2.2, 4900, .3]),
    S('giang-sinh-do', (1232, -60), (75, 0), scale=.72, sway=[2.4, 4500, .6]),
    bay('tuyet', 34, (.07, .3), (12000, 26000), (-60, 46), 11, spin=.5, tumble=False, alpha=.85)], mo='#0A1F1A',
    vao={2: [350, 1200, 0, -300, 1, 8], 3: [600, 1200, 0, -300, 1, -8], 4: [850, 1200, 0, -300, 1, 8]},
    md=('Nhà gỗ sáng đèn dưới tán thông, tuyết rơi chậm.', 'A lit cabin among the firs, snow falling slowly.'))
canh('nam-moi', 'Năm mới', 'New Year', (470, 330), P, ('#FBF6EA', '#C9C6C0', '#F2D59A'), [
    den((470, 330), 330, '#FFE2AE', (0, .14, 9000, 0)),
    phao((820, 70, 360, 70), ['#F2D59A', '#FFB46B', '#FFF3D8'], 5200, 4, 130),
    phao((60, 60, 520, 40), ['#F2D59A', '#FF9D7A', '#BFE3FF'], 7300, 9, 110, 26),
    sao(26, (900, 10, 370, 260), 6, size=(.8, 2))], mo='#0D0F14', wide=410, y=390,
    them=[bay('giay-vang', 22, (.4, .9), (2600, 4800), (40, 60), 21, spin=2), ],
    md=('Thành phố giao thừa, pháo hoa nở trên những tòa nhà sáng đèn.', 'The city at midnight, fireworks over lit towers.'))
canh('quoc-khanh', 'Quốc khánh', 'National Day', (880, 340), T, ('#FFF3DC', '#F2C6A6', '#FFD166'), [
    den((872, 310), 330, '#FFE39A', (0, .24, 8000, 0)),
    bay('canh-hong', 12, (.2, .46), (15000, 26000), (-150, 44), 13)], mo='#2A0A0C',
    them=[phao((560, 90, 620, 160), ['#FFD166', '#FF8A5C', '#FFF1C9'], 2500, 5, 170)],
    md=('Sao vàng trong vầng sáng, chim câu và sen hồng.', 'A gold star in the rising light, doves and pink lotus.'))
canh('gio-to', 'Giỗ Tổ', 'Hùng Kings Day', (850, 320), T, ('#FFF0D6', '#E0BE94', '#F0B85C'), [
    den((850, 318), 400, '#FFCE7A', (.05, .30, 9000, 0)),
    S('gio-to-trong', (850, 318), (200, 200), scale=.80, turn=240000),
    bay('dom', 9, (.2, .5), (18000, 32000), (50, 50), 8, spin=0, tumble=False, alpha=.7)], y=478, mo='#1C1008',
    vao={1: [500, 1100, 0, 0, .55, -24]},
    md=('Trống đồng xoay chậm trước mặt trời, đàn chim Lạc bay qua núi.', 'A bronze drum turning slowly before the sun, Lạc birds over the hills.'))
canh('hoa', 'Ngày hoa', 'Flowers', (880, 330), T, ('#FFF1F0', '#F2C4CC', '#FFC9A8'), [
    den((880, 330), 340, '#FFE8B8', (0, .22, 9000, 0)),
    bay('canh-hong', 16, (.22, .55), (14000, 26000), (-170, 46), 17)], mo='#2A0F1A',
    md=('Hoa giấy nở trước nắng, cánh hoa bay. Dành cho 8/3 và 20/10.', 'Paper flowers in the sun, petals drifting. For 8 March and 20 October.'))
canh('sinh-nhat', 'Sinh nhật', 'Birthday', (870, 340), T, ('#FFF4EC', '#DCC3E6', '#FFC98A'), [
    den((870, 330), 320, '#FFE3AA', (0, .16, 9000, 0)),
    *[den((x, 312), 20, '#FFC25A', (.55, 1, ms, .2 * i)) for i, (x, ms) in enumerate(((827, 1700), (848, 2100), (869, 1500), (891, 1900), (912, 2300)))],
    S('bong-hong', (606, 640), (75, 330), scale=.92, bob=[8, 16, 9000, 0], sway=[2.2, 7000, 0]),
    S('bong-xanh', (1180, 560), (75, 330), scale=1, bob=[9, 18, 10000, .3], sway=[2, 7600, .4]),
    S('bong-vang', (1108, 690), (75, 330), scale=.8, bob=[7, 14, 8000, .6], sway=[2.6, 6400, .7]),
    bay('giay-vang', 9, (.4, .8), (14000, 24000), (-40, 50), 3, spin=1.6), bay('giay-xanh', 7, (.4, .8), (14000, 24000), (-40, 50), 5, spin=1.6)], mo='#1E1030', wide=440,
    vao={6: [300, 1500, 0, 420, 1, 6], 7: [550, 1500, 0, 420, 1, -6], 8: [800, 1500, 0, 420, 1, 6]},
    md=('Bánh kem ba tầng, nến cháy và bóng bay.', 'A three-tier cake, candles and balloons.'))
canh('tinh-nhan', 'Tình nhân', 'Valentine', (870, 330), T, ('#FFF0EC', '#EFC0BE', '#FFB49C'), [
    den((870, 300), 330, '#FFD9C0', (0, .20, 7000, 0)),
    S('tim-do', (606, -54), (75, 0), scale=.86, sway=[2.4, 5600, 0]),
    S('tim-hong', (1146, -40), (75, 0), scale=.92, sway=[2.2, 6100, .35]),
    S('tim-do', (1232, -92), (75, 0), scale=.74, sway=[2.8, 5000, .7]),
    bay('tim-giay', 9, (.3, .62), (16000, 27000), (-120, 40), 41), bay('canh-hong', 7, (.18, .4), (15000, 26000), (-150, 44), 42)], mo='#260A15', wide=430,
    vao={1: [250, 1200, 0, -320, 1, 8], 2: [550, 1200, 0, -320, 1, -8], 3: [800, 1200, 0, -320, 1, 8]},
    md=('Hai thiên nga giấy trong trái tim nhiều lớp, tim treo đung đưa, hoa giấy ở góc.', 'Two paper swans inside a layered heart, hanging hearts swaying, paper flowers in the corner.'))
canh('thieu-nhi', 'Thiếu nhi', "Children's Day", (860, 330), T, ('#F4FCF8', '#BFDEDD', '#FFD27A'), [
    den((944, 246), 210, '#FFE9A8', (0, .26, 8000, 0)),
    S('chong-do', (690, 520), (120, 120), scale=.62, turn=10000), S('chong-xanh', (1056, 470), (120, 120), scale=.78, turn=13000), S('chong-hong', (1204, 560), (120, 120), scale=.56, turn=11500),
    S('dieu', (1180, 196), (130, 120), scale=.62, bob=[20, 24, 9500, 0], sway=[5, 6200, .2]),
    bay('dom', 8, (.2, .5), (17000, 30000), (80, 50), 43, spin=0, tumble=False, alpha=.75)], mo='#0B2433', wide=440,
    vao={1: [60, 1300, 0, 60, .4, -45], 2: [200, 1400, 0, 60, .4, 45], 3: [340, 1300, 0, 60, .4, -45], 4: [900, 1500, -260, 260, .7, 18]},
    md=('Cầu vồng giấy trên đồi cỏ, chong chóng quay và diều bay.', 'A paper rainbow over grassy hills, pinwheels turning and a kite in the wind.'))
canh('vu-lan', 'Vu Lan', 'Vu Lan', (440, 290), P, ('#F7F1FB', '#C9BEDF', '#FFC7A0'), [
    den((420, 250), 330, '#FFE6D0', (0, .18, 10000, 0)),
    sao(22, (760, 20, 500, 300), 44, '#F0E8FF', (.8, 1.9)),
    nuoc(22, (150, 470, 620, 200), '#FFD6B8', 45),
    den((420, 512), 110, '#FFB070', (.10, .32, 4600, 0)), den((172, 556), 100, '#FFB070', (.08, .28, 5200, .4)), den((690, 548), 90, '#FFB070', (.08, .28, 4900, .7)),
    S('hoa-dang', (560, 640), (150, 180), scale=.50, bob=[26, 5, 15000, 0], sway=[1.4, 6200, 0]),
    S('hoa-dang', (880, 668), (150, 180), scale=.38, bob=[34, 4, 18000, .4], sway=[1.6, 5600, .3]),
    bay('dom', 10, (.2, .5), (18000, 32000), (40, 60), 46, area=(0, 300, 1280, 400), spin=0, tumble=False, alpha=.75)], mo='#131430', y=340, wide=440,
    vao={6: [500, 1800, -180, 30, .8, 0], 7: [900, 1800, 200, 20, .8, 0]},
    md=('Hoa đăng trôi trên sông dưới trăng rằm, bóng chùa xa.', 'Lotus lanterns on the river under a full moon, a pagoda far away.'))
canh('halloween', 'Halloween', 'Halloween', (870, 300), T, ('#FFF2E2', '#D6BBD0', '#FFAE5C'), [
    den((890, 290), 360, '#FFC46E', (0, .24, 9000, 0)),
    den((1002, 662), 130, '#FF9A3A', (.10, .42, 2600, 0)), den((840, 688), 96, '#FF9A3A', (.08, .36, 3100, .35)), den((1140, 684), 100, '#FF9A3A', (.08, .36, 2800, .7)),
    S('doi', (640, 150), (100, 35), scale=.36, bob=[150, 30, 15000, 0], sway=[7, 2400, 0]),
    S('doi', (1096, 108), (100, 35), scale=.28, bob=[-170, 26, 18000, .3], sway=[8, 2100, .4]),
    S('doi', (742, 262), (100, 35), scale=.20, bob=[130, 34, 13000, .6], sway=[9, 1900, .7]),
    bay('dom', 8, (.16, .4), (18000, 32000), (-50, 50), 48, area=(560, 300, 720, 400), spin=0, tumble=False, alpha=.6)], mo='#170D22',
    vao={4: [500, 1500, 560, -120, 2.2, 24], 5: [750, 1500, -620, 60, 2, -22], 6: [1000, 1500, 420, 160, 2.4, 20]},
    md=('Bí ngô thắp đèn trước ngôi nhà nghiêng, dơi giấy bay qua trăng cam.', 'Lit pumpkins before a crooked house, paper bats crossing an orange moon.'))
canh('nha-giao', 'Nhà giáo', "Teachers' Day", (440, 300), P, ('#FBF8EA', '#CBD3B8', '#F0CE84'), [
    den((440, 280), 340, '#FFEFC0', (0, .20, 10000, 0)),
    S('hac-trang', (742, 170), (150, 130), scale=.56, bob=[18, 20, 9800, 0], sway=[3, 7400, 0]),
    S('hac-do', (936, 96), (150, 130), scale=.38, bob=[20, 16, 8600, .4], sway=[3.4, 6600, .3]),
    bay('dom', 11, (.2, .5), (18000, 32000), (70, 44), 50, spin=0, tumble=False, alpha=.75)], mo='#12241C', wide=380, y=390,
    vao={1: [1000, 1900, -330, 330, .25, -14], 2: [1250, 1900, -480, 400, .2, -18]},
    md=('Quyển sách mở bên bó hoa, hạc giấy bay ra từ trang sách.', 'An open book beside flowers, paper cranes flying out of its pages.'))
canh('ngay-dem', 'Ngày và Đêm', 'Day and Night', (870, 380), T, ('#FFF3E0', '#D8BFA2', '#FFB547'), [
    den((870, 360), 340, '#FFC36B', (0, .24, 11000, 0)),
    sao(20, (20, 30, 330, 520), 2),
    bay('dom', 14, (.18, .5), (18000, 34000), (40, 60), 6, area=(620, 120, 520, 520), spin=0, tumble=False, alpha=.7)], mo='#110F0D',
    md=('Mặt trời sau vòm cửa, sao bên phía đêm.', 'The sun behind an arch, stars on the side of the night.'))
canh('gach-bong', 'Gạch bông', 'Cement tiles', (1080, 160), T, ('#FFF4E4', '#E2C7A8', '#F0A86E'), [
    den((1080, 150), 520, '#FFD08A', (0, .22, 12000, 0)),
    bay('dom', 14, (.18, .5), (18000, 34000), (-60, 50), 9, spin=0, tumble=False, alpha=.75)], toi=.86, mo='#161412',
    md=('Nắng xiên trên nền gạch bông nhà phố cũ.', 'Slanting sun on old town cement tiles.'))
canh('gom-xanh', 'Gốm xanh', 'Blue porcelain', (470, 300), P, ('#F3F8FF', '#BFD2F2', '#9CCBFF'), [
    den((460, 300), 330, '#DCEBFF', (0, .22, 10000, 0)),
    bay('canh-trang', 11, (.18, .42), (16000, 28000), (120, 44), 10)], mo='#0B1736',
    md=('Hoa sen men lam bên hồ trăng, cánh sen trắng bay.', 'Blue-glaze lotus by a moonlit lake, white petals drifting.'))
canh('vuon-la', 'Vườn lá', 'Leaf garden', (870, 330), T, ('#F4FBEF', '#C3DEC0', '#B7E08A'), [
    den((870, 320), 340, '#F4FFB8', (0, .20, 9000, 0)),
    bay('la', 12, (.3, .75), (15000, 27000), (-170, 50), 12)], mo='#0B130F',
    md=('Nắng xuyên vòm lá, lá rơi nhẹ.', 'Sun through a round of leaves, leaves falling lightly.'))
canh('den-long', 'Đèn lồng', 'Lanterns', (900, 330), T, ('#FFF1E2', '#E3BC9C', '#FFA65C'), [
    den((910, 250), 320, '#FFCB7A', (0, .16, 9000, 0)),
    den((640, 300), 150, '#FF7A3A', (.10, .24, 5200, .1)), den((1190, 250), 150, '#FF9A3A', (.10, .24, 6100, .5)),
    S('den-do', (640, -30), (75, 0), scale=1.15, sway=[2.4, 5600, 0]),
    S('den-vang', (770, -70), (75, 0), scale=.8, sway=[3, 4800, .35]),
    S('den-xanh', (1075, -70), (75, 0), scale=.85, sway=[2.8, 5000, .6]),
    S('den-vang', (1196, -20), (75, 0), scale=1.05, sway=[2.4, 5900, .15]),
    bay('dom', 9, (.2, .5), (18000, 32000), (-50, 60), 15, spin=0, tumble=False, alpha=.75)], mo='#140E12',
    vao={3: [100, 900, 0, -260, 1, 9], 4: [400, 900, 0, -260, 1, -9], 5: [700, 900, 0, -260, 1, 9], 6: [980, 900, 0, -260, 1, -9]},
    md=('Phố cổ lên đèn, bốn chiếc lồng đèn đung đưa.', 'The old town lights up, four lanterns swaying.'))
canh('hoa-dao', 'Hoa đào', 'Peach blossom', (470, 310), P, ('#FFF3F1', '#F2C3C8', '#FFB0BE'), [
    den((440, 280), 340, '#FFE4DC', (0, .20, 10000, 0)),
    S('hoa-dao-canh', (0, 40), (40, 70), sway=[.8, 10500, 0]),
    bay('canh-dao', 15, (.2, .5), (15000, 26000), (190, 44), 14)], mo='#1D0B0E',
    vao={1: [250, 1700, -330, -80, 1, -5]},
    md=('Cành đào trước nắng sớm, cánh đào bay theo gió.', 'A peach branch in early sun, petals on the wind.'))
canh('doi-chieu', 'Đồi chiều', 'Evening hills', (870, 360), T, ('#FFF0E8', '#E6B9AE', '#FFA98E'), [
    den((865, 340), 360, '#FFC27A', (0, .26, 11000, 0)),
    S('chim-bay', (980, 175), (95, 50), scale=.9, bob=[150, 22, 110000, 0]),
    bay('dom', 9, (.2, .45), (18000, 32000), (-70, 40), 18, area=(560, 260, 720, 420), spin=0, tumble=False, alpha=.7)], mo='#170F1A',
    vao={1: [500, 1800, -260, 60, .7, 0]},
    md=('Mặt trời lặn sau đồi, đàn chim về tổ.', 'The sun setting behind the hills, birds going home.'))
canh('vinh-dem', 'Vịnh đêm', 'Bay at night', (840, 260), T, ('#EFFAFC', '#A9CBD6', '#7FDCF2'), [
    den((818, 246), 330, '#DDF6FF', (0, .20, 10000, 0)),
    sao(24, (10, 20, 440, 330), 1, '#E8F8FF'),
    nuoc(34, (560, 470, 640, 190), '#CFF3FF', 4),
    S('vinh-dem-thuyen', (760, 560), (95, 100), scale=.8, bob=[90, 3, 70000, .1], sway=[1.2, 6000, 0]),
    ], mo='#06131D', y=380,
    vao={3: [600, 2200, -240, 0, 1, 2]},
    md=('Trăng trên vịnh, thuyền gỗ trôi qua vệt sáng.', 'The moon over the bay, a wooden boat crossing its light.'))
canh('dong-muc', 'Đồng mức', 'Contour lines', (870, 340), T, ('#F6F6F4', '#B9BDC3', '#E3E7EE'), [
    den((870, 340), 380, '#F2F4F8', (0, .16, 12000, 0)),
    bay('dom', 8, (.15, .4), (20000, 34000), (-40, 40), 19, spin=0, tumble=False, alpha=.5)], mo='#0F1011',
    md=('Núi giấy xếp theo đường đồng mức, ánh sáng trượt chậm.', 'Paper mountains along their contour lines, light passing slowly.'))
canh('ro-xa', 'Rõ từ xa', 'Clear from afar', (640, 360), 'center', ('#FFFFFF', '#D9DDE3', '#FFB547'), [
    den((640, 700), 420, '#FFB547', (.02, .12, 12000, 0))], mo='#000000', wide=800,
    md=('Nền đen, đồng hồ thật lớn, một vệt sáng hổ phách.', 'Black, a very large clock, one line of amber light.'))

# tâm và cỡ mặt trời, mặt trăng trong từng cảnh: chỗ ánh sáng mở ra và vòng sáng quét quanh; 0: không có vòng
VONG = {'tet': (847, 310, 196), 'trung-thu': (410, 304, 204), 'giang-sinh': (880, 259, 126), 'nam-moi': (470, 330, 0), 'quoc-khanh': (880, 317, 112), 'gio-to': (850, 318, 0), 'hoa': (883, 315, 180), 'sinh-nhat': (870, 340, 0), 'tinh-nhan': (870, 330, 0), 'thieu-nhi': (944, 246, 66), 'vu-lan': (420, 246, 132), 'halloween': (890, 290, 172), 'nha-giao': (440, 280, 140), 'ngay-dem': (867, 336, 132), 'gach-bong': (1080, 150, 0), 'gom-xanh': (469, 299, 176), 'vuon-la': (861, 315, 160), 'den-long': (920, 251, 100), 'hoa-dao': (459, 272, 150), 'doi-chieu': (867, 339, 150), 'vinh-dem': (829, 248, 122), 'dong-muc': (907, 344, 100), 'ro-xa': (640, 360, 0)}

# màn chờ vật liệu thật: hai thế sáng của cùng một cảnh, app cho sáng trượt chậm từ thế này sang thế kia; không kèm theme
VAT = {}
def vat(ten, tep, vi, en, muc, lop, md, y=360, wide=440, hang=1, nhip=26000):
    canh(ten, vi, en, (890, 360), T, muc, [S(f'vl-{tep}-b', (540, 0), (540, 0), fade=[0, 1, nhip, 0])] + lop, y=y, wide=wide, hang=hang, md=md); VAT[ten] = tep
TRANG = ('#F6F4EF', '#B9B6AE', '#E3BE84')
vat('men-ran', 'gom-ran', 'Bát men rạn', 'Crackle glaze', TRANG, [
    sao(20, (0, 0, 1280, 720), 31, '#DCE6E0', (.7, 1.6), 7000),
    S('vl-gom-ran-bi', (985, 205), (50, 50), scale=.86, bob=[6, 13, 11000, 0])],
    ('Bát men rạn miệng bịt đồng trước vành trăng mảnh, viên bi đồng lơ lửng, sáng trượt chậm trên men.', 'A crackle-glazed bowl with a brass rim before a thin moon, a brass ball floating, light sliding over the glaze.'))
vat('vong-ngoc', 'ngoc-dong', 'Vòng ngọc', 'Jade ring', ('#F2F6F2', '#AFBDB4', '#9FD0B4'), [
    sao(18, (0, 0, 1280, 720), 32, '#D8F0E4', (.7, 1.6), 7600),
    S('vl-ngoc-dong-bi', (706, 566), (50, 50), scale=.7, bob=[10, 12, 12500, .2])],
    ('Vòng ngọc treo trên thanh đồng đỏ, vân ngọc sáng dần rồi dịu lại.', 'A jade ring on a copper bar, its veins slowly brightening and fading.'), hang=2, wide=250)
vat('lam-go', 'lam-go', 'Lam gỗ', 'Wood slats', ('#FBF1E4', '#C9B49C', '#E7B27A'), [
    bay('dom', 9, (.14, .36), (20000, 36000), (-40, 40), 33, area=(560, 0, 700, 720), spin=0, tumble=False, alpha=.55)],
    ('Lam gỗ óc chó lượn sóng, quả cầu kính uốn cong những thanh lam khi sáng đi qua.', 'Walnut slats in a wave, a glass ball bending them as the light goes by.'))
vat('vanh-thep', 'quy-dao', 'Vành thép', 'Steel orbits', ('#F4F6FA', '#AEB5C2', '#C9D5EE'), [
    sao(34, (0, 0, 1280, 720), 34, '#E6EEFF', (.7, 1.9), 6400),
    S('vl-quy-dao-bi', (1128, 214), (50, 50), scale=.62, bob=[22, 14, 17000, .4])],
    ('Quả cầu đá đen vân trắng giữa ba vành thép nghiêng, một viên bi thép trôi bên ngoài.', 'A black marble sphere inside three tilted steel rings, a steel ball drifting outside.'), hang=2, wide=250)
vat('da-ong', 'vom-dat', 'Vòm đá ong', 'Laterite arches', ('#FFF3E6', '#CDB29C', '#EBAF7E'), [
    bay('dom', 8, (.14, .36), (20000, 36000), (-40, 40), 35, area=(560, 0, 700, 720), spin=0, tumble=False, alpha=.55)],
    ('Ba lớp vòm đá ong lùi dần, viên bi đồng nằm ở ngưỡng cửa, bóng nắng đổi hướng.', 'Three laterite arches one behind the other, a brass ball on the sill, the shadows turning.'))

NGUOI = 'Lumio tự dựng bằng mã Blender (thư mục tools/canh), không dùng ảnh, mô hình hay tranh của bên khác. Bản quyền Lumio.'

def cat(ten):
    """Cắt sát hình, chừa 2 px; trả (tên tệp, ảnh, lệch)."""
    im = Image.open(RA / f'{ten}.png').convert('RGBA')
    if ten.startswith('vl-') and ten.endswith('-b'):        # thế sáng thứ hai: nửa phải của cảnh, mép trái và mép ngoài tan dần
        a = np.asarray(im.crop((540, 0, 1280, 720))).copy(); x, y = np.arange(740), np.arange(720)
        a[..., 3] = (255 * np.clip(x / 40, .004, 1)[None, :] * np.ones((720, 1))).astype('uint8')
        return ten.replace('-', '_'), Image.fromarray(a, 'RGBA'), (540, 0)
    x0, y0, x1, y1 = im.getchannel('A').point(lambda v: 255 if v > 4 else 0).getbbox()
    x0, y0, x1, y1 = max(0, x0 - 2), max(0, y0 - 2), min(im.width, x1 + 2), min(im.height, y1 + 2)
    if (x1 - x0) < 12: x0, x1 = x0 - 4, x1 + 4
    return ten.replace('-', '_'), im.crop((x0, y0, x1, y1)), (x0, y0)

def nen(ten, c):
    im = Image.open(RA / (f'vl-{VAT[ten]}-a.png' if ten in VAT else f'{ten}-nen.png')).convert('RGB').resize((1280, 720))
    if c['toi']:
        a = np.asarray(im, float)
        x = np.linspace(0, 1, 1280)[None, :, None]; y = np.linspace(-1, 1, 720)[:, None, None]
        if c['ben'] == P: x = 1 - x
        phu = c['toi'] * np.clip(1.12 - (x / .62) ** 2.2, 0, 1) * (1 - .12 * y * y)
        im = Image.fromarray(np.clip(a * (1 - phu) + np.array([22, 14, 9]) * phu, 0, 255).astype('uint8'))
    return im

def dong(ra, ten):
    c = L[ten]
    cat_ = {}
    def lop(ds, vao):
        out = []
        for i, l in enumerate(ds):
            l = json.loads(json.dumps(l))
            if 'file' in l:
                if l['file'] not in cat_: cat_[l['file']] = cat(l['file'])
                tep, _, (dx, dy) = cat_[l['file']]
                l['file'] = tep + '.webp'
                if 'pivot' in l: l['pivot'] = [round(l['pivot'][0] - dx, 1), round(l['pivot'][1] - dy, 1)]
            if i in vao: l['enter'] = vao[i]
            out.append(l)
        return out
    x = {'left': 72, 'right': 1208, 'center': 640}[c['ben']]
    ink, dim, acc = c['muc']
    cho = dict(clock=dict(at=[x, c['y']], wide=c['wide'], align=c['ben'], lines=c['hang'], ink=ink, dim=dim, accent=acc), layers=lop(c['lop'], {}))
    if ten in VAT:
        ghi_goi(ra, ten, c, cat_, [('scene', cho, 'màn chờ')]); return
    moc = json.load(open(TIENG / ten / 'moc.json'))
    dinh = round(moc['dinh'] * 1000); ms = round(moc['dai'] * 1000)
    beats = [[round(m['t'] * 1000), 1 if abs(m['t'] * 1000 - dinh) < 30 else .3] for m in moc['moc'] if m['t'] * 1000 < ms - 600][:16]
    gx, gy, vong = VONG[ten]
    mo_dau = lop(c['lop'], c['vao']) + lop(c['them'], {})
    if vong: mo_dau.insert(1, dict(kind='ring', at=[gx, gy], size=vong, wide=2.4, color=acc, fade=[.25, .6, 3000, 0], enter=[500, 1100, 0, 0, 1, 0]))
    mo_dau.insert(1, dict(kind='glow', at=[gx, gy], size=430, color=l_mau(c), fade=[0, .06, 3000, 0], beat=.42))
    gt = dict(ms=ms, veil=c['mo'], open=[gx, gy, 0, 1500], beats=beats, name=dict(at=[x, c['y']], wide=c['wide'], align=c['ben'], ink=ink, accent=acc), layers=mo_dau)
    ghi_goi(ra, ten, c, cat_, [('scene', cho, 'màn chờ'), ('intro', gt, 'đoạn giới thiệu')])

def ghi_goi(ra, ten, c, cat_, cac):
    im = nen(ten, c)
    for loai, doc, viec in cac:
        d = ra / f'{loai}s' / f'{loai}-{ten}'
        if d.exists(): shutil.rmtree(d)
        d.mkdir(parents=True)
        dung = {l['file'][:-5] for l in doc['layers'] if 'file' in l}
        png = PNG / f'{loai}-{ten}'; png.mkdir(parents=True, exist_ok=True)
        ghi = [f'- `back.jpg`: {"cảnh vật liệu" if ten in VAT else "cảnh giấy cắt lớp"} "{c["vi"]}". {NGUOI}']
        im.save(d / 'back.jpg', quality=90, subsampling=0, optimize=True); im.save(png / 'back.png')
        for tep, h, _ in cat_.values():
            if tep in dung:
                h.save(d / f'{tep}.webp', quality=88, alpha_quality=92, method=6); h.save(png / f'{tep}.png')
                ghi.append(f'- `{tep}.webp`: hình rời của cảnh. {NGUOI}')
        (d / f'{loai}.json').write_text(json.dumps(doc, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
        ghi.append(f'- `{loai}.json`: chuyển động của {viec}, Lumio tự viết.')
        if loai == 'intro':
            shutil.copy(TIENG / ten / 'intro.ogg', d / 'intro.ogg')
            ghi.append('- `intro.ogg`: tiếng Lumio tự tổng hợp và phối, nguồn từng mẫu ghi trong `tools/sfx` của kho này.')
        (d / 'NGUON.md').write_text(f'# {loai}-{ten}: nguồn và giấy phép\n\n' + '\n'.join(ghi) + '\n- `thumb.jpg`, `preview-1.jpg`: hình vẽ từ chính gói này.\n', encoding='utf-8')
        vi, en = c['vi'], c['en']
        mota = dict(vi=c['md'][0], en=c['md'][1]) if loai == 'scene' else dict(vi=f'Đoạn giới thiệu của theme {vi}.', en=f'The intro of the {en} theme.')
        (d / 'pack.json').write_text(json.dumps(dict(schema=1, id=f'{loai}-{ten}', type=loai, format=1, versionCode=1, min_panel=MIN, name=dict(vi=vi, en=en), desc=mota, author='Lumio', license='Lumio', files={}), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    kb = lambda d: sum(p.stat().st_size for p in d.iterdir()) // 1024
    print(ten, *(f'{x[0]} {kb(ra / (x[0] + "s") / (x[0] + "-" + ten))} KB' for x in cac), 'hình rời', sum(h.width * h.height for _, h, _ in cat_.values()))

def l_mau(c): return next(l['color'] for l in c['lop'] if l['kind'] == 'glow')
MIN = 27010105
if __name__ == '__main__':
    for t in sys.argv[2:] or L: dong(Path(sys.argv[1]), t)
