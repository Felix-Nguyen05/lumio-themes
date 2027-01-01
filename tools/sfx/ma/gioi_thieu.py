"""Đoạn giới thiệu theme: mỗi theme một tệp intro.ogg dài đúng 4,6 giây.
Khung chung: 0,0-0,6 mở nhẹ; Rê dẫn vào; Sol rơi đúng 1,6 giây, lúc tên theme hiện; tắt hẳn trước 4,55 giây.
Rê Sol là "tiếng Xong" của Lumio, nên mọi theme khác chất liệu mà vẫn cùng một nhà.
    python gioi_thieu.py <thư mục ra> [mã theme ...]"""
import json, sys
from nhac_cu import *
from xuat import can, ghi
from sfx_pack import CUES, ogg
DAI, DINH, TAT = 4.6, 1.6, 4.5
MUC = CUES['welcome'][2] - 20 * np.log10(CUES['welcome'][1])              # to bằng tiếng Lời chào của bộ Gỗ ấm, app nhân cùng mức 0,40
class Ban:
    """một bản: đặt tiếng vào lúc t, nhớ mốc để khớp hình"""
    def __init__(s): s.b = buf(DAI); s.moc = []
    def __call__(s, t, x, g=1.0, viec=None):
        put(s.b, t, x, g)
        if viec: s.moc.append((round(t, 3), viec))
        return s

def tet():
    """đàn tranh vuốt lên, khánh đá điểm tên, pháo hoa nở rất xa"""
    B = Ban(); B(.05, phao_hoa(2.4, (0,), 1, 1900), .24, 'pháo hoa xa nở lần một'); B(0, rac(1.2, 2600, 4200, 1, 9), .05)
    for i, k in enumerate(('G4', 'A4', 'C5', 'D5', 'F5', 'G5', 'A5')): B(.52 + .075 * i + .003 * (i % 2), tranh(k, 1.5, 1.1, 0, i), .34 + .035 * i, 'đàn tranh vuốt lên' if i == 0 else None)
    B(1.24, tranh('D5', 1.2, 1.0, .15, 31, .6), .55, 'nốt Rê dẫn vào')
    B(1.6, tranh('G5', 2.8, 2.4, .28, 32, 1.0), .95, 'ĐỈNH: tên theme hiện'); B(1.6, tranh('G4', 2.6, 2.2, .12, 33), .5); B(1.6, khanh('G5', 2.4, 1.5), .5); B(1.6, khanh('D6', 1.6, .9, 1), .16)
    B(1.66, phao_hoa(2.8, (0, .55), 2, 2300), .30, 'pháo hoa xa nở lần hai'); B(1.72, rac(1.5, 5600, 2700, 2, 16), .05, 'tàn sáng rơi xuống')
    B(2.45, tranh('A5', 1.5, 1.2, .2, 34, .5), .20); B(2.72, tranh('D5', 1.7, 1.5, .3, 35, .8), .24, 'câu đáp nhỏ')
    return B, dict(t60=1.7, wet=-13)

def trung_thu():
    """trống ếch gõ nhỏ, sáo trúc cất lên, tiếng sáo ngân khi tên hiện"""
    B = Ban(); T = lambda t, f=430, g=.3, v=None, i=0: B(t, trong(f, .35, .9, 1.4, .3, i), g, v)
    T(.06, 330, .30, 'trống ếch gõ mở'); T(.36, 430, .20, None, 1); T(.48, 430, .24, None, 2)
    B(.52, sao('G4', .30, .06, .12, -.8, .2, 0, 1), .30, 'sáo cất lên'); B(.78, sao('A4', .22, .04, .10, -.5, .2, 0, 2), .32); B(.96, sao('C5', .28, .04, .10, -.5, .2, 0, 3), .36); B(1.20, sao('D5', .42, .04, .08, -.8, .2, .1, 4), .46, 'nốt Rê dẫn vào'); T(1.44, 430, .16, None, 3)
    x = sao('G5', 2.4, .018, 1.6, -.7, .2, .07, 5); x *= .38 + .62 * np.exp(-np.arange(len(x)) / SR / .4); B(1.6, x, .75, 'ĐỈNH: tên theme hiện'); T(1.6, 330, .85, None, 4); B(1.6, celesta('G5', 1.6, 1.3), .55); B(1.6, celesta('G4', 1.6, 1.3, 1), .22)
    T(2.12, 430, .15, 'trống đáp nhỏ', 5); T(2.24, 430, .18, None, 6); B(2.5, celesta('A5', 1.2, 1.0, 2), .13); B(2.78, celesta('D6', 1.4, 1.1, 3), .13, 'hai đốm sáng')
    return B, dict(t60=1.4, wet=-17)
