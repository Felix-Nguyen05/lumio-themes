"""Bộ máy làm tiếng SFX Lumio: tổng hợp theo mô hình vật thể, dùng mẫu thu CC0, giả loa nhỏ, đo độ to."""
import subprocess
import numpy as np
from scipy import signal

SR = 44100
N = lambda s: int(round(s * SR))
db = lambda d: 10 ** (d / 20)
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)          # số nốt MIDI ra Hz
NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def n(name):                                         # 'C5' -> 72
    return NOTE[name[0]] + (1 if '#' in name else 0) + 12 * (int(name[-1]) + 1)

def rng(seed): return np.random.default_rng(seed)

def filt(x, kind, f, order=2):
    return signal.sosfilt(signal.butter(order, np.array(f) / (SR / 2), kind, output='sos'), x)
hp = lambda x, f, o=2: filt(x, 'highpass', f, o)
lp = lambda x, f, o=2: filt(x, 'lowpass', f, o)
bp = lambda x, a, b, o=2: filt(x, 'bandpass', [a, b], o)

def peq(x, f, g, q=1.0):
    A = 10 ** (g / 40); w = 2 * np.pi * f / SR; a = np.sin(w) / (2 * q); c = np.cos(w)
    b = np.array([1 + a * A, -2 * c, 1 - a * A]); d = np.array([1 + a / A, -2 * c, 1 - a / A])
    return signal.lfilter(b / d[0], d / d[0], x)

def shelf(x, f, g, high=True):
    A = 10 ** (g / 40); w = 2 * np.pi * f / SR; c = np.cos(w); s = np.sin(w); a = s / 2 * np.sqrt(2); r = 2 * np.sqrt(A) * a; k = 1 if high else -1
    b = np.array([A * ((A + 1) + k * (A - 1) * c + r), -2 * k * A * ((A - 1) + k * (A + 1) * c), A * ((A + 1) + k * (A - 1) * c - r)])
    d = np.array([(A + 1) - k * (A - 1) * c + r, 2 * k * ((A - 1) - k * (A + 1) * c), (A + 1) - k * (A - 1) * c - r])
    return signal.lfilter(b / d[0], d / d[0], x)

def put(b, t, x, g=1.0):
    """đặt tiếng x vào nền b ở giây t"""
    i = N(t); k = min(len(x), len(b) - i)
    if k > 0: b[i:i + k] += g * x[:k]
    return b
buf = lambda s: np.zeros(N(s))

