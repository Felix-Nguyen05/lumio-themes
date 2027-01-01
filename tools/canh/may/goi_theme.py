#!/usr/bin/env python3
"""goi_theme.py <nguồn ra> [tên]: theme dịp lễ (nền tối, nền sáng) và bộ set-*. Hình dựng ở ra/ và ra/ngay/, hoặc thư mục trong RA_."""
import json, os, sys
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 've-viet')); sys.path.insert(0, str(Path(__file__).parent))
import ve, goi
from PIL import Image, ImageDraw, ImageFilter
RA = Path(os.environ.get('RA_') or Path(__file__).resolve().parents[1] / 'ra')
A1 = 'Lumio dựng bằng mã Blender (`tools/canh`), không dùng ảnh ngoài'
B = goi.bo
THEME = {
 'tet': ('Tết', 'Lunar New Year', 'Dê giấy đỏ trong vầng trăng vàng, mây cuộn. Nền tối đỏ son, nền sáng hồng phấn.', 'A red paper goat in a golden moon, curling clouds. Vermilion when dark, soft pink when light.',
   B('#240A0D #35111A #EA35111A #481B25 #66303A #FFF2E4 #D9B5A6 #94686A', '#FFB547'), B('#F9E6E2 #FFFCFA #F0FFFCFA #FBEFEB #E8CCC5 #33100F #6E4A46 #A68580', '#FFB547'),
   [dict(calendar='lunar', month=1, day=1, before=8, after=9)]),
 'trung-thu': ('Trung thu', 'Mid-Autumn', 'Trăng rằm, gốc đa và thỏ ngọc trên mây. Nền tối xanh đêm, nền sáng xanh sương.', 'The full moon, the banyan and the jade rabbit over clouds. Night blue when dark, mist blue when light.',
   B('#0B1433 #14204A #EA14204A #1E2D60 #30427C #F4F3FF #B4BEE0 #6B79A8', '#FFB547'), B('#E6EBF8 #FCFDFF #F0FCFDFF #EDF1FA #C9D3EA #101B3C #4B587C #8490B0', '#FFB547'),
   [dict(calendar='lunar', month=8, day=15, before=10, after=1)]),
 'giang-sinh': ('Giáng sinh', 'Christmas', 'Nhà gỗ dưới tán thông tuyết. Nền tối xanh thông, nền sáng xanh bạc hà.', 'A cabin among snowy firs. Fir green when dark, mint when light.',
   B('#0A1F1A #12302A #EA12302A #1B3F37 #2D564C #F1FAF5 #A9C8BC #668679', '#FF5A5F'), B('#E4F1EC #FCFEFD #F0FCFEFD #EBF5F1 #C6DDD4 #0E2A22 #48645B #7F998F', '#FF5A5F'),
   [dict(calendar='solar', month=12, day=25, before=15, after=1)]),
 'nam-moi': ('Năm mới', 'New Year', 'Thành phố giao thừa trong vòm giấy viền vàng. Nền tối than, nền sáng xám ngọc trai.', 'The city at midnight in a gold-rimmed paper arch. Charcoal when dark, pearl grey when light.',
   B('#0D0F14 #171A22 #EB171A22 #252935 #3A3F4E #F8F4EA #B5B1A8 #6F6E70', '#FFB547'), B('#EEECEC #FFFFFF #F0FFFFFF #F3F1F1 #D3CFD0 #1B191D #5A565C #8F8B90', '#FFB547'),
   [dict(calendar='solar', month=1, day=1, before=5, after=3)]),
 'gio-to': ('Giỗ Tổ', 'Hung Kings Day', 'Trống đồng và chim lạc trước vầng sáng. Nền tối nâu trầm, nền sáng màu giấy dó.', 'A bronze drum and lac birds before the glow. Deep brown when dark, handmade paper when light.',
   B('#1B1209 #2A1C0F #EA2A1C0F #3B2917 #574026 #FBF1E0 #CDB797 #8A7454', '#FFB547'), B('#F3E9D8 #FFFCF6 #F0FFFCF6 #F7EFE1 #DDCDB0 #2A1B0C #67523A #9A866B', '#FFB547'),
   [dict(calendar='lunar', month=3, day=10, before=2, after=0)]),
 'quoc-khanh': ('Quốc khánh', 'National Day', 'Sao vàng, bồ câu và hoa sen dưới tia nắng. Nền tối đỏ son, nền sáng màu nắng đào.', 'A gold star, doves and lotus under the sunbeams. Deep red when dark, warm peach when light.',
   B('#250B06 #39140C #EA39140C #4D1F14 #6C3422 #FFF3E2 #DEB9A0 #987057', '#FFB547'), B('#FAEADB #FFFCF8 #F0FFFCF8 #FBF1E6 #E8CEB8 #35130A #704C3C #A8857A', '#FFB547'),
   [dict(calendar='solar', month=4, day=30, before=2, after=1), dict(calendar='solar', month=9, day=2, before=3, after=1)]),
 'hoa': ('Ngày hoa', 'Flowers', 'Mẫu đơn giấy bên vầng sáng hồng, cho ngày của phụ nữ. Nền tối mận chín, nền sáng hồng phấn.', "Paper peonies by a rosy glow, for women's days. Plum when dark, powder pink when light.",
   B('#21101A #351A29 #EA351A29 #482639 #64394F #FFF1F5 #D9B3C2 #94697B', '#FF6FA3'), B('#FAE9EE #FFFCFD #F0FFFCFD #FBEFF3 #EACDD7 #32121F #6C4856 #A58390', '#FF6FA3'),
   [dict(calendar='solar', month=3, day=8, before=2, after=0), dict(calendar='solar', month=10, day=20, before=2, after=0)]),
 'sinh-nhat': ('Sinh nhật', 'Birthday', 'Bánh ba tầng, bóng bay và dây cờ. Nền tối tím, nền sáng tím nhạt.', 'A three-tier cake, balloons and bunting. Violet when dark, lilac when light.',
   B('#1A1030 #2A1B48 #EA2A1B48 #3A285E #52397C #F8F2FF #C6B4E0 #7E6C9C', '#FF9A4D'), B('#F0EAFA #FDFCFF #F0FDFCFF #F4EFFB #D7CBEC #1E1238 #5A4A7A #9384B0', '#FF9A4D'),
   []),
 'tinh-nhan': ('Tình nhân', 'Valentine', 'Hai thiên nga giấy trong trái tim nhiều lớp. Nền tối đỏ rượu, nền sáng hồng kem.', 'Two paper swans in a layered heart. Wine red when dark, creamy pink when light.',
   B('#240A15 #381222 #EA381222 #4C1C30 #6A3046 #FFF0EE #DDB2B6 #966470', '#FF5A5F'), B('#FAE7E8 #FFFCFC #F0FFFCFC #FBEEEF #EACACE #350F1C #704550 #A8818A', '#FF5A5F'),
   [dict(calendar='solar', month=2, day=14, before=0, after=0)]),
 'thieu-nhi': ('Thiếu nhi', "Children's Day", 'Cầu vồng giấy, chong chóng và diều trên đồi cỏ. Nền tối xanh hồ, nền sáng xanh trời nhạt.', 'A paper rainbow, pinwheels and a kite over the hills. Lake blue when dark, pale sky when light.',
   B('#0A2230 #11323F #EA11323F #1B4552 #2E606C #EFFBF8 #A9CCCE #648890', '#FFB547'), B('#E1F1F2 #FCFEFE #F0FCFEFE #EAF5F5 #C2DDE0 #0D2C38 #456470 #7C9AA4', '#FFB547'),
   [dict(calendar='solar', month=6, day=1, before=2, after=0)]),
 'vu-lan': ('Vu Lan', 'Vu Lan', 'Hoa đăng trôi dưới trăng rằm tháng Bảy. Nền tối chàm tím, nền sáng oải hương.', 'Lotus lanterns under the full moon of the seventh month. Indigo when dark, lavender when light.',
   B('#131430 #1E1F45 #EA1E1F45 #2B2C5A #434478 #F7F2FC #BFB6DA #7A739E', '#FF7A66'), B('#E9E7F6 #FDFCFF #F0FDFCFF #F0EEFA #CFCBE8 #17163A #525078 #8B88AE', '#FF7A66'),
   [dict(calendar='lunar', month=7, day=15, before=3, after=0)]),
 'halloween': ('Halloween', 'Halloween', 'Bí ngô thắp đèn, nhà nghiêng và dơi giấy trước trăng cam. Nền tối tím than, nền sáng tím khói.', 'Lit pumpkins, a crooked house and paper bats before an orange moon. Violet black when dark, smoky lilac when light.',
   B('#170D22 #271636 #EA271636 #372148 #513463 #FFF3E8 #CDB2CE #866C8C', '#FF9A4D'), B('#EFE6F4 #FDFBFF #F0FDFBFF #F4EDF8 #D8C7E2 #220F32 #5E4870 #9682A6', '#FF9A4D'),
   [dict(calendar='solar', month=10, day=31, before=3, after=0)]),
 'nha-giao': ('Nhà giáo', "Teachers' Day", 'Quyển sách mở, hạc giấy bay ra từ trang sách. Nền tối xanh bảng, nền sáng xanh trà.', 'An open book with paper cranes flying from its pages. Blackboard green when dark, tea green when light.',
   B('#10211A #1A3127 #EA1A3127 #264335 #3C5E4C #FAF7E8 #BECBB0 #76876F', '#D9935F'), B('#E6F0E6 #FDFEFB #F0FDFEFB #EDF4EB #C9DAC8 #132A1F #4B6353 #839A88', '#D9935F'),
   [dict(calendar='solar', month=11, day=20, before=2, after=0)]),
}
SET = {'tet': ('Bộ Tết', 'Lunar New Year set'), 'trung-thu': ('Bộ Trung thu', 'Mid-Autumn set'), 'giang-sinh': ('Bộ Giáng sinh', 'Christmas set'), 'nam-moi': ('Bộ Năm mới', 'New Year set'),
       'gio-to': ('Bộ Giỗ Tổ', 'Hung Kings Day set'), 'quoc-khanh': ('Bộ Quốc khánh', 'National Day set'), 'hoa': ('Bộ Ngày hoa', 'Flowers set'), 'sinh-nhat': ('Bộ Sinh nhật', 'Birthday set'),
       'tinh-nhan': ('Bộ Tình nhân', 'Valentine set'), 'thieu-nhi': ('Bộ Thiếu nhi', "Children's Day set"), 'vu-lan': ('Bộ Vu Lan', 'Vu Lan set'), 'halloween': ('Bộ Halloween', 'Halloween set'), 'nha-giao': ('Bộ Nhà giáo', "Teachers' Day set")}