def giang_sinh():
    """chuông gió và lục lạc rất nhẹ, celesta rải lên, hợp âm sáng khi tên hiện"""
    B = Ban(); B(0, vuot(chuong_gio(1.55, 9, 1700, 4200, 1, .4), .3, .5), .17, 'chuông gió')
    for i, t in enumerate((.30, .60, .90, 1.05, 1.20, 1.45)): B(t, lac(.13, i), .13 + .02 * i, 'lục lạc' if i == 0 else None)
    for i, (t, k) in enumerate(((.60, 'G4'), (.78, 'B4'), (.96, 'D5'), (1.14, 'A4'))): B(t, celesta(k, 1.4, 1.1, i), .36, 'celesta rải lên' if i == 0 else None)
    B(1.32, celesta('D5', 1.2, 1.1, 5), .5, 'nốt Rê dẫn vào')
    for i, (k, g) in enumerate((('G5', .95), ('G4', .5), ('B4', .4), ('D5', .4), ('G6', .22))): B(1.6 + .006 * i, celesta(k, 2.6, 2.0, 6 + i), g, 'ĐỈNH: tên theme hiện' if i == 0 else None)
    B(1.6, lac(.2, 9), .22); B(1.62, ong('G5', 2.4, 2.0), .5); B(1.7, vuot(chuong_gio(1.9, 7, 2000, 4200, 2, .05), 0, 1.4), .13, 'chuông gió tan dần')
    for t, k in ((2.30, 'B5'), (2.52, 'A5'), (2.80, 'D6')): B(t, celesta(k, 1.4, 1.1, 12), .16, 'câu đáp nhỏ' if k == 'B5' else None)
    return B, dict(t60=2.0, wet=-12)
def nam_moi():
    """dải sáng vút lên rồi hai ly chạm nhau"""
    B = Ban(); B(.10, vuot(gio(1.5, 700, 5200, .7, 1, .93), .4, .06), .15, 'dải sáng vút lên'); B(.35, rac(1.35, 1200, 5200, 4, 22), .12)
    for i, k in enumerate(('G4', 'A4', 'B4', 'D5', 'E5', 'G5', 'A5', 'B5')): B(.40 + .095 * i, dien(k, .5, .35, .3), .36 + .05 * i, 'nốt sáng bước lên' if i == 0 else None)
    B(1.30, dien('D5', .5, .4, .3), 1.0, 'nốt Rê dẫn vào')
    B(1.6, ly_cham(hz(n('G6')), 2.4, 1.6), .50, 'ĐỈNH: hai ly chạm, tên theme hiện'); B(1.6, glass('G5', 2.6, 2.2, .0003, 3), .75); B(1.6, dien('G4', 2.4, 1.8, .2), .5); B(1.6, dien('B4', 2.2, 1.6, .2), .32); B(1.6, dien('D5', 2.2, 1.6, .2), .32)
    for i in range(9): B(1.85 + .11 * i + .03 * rng(i).uniform(), giot(1250 + 260 * (i % 4), i), .14 * (1 - i / 14), 'bọt li ti nổi lên' if i == 0 else None)
    B(2.55, ly_cham(hz(n('D7')), 1.4, .8, 4), .10, 'ly chạm nhẹ lần hai')
    return B, dict(t60=1.6, wet=-14)
def quoc_khanh():
    """kèn cor ấm dâng lên, pháo hoa xa, một tiếng trống"""
    B = Ban(); B(.08, phao_hoa(2.6, (0, .55), 5, 1800), .22, 'pháo hoa xa')
    B(.35, ngan('french-horn', 'G4', .75, .22, .3), .22, 'kèn cất lên'); B(.80, ngan('french-horn', 'B4', .6, .15, .25), .26); B(1.18, ngan('french-horn', 'D5', .46, .06, .10), .42, 'nốt Rê dẫn vào')
    for k, g in (('G4', .5), ('B4', .36), ('D5', .42), ('G5', .34)): x = ngan('french-horn', k, 2.6, .02, 1.9); B(1.57, x * (.38 + .62 * np.exp(-np.arange(len(x)) / SR / .28)), g)
    B(1.6, trong(262, .8, 1.8, 1.0, .3, 3), 1.2, 'ĐỈNH: tiếng trống, tên theme hiện'); B(1.6, ong('G5', 2.6, 2.2), .8); B(1.66, phao_hoa(2.8, (0, .5, .95), 6, 2300), .34, 'pháo hoa nở ba lần'); B(1.75, rac(1.5, 5200, 2600, 6, 14), .05)
    return B, dict(t60=2.1, wet=-12)
