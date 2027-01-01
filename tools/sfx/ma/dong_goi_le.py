"""Đóng phần tiếng cho theme dịp lễ: intro/<theme>/(intro.ogg, moc.json), goi/<mã bộ>/ và NGUON.md, rồi nén .tgz kèm SHA-256.
    python dong_goi_le.py <thư mục intro> <thư mục ra của xuat.py> <thư mục đích> <tên đợt> [theme hoặc mã bộ ...]"""
import hashlib, io, json, shutil, subprocess, sys, tarfile
from pathlib import Path
from bo import MA
from sfx_pack import check_sounds
from trang import song
SGO = 'Versilian Studios, https://github.com/sgossner/'
KHO = {**dict.fromkeys(('grand-piano', 'marimba', 'vibraphone', 'tubular-bells', 'glockenspiel', 'xylophone'), f'VCSL, {SGO}VCSL, CC0 1.0'), **dict.fromkeys(('harp', 'flute', 'french-horn', 'strings', 'pizzicato-strings', 'clarinet'), f'VSCO 2 Community Edition, {SGO}VSCO-2-CE, CC0 1.0'),
       'cello': 'Karoryfer x bigcat cello, Karoryfer Samples và bigcat, https://github.com/sfzinstruments/karoryfer-bigcat.cello, CC0 1.0', 'synth-choir': 'FreePats Synth Pad Choir, https://github.com/freepats/synth-pad-choir, CC0 1.0', 'nylon-guitar': 'FreePats Spanish Classical Guitar, https://github.com/freepats/spanish-classical-guitar, CC0 1.0'}