# Bộ biểu tượng đi cùng từng dịp, lấy trong các gói biểu tượng chung của kho.
ICON = {'tet': 'thanh-dam', 'trung-thu': 'hai-lop', 'giang-sinh': 'khoi', 'nam-moi': 'net-manh', 'gio-to': 'thanh-dam', 'quoc-khanh': 'khoi', 'hoa': 'net-manh', 'sinh-nhat': 'hai-lop',
        'tinh-nhan': 'hai-lop', 'thieu-nhi': 'khoi', 'vu-lan': 'net-manh', 'halloween': 'khoi', 'nha-giao': 'thanh-dam'}
# Tám bộ đầu đã phát bản 1 chưa có biểu tượng (đợt packs-27010101).
BAN_BO = dict.fromkeys(('tet', 'trung-thu', 'giang-sinh', 'nam-moi', 'gio-to', 'quoc-khanh', 'hoa', 'sinh-nhat'), 2)
MIN = 27010105
def ghi_nguon(d, ten, hang, cuoi): (d / 'NGUON.md').write_text(f'# {ten}\n\n| Tệp | Nguồn |\n|---|---|\n' + ''.join(f'| `{a}` | {b} |\n' for a, b in hang) + f'\n{cuoi}\n', 'utf-8')
# Hình rời đặt lên nền: tên, chỗ đặt, điểm giữ trên hình, cỡ; cùng số với cảnh màn chờ trong goi_canh.py.
CHONG = {'gio-to': [('gio-to-trong', (850, 318), (200, 200), .8)],
         'sinh-nhat': [('bong-hong', (606, 640), (75, 330), .92), ('bong-xanh', (1180, 560), (75, 330), 1), ('bong-vang', (1108, 690), (75, 330), .8)],
         'tinh-nhan': [('tim-do', (606, -54), (75, 0), .86), ('tim-hong', (1146, -40), (75, 0), .92), ('tim-do', (1232, -92), (75, 0), .74)],
         'thieu-nhi': [('chong-do', (690, 520), (120, 120), .62), ('chong-xanh', (1056, 470), (120, 120), .78), ('chong-hong', (1204, 560), (120, 120), .56), ('dieu', (1180, 196), (130, 120), .62)],
         'vu-lan': [('hoa-dang', (560, 640), (150, 180), .50), ('hoa-dang', (880, 668), (150, 180), .38)],
         'nha-giao': [('hac-trang', (742, 170), (150, 130), .56), ('hac-do', (936, 96), (150, 130), .38)]}