def gio_to():
    """trống đồng gõ chậm ba tiếng, tiếng cuối ngân dài, đàn đá điểm theo"""
    B = Ban(); f = hz(n('G4')) / 1.47
    B(.08, trong_dong(f * 1.0, 1.4, .7, 1), .22, 'trống đồng tiếng một'); B(.72, trong_dong(f * 1.0, 1.4, .8, 2), .30, 'trống đồng tiếng hai')
    B(.98, khanh('A4', 1.0, .6, 1), .14); B(1.25, khanh('D5', 1.2, .8, 2), .38, 'đàn đá, nốt Rê dẫn vào')
    B(1.6, trong_dong(f * 1.0, 2.9, 1.5, 3), .80, 'ĐỈNH: trống đồng tiếng ba, tên theme hiện'); B(1.6, khanh('G5', 2.4, 1.5, 3), .42); B(1.6, khanh('G4', 2.4, 1.6, 4), .42)
    B(2.45, khanh('C5', 1.4, 1.0, 5), .13, 'đàn đá đáp nhỏ'); B(2.75, khanh('D5', 1.5, 1.1, 6), .13)
    return B, dict(t60=2.3, wet=-11, cat=230)
def hoa():
    """dương cầm nỉ rải nhẹ như hoa nở, dây ngân rất khẽ"""
    B = Ban(); B(.05, rac(1.3, 2600, 4200, 7, 9), .07)
    for i, (t, k) in enumerate(((.42, 'G4'), (.62, 'B4'), (.80, 'E5'), (.98, 'B4'))): B(t, nỉ(k, 1.6, 1.4, 2600, .25, i), .40, 'dương cầm rải nhẹ' if i == 0 else None)
    B(.5, ngan('strings', 'G4', 1.2, .8, .3), .07, 'dây dâng rất khẽ'); B(1.24, nỉ('D5', 1.2, 1.2, 2800, .25, 5), .58, 'nốt Rê dẫn vào')
    for i, (k, g) in enumerate((('G5', .95), ('G4', .5), ('B4', .38), ('D5', .38))): B(1.6 + .009 * i, nỉ(k, 2.8, 2.4, 3200, .25, 6 + i), g, 'ĐỈNH: tên theme hiện' if i == 0 else None)
    for k, g in (('G4', .10), ('D5', .08), ('B5', .04)): B(1.6, ngan('strings', k, 2.6, .25, 1.8), g)
    B(1.75, rac(1.6, 5000, 2600, 8, 13), .08, 'cánh hoa rơi'); 
    for t, k, g in ((2.30, 'B5', .24), (2.52, 'A5', .20), (2.86, 'D5', .22)): B(t, nỉ(k, 1.5, 1.4, 2800, .25, 11), g, 'câu đáp nhỏ' if k == 'B5' else None)
    return B, dict(t60=1.8, wet=-14)
def sinh_nhat():
    """vặn dây cót vài nấc, hộp nhạc kêu câu ngắn"""
    B = Ban()
    for i in range(6): B(.05 + .062 * i, click(.02, 1800, 5200, .0028, 60 + i), .34 + .04 * i, 'vặn dây cót' if i == 0 else None)
    for i, (t, k) in enumerate(((.52, 'G5'), (.69, 'B5'), (.86, 'E6'), (1.03, 'B5'))): B(t, hop_nhac(k, 1.2, .9, i), .42, 'hộp nhạc bắt đầu' if i == 0 else None)
    B(1.28, hop_nhac('D5', 1.2, 1.0, 5), .62, 'nốt Rê dẫn vào')
    for i, (k, g) in enumerate((('G5', .95), ('G6', .34), ('D5', .36), ('B4', .34))): B(1.6 + .010 * i, hop_nhac(k, 2.6, 2.0, 6 + i), g, 'ĐỈNH: tên theme hiện' if i == 0 else None)
    B(1.62, rac(1.0, 3000, 6000, 9, 16), .06, 'giấy màu bay')
    for t, k in ((2.20, 'B5'), (2.37, 'A5'), (2.54, 'B5'), (2.80, 'D6')): B(t, hop_nhac(k, 1.4, 1.1, 12), .20, 'câu đáp nhỏ' if t == 2.20 else None)
    return B, dict(t60=1.3, wet=-16)

def ngay_dem():
    """dế đêm xa, một nốt ấm dâng lên, chim sớm đáp lại"""
    B = Ban(); B(0, vuot(de(1.7, 4300, 1), .25, .5), .045, 'dế đêm'); B(.30, ngan('synth-choir', 'D5', 1.35, .9, .12), .16, 'nền dâng lên')
    B(.66, vib('G4', 1.4, 1.2), .30); B(.95, vib('A4', 1.4, 1.2), .30); B(1.24, vib('D5', 1.3, 1.2), .50, 'nốt Rê dẫn vào')
    B(1.6, vib('G5', 2.7, 2.4), .95, 'ĐỈNH: mặt trời lên, tên theme hiện'); B(1.6, vib('G4', 2.6, 2.2), .5); B(1.6, vib('B4', 2.4, 2.0), .3); B(1.6, ngan('synth-choir', 'G4', 2.6, .06, 1.9), .20); B(1.6, rac(1.0, 3000, 5600, 11, 9), .05)
    B(2.32, chim(3000, 1), .055, 'chim sớm'); B(2.86, chim(3300, 2), .04)
    return B, dict(t60=1.9, wet=-14)