def modal(f, modes, dur, soft=0.0008, seed=0, split=0.0):
    """Vật bị gõ: mỗi mode là (tỷ lệ tần số, độ lớn, giây tắt 60 dB). soft: búa mềm bao nhiêu giây (càng lâu càng ít tiếng cao).
    split: hai mode gần nhau lệch bao nhiêu Hz, cho tiếng rung nhẹ như thủy tinh, chuông."""
    t = np.arange(N(dur)) / SR; y = np.zeros_like(t); r = rng(seed)
    for ratio, a, t60 in modes:
        fr = f * ratio
        if fr > SR * .45: continue
        a = a * np.exp(-(np.pi * fr * soft) ** 2 / 8)       # phổ của cú gõ hình chuông
        env = np.exp(-6.91 * t / t60)
        if split: y += a * env * .5 * (np.sin(2 * np.pi * fr * t) + np.sin(2 * np.pi * (fr + split * ratio ** .5) * t + r.uniform(-.4, .4)))
        else: y += a * env * np.sin(2 * np.pi * fr * t)
    a = N(max(.0006, soft)); y[:a] *= .5 - .5 * np.cos(np.pi * np.arange(a) / a); e = min(len(y) // 3, N(.02)); y[-e:] *= np.cos(np.linspace(0, np.pi / 2, e)) ** 2
    return y

def click(dur, lo, hi, tau, seed=1, order=2):
    """tiếng chạm rất ngắn: nhiễu qua dải lọc, tắt nhanh"""
    x = rng(seed).standard_normal(N(dur) + 400); x = bp(x, lo, hi, order)[400:]; t = np.arange(len(x)) / SR
    x *= np.exp(-t / tau); a = N(.0004); x[:a] *= np.linspace(0, 1, a); return x / (np.abs(x).max() + 1e-9)

def pluck(f, dur, bright=.5, damp=.996, pos=.18, seed=2, bend=None):
    """Dây gảy (Karplus-Strong). bend: hàm t -> số nửa cung, để nhấn nhá như đàn tranh."""
    p = SR / f; L = int(p) + 2; r = rng(seed); m = N(dur); c = max(1, int(pos * p))
    exc = np.full(L, -c / (L - c)); exc[:c] = 1; exc += .12 * r.uniform(-1, 1, L); w = max(1, int((1 - bright) * 14)); exc = np.convolve(np.tile(exc, 3), np.ones(w) / w, 'same')[L:2 * L]; exc -= exc.mean(); s = 0
    y = np.zeros(m + L); y[:L] = exc; lpz = 0.0; s = .5 * (1 - bright) + .02
    for i in range(L, m + L):
        d = p if bend is None else SR / (f * 2 ** (bend((i - L) / SR) / 12))
        x = i - d + s; j = int(x); fr = x - j; v = (y[j] * (1 - fr) + y[min(j + 1, i - 1)] * fr) if j + 1 < i else y[i - 1]
        lpz = (1 - s) * v + s * lpz; y[i] = damp * lpz
    y = y[L:]; return y / (np.abs(y).max() + 1e-9)

def sweep_noise(dur, f0, f1, width=.7, seed=3, rise=.35):
    """tiếng lướt: nhiễu đi qua dải lọc trượt từ f0 tới f1"""
    m = N(dur); x = rng(seed).standard_normal(m + 2048); hop = 256; win = signal.windows.hann(1024, sym=False); y = np.zeros(m + 4096)
    fr = np.fft.rfftfreq(1024, 1 / SR) + 1e-6
    for i in range(0, m + 1024, hop):
        s = x[i:i + 1024]
        if len(s) < 1024: break
        c = f0 * (f1 / f0) ** min(1, i / m); H = np.exp(-(np.log2(fr / c) / width) ** 2)
        y[i:i + 1024] += np.fft.irfft(np.fft.rfft(s * win) * H) * win
    y = y[512:512 + m]; t = np.linspace(0, 1, m); env = np.where(t < rise, np.sin(np.pi / 2 * t / rise) ** 2, np.cos(np.pi / 2 * (t - rise) / (1 - rise)) ** 2)
    y *= env; return y / (np.abs(y).max() + 1e-9)

def room(x, wet=-20, size=.16, seed=9, lo=500, hi=6500, out=None):
    """phòng nhỏ rất kín: vài phản xạ sớm và đuôi khuếch tán, để tiếng có không gian mà không vang"""
    m = N(size); r = rng(seed); ir = r.standard_normal(m) * np.exp(-6.91 * np.arange(m) / m); ir[:N(.004)] = 0
    ir = bp(ir, lo, hi, 1); ir /= np.sqrt((ir ** 2).sum()) + 1e-9
    for t, g in ((.0043, .5), (.0071, -.4), (.0112, .3), (.0167, -.22)): ir[N(t)] += g
    y = signal.fftconvolve(x, ir)[:out or len(x) + m]; z = np.zeros(len(y)); z[:min(len(x), len(z))] = x[:len(z)]
    return z + db(wet) * y

def sat(x, drive=1.0):
    p = np.abs(x).max() + 1e-9; return np.tanh(x / p * drive) / np.tanh(drive) * p

def speaker(x):
    """GIẢ loa nhỏ của V1s, cùng đường ước lượng với phim chào: cắt dưới 350 Hz và trên 11 kHz, nhô ở 900 Hz và 3,2 kHz. CHƯA đo loa thật."""
    y = lp(hp(x, 350, 4), 11000, 4); return peq(peq(y, 900, 3, 1.2), 3200, 2, 1.0)

def kw(x):                                           # trọng số K của BS.1770
    return hp(shelf(x, 1500, 4), 38, 2)

def loud(x, win=.1):
    """độ to nghe thấy của tiếng ngắn: mức lớn nhất trong cửa sổ 100 ms, trọng số K, sau khi qua loa nhỏ giả"""
    y = kw(speaker(np.concatenate([np.zeros(N(.05)), x, np.zeros(N(win))]))) ** 2; c = np.cumsum(np.concatenate([[0], y])); w = N(win)
    return 10 * np.log10((c[w:] - c[:-w]).max() / w + 1e-12)

def load(path):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(p.stdout, '<f4').astype(float)

def onset(x, thr=-34, pre=.001):
    """bỏ phần im trước cú gõ"""
    i = np.argmax(np.abs(x) > np.abs(x).max() * db(thr)); return x[max(0, i - N(pre)):]

def shift(x, semi):
    if not semi: return x
    k = 2 ** (semi / 12); return np.interp(np.arange(0, len(x) - 1, k), np.arange(len(x)), lp(x, min(18000, 18000 / k), 4) if k > 1 else x)

def decay(x, t60, hold=0.0):
    t = np.arange(len(x)) / SR; return x * np.exp(-6.91 * np.maximum(0, t - hold) / t60)

def finish(x, low=170):
    """cắt trầm loa không phát được, bỏ đuôi dưới -58 dB, vuốt hai đầu cho không lụp bụp"""
    x = hp(x, low, 2); a = np.abs(x); p = a.max(); e = signal.fftconvolve(a, np.ones(441) / 441, 'same'); i = np.nonzero(e > p * db(-56))[0]; x = x[:min(len(x), i[-1] + N(.01))].copy()
    f = min(len(x) // 3, N(.03)); x[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)) ** 2; k = N(.0003); x[:k] *= np.linspace(0, 1, k); return x
