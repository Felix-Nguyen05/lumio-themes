"""Ghép trang nghe thử: hình sóng lấy từ tệp OGG đã xuất."""
import json
from bo import *
from sfx_pack import CUES
GAIN = {k: v[1] for k, v in CUES.items()}
G = Path(__file__).resolve().parent.parent; R = G / 'ra'; T = G / 'trang'
a = lambda u, t: f'<a href="{u}">{t}</a>'
VCSL = a('https://github.com/sgossner/VCSL', 'VCSL, Versilian Studios'); KEN = a('https://kenney.nl/assets/interface-sounds', 'Kenney Interface Sounds'); UI = a('https://github.com/romainsimon/uisfx', 'UISFX')
S = [
 ('sfx-go-am', 'Gỗ ấm', '#d0935a', '#1e1005', 'Marimba thu thật và tiếng gõ gỗ. Ấm, tròn, ngắn. Bộ nằm sẵn trong máy từ bản 1.1.0.', 'Nhạc cụ thu thật, tiếng gõ dựng bằng mã', VCSL + ' (marimba)'),
 ('sfx-pha-le', 'Pha lê', '#a8d7e4', '#062029', 'Ly thủy tinh gõ nhẹ. Trong, thanh, ngân dài hơn các bộ khác.', 'Dựng hoàn toàn bằng mã', 'Claude tự làm'),
 ('sfx-phim-ni', 'Phím nỉ', '#6b2737', '#ffe8e3', 'Đàn piano thu thật, làm mềm như có lớp nỉ. Êm, hợp phòng ngủ.', 'Nhạc cụ thu thật', VCSL + ' (piano)'),
 ('sfx-tre-viet', 'Tre Việt', '#bcc468', '#1b2104', 'Phỏng theo đàn t’rưng, đàn tranh và cồng, thang âm năm cung.', 'Dựng hoàn toàn bằng mã, không phải nhạc cụ thu thật', 'Claude tự làm'),
 ('sfx-do-that', 'Đồ thật', '#c8cbd0', '#14161a', 'Công tắc, chốt cửa, vải kéo thu âm thật; nốt nhạc là vibraphone và chuông ống.', 'Thu âm thật, Claude cắt ghép', ', '.join([VCSL, a('https://kenney.nl', 'Kenney'), a('https://github.com/code4fukui/sound-cc0', 'code4fukui'), a('https://abstractionmusic.com', 'Ben Burnes'), a('https://freesound.org/people/sribubba/sounds/130153/', 'sribubba trên Freesound')])),
 ('sfx-toi-gian', 'Tối giản', '#efece4', '#151515', 'Bộ có sẵn trên internet. Âm điện tử gọn, trung tính.', 'Lấy từ internet, kéo cao vài tiếng cho loa nhỏ', UI + ', gói minimal'),
 ('sfx-vien-tuong', 'Viễn tưởng', '#2a2e8c', '#e9ebff', 'Bộ có sẵn trên internet. Giống bảng điều khiển trong phim khoa học viễn tưởng.', 'Lấy từ internet, kéo cao vài tiếng cho loa nhỏ', UI + ', gói scifi'),
 ('sfx-tro-choi', 'Trò chơi', '#f6c52c', '#231a00', 'Bộ có sẵn trên internet. Vui, kiểu máy chơi game cũ.', 'Lấy từ internet, kéo cao vài tiếng cho loa nhỏ', UI + ', gói arcade'),
 ('sfx-dien-tu', 'Điện tử', '#0d7a73', '#eafffb', 'Bộ có sẵn trên internet. Tiếng giao diện máy tính, mỗi tiếng một kiểu.', 'Lấy từ internet, chọn 25 tiếng trong gói', KEN),
 ('hien-tai', 'Bộ cũ', '#23272f', '#f1f3f6', 'Tiếng của app trước bản 1.1.0, để so. Theo phép đo, chuông cửa nhỏ hơn tiếng thông báo, tiếng lỗi quá trầm so với loa nhỏ.', '', ''),
]
NHOM = [
 ('Chạm và chỉnh', [('tap', 'Chạm', 'bấm một nút'), ('key', 'Bàn phím', 'gõ chữ, nhập mã'), ('back', 'Quay lại', 'rời một trang'), ('slider_tick', 'Kéo thanh', 'chỉnh sáng, nhiệt độ')]),
 ('Thiết bị trong nhà', [('toggle_on', 'Bật', 'đèn, ổ cắm'), ('toggle_off', 'Tắt', 'đèn, ổ cắm'), ('curtain', 'Rèm', 'mở, đóng rèm'), ('scene', 'Cảnh', 'chạy một cảnh'), ('fan_step', 'Quạt', 'đổi mức gió'), ('ac_beep', 'Điều hòa', 'bật, đổi nhiệt độ'), ('lock', 'Khóa', 'khóa cửa'), ('unlock', 'Mở khóa', 'mở cửa')]),
 ('Báo tin', [('success', 'Xong', 'lưu, làm được'), ('error', 'Lỗi', 'thiết bị không nhận'), ('notify', 'Thông báo', 'có tin mới'), ('doorbell', 'Chuông cửa', 'có khách bấm chuông')]),
 ('Máy và kết nối', [('wake', 'Sáng màn', 'màn chờ sang trang chính'), ('welcome', 'Lời chào', 'mở máy lần đầu'), ('pairing', 'Đang ghép', 'tìm Home Assistant'), ('link_lost', 'Mất kết nối', 'rớt mạng'), ('link_back', 'Có lại kết nối', 'mạng về'), ('update_start', 'Bắt đầu cập nhật', 'tải bản mới'), ('update_done', 'Cập nhật xong', 'chạy bản mới'), ('update_error', 'Cập nhật lỗi', 'giữ bản cũ')]),
 ('Trợ lý giọng nói', [('listen_start', 'Bắt đầu nghe', 'mở micro'), ('listen_end', 'Nghe xong', 'tắt micro'), ('assist_error', 'Chưa hiểu', 'cần nói lại'), ('announce', 'Phát loa', 'trước lời nhắn')]),
]
C = [(*c, n) for n, cs in NHOM for c in cs]; assert {c[0] for c in C} == set(MA)
def song(p, k=46):
    x = np.abs(load(p)); m = np.array([b.max() for b in np.array_split(x, k)]); return [int(v) for v in np.round(100 * (m / m.max()) ** .7)]