def gach_bong():
    """gạch đặt xuống theo nhịp, guitar dây nylon rải một hợp âm"""
    B = Ban()
    for i, (t, f) in enumerate(((.06, 1500), (.21, 1900), (.36, 1500), (.51, 2200), (.66, 1700), (.81, 1900), (.96, 1500), (1.11, 2400))): B(t, gom(f, i), .20 + .02 * i, 'gạch đặt xuống theo nhịp' if i == 0 else None)
    B(.66, dan_ghi('G4', 1.2, 1.0), .30, 'guitar vào'); B(.96, dan_ghi('B4', 1.2, 1.0), .32); B(1.26, dan_ghi('D5', 1.2, 1.1), .55, 'nốt Rê dẫn vào')
    for i, (k, g) in enumerate((('G5', .9), ('G4', .5), ('B4', .42), ('D5', .42))): B(1.6 + .012 * i, dan_ghi(k, 2.7, 2.2), g, 'ĐỈNH: hợp âm, tên theme hiện' if i == 0 else None)
    B(1.6, gom(1300, 9), .55); B(1.6, mar('G5', 1.2, 1.0, 6000), .35)
    for i, t in enumerate((2.10, 2.25, 2.55)): B(t, gom((1900, 2300, 1500)[i], 10 + i), .20, 'ba viên gạch cuối' if i == 0 else None)
    B(2.55, dan_ghi('A5', 1.4, 1.2), .15); B(2.80, dan_ghi('D5', 1.6, 1.4), .18)
    return B, dict(t60=1.2, wet=-16)
def gom_xanh():
    """giọt nước rơi vào bát sứ, bát ngân thành nốt"""
    B = Ban()
    for i, (t, f) in enumerate(((.08, 760), (.44, 980), (.70, 860), (.88, 1180))): B(t, giot(f, i), .26, 'giọt nước' if i == 0 else None)
    B(.46, su('G4', 1.3, .9, 1), .20, 'bát sứ ngân nhỏ'); B(.90, su('B4', 1.3, .9, 2), .24); B(1.24, su('D5', 1.4, 1.1, 3), .52, 'nốt Rê dẫn vào')
    B(1.6, su('G5', 2.7, 2.1, 4), .95, 'ĐỈNH: bát sứ ngân, tên theme hiện'); B(1.6, su('G4', 2.6, 2.0, 5), .5); B(1.6, giot(700, 6), .30)
    for i, (t, f) in enumerate(((2.15, 1100), (2.42, 900), (2.95, 1250))): B(t, giot(f, 8 + i), .10, 'giọt nước thưa dần' if i == 0 else None)
    B(2.44, su('A5', 1.5, 1.0, 7), .12); B(2.80, su('D5', 1.6, 1.2, 8), .16)
    return B, dict(t60=2.0, wet=-13)
def vuon_la():
    """lá xào xạc, gõ tre và marimba, một tiếng chim"""
    B = Ban(); B(0, la(1.6, 1), .16, 'lá xào xạc'); B(.42, chim(2700, 3), .05, 'chim xa')
    for i, (t, k) in enumerate(((.58, 'G4'), (.74, 'A4'), (.90, 'B4'), (1.06, 'D5'))): B(t, tre(k, .4, 1.0, .0005, i), .32, 'gõ tre bước lên' if i == 0 else None)
    B(1.28, mar('D5', 1.0, .8, 5000), .60, 'nốt Rê dẫn vào')
    B(1.6, mar('G5', 1.9, 1.7, 6000), .95, 'ĐỈNH: tên theme hiện'); B(1.6, mar('G4', 1.8, 1.6, 5000), .6); B(1.6, tre('G5', .5, 1.4, .0004, 7), .4); B(1.6, mar('B4', 1.6, 1.4, 5000), .35); B(1.62, la(1.7, 2), .16, 'gió qua vườn')
    for t, k in ((2.22, 'B5'), (2.38, 'A5'), (2.70, 'D5')): B(t, mar(k, 1.0, .9, 5000), .20, 'câu đáp nhỏ' if k == 'B5' else None)
    B(2.95, chim(3000, 4), .035)
    return B, dict(t60=1.4, wet=-16)
def den_long():
    """bốn ngọn đèn lần lượt sáng, cồng nhỏ ngân khi cả phố sáng"""
    B = Ban()
    for i, (t, k) in enumerate(((.10, 'G4'), (.40, 'A4'), (.70, 'B4'), (.98, 'E5'))): B(t, vuot(gio(.26, 500, 1500, .8, i, .3), .05, .12), .12, f'ngọn đèn thứ {("nhất", "hai", "ba", "tư")[i]} sáng'); B(t + .05, vib(k, 1.4, 1.1), .26 + .03 * i)
    B(1.28, tranh('D5', 1.2, 1.0, .12, 41, .5), .55, 'nốt Rê dẫn vào')
    B(1.6, cong(hz(n('G4')), 2.8, 1.5, 4), .55, 'ĐỈNH: cả phố sáng, tên theme hiện'); B(1.6, tranh('G5', 2.7, 2.2, .25, 42, .5), .72); B(1.6, vib('G5', 2.4, 2.0), .35); B(1.62, vuot(gio(.8, 600, 2600, .8, 7, .3), .02, .5), .10)
    B(2.42, vib('A5', 1.4, 1.1), .14, 'hai ngọn đèn xa'); B(2.72, vib('D6', 1.5, 1.2), .13)
    return B, dict(t60=1.9, wet=-13)
