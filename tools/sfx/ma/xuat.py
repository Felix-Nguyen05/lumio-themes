"""Dựng mọi bộ (mỗi bộ một tiến trình), cân độ to như nhau, xuất OGG cho máy, rồi đo lại trên tệp đã xuất.
    python xuat.py <thư mục ra> [mã bộ ...]"""
import json, sys
from multiprocessing import Pool
from bo import *
import bo as B
from sfx_pack import CUES
RA = Path(sys.argv[1]) if len(sys.argv) > 1 else None
def can(x, muc):
    """đưa về độ to muc; đỉnh quá -1 dBFS thì ép mềm. Trả về (sóng, số dB đã ép)"""
    ep = 0
    for _ in range(30):
        x = x * db(muc - loud(x)); p = 20 * np.log10(np.abs(x).max())
        if p <= -1: break
        ep = max(ep, p + 1); c = db(-1); x = c * np.tanh(x / c * 1.02)
    return x, ep
def ghi(x, p, *a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-map_metadata', '-1', '-fflags', '+bitexact', '-flags:a', '+bitexact', *a, str(p)], input=x.astype('<f4').tobytes(), check=True)
def LE():
    from le import BO_LE; return BO_LE
def mot_bo(ma):
    ham = {b[0]: b[3] for b in B.BO + LE()}.get(ma, hien_tai); (RA / 'ogg' / ma).mkdir(parents=True, exist_ok=True); o = ham(); kq = {}; S = {}; ng = getattr(o, 'nguon', None)
    if ng: (RA / 'ogg' / ma / 'nguon.json').write_text(json.dumps({k: ng[k] for k in MA}, ensure_ascii=False))
    assert set(o) == set(MA), (ma, set(MA) ^ set(o))
    for k in MA:
        dai, gain, nghe = CUES[k]; muc = nghe - 20 * np.log10(gain); ep = 0
        x, ep = (o[k], 0) if ma == 'hien-tai' else can(finish(o[k]), muc)
        f = RA / 'ogg' / ma / f'{k}.ogg'; ghi(x, f, '-c:a', 'libvorbis', '-q:a', '4', '-serial_offset', '1')
        y = load(f); X = np.abs(np.fft.rfft(y)) ** 2; fr = np.fft.rfftfreq(len(y), 1 / SR); e = np.abs(y); on = np.argmax(e > e.max() * .1) / SR * 1000
        kq[k] = {a: float(b) for a, b in dict(ms=round(1000 * len(y) / SR), kb=round(f.stat().st_size / 1024, 1), nghe=round(loud(y) + 20 * np.log10(gain), 1), lech=round(loud(y) - muc, 1), dinh=round(20 * np.log10(e.max()), 1), ep=round(ep, 1), duoi350=round(100 * X[fr < 350].sum() / X.sum()), tam=round((X * fr).sum() / X.sum()), tre=round(on, 1)).items()}
        # vân tiếng: 32 dải tần theo 60 khoảng 20 ms, để tìm hai tiếng nghe quá giống nhau
        z = np.zeros((60, 32)); w = N(.02); bo_ = np.geomspace(250, 9000, 33)
        for i in range(min(60, len(y) // w)): q = np.abs(np.fft.rfft(y[i * w:(i + 1) * w], 4096)) ** 2; g = np.fft.rfftfreq(4096, 1 / SR); z[i] = [q[(g >= a) & (g < b)].sum() for a, b in zip(bo_[:-1], bo_[1:])]
        z = np.sqrt(z).ravel(); S[k] = z / (np.linalg.norm(z) + 1e-12)
    giong = sorted(((round(float(S[a] @ S[b]), 2), a, b) for i, a in enumerate(MA) for b in MA[i + 1:]), reverse=True)[:5]
    return ma, kq, giong, {'/'.join(k): v for k, v in B.DOI.items() if v}
if __name__ == '__main__':
    chi = sys.argv[2:] or ['hien-tai'] + [b[0] for b in BO]; F = RA / 'ket-qua-do.json'; RA.mkdir(exist_ok=True); tat = json.loads(F.read_text()) if F.exists() and sys.argv[2:] else {}
    dem = {}
    with Pool(4) as p:
        for ma, kq, giong, doi in p.imap(mot_bo, chi):
            tat[ma] = kq; dem.update(doi); xau = [f"{k}: lệch {v['lech']} ép {v['ep']} trễ {v['tre']} dưới350 {v['duoi350']}%" for k, v in kq.items() if abs(v['lech']) > 1 or v['ep'] > 3.5 or v['tre'] > 40 or v['duoi350'] > 30]
            print(f"{ma}: {len(kq)} tiếng, {sum(v['kb'] for v in kq.values()):.0f} KB, lớn nhất {max(v['kb'] for v in kq.values())} KB, dài nhất {max(v['ms'] for v in kq.values()):.0f} ms\n   giống nhau nhất: {giong}\n   cần xem: {xau if ma != 'hien-tai' else '(bản cũ, chỉ để so)'}" + (f'\n   kéo cao (nửa cung): {doi}' if doi else ''))
    if not sys.argv[2:]: (RA / 'keo-cao.json').write_text(json.dumps(dem, ensure_ascii=False, indent=1))
    F.write_text(json.dumps(tat, ensure_ascii=False, indent=1))
