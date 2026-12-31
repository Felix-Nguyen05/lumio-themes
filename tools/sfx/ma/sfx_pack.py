r"""Kiểm nội dung gói tiếng "sfx" của Lumio (loại gói thứ ba cạnh theme và icons, theo C-036).

    python -I sfx_pack.py <thư mục nguồn hoặc zip> ...     kiểm dạng tệp; có numpy, scipy, ffmpeg và dsp.py thì đo thêm độ to

check_sounds() chỉ dùng thư viện chuẩn, để look_pack.py gọi khi type là "sfx".
"""
import re, struct, sys
from pathlib import Path
from zipfile import ZipFile

KB = 1024
# mã tiếng: (dài nhất, ms; mức app nhân khi phát; độ to muốn nghe trên máy, dB)
CUES = dict(tap=(150, .27, -32), key=(120, .18, -35), back=(250, .22, -28), slider_tick=(80, .14, -37.5), toggle_on=(700, .40, -20.5), toggle_off=(700, .36, -21.5),
            curtain=(900, .35, -24.5), fan_step=(500, .35, -24), ac_beep=(500, .35, -23), lock=(700, .30, -23.5), unlock=(800, .30, -22.5), scene=(1200, .34, -21),
            success=(1100, .34, -20.5), error=(600, .36, -22.5), notify=(1100, .35, -19.5), doorbell=(2500, .35, -17.5), pairing=(1200, .26, -23), wake=(500, .15, -31),
            welcome=(3000, .40, -19), link_lost=(900, .34, -22), link_back=(900, .28, -22), update_start=(900, .28, -21), update_done=(1200, .40, -20), update_error=(900, .40, -21),
            listen_start=(500, .35, -25), listen_end=(500, .35, -26), assist_error=(700, .35, -24), announce=(1200, .35, -24))
NEED = {'tap', 'slider_tick', 'toggle_on', 'toggle_off', 'curtain', 'lock', 'unlock', 'scene', 'success', 'error', 'notify', 'doorbell'}
FILE_MAX, ALL_MAX = 30 * KB, 600 * KB
LECH = 2.0                                   # độ to được lệch bao nhiêu dB

def need(ok, why):
    if not ok: raise ValueError(why)

def ogg(raw, what):
    """(tần số mẫu, ms) của một tệp OGG Vorbis một kênh. Đi hết từng trang nên phần thừa sau tệp cũng bị bắt."""
    at, first, last, rate, serial, ended = 0, True, 0, 0, None, False
    while at < len(raw):
        need(raw[at:at + 5] == b'OggS\0' and len(raw) >= at + 27, f'{what}: không phải OGG hoặc có vùng thừa')
        need(not ended, f'{what}: còn dữ liệu sau trang cuối')
        kind, granule, number, _, _, count = struct.unpack_from('<BqIIIB', raw, at + 5)
        need(serial in (None, number), f'{what}: có hai luồng tiếng'); serial = number
        body = at + 27 + count; size = sum(raw[at + 27:body]); need(body <= len(raw) and body + size <= len(raw), f'{what}: tệp cụt')
        if first:
            need(raw[body:body + 7] == b'\x01vorbis' and size == 30, f'{what}: không phải Vorbis')
            version, channels, rate = struct.unpack_from('<IBI', raw, body + 7); need(version == 0 and channels == 1, f'{what}: phải một kênh, đang {channels}'); need(rate in (22050, 44100), f'{what}: tần số {rate}, cần 22050 hoặc 44100')
        first = False; last = max(last, granule); ended = bool(kind & 4); at = body + size
    need(ended and last > 0, f'{what}: thiếu trang cuối')
    return rate, last * 1000 / rate

def check_sounds(files):
    """files: {tên tệp: bytes}, không tính pack.json. Trả về {mã tiếng: ms}; ValueError khi sai."""
    out = {}
    need('alarm.ogg' not in files, 'Tiếng báo động không được thay')
    for name, raw in files.items():
        m = re.fullmatch(r'([a-z_]+)\.ogg', name); need(m and m[1] in CUES, f'Gói sfx có tệp lạ: {name}')
        need(len(raw) <= FILE_MAX, f'{name}: {len(raw)} byte, quá {FILE_MAX}'); ms = ogg(raw, name)[1]; need(10 <= ms <= CUES[m[1]][0], f'{name}: dài {ms:.0f} ms, cho phép 10 tới {CUES[m[1]][0]}'); out[m[1]] = ms
    thieu = NEED - set(out); need(not thieu, f'Gói sfx thiếu tiếng: {", ".join(sorted(thieu))}'); need(sum(map(len, files.values())) <= ALL_MAX, 'Gói sfx quá 600 KB')
    return out

def do_to(folder):
    """Chỉ chạy lúc làm gói: đo độ to nghe thấy, đỉnh sóng, độ trễ đầu tiếng của từng tệp."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try: import numpy as np; from dsp import load, loud, SR
    except ImportError: return []
    loi = []
    for p in sorted(Path(folder).glob('*.ogg')):
        x = load(p); _, gain, want = CUES[p.stem]; e = np.abs(x); d = loud(x) + 20 * np.log10(gain) - want
        tre = np.argmax(e > e.max() * .1) / SR * 1000
        for sai, chu in ((abs(d) > LECH, f'độ to lệch {d:+.1f} dB'), (e.max() >= 1, 'vỡ tiếng'), (tre > (90 if p.stem == 'curtain' else 40), f'trễ {tre:.0f} ms')):
            if sai: loi.append(f'{p.stem}: {chu}')
    return loi

if __name__ == '__main__':
    bad = 0
    for a in map(Path, sys.argv[1:]):
        try:
            files = {p.name: p.read_bytes() for p in a.glob('*.ogg')} if a.is_dir() else {n: ZipFile(a).read(n) for n in ZipFile(a).namelist() if n != 'pack.json'}
            co = check_sounds(files); loi = do_to(a) if a.is_dir() else []
            need(not loi, '; '.join(loi)); print(f'ĐẠT {a.name}: {len(co)} tiếng, {sum(map(len, files.values())) / KB:.0f} KB' + ('' if a.is_dir() else ' (zip, chưa đo độ to)'))
        except (ValueError, struct.error) as e: bad = 1; print(f'HỎNG {a.name}: {e}')
    sys.exit(bad)