def hoa_dao():
    """sáo trúc và đàn tranh hỏi đáp, cánh hoa rơi"""
    B = Ban(); B(.05, rac(1.4, 4600, 3000, 12, 10), .045, 'cánh hoa bay')
    B(.40, sao('A4', .42, .10, .2, -1.0, .2, .06, 11), .15, 'sáo hỏi'); B(.80, sao('C5', .40, .06, .15, -.6, .2, .06, 12), .17)
    B(1.02, tranh('A4', .9, .8, 0, 43), .22); B(1.10, tranh('C5', .9, .8, 0, 44), .24); B(1.26, tranh('D5', 1.2, 1.0, .15, 45, .7), .55, 'nốt Rê dẫn vào')
    B(1.6, tranh('G5', 2.7, 2.3, .3, 46, 1.0), .95, 'ĐỈNH: đàn đáp, tên theme hiện'); B(1.6, tranh('D5', 2.4, 2.0, 0, 47), .3); B(1.612, tranh('G4', 2.4, 2.0, 0, 48), .45); x = sao('D5', 2.2, .3, 1.3, 0, .15, .08, 13); B(1.75, x, .10, 'sáo ngân theo')
    B(1.8, rac(1.7, 5000, 2400, 13, 15), .05, 'cánh hoa rơi'); B(2.62, tranh('A5', 1.4, 1.1, .2, 49, .5), .17)
    return B, dict(t60=1.7, wet=-14)
def doi_chieu():
    """cello trầm ấm dâng như nắng chiều, guitar điểm nhẹ"""
    B = Ban(); B(.10, ngan('cello', 'G4', 1.35, .7, .3), .20, 'cello dâng lên'); B(0, vuot(de(4.2, 3900, 3), .6, 1.6), .03, 'tiếng đồi rất khẽ')
    B(.55, dan_ghi('G4', 1.3, 1.2), .28); B(.80, dan_ghi('B4', 1.3, 1.2), .30); B(1.04, dan_ghi('E5', 1.2, 1.0), .28); B(1.27, dan_ghi('D5', 1.3, 1.2), .52, 'nốt Rê dẫn vào')
    B(1.6, dan_ghi('G5', 2.6, 2.2), .85, 'ĐỈNH: tên theme hiện'); B(1.61, dan_ghi('G4', 2.6, 2.2), .55); B(1.6, mar('G5', 1.6, 1.4, 3500), .45)
    for k, g in (('G4', .26), ('D5', .20), ('B4', .16)): B(1.58, ngan('cello', k, 2.7, .10, 2.0), g)
    B(2.50, dan_ghi('B4', 1.5, 1.4), .16, 'guitar đáp nhỏ'); B(2.78, dan_ghi('D5', 1.6, 1.5), .16)
    return B, dict(t60=2.0, wet=-13)
def vinh_dem():
    """sóng nước vỗ khẽ, đàn hạc rải lên như trăng trên mặt nước"""
    B = Ban(); B(0, vuot(gio(1.9, 500, 1300, .9, 21, .55), .6, .7), .13, 'sóng vỗ khẽ'); B(.35, ngan('synth-choir', 'D5', 1.4, .9, .2), .12)
    for i, k in enumerate(('G4', 'B4', 'D5', 'E5', 'G5', 'B5')): B(.55 + .105 * i, harp(k, 1.8, 1.6), .26 + .03 * i, 'đàn hạc rải lên' if i == 0 else None)
    B(1.30, harp('D5', 1.6, 1.5), .55, 'nốt Rê dẫn vào')
    B(1.6, harp('G5', 2.7, 2.4), .95, 'ĐỈNH: trăng trên mặt nước, tên theme hiện'); B(1.6, harp('G4', 2.7, 2.4), .6); B(1.6, vib('G5', 2.4, 2.0), .40); B(1.6, ngan('synth-choir', 'G4', 2.6, .08, 1.9), .20); B(1.9, vuot(gio(1.9, 1200, 450, .9, 22, .35), .5, 1.1), .10, 'sóng rút')
    B(2.40, harp('A5', 1.6, 1.4), .17, 'hai nốt xa dần'); B(2.72, harp('D6', 1.6, 1.4), .14)
    return B, dict(t60=2.3, wet=-12)