TEN = {'grand-piano': 'piano', 'marimba': 'marimba', 'vibraphone': 'vibraphone', 'tubular-bells': 'chuông ống', 'glockenspiel': 'glockenspiel', 'harp': 'đàn hạc', 'flute': 'sáo', 'french-horn': 'kèn cor', 'strings': 'dàn dây', 'xylophone': 'xylophone', 'clarinet': 'clarinet', 'pizzicato-strings': 'dàn dây gảy', 'cello': 'cello', 'synth-choir': 'hợp xướng điện tử', 'nylon-guitar': 'guitar dây nylon'}
MAY = 'Dựng bằng mã (Claude, dự án Lumio), CC0 1.0'
nguon = lambda ds: MAY + ''.join(f'; {TEN[d]} thu thật: {KHO[d]}' for d in ds)
DAU = '# Nguồn tiếng: {}\n\nMọi tệp nguồn đều CC0 1.0 (https://creativecommons.org/publicdomain/zero/1.0/): dùng thương mại và phát lại được, không bắt buộc ghi công. Tệp đã được cắt, cân độ to và xuất lại OGG Vorbis một kênh.\n\n| Tệp | Nguồn |\n|---|---|\n'
BO = {  # tên, mô tả hai thứ tiếng, màu nền và màu nét của ảnh xem trước
 'sfx-tet': ('Tết', 'Lunar New Year', 'Đàn tranh và khánh đá, thang âm năm cung.', 'Đàn tranh zither and stone chimes, in a five-note scale.', '#8e1b1b', '#ffd98a'),
 'sfx-trung-thu': ('Trung thu', 'Mid-Autumn', 'Sáo trúc và trống ếch nhỏ.', 'Bamboo flute and a small hand drum.', '#17305c', '#ffcf6b'),
 'sfx-giang-sinh': ('Giáng sinh', 'Christmas', 'Celesta, lục lạc và chuông gió.', 'Celesta, sleigh bells and wind chimes.', '#123d2d', '#f3e6c4'),
 'sfx-nam-moi': ('Năm mới', 'New Year', 'Ly chạm nhau và những nốt sáng vút lên.', 'Clinking glasses and bright rising notes.', '#1a1a3d', '#c9e4ff'),
 'sfx-gio-to': ('Giỗ Tổ', 'Hùng Kings’ Day', 'Trống đồng, cồng nhỏ và đàn đá trầm.', 'Bronze drum, small gong and low stone chimes.', '#4a3218', '#e9c98a'),
 'sfx-quoc-khanh': ('Quốc khánh', 'National Day', 'Kèn cor, chuông ống và trống nhỏ, sáng và gọn.', 'French horn, tubular bells and a small drum, bright and short.', '#a81e1e', '#ffe27a'),
 'sfx-hoa': ('Ngày hoa', 'Flowers', 'Dương cầm nỉ và dàn dây gảy, mềm và nhẹ. Cho 8/3 và 20/10.', 'Felt piano and plucked strings, soft and light. For 8 March and 20 October.', '#f3c9d2', '#5e1f33'),
 'sfx-sinh-nhat': ('Sinh nhật', 'Birthday', 'Hộp nhạc, dây cót và nút chai bật, vui và ngắn.', 'Music box, clockwork and a popping cork, cheerful and short.', '#f2b632', '#3b2200'),
 'sfx-tinh-nhan': ('Tình nhân', 'Valentine', 'Guitar dây nylon và đàn hạc đi đôi, ấm và mềm.', 'Nylon guitar and harp played as a pair, warm and soft.', '#7a1f3a', '#ffd3cf'),
 'sfx-thieu-nhi': ('Thiếu nhi', 'Children’s Day', 'Xylophone, huýt sáo và chong chóng quay, vui và trong.', 'Xylophone, whistling and a spinning pinwheel, cheerful and clear.', '#8fd3ee', '#12365c'),
 'sfx-vu-lan': ('Vu Lan', 'Vu Lan', 'Chuông bát ngân chậm và giọt nước, lặng và nhẹ.', 'Slow singing bowls and water drops, calm and light.', '#1c2f4a', '#f6cf9a'),
 'sfx-halloween': ('Halloween', 'Halloween', 'Thanh gỗ khô, clarinet và cửa cọt kẹt, tinh nghịch mà không đáng sợ.', 'Dry wooden bars, clarinet and a creaky door, playful and never scary.', '#2b1b3d', '#ff9a3c'),
 'sfx-nha-giao': ('Nhà giáo', 'Teachers’ Day', 'Dương cầm, tiếng lật giấy và bút chì.', 'Piano, turning pages and pencil.', '#f4ecd8', '#2f4a3a'),
}
if __name__ == '__main__':
    IN, SF, D, dot = Path(sys.argv[1]), Path(sys.argv[2]) / 'ogg', Path(sys.argv[3]), sys.argv[4]; anh = {}; muc = sys.argv[5:]
    for m in muc:
        if m in BO:
            vi, en, tvi, ten, mau, chu = BO[m]; G = D / 'goi' / m; G.mkdir(parents=True, exist_ok=True); ng = json.loads((SF / m / 'nguon.json').read_text())
            for k in MA: shutil.copy(SF / m / f'{k}.ogg', G)
            check_sounds({p.name: p.read_bytes() for p in G.glob('*.ogg')})
            (G / 'NGUON.md').write_text(DAU.format(f'{vi} ({m})') + ''.join(f'| `{k}.ogg` | {nguon(ng[k])} |\n' for k in MA) + '| `thumb.jpg`, `preview-1.jpg` | Claude vẽ từ dạng sóng của chính bộ này |\n')
            (G / 'pack.json').write_text(json.dumps(dict(schema=1, id=m, type='sfx', format=1, versionCode=1, min_panel=26123113, name=dict(vi=vi, en=en), desc=dict(vi=tvi, en=ten), author='Lumio', license='CC0-1.0', files={}), ensure_ascii=False, indent=1) + '\n')
            anh[m] = dict(mau=mau, chu=chu, song=[song(G / f'{k}.ogg', 40) for k in ('scene', 'success', 'doorbell', 'notify', 'toggle_on', 'curtain')])
        else: shutil.copytree(IN / m, D / 'intro' / m, dirs_exist_ok=True)
    if anh: (D / 'goi' / 'anh.json').write_text(json.dumps(anh)); subprocess.run(['node', str(Path(__file__).with_name('anh.js')), str(D / 'goi')], check=True); (D / 'goi' / 'anh.json').unlink()
    q = [(p.parent.name, json.loads(p.read_text())) for p in sorted((D / 'intro').glob('*/moc.json'))]
    if q: (D / 'intro' / 'NGUON.md').write_text(DAU.format('đoạn giới thiệu theme') + ''.join(f'| `{m}/intro.ogg` | {nguon(k["mau_thu"])} |\n' for m, k in q))
    T = D / f'{dot}.tgz'
    with tarfile.open(T, 'w:gz') as t:
        for m in muc: t.add(D / ('goi' if m in BO else 'intro') / m, f"{'goi' if m in BO else 'intro'}/{m}")
        if q: t.add(D / 'intro' / 'NGUON.md', 'intro/NGUON.md')
    print(T, T.stat().st_size, hashlib.sha256(T.read_bytes()).hexdigest())
