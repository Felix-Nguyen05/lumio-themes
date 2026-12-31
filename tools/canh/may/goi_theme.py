#!/usr/bin/env python3
"""goi_theme.py <nguồn ra>: bốn theme dịp lễ (nền tối, nền sáng) và bốn bộ set-*. Hình dựng ở ra/ và ra/ngay/."""
import json, sys
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 've-viet')); sys.path.insert(0, str(Path(__file__).parent))
import ve, goi
from PIL import Image
RA = Path(__file__).resolve().parents[1] / 'ra'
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
}
SET = {'tet': ('Bộ Tết', 'Lunar New Year set'), 'trung-thu': ('Bộ Trung thu', 'Mid-Autumn set'), 'giang-sinh': ('Bộ Giáng sinh', 'Christmas set'), 'nam-moi': ('Bộ Năm mới', 'New Year set')}
MIN = 0
def ghi_nguon(d, ten, hang, cuoi): (d / 'NGUON.md').write_text(f'# {ten}\n\n| Tệp | Nguồn |\n|---|---|\n' + ''.join(f'| `{a}` | {b} |\n' for a, b in hang) + f'\n{cuoi}\n', 'utf-8')
def am(im, mau, tint, g=.42):
    """Nén độ sáng cho vừa trần chữ mà vẫn giữ nét trong chỗ sáng; vàng tối đi thì ngả ô liu nên kéo về hổ phách."""
    a = ve._tuyen(np.asarray(im)); L = np.array([.2126, .7152, .0722]); y = a @ L; tran = (ve._sang(mau['textDim']) + .05) / 4.5 - .05
    m = np.clip((a[..., 0] / np.maximum(a[..., 2], 1e-4) - 1.12) / .5, 0, 1) * np.clip((a[..., 1] / np.maximum(a[..., 0], 1e-4) - .22) / .2, 0, 1) * np.clip(y / .16 - .5, 0, 1)
    t = ve._tuyen(np.array([[[int(tint[i:i + 2], 16) for i in (1, 3, 5)]]], 'uint8'))[0, 0]; t = t / (t @ L); m = (.85 * m)[..., None]
    y2 = .92 * tran * np.power(np.maximum(y, 1e-6) / np.percentile(y, 99.5), g); y2 = np.minimum(y2, y * 2.2)
    c = (a / np.maximum(y, 1e-6)[..., None] * (1 - m) + t * m) * y2[..., None]
    s = np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 0, 1) ** (1 / 2.4) - .055) * 255
    return Image.fromarray(np.clip(s + np.random.default_rng(2).uniform(0, 1, s.shape[:2])[..., None], 0, 255).astype('uint8'))
TINT = {'tet': '#E07A20', 'trung-thu': '#D98A24', 'giang-sinh': '#C99A4A', 'nam-moi': '#C48A45'}
def lam(ra, t):
    vi, en, mvi, men, dem, ngay, days = THEME[t]
    dem, ngay = goi.ro(dem, 10.5), goi.ro(ngay)
    d = ra / 'themes' / f'theme-{t}'; d.mkdir(parents=True, exist_ok=True)
    goi.ghi(d / 'colors.json', dem); goi.ghi(d / 'day.json', ngay)
    for tep, goc, mau, phai in (x for x in (('background.jpg', RA / f'{t}-nen.png', dem, 0), ('day.jpg', RA / 'ngay' / f'{t}-nen.png', ngay, .30)) if x[1].exists()):
        im = Image.open(goc).convert('RGB').resize((1280, 720)); im = am(im, mau, TINT[t]) if mau is dem else im; im = Image.blend(im, Image.new('RGB', im.size, mau['bg']), phai)
        ve.diu(im, mau, phu=4.5).save(d / tep, quality=92, subsampling=0, optimize=True)
    goi.ghi(d / 'pack.json', dict(schema=1, id=f'theme-{t}', type='theme', format=2, versionCode=1, min_panel=26123113, name=dict(vi=vi, en=en), desc=dict(vi=mvi, en=men), author='Lumio', license='Lumio', files={}))
    ghi_nguon(d, vi, [('colors.json', 'Màu nền tối, Lumio chọn'), ('day.json', 'Màu nền sáng, Lumio chọn'), ('background.jpg', f'{A1}, cảnh `{t}`'), ('day.jpg', f'{A1}, cảnh `{t}`, bản giấy màu nhạt')],
              '`thumb.jpg`, `preview-1.jpg`, `preview-2.jpg`: hình app Lumio Panel vẽ trên máy tính, chưa chụp từ máy thật.')
    d = ra / 'sets' / f'set-{t}'; d.mkdir(parents=True, exist_ok=True); svi, sen = SET[t]
    goi.ghi(d / 'set.json', dict(parts={k: f'{k}-{t}' for k in ('theme', 'scene', 'sfx', 'tiles')}, days=days))
    goi.ghi(d / 'pack.json', dict(schema=1, id=f'set-{t}', type='set', format=1, versionCode=1, min_panel=MIN, name=dict(vi=svi, en=sen),
            desc=dict(vi=f'Trọn bộ {vi}: màu, hình nền, thẻ, tiếng, màn chờ và đoạn giới thiệu.', en=f'The whole {en} set: colours, wallpaper, cards, sounds, standby screen and intro.'), author='Lumio', license='Lumio', files={}))
    ghi_nguon(d, svi, [('set.json', 'Danh sách gói và ngày, Lumio viết')], '`thumb.jpg`, `preview-1.jpg`, `preview-2.jpg`: hình app Lumio Panel vẽ trên máy tính, chưa chụp từ máy thật.')
    print(t, [(p.name, p.stat().st_size // 1024) for p in sorted((ra / 'themes' / f'theme-{t}').glob('*.jpg'))])
if __name__ == '__main__':
    for t in sys.argv[2:] or THEME: lam(Path(sys.argv[1]), t)