def dong_muc():
    """nốt điện tử sạch bước theo từng đường đồng mức"""
    B = Ban()
    for i, k in enumerate(('G4', 'A4', 'B4', 'D5', 'B4', 'E5')): B(.10 + .17 * i, dien(k, .5, .35, .18), .24 + .025 * i, 'đường đồng mức vẽ ra' if i == 0 else None); B(.10 + .17 * i, click(.008, 2500, 7000, .0012, 300 + i), .06)
    B(1.28, dien('D5', .6, .5, .2), .55, 'nốt Rê dẫn vào'); B(.3, vuot(gio(1.3, 700, 1700, .5, 25, .9), .5, .05), .06)
    B(1.6, dien('G5', 2.6, 2.0, .22), .85, 'ĐỈNH: tên theme hiện'); B(1.6, dien('G4', 2.6, 2.0, .3), .45); B(1.6, dien('D5', 2.4, 1.8, .2), .28); B(1.6, click(.012, 1800, 6000, .002, 310), .25)
    for i, (t, k) in enumerate(((2.15, 'B5'), (2.32, 'A5'), (2.49, 'G5'), (2.66, 'D5'))): B(t, dien(k, .7, .5, .15), .15 - .015 * i, 'đường nét khép lại' if i == 0 else None)
    return B, dict(t60=1.2, wet=-17)
def ro_xa():
    """hai nốt rõ và gọn, không thêm gì thừa"""
    B = Ban(); B(.45, mar('G4', .6, .5, 6000), .34, 'nốt mở'); B(.85, mar('B4', .6, .5, 6000), .36); B(1.25, mar('D5', .8, .7, 7000), .60, 'nốt Rê dẫn vào')
    B(1.6, mar('G5', 1.8, 1.6, 8000), .95, 'ĐỈNH: tên theme hiện'); B(1.6, dien('G5', 2.4, 1.7, .3), -.55); B(1.6, dien('G4', 2.4, 1.7, .3), .30); B(1.6, mar('G4', 1.6, 1.4, 6000), .45)
    return B, dict(t60=1.0, wet=-20)

def tinh_nhan():
    """hai nhịp tim khẽ, đàn hạc và guitar quấn vào nhau, cello đỡ dưới"""
    B = Ban(); T = lambda t, g, v=None, i=0: B(t, lp(trong(420, .16, .4, .8, .05, i), 1300), g, v)
    T(.06, .34, 'nhịp tim thứ nhất'); T(.22, .24, None, 1); T(.82, .34, 'nhịp tim thứ hai', 2); T(.98, .24, None, 3)
    for i, (t, k) in enumerate(((.46, 'G4'), (.62, 'B4'), (.78, 'E5'), (.94, 'B4'), (1.08, 'A4'))): B(t, harp(k, 1.6, 1.4), .34, 'đàn hạc rải nhẹ' if i == 0 else None)
    B(.5, ngan('cello', 'G4', 1.15, .7, .3), .10); B(1.27, dan_ghi('D5', 1.3, 1.2), .58, 'nốt Rê dẫn vào')
    B(1.6, harp('G5', 2.7, 2.4), .85, 'ĐỈNH: hai tiếng đàn gặp nhau, tên theme hiện'); B(1.608, dan_ghi('G5', 2.4, 2.0), .55); B(1.6, dan_ghi('G4', 2.5, 2.1), .5); B(1.61, harp('B4', 2.5, 2.2), .36); B(1.62, harp('D5', 2.5, 2.2), .36)
    for k, g in (('G4', .20), ('B4', .12)): B(1.58, ngan('cello', k, 2.6, .12, 1.9), g)
    for i, (t, a, b) in enumerate(((2.28, 'B5', 'G5'), (2.54, 'A5', 'E5'), (2.86, 'B5', 'D5'))): B(t, harp(a, 1.5, 1.3), .15, 'hai bè đi đôi' if i == 0 else None); B(t + .012, dan_ghi(b, 1.5, 1.3), .15)
    return B, dict(t60=1.8, wet=-14)
def thieu_nhi():
    """gió lên, chong chóng quay nhanh dần, xylophone nhảy, huýt sáo đáp"""
    B = Ban(); B(0, vuot(gio(1.55, 600, 2400, .8, 31, .85), .3, .15), .12, 'gió lên'); B(.10, chong(1.45, 6, 26, 1, .3, .06), .24, 'chong chóng quay nhanh dần')
    for i, (t, k) in enumerate(((.50, 'G4'), (.64, 'D5'), (.78, 'B4'), (.92, 'E5'), (1.06, 'D5'))): B(t, xylo(k, .7, .5), .36, 'xylophone nhảy bậc' if i == 0 else None)
    B(1.29, xylo('D5', .9, .7), .62, 'nốt Rê dẫn vào')
    B(1.6, xylo('G5', 1.5, 1.2), .95, 'ĐỈNH: diều bay, tên theme hiện'); B(1.6, mar('G4', 1.6, 1.4, 5000), .55); B(1.6, xylo('G6', 1.0, .8), .28); B(1.61, mar('B4', 1.5, 1.3, 5000), .36); B(1.62, mar('D5', 1.5, 1.3, 5000), .36)
    B(1.62, chong(2.1, 26, 5, 2, .02, 1.1), .17, 'chong chóng quay chậm lại'); B(1.7, vuot(gio(1.9, 2000, 700, .8, 32, .25), .2, 1.2), .08)
    for i, (t, k, d) in enumerate(((2.12, 'B5', .16), (2.31, 'A5', .14), (2.48, 'B5', .14), (2.66, 'D6', .55))): B(t, huyt(k, d, -1.5, .14, i, 0, .02, .2 if d > .3 else .06), .085, 'huýt sáo đáp' if i == 0 else None)
    return B, dict(t60=1.1, wet=-17)