LE = [  # các bộ dịp lễ, cùng dạng bảng S; màu lấy theo dong_goi_le.BO
 ('sfx-tet', 'Tết', '#8e1b1b', '#ffd98a', 'Đàn tranh, khánh đá và mõ gỗ, thang âm năm cung.', 'Dựng hoàn toàn bằng mã, không phải nhạc cụ thu thật', 'Claude tự làm'),
 ('sfx-trung-thu', 'Trung thu', '#17305c', '#ffcf6b', 'Sáo trúc, trống ếch và tiếng gõ vành trống.', 'Sáo thu thật; trống dựng bằng mã', a('https://github.com/sgossner/VSCO-2-CE', 'VSCO 2 CE, Versilian Studios') + ' (sáo)'),
 ('sfx-giang-sinh', 'Giáng sinh', '#123d2d', '#f3e6c4', 'Celesta, lục lạc, chuông gió và chuông ống.', 'Chuông ống thu thật; phần còn lại dựng bằng mã', VCSL + ' (chuông ống)'),
 ('sfx-nam-moi', 'Năm mới', '#1a1a3d', '#c9e4ff', 'Ly chạm nhau, nốt sáng vút lên, bọt li ti.', 'Dựng hoàn toàn bằng mã', 'Claude tự làm'),
 ('sfx-gio-to', 'Giỗ Tổ', '#4a3218', '#e9c98a', 'Trống đồng, cồng nhỏ và đàn đá trầm, trang nghiêm.', 'Dựng hoàn toàn bằng mã, không phải nhạc cụ thu thật', 'Claude tự làm'),
 ('sfx-quoc-khanh', 'Quốc khánh', '#a81e1e', '#ffe27a', 'Kèn cor, chuông ống và trống nhỏ, sáng và gọn.', 'Kèn cor, chuông ống thu thật; trống dựng bằng mã', a('https://github.com/sgossner/VSCO-2-CE', 'VSCO 2 CE, Versilian Studios') + ' (kèn cor); ' + VCSL + ' (chuông ống)'),
 ('sfx-hoa', '8/3 và 20/10', '#f3c9d2', '#5e1f33', 'Dương cầm nỉ và dàn dây gảy, mềm và nhẹ.', 'Nhạc cụ thu thật', a('https://github.com/sgossner/VSCO-2-CE', 'VSCO 2 CE, Versilian Studios') + ' (dàn dây); ' + VCSL + ' (piano)'),
 ('sfx-sinh-nhat', 'Sinh nhật', '#f2b632', '#3b2200', 'Hộp nhạc, dây cót và nút chai bật, vui và ngắn.', 'Dựng hoàn toàn bằng mã', 'Claude tự làm'),
 ('sfx-tinh-nhan', 'Tình nhân', '#7a1f3a', '#ffd3cf', 'Guitar dây nylon và đàn hạc đi đôi, ấm và mềm.', 'Nhạc cụ thu thật', a('https://github.com/sgossner/VSCO-2-CE', 'VSCO 2 CE, Versilian Studios') + ' (đàn hạc); ' + a('https://github.com/freepats/spanish-classical-guitar', 'FreePats Spanish Classical Guitar') + ' (guitar)'),
 ('sfx-thieu-nhi', 'Thiếu nhi', '#8fd3ee', '#12365c', 'Xylophone, huýt sáo và chong chóng quay, vui và trong.', 'Xylophone thu thật; huýt sáo, chong chóng dựng bằng mã', VCSL + ' (xylophone, marimba)'),
 ('sfx-vu-lan', 'Vu Lan', '#1c2f4a', '#f6cf9a', 'Chuông bát ngân chậm và giọt nước, lặng và nhẹ.', 'Dựng hoàn toàn bằng mã, không phải nhạc cụ thu thật', 'Claude tự làm'),
 ('sfx-halloween', 'Halloween', '#2b1b3d', '#ff9a3c', 'Thanh gỗ khô, clarinet và cửa cọt kẹt, tinh nghịch mà không đáng sợ.', 'Clarinet, marimba, xylophone thu thật; cửa cọt kẹt dựng bằng mã', a('https://github.com/sgossner/VSCO-2-CE', 'VSCO 2 CE, Versilian Studios') + ' (clarinet); ' + VCSL + ' (marimba, xylophone)'),
 ('sfx-nha-giao', 'Nhà giáo', '#f4ecd8', '#2f4a3a', 'Dương cầm, tiếng lật giấy và bút chì.', 'Dương cầm thu thật; giấy, bút chì dựng bằng mã', VCSL + ' (piano)'),
]
GT = [('Dịp lễ', [('tet', 'Tết', '#8e1b1b'), ('trung-thu', 'Trung thu', '#17305c'), ('giang-sinh', 'Giáng sinh', '#123d2d'), ('nam-moi', 'Năm mới', '#1a1a3d'), ('quoc-khanh', 'Quốc khánh', '#b3201f'), ('gio-to', 'Giỗ Tổ Hùng Vương', '#6d4a1d'), ('hoa', '8/3 và 20/10', '#d9728c'), ('sinh-nhat', 'Sinh nhật', '#e6a531'), ('tinh-nhan', 'Tình nhân', '#7a1f3a'), ('thieu-nhi', 'Thiếu nhi', '#3a9cc4'), ('vu-lan', 'Vu Lan', '#1c2f4a'), ('halloween', 'Halloween', '#2b1b3d'), ('nha-giao', 'Nhà giáo', '#2f6b4f')]),
      ('Theme đã đăng', [('ngay-dem', 'Ngày và Đêm', '#c98a4b'), ('gach-bong', 'Gạch bông', '#2f8f83'), ('gom-xanh', 'Gốm xanh', '#2b4f9e'), ('vuon-la', 'Vườn lá', '#3e7a3a'), ('den-long', 'Đèn lồng', '#d9772b'), ('hoa-dao', 'Hoa đào', '#d1587a'), ('doi-chieu', 'Đồi chiều', '#8a4a6b'), ('vinh-dem', 'Vịnh đêm', '#1d3d5c'), ('dong-muc', 'Đồng mức', '#7d8590'), ('ro-xa', 'Rõ từ xa', '#e8e8e8')])]