LOI = {'gio-to', 'quoc-khanh', 'hoa', 'sinh-nhat', 'tinh-nhan', 'thieu-nhi', 'vu-lan', 'halloween', 'nha-giao'}
def dat(im, t):
    k = im.width / 1280
    for ten, (x, y), (px, py), c in CHONG.get(t, ()):
        h = Image.open((RA if (RA / f'{ten}.png').exists() else RA.parent) / f'{ten}.png').convert('RGBA'); h = h.resize((round(h.width * c * k), round(h.height * c * k)), Image.LANCZOS)
        im.paste(h, (round((x - px * c) * k), round((y - py * c) * k)), h)
    return im
def noi_sao(im, x, y, r):
    """Trần chữ ép sao vàng và quầng sáng về cùng độ sáng; đẩy quầng quanh sao về đỏ cam sẫm để sao nổi lên."""
    d = Image.new('L', im.size); ImageDraw.Draw(d).polygon([(x + (r if k % 2 == 0 else r * .42) * np.cos(np.radians(36 * k - 90)), y + (r if k % 2 == 0 else r * .42) * np.sin(np.radians(36 * k - 90))) for k in range(10)], fill=255)
    sao = np.asarray(d.filter(ImageFilter.GaussianBlur(1.6)), float) / 255; yy, xx = np.mgrid[:im.height, :im.width]
    quang = np.exp(-(np.hypot((xx - x) / 1.25, yy - y) / 230) ** 4)
    return Image.fromarray(np.clip(np.asarray(im) * (1 - (quang * (1 - sao))[..., None] * np.array([.22, .56, .40])), 0, 255).astype('uint8'))