def vu_lan():
    """chuông chùa rất xa, nước khẽ, chuông bát ngân như đèn thả trôi"""
    B = Ban(); B(.05, chuong_chua(392, 2.6, .8, 1), .20, 'chuông chùa rất xa'); B(.0, vuot(nuoc(1.7, 7, 1), .3, .4), .13, 'nước khẽ')
    B(.62, chuong_bat('G4', 1.6, .8, 1), .24, 'chuông bát nhỏ'); B(.94, chuong_bat('A4', 1.5, .8, 2), .24); B(1.24, chuong_bat('D5', 1.6, .9, 3), .46, 'nốt Rê dẫn vào')
    B(1.6, chuong_bat('G5', 2.8, 1.5, 4), .95, 'ĐỈNH: đèn sáng trên nước, tên theme hiện'); B(1.6, chuong_bat('G4', 2.8, 1.5, 5), .55); B(1.6, chuong_bat('D5', 2.6, 1.3, 6), .30)
    B(1.9, vuot(nuoc(2.2, 5, 2), .2, 1.2), .11, 'nước trôi đi'); B(2.55, chuong_bat('C5', 1.8, .9, 7), .13, 'đèn trôi xa'); B(2.95, chuong_bat('D5', 1.6, .8, 8), .11)
    return B, dict(t60=2.4, wet=-11)
def halloween():
    """cửa gỗ cọt kẹt vui, xylophone gỗ khô rón rén, clarinet tinh nghịch"""
    B = Ban(); B(.04, cot_ket(.44, 40, 85, 1), .14, 'cửa gỗ cọt kẹt')
    for i, (t, k) in enumerate(((.54, 'G4'), (.68, 'A#4'), (.82, 'D5'), (.96, 'C#5'), (1.10, 'C5'))): B(t, go_xuong(k, .2, i), .42, 'rón rén từng bước' if i == 0 else None)
    B(1.30, clar('D5', .20), .42, 'nốt Rê dẫn vào'); B(1.30, go_xuong('D5', .2, 6), .36)
    B(1.6, go_xuong('G5', .25, 7), .80, 'ĐỈNH: bí ngô sáng, tên theme hiện'); B(1.6, mar('G5', 1.4, 1.1, 6000), .55); B(1.6, mar('G4', 1.5, 1.2, 5000), .6); x = clar('G4', 1.5, .015, 1.0); B(1.6, x * np.exp(-np.arange(len(x)) / SR / .45), .45); B(1.61, mar('A#4', 1.4, 1.1, 5000), .42); B(1.62, mar('D5', 1.4, 1.1, 5000), .38)
    B(2.16, huyt('D6', .85, -4, .42, 5, -5, .10, .35), .055, 'gió huýt trêu')
    for i, (t, k) in enumerate(((3.02, 'D5'), (3.14, 'G4'))): B(t, go_xuong(k, .2, 10 + i), .24, 'hai bước chạy trốn' if i == 0 else None)
    return B, dict(t60=1.2, wet=-16)
def nha_giao():
    """lật trang sách, bút chì viết vài nét, dương cầm sáng lên, giấy xòe ra"""
    B = Ban(); B(.05, giay(.36, 1), .34, 'lật trang sách'); B(.50, chi(.50, 4, 1), .23, 'bút chì viết')
    for i, (t, k) in enumerate(((.56, 'G4'), (.74, 'B4'), (.92, 'D5'), (1.08, 'A4'))): B(t, duong_cam(k, 1.4, 1.2, 4200), .32, 'dương cầm vào' if i == 0 else None)
    B(1.27, duong_cam('D5', 1.3, 1.2), .56, 'nốt Rê dẫn vào')
    for i, (k, g) in enumerate((('G5', .95), ('G4', .55), ('B4', .42), ('D5', .42), ('G6', .12))): B(1.6 + .007 * i, duong_cam(k, 2.8, 2.4, 6000), g, 'ĐỈNH: hạc giấy bay ra, tên theme hiện' if i == 0 else None)
    for i, t in enumerate((1.78, 1.98, 2.17, 2.35, 2.52)): B(t, giay(.17, 3 + i, i % 2 == 0), .17 - .02 * i, 'cánh giấy vỗ xa dần' if i == 0 else None)
    for i, (t, k) in enumerate(((2.34, 'B5'), (2.56, 'A5'), (2.88, 'D5'))): B(t, duong_cam(k, 1.5, 1.3, 5000), .17, 'câu đáp nhỏ' if i == 0 else None)
    return B, dict(t60=1.5, wet=-16)

