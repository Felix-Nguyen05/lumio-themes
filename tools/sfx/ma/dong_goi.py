"""Đóng thư mục nguồn của tám gói tải về: goi/<mã gói>/ có pack.json, các tệp OGG, NGUON.md, thumb.jpg, preview-1.jpg. Ảnh do anh.js vẽ từ goi/anh.json.
    python dong_goi.py        rồi        node anh.js"""
import json, shutil
from bo import *
from nguon import viet
from trang import S, song
T = {  # tên và mô tả hai thứ tiếng, dưới 160 ký tự
 'sfx-pha-le': ('Pha lê', 'Crystal', 'Ly thủy tinh gõ nhẹ. Trong, thanh, ngân dài.', 'Glasses tapped lightly. Clear, bright, with a long ring.'),
 'sfx-phim-ni': ('Phím nỉ', 'Felt keys', 'Đàn piano thu thật, làm mềm như có lớp nỉ. Êm, hợp phòng ngủ.', 'A recorded piano, softened as if by felt. Quiet, good for a bedroom.'),
 'sfx-tre-viet': ('Tre Việt', 'Vietnamese bamboo', 'Phỏng theo đàn t’rưng, đàn tranh và cồng, thang âm năm cung.', 'Modelled on the t’rưng, đàn tranh and gong, in a five-note scale.'),
 'sfx-do-that': ('Đồ thật', 'Real things', 'Công tắc, chốt cửa, vải kéo thu âm thật, thêm nốt vibraphone.', 'Recorded switches, door latches and cloth, with vibraphone notes.'),
 'sfx-toi-gian': ('Tối giản', 'Minimal', 'Âm điện tử gọn, trung tính.', 'Short, neutral electronic tones.'),
 'sfx-vien-tuong': ('Viễn tưởng', 'Sci-fi', 'Như bảng điều khiển trong phim khoa học viễn tưởng.', 'Like a control panel in a science fiction film.'),
 'sfx-tro-choi': ('Trò chơi', 'Arcade', 'Vui, kiểu máy chơi game cũ.', 'Playful, like an old game console.'),
 'sfx-dien-tu': ('Điện tử', 'Digital', 'Tiếng giao diện máy tính, mỗi tiếng một kiểu.', 'Computer interface sounds, each with its own character.'),
}
AI = {'sfx-toi-gian': 'Romain Simon (UISFX)', 'sfx-vien-tuong': 'Romain Simon (UISFX)', 'sfx-tro-choi': 'Romain Simon (UISFX)', 'sfx-dien-tu': 'Kenney'}
G = Path(__file__).resolve().parent.parent; anh = {}
for ma, (vi, en, tvi, ten) in T.items():
    D = G / 'goi' / ma; D.mkdir(parents=True, exist_ok=True)
    for k in MA: shutil.copy(G / 'ra' / 'ogg' / ma / f'{k}.ogg', D)
    (D / 'NGUON.md').write_text(viet(ma, vi) + '| `thumb.jpg`, `preview-1.jpg` | Claude vẽ từ dạng sóng của chính bộ này |\n')
    (D / 'pack.json').write_text(json.dumps(dict(schema=1, id=ma, type='sfx', format=1, versionCode=1, min_panel=26123112, name=dict(vi=vi, en=en), desc=dict(vi=tvi, en=ten), author=AI.get(ma, 'Lumio'), license='CC0-1.0', files={}), ensure_ascii=False, indent=1) + '\n')
    s = next(x for x in S if x[0] == ma); anh[ma] = dict(mau=s[2], chu=s[3], song=[song(D / f'{k}.ogg', 40) for k in ('scene', 'success', 'doorbell', 'notify', 'toggle_on', 'curtain')])
(G / 'goi' / 'anh.json').write_text(json.dumps(anh)); print(len(anh), 'gói')