def trong_sang(im, x, y, r):
    """Nền sáng nhấc phần tối của trống đồng lên thành xám; vẽ lại hai sắc đồng ấm, giữ nguyên hoa văn."""
    d = Image.new('L', im.size); ImageDraw.Draw(d).ellipse((x - r, y - r, x + r, y + r), fill=255); d = np.asarray(d.filter(ImageFilter.GaussianBlur(1)), float)[..., None] / 255
    a = np.asarray(im, float); l = a @ np.array([.3, .59, .11]); v = l[np.hypot(*np.mgrid[-y:im.height - y, -x:im.width - x]) < r - 4]; lo, hi = np.percentile(v, (5, 97)); k = np.clip((l - lo) / max(hi - lo, 1), 0, 1)[..., None] ** .8
    return Image.fromarray(np.clip(a * (1 - d) + (np.array([186, 128, 62]) * (1 - k) + np.array([255, 232, 176]) * k) * d, 0, 255).astype('uint8'))
def am(im, mau, tint, g=.42, loi=False, day=9999):
    """Nén độ sáng cho vừa trần chữ mà vẫn giữ nét trong chỗ sáng; vàng tối đi thì ngả ô liu nên kéo về hổ phách."""
    a = ve._tuyen(np.asarray(im)); L = np.array([.2126, .7152, .0722]); y = a @ L; tran = (ve._sang(mau['textDim']) + .05) / 4.5 - .05
    m = np.clip((a[..., 0] / np.maximum(a[..., 2], 1e-4) - 1.12) / .5, 0, 1) * np.clip((a[..., 1] / np.maximum(a[..., 0], 1e-4) - .22) / .2, 0, 1) * np.clip(y / .16 - .5, 0, 1)
    t = ve._tuyen(np.array([[[int(tint[i:i + 2], 16) for i in (1, 3, 5)]]], 'uint8'))[0, 0]; t = t / (t @ L); m = .85 * m
    if loi: m = np.maximum(m, .9 * np.clip((y - .42) / .3, 0, 1) * np.clip((a.min(-1) / np.maximum(a.max(-1), 1e-4) - .3) / .25, 0, 1))   # lõi sáng gần trắng nén xuống sẽ ngả xám xanh
    m = m * np.clip((day - np.arange(im.height)) / 40, 0, 1)[:, None] if loi else m; m = m[..., None]
    y2 = .92 * tran * np.power(np.maximum(y, 1e-6) / np.percentile(y, 99.5), g); y2 = np.minimum(y2, y * 2.2)
    c = (a / np.maximum(y, 1e-6)[..., None] * (1 - m) + t * m) * y2[..., None]
    s = np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 0, 1) ** (1 / 2.4) - .055) * 255
    return Image.fromarray(np.clip(s + np.random.default_rng(2).uniform(0, 1, s.shape[:2])[..., None], 0, 255).astype('uint8'))