LE = {'tet': tet, 'trung-thu': trung_thu, 'giang-sinh': giang_sinh, 'nam-moi': nam_moi, 'quoc-khanh': quoc_khanh, 'gio-to': gio_to, 'hoa': hoa, 'sinh-nhat': sinh_nhat,
      'tinh-nhan': tinh_nhan, 'thieu-nhi': thieu_nhi, 'vu-lan': vu_lan, 'halloween': halloween, 'nha-giao': nha_giao}
THEME = {'ngay-dem': ngay_dem, 'gach-bong': gach_bong, 'gom-xanh': gom_xanh, 'vuon-la': vuon_la, 'den-long': den_long, 'hoa-dao': hoa_dao, 'doi-chieu': doi_chieu, 'vinh-dem': vinh_dem, 'dong-muc': dong_muc, 'ro-xa': ro_xa}
DS = {**LE, **THEME}


def xuat(ma, RA):
    DUNG.clear(); B, p = DS[ma](); mau = sorted(DUNG); x = sanh(B.b, p['t60'], p['wet'], 19); x = hp(x, p.get('cat', 150), 2); k = N(TAT); a = N(p.get('tắt từ', 3.5)); x[a:k] *= np.cos(np.linspace(0, np.pi / 2, k - a)) ** 1.6; x[k:] = 0; x[:N(.004)] *= np.linspace(0, 1, N(.004))
    x, ep = can(x, MUC); D = RA / ma; D.mkdir(parents=True, exist_ok=True); f = D / 'intro.ogg'; ghi(x, f, '-c:a', 'libvorbis', '-q:a', '5', '-serial_offset', '1')
    y = load(f); raw = f.read_bytes(); rate, ms = ogg(raw, 'intro.ogg'); w = N(.05); z = kw(speaker(np.concatenate([y, buf(.1)]))) ** 2; c = np.cumsum(np.concatenate([[0], z])); L = lambda t: 10 * np.log10((c[N(t) + w] - c[N(t)]) / w + 1e-12)
    T = np.arange(0, DAI - .05, .01); E = np.array([L(t) for t in T]); đ = float(T[E.argmax()]); truoc = E[T < 1.545].max(); duoi = E[T >= 4.5].max() if (T >= 4.5).any() else -99
    X = np.abs(np.fft.rfft(y)) ** 2; fr = np.fft.rfftfreq(len(y), 1 / SR); bao = 10 ** (E[::3] / 20); bao = [round(float(v), 3) for v in bao / bao.max()]
    kq = dict(ma=ma, ta=DS[ma].__doc__, dai=round(ms / 1000, 3), dinh=DINH, dinh_do=round(đ, 2), tat=TAT, muc_phat=.40, kb=round(len(raw) / 1024, 1), do_to=round(loud(y), 1), dinh_song=round(float(20 * np.log10(np.abs(y).max())), 1), ep=round(float(ep), 1),
              truoc_dinh=round(float(truoc - E.max()), 1), cuoi=round(float(duoi - E.max()), 1), duoi350=round(float(100 * X[fr < 350].sum() / X.sum())), mau_thu=mau, moc=[dict(t=t, viec=v) for t, v in sorted(B.moc)], bao=dict(buoc=.03, gia_tri=bao))
    loi = [s for sai, s in ((rate != SR, 'tần số'), (abs(ms - 4600) > 1, 'độ dài'), (len(raw) > 90 * 1024, 'quá 90 KB'), (not 1.57 <= đ <= 1.68, 'đỉnh lệch'), (kq['truoc_dinh'] > -3, 'trước đỉnh quá to'), (kq['cuoi'] > -45, 'chưa tắt'), (abs(kq['do_to'] - MUC) > 1, 'độ to'), (ep > 3.5, 'ép nhiều')) if sai]
    (D / 'moc.json').write_text(json.dumps(kq, ensure_ascii=False, indent=1) + '\n'); return ma, kq, loi
def _x(a): return xuat(*a)
if __name__ == '__main__':
    from multiprocessing import Pool
    RA = Path(sys.argv[1])
    with Pool(4) as p:
        for ma, k, loi in p.imap(_x, [(m, RA) for m in sys.argv[2:] or DS]): print(f"{'HỎNG ' + ', '.join(loi) if loi else 'ĐẠT'} {ma}: {k['kb']} KB, độ to {k['do_to']} (muốn {MUC:.1f}), đỉnh ở {k['dinh_do']} s, trước đỉnh {k['truoc_dinh']} dB, cuối {k['cuoi']} dB, ép {k['ep']}, dưới 350 Hz {k['duoi350']}%")