def mp3(x, p): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-map_metadata', '-1', '-c:a', 'libmp3lame', '-b:a', '128k', str(p)], input=x.astype('<f4').tobytes(), check=True)
if __name__ == "__main__":
    S = S[:-1] + LE + S[-1:]; IN = G / 'le' / 'intro'; gt = []
    sets = [dict(id=i, ten=t, mau=m, chu=c, ta=d, cach=h, nguon=g, song={k[0]: song(R / 'ogg' / i / f'{k[0]}.ogg') for k in C}) for i, t, m, c, d, h, g in S]
    # mỗi bộ một tệp MP3, các tiếng nối nhau cách 0,15 giây; moc = [chỗ bắt đầu, độ dài]
    (T / 'audio').mkdir(parents=True, exist_ok=True)
    for b in sets:
        x = []; t = 0; b['moc'] = {}
        for k in C:
            y = load(R / 'ogg' / b['id'] / f'{k[0]}.ogg') * GAIN[k[0]]; b['moc'][k[0]] = [round(t, 3), round(len(y) / SR, 3)]; y = np.concatenate([y, buf(.15)]); x.append(y); t += len(y) / SR
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-map_metadata', '-1', '-c:a', 'libmp3lame', '-b:a', '112k', str(T / 'audio' / f"{b['id']}.mp3")], input=np.concatenate(x).astype('<f4').tobytes(), check=True)
    for i, (nhom, ds) in enumerate(GT):
        x = []; t = 0
        for m, ten, mau in ds:
            k = json.loads((IN / m / 'moc.json').read_text()); y = load(IN / m / 'intro.ogg') * k['muc_phat']; ta = k['ta']
            gt.append(dict(id=m, ten=ten, mau=mau, ta=ta[0].upper() + ta[1:] + '.', nhom=nhom, tep=f'intro-{i}', moc=[round(t, 3), round(len(y) / SR, 3)], song=song(IN / m / 'intro.ogg', 72))); y = np.concatenate([y, buf(.15)]); x.append(y); t += len(y) / SR
        mp3(np.concatenate(x), T / 'audio' / f'intro-{i}.mp3')
    J = lambda o: '[\n' + ',\n'.join(json.dumps(v, ensure_ascii=False, separators=(',', ':')) for v in o) + ']'
    h = (G / 'ma' / 'trang-mau.html').read_text().replace('/*SETS*/', J(sets)).replace('/*GT*/', J(gt)).replace('/*CUES*/', J([dict(id=i, ten=t, khi=k, nhom=g) for i, t, k, g in C]))
    (T / 'index.html').write_text(h); print(len(h) // 1024, 'KB', len(list(T.rglob('*.mp3'))), 'tệp tiếng')