TINT = {'tet': '#E07A20', 'trung-thu': '#D98A24', 'giang-sinh': '#C99A4A', 'nam-moi': '#C48A45', 'gio-to': '#C8842E', 'quoc-khanh': '#E07A20', 'hoa': '#E0809A', 'sinh-nhat': '#C986A0', 'tinh-nhan': '#E08A8A', 'thieu-nhi': '#D9A84A', 'vu-lan': '#D08A78', 'halloween': '#E07A20', 'nha-giao': '#CFA050'}
def bo_(ra, t):
    vi, en, *_, days = THEME[t]
    d = ra / 'sets' / f'set-{t}'; d.mkdir(parents=True, exist_ok=True); svi, sen = SET[t]
    goi.ghi(d / 'set.json', dict(parts=dict({k: f'{k}-{t}' for k in ('theme', 'scene', 'sfx', 'tiles')}, icons=f'icons-{ICON[t]}'), days=days))
    goi.ghi(d / 'pack.json', dict(schema=1, id=f'set-{t}', type='set', format=1, versionCode=BAN_BO.get(t, 1), min_panel=MIN, name=dict(vi=svi, en=sen),
            desc=dict(vi=f'Trọn bộ {vi}: màu, hình nền, thẻ, biểu tượng, tiếng, màn chờ và đoạn giới thiệu.', en=f'The whole {en} set: colours, wallpaper, cards, icons, sounds, standby screen and intro.'), author='Lumio', license='Lumio', files={}))
    ghi_nguon(d, svi, [('set.json', 'Danh sách gói và ngày, Lumio viết')], '`thumb.jpg`, `preview-1.jpg`, `preview-2.jpg`: hình app Lumio Panel vẽ trên máy tính, chưa chụp từ máy thật.')
def lam(ra, t):
    vi, en, mvi, men, dem, ngay, days = THEME[t]
    dem, ngay = goi.ro(dem, 10.5), goi.ro(ngay)
    d = ra / 'themes' / f'theme-{t}'; d.mkdir(parents=True, exist_ok=True)
    goi.ghi(d / 'colors.json', dem); goi.ghi(d / 'day.json', ngay)
    for tep, goc, mau, phai in (x for x in (('background.jpg', RA / f'{t}-nen.png', dem, 0), ('day.jpg', RA / 'ngay' / f'{t}-nen.png', ngay, .30)) if x[1].exists()):
        im = dat(Image.open(goc).convert('RGB'), t).resize((1280, 720)); im = am(im, mau, TINT[t], loi=t in LOI, day=540 if t == 'quoc-khanh' else 9999) if mau is dem else im; im = noi_sao(im, 880, 315, 88) if t == 'quoc-khanh' and mau is dem else im; im = trong_sang(im, 850, 318, 154) if t == 'gio-to' and mau is ngay else im; im = Image.blend(im, Image.new('RGB', im.size, mau['bg']), phai)
        ve.diu(im, mau, phu=4.5).save(d / tep, quality=92, subsampling=0, optimize=True)
    goi.ghi(d / 'pack.json', dict(schema=1, id=f'theme-{t}', type='theme', format=2, versionCode=1, min_panel=26123113, name=dict(vi=vi, en=en), desc=dict(vi=mvi, en=men), author='Lumio', license='Lumio', files={}))
    ghi_nguon(d, vi, [('colors.json', 'Màu nền tối, Lumio chọn'), ('day.json', 'Màu nền sáng, Lumio chọn'), ('background.jpg', f'{A1}, cảnh `{t}`'), ('day.jpg', f'{A1}, cảnh `{t}`, bản giấy màu nhạt')],
              '`thumb.jpg`, `preview-1.jpg`, `preview-2.jpg`: hình app Lumio Panel vẽ trên máy tính, chưa chụp từ máy thật.')
    bo_(ra, t)
    print(t, [(p.name, p.stat().st_size // 1024) for p in sorted((ra / 'themes' / f'theme-{t}').glob('*.jpg'))])
if __name__ == '__main__':
    # goi_theme.py <nguồn> --bo [tên]: chỉ viết lại bộ set-*, không đụng theme đã phát
    chi_bo = '--bo' in sys.argv; ten = [a for a in sys.argv[2:] if a != '--bo']
    for t in ten or THEME: (bo_ if chi_bo else lam)(Path(sys.argv[1]), t)
