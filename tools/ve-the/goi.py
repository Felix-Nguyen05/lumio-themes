"""Dựng các bộ thẻ vào tiles/<mã gói>/: tiles.json, pack.json, NGUON.md. Hình xem trước thì chụp từ app, xem README.

    python tools/ve-the/goi.py [mã gói ...]
"""
import json
from pathlib import Path
import sys

import hoa_tiet as ht
from hoa_tiet import ho
import kieu
from do_vat import do_vat

RA = Path(__file__).resolve().parents[2] / "tiles"
VAT = do_vat()


def khung(corner=22, shape="round", fill="solid", edge="line", width=1.5, c="line", bar="none", lit="edge"):
    return dict(corner=corner, shape=shape, fill=fill, edge=edge, width=width, c=c, bar=bar, lit=lit)


def bo(vi, en, mo_ta, desc, khung, nut, chu, hinh, hoa=(), bang=None):
    """nut: (bo góc, kiểu); chu: (cỡ số, nét); hinh: (loại, chỗ, cỡ, huy hiệu)."""
    return dict(ten=dict(vi=vi, en=en), mo_ta=dict(vi=mo_ta, en=desc), tiles=dict(
        frame=khung, button=dict(zip(("corner", "fill"), nut)), text=dict(zip(("number", "face"), chu)), picture=dict(zip(("kind", "place", "size", "badge"), hinh)),
        ornaments=list(hoa), things={ten: kieu.ve(vat, bang) for ten, vat in VAT.items()} if bang else {}))


def cac_bo():
    mai, mai_hoa, mai_nhuy = ht.canh_mai()
    may, sao, sao_gan, sao_vong = ht.may_den()
    thong, la, qua = ht.canh_thong()
    tia, cham = ht.phao_hoa(12, 10, 44, 24)
    tia2, cham2 = ht.phao_hoa(-26, 34, 20, 16)
    gach1, gach2, gach3 = ht.gach()
    vanh, vanh_cham, rang, chim = ht.trong_dong()
    sen, sen_truoc = ht.hoa_sen(20, 40, 38)
    nu_sen, nu_sen_truoc = ht.hoa_sen(-24, 45, 21)
    don = [a + b for a, b in zip(ht.mau_don(26, 22, 25), ht.mau_don(-14, 38, 15, 12))]
    la_don = [a + b + c + d for a, b, c, d in zip(ht.la(12, 6, 26, -128), ht.la(36, 2, 24, -62), ht.la(-24, 32, 22, 196), ht.la(-15, 26, 19, 252))]
    bong = [a + b + c for a, b, c in zip(ht.bong_bay(28, -8, 17, 6), ht.bong_bay(-4, 14, 13, -8), ht.bong_bay(38, 30, 11, 10))]
    day_bong = "M26 15C20 28 30 36 24 52M-2 31C-6 38 2 44 -2 52M36 44C34 47 37 49 36 52"
    tim = ht.trai_tim(24, 10, 21, 10) + ht.trai_tim(-8, 32, 13, -14)
    tim_nho = ht.trai_tim(-30, 40, 5.5, 12) + ht.trai_tim(4, -12, 6, -10) + ht.trai_tim(41, -18, 4.5, 14)
    day_tim = "M20.6 29C19 38 25 43 23 52M-5 44C-6 47 -3 49 -4 52"
    dieu, khung_dieu, no = ht.dieu_giay(8, -18, 19, 24)
    c1, c2, nep = ht.chong_chong(32, 20, 17, 12)
    dang, dang_truoc = ht.hoa_sen(20, 26, 27)
    dang2, dang2_truoc = ht.hoa_sen(-22, 36, 13)
    gon = ht.gon_nuoc([(-14, 31, 62), (-44, 40, 46), (4, 41, 48), (-28, 48, 70)])
    bi, mui_bi, cuong_bi, mat_bi = ht.bi_ngo(20, 24, 21)
    bi2, mui_bi2, cuong_bi2, _ = ht.bi_ngo(-17, 38, 11)
    bia, trang, chu_sach = ht.sach_mo(14, 33, 32)
    hac1, hac2, nep_hac = [a + b for a, b in zip(ht.hac_giay(26, -6, 15, -10, 1), ht.hac_giay(-18, 6, 9, -18, 1))]
    day, co_le, co_chan = ht.day_co((-52, -51), (53, -34), 9, 8, 13)
    return {
        "tiles-net-ve": bo("Nét vẽ", "Line drawing", "Đồ vật vẽ bằng nét, chỗ đang chạy mới lên màu.", "Things drawn in lines; colour only where something is on.",
                           khung(18, edge="line", width=1.5, lit="edge"), (18, "line"), (1, "light"), ("art", "side", 1, "none"), bang=kieu.NET_VE),
        "tiles-khoi-mau": bo("Khối màu", "Colour blocks", "Mảng màu phẳng tươi, góc tròn lớn, thẻ đang bật nhuộm cả mặt.", "Flat, bright shapes on very round cards that take on the colour of what is on.",
                             khung(36, edge="none", lit="wash"), (38, "soft"), (1.05, "medium"), ("art", "side", 1.05, "none"), bang=kieu.KHOI_MAU),
        "tiles-bieu-tuong": bo("Biểu tượng lớn", "Big icons", "Mỗi thẻ một biểu tượng trong vòng tròn, đang bật thì sáng lên.", "One icon in a circle on each card; it lights up when the device is on.",
                               khung(26, edge="none", lit="glow"), (26, "soft"), (1, "regular"), ("icon", "side", .84, "round")),
        "tiles-chu-lon": bo("Chữ lớn", "Large type", "Không hình, số và chữ to, vạch màu bên trái cho biết máy đang bật.", "No pictures: large numbers and words, and a bar on the left that shows what is on.",
                            khung(10, edge="none", bar="left", lit="edge"), (10, "soft"), (1.2, "medium"), ("none", "side", 1, "none")),
        "tiles-kinh-mo": bo("Kính mờ", "Frosted glass", "Thẻ trong như kính, nhìn thấy ảnh nền, đồ vật cũng bằng kính.", "Clear cards that let the wallpaper through, and things made of glass.",
                            khung(28, fill="clear", edge="line", width=1, lit="glow"), (26, "soft"), (1, "thin"), ("art", "side", 1, "none"),
                            [ho("tr", 220, "ink", .05, ("M-10 -50A60 60 0 0 0 50 10V-50Z", 0), ("M14 -50A36 36 0 0 0 50 -14V-50Z", 0))], kieu.KINH),
        "tiles-gach-bong": bo("Gạch bông", "Cement tile", "Nền hoa văn gạch bông, viền đôi, màu ngọc và vàng đất.", "Cement tile pattern, a double edge, teal and ochre.",
                              khung(12, edge="double", width=2, c="#D49A3A", lit="wash"), (10, "line"), (1, "regular"), ("art", "side", .96, "none"),
                              [ho("fill", 92, "ink", .055, (gach1, 2), (gach2, 0), (gach3, 2))], kieu.GACH),
        "tiles-ban-ve": bo("Bản vẽ", "Blueprint", "Như bản vẽ kỹ thuật: góc cắt, dấu góc, lưới ô, nét mảnh.", "Like a technical drawing: cut corners, corner marks, a grid and fine lines.",
                           khung(16, shape="cut", edge="ticks", width=2, c="line", lit="edge"), (4, "line"), (1, "thin"), ("art", "side", 1, "none"),
                           [ho("fill", 48, "ink", .07, ("M-50 -50H50M-50 -50V50", 1.6), ("M0 -50V50M-50 0H50", .8, .6))], kieu.BAN_VE),
        "tiles-tranh-nen": bo("Tranh nền", "Backdrop", "Hình lớn nằm sau chữ, tràn ra mép thẻ.", "A large picture behind the words, running off the edge of the card.",
                              khung(24, fill="fade", edge="none", lit="wash"), (22, "soft"), (1.1, "light"), ("art", "back", 1.1, "none"), bang=kieu.TRANH),
        "tiles-tet": bo("Tết", "Lunar New Year", "Viền chỉ vàng, nhành mai ở góc, đồ vật đỏ và vàng.", "A thin gold edge, a branch of apricot blossom, things in red and gold.",
                        khung(20, edge="double", width=1.4, c="#E9B95B", lit="wash"), (18, "line"), (1, "regular"), ("art", "side", .98, "none"),
                        [ho("br", 168, "#C98A2B", .42, (mai, 2)), ho("br", 168, "#F2B92E", .46, (mai_hoa, 0), (mai_hoa, 1.4), (mai_nhuy, 1.2, .5))], kieu.TET),
        "tiles-trung-thu": bo("Trung thu", "Mid-Autumn", "Viền vàng trăng, vân mây và đèn ông sao ở góc.", "A moon-gold edge, scroll clouds and a star lantern in the corner.",
                              khung(24, edge="line", width=1.4, c="#C79A4C", lit="glow"), (22, "soft"), (1, "regular"), ("art", "side", .98, "none"),
                              [ho("br", 176, "#FFD27A", .34, (may, 1.8), (sao_vong, 1.2, .7)), ho("br", 176, "#FF7A66", .42, (sao, 0, .55), (sao, 1.4), (sao_gan, 1.2))], kieu.TRUNG_THU),
        "tiles-giang-sinh": bo("Giáng sinh", "Christmas", "Cành thông và quả đỏ ở góc, đồ vật đỏ, trắng và xanh lá.", "A pine branch with red berries in the corner, things in red, white and green.",
                               khung(24, edge="line", width=1.4, c="#4F8A70", lit="wash"), (22, "soft"), (1, "regular"), ("art", "side", .98, "none"),
                               [ho("br", 172, "#3F9C74", .6, (thong, 2.4), (la, 1.5)), ho("br", 172, "#E5534B", .6, (qua, 0))], kieu.GIANG_SINH),
        "tiles-nam-moi": bo("Năm mới", "New Year", "Viền và đồ vật màu vàng champagne, pháo hoa ở góc.", "Champagne gold, and fireworks in the corner.",
                            khung(16, edge="line", width=1.2, c="#B99A62", lit="edge"), (14, "line"), (1.05, "thin"), ("art", "side", 1, "none"),
                            [ho("br", 200, "#E3BE78", .5, (tia, 1.3), (cham, 0)), ho("br", 200, "#E3BE78", .36, (tia2, 1.1), (cham2, 0))], kieu.NAM_MOI),
        "tiles-gio-to": bo("Giỗ Tổ", "Hùng Kings Day", "Mặt trống đồng và chim lạc ở góc, đồ vật màu đồng.", "A bronze drum with its flying birds in the corner, things in bronze.",
                           khung(14, edge="double", width=1.4, c="#B9803A", lit="wash"), (12, "line"), (1, "regular"), ("art", "side", .98, "none"),
                           [ho("br", 176, "#D9A04E", .4, (vanh, 1), (vanh_cham, .8), (rang, 0, .6)), ho("br", 176, "#F0B85C", .5, (chim, 0))], kieu.GIO_TO),
        "tiles-quoc-khanh": bo("Quốc khánh", "National Day", "Tia nắng và hoa sen ở góc, đồ vật đỏ viền vàng.", "Sun rays and a lotus in the corner, things in red with a gold edge.",
                               khung(18, edge="line", width=1.6, c="#E3A94A", lit="wash"), (18, "soft"), (1.05, "medium"), ("art", "side", .98, "none"),
                               [ho("br", 200, "#FFD166", .2, (ht.tia_nang(), 0)), ho("br", 150, "#F7AFA2", .5, (sen + nu_sen, 1.2), (sen_truoc + nu_sen_truoc, 0, .34), (sen_truoc + nu_sen_truoc, 1.2))], kieu.QUOC_KHANH),
        "tiles-hoa": bo("Ngày hoa", "Flowers", "Mẫu đơn giấy ở góc, đồ vật hồng phấn và mận.", "Paper peonies in the corner, things in blush and plum.",
                        khung(30, edge="line", width=1.2, c="#D98AA0", lit="wash"), (28, "soft"), (1.05, "light"), ("art", "side", .98, "none"),
                        [ho("br", 172, "#6FA98A", .5, (la_don[0], 0, .5), (la_don[0] + la_don[1], 1.1)), ho("br", 172, "#F2A5B5", .56, *((lop, 0, .2) for lop in don), *((lop, 1.1) for lop in don))], kieu.HOA),
        "tiles-sinh-nhat": bo("Sinh nhật", "Birthday", "Viền đứt như đường khâu, dây cờ và bóng bay ở góc.", "A stitched edge, bunting and balloons in the corner.",
                              khung(28, edge="dash", width=2, c="#FFC98A", lit="glow"), (26, "soft"), (1.05, "medium"), ("art", "side", 1, "none"),
                              [ho("tr", 190, "#8FD6CC", .3, (day, 1), (co_le, 0), (co_chan, 0, .5)), ho("br", 170, "#FFB98F", .5, (bong[0], 0, .42), (bong[0], 1.2), (bong[1], 1.6), (day_bong, 1))], kieu.SINH_NHAT),
        "tiles-tinh-nhan": bo("Tình nhân", "Valentine", "Tim giấy ở góc, đồ vật đỏ rượu và kem hồng.", "Paper hearts in the corner, things in wine red and blush.",
                              khung(34, edge="line", width=1.3, c="#E0808F", lit="glow"), (34, "soft"), (1.05, "light"), ("art", "side", .98, "none"),
                              [ho("br", 168, "#F0788C", .5, (tim, 0, .46), (tim, 1.3), (day_tim, 1)), ho("br", 168, "#FFC2B4", .5, (tim_nho, 0, .7))], kieu.TINH_NHAN),
        "tiles-thieu-nhi": bo("Thiếu nhi", "Children's Day", "Viền đứt, diều và chong chóng ở góc, đồ vật màu tươi như đồ chơi.", "A dashed edge, a kite and a pinwheel in the corner, things bright as toys.",
                              khung(32, edge="dash", width=2.2, c="#6CC7BC", lit="wash"), (32, "soft"), (1.1, "medium"), ("art", "side", 1, "none"),
                              [ho("br", 176, "#FFC45E", .46, (dieu, 0, .44), (khung_dieu + dieu, 1.3), (no, 0)), ho("br", 176, "#FF8A6B", .5, (c1, 0, .62), (c2, 0, .3), (nep, 1.1), ("M32 20L26 52", 1.8))], kieu.THIEU_NHI),
        "tiles-vu-lan": bo("Vu Lan", "Vu Lan", "Đèn hoa sen trôi trên gợn nước ở góc, đồ vật màu sen và chàm.", "Lotus lanterns drifting on ripples in the corner, things in lotus pink and indigo.",
                           khung(22, edge="line", width=1.2, c="#A98BB8", lit="glow"), (22, "line"), (1, "thin"), ("art", "side", .98, "none"),
                           [ho("br", 176, "#A9A2DE", .4, (gon, 1.3)), ho("br", 176, "#FFAE96", .56, (dang + dang2, 1.1), (dang_truoc + dang2_truoc, 0, .4), (dang_truoc + dang2_truoc, 1.1))], kieu.VU_LAN),
        "tiles-halloween": bo("Halloween", "Halloween", "Bí ngô cười ở góc, mạng nhện mảnh và dơi giấy, đồ vật cam và tím.", "A grinning pumpkin, a fine cobweb and paper bats, things in orange and violet.",
                              khung(20, edge="line", width=1.8, c="#D9772F", lit="glow"), (16, "soft"), (1.1, "medium"), ("art", "side", 1, "none"),
                              [ho("tr", 150, "#A98BDA", .46, (ht.mang_nhen(r=74), .9, .62), (ht.con_doi(-36, 2, 11, -12) + ht.con_doi(-18, 30, 7, 14), 0)), ho("br", 170, "#FF9A3C", .5, (bi + bi2, 0, .3), (bi + bi2 + mui_bi + mui_bi2, 1.3), (mat_bi, 0), (cuong_bi + cuong_bi2, 0, .7))], kieu.HALLOWEEN),
        "tiles-nha-giao": bo("Nhà giáo", "Teachers' Day", "Sách mở và hạc giấy ở góc, đồ vật màu bảng xanh, kem và đất nung.", "An open book and paper cranes in the corner, things in blackboard green, cream and terracotta.",
                             khung(14, edge="double", width=1.3, c="#B99B5E", lit="edge"), (12, "line"), (1, "regular"), ("art", "side", .98, "none"),
                             [ho("br", 176, "#E6CD94", .42, (trang, 0, .34), (trang + bia, 1.3), (chu_sach, .9, .8)), ho("br", 176, "#EE9A72", .5, (hac1, 0, .7), (hac2, 0, .34), (nep_hac, .9))], kieu.NHA_GIAO),
    }


NGUON = """# Nguồn

tiles.json: Lumio vẽ bằng mã, `tools/ve-the/` trong kho này. Không dùng hình của bên khác.
thumb.jpg, preview-1.jpg, preview-2.jpg: chụp app Lumio Panel đang dùng gói này trong máy ảo, nền tối rồi nền sáng.

Giấy phép: © Lumio, dùng cho Lumio Panel.
"""


def main(ma):
    for ten, mot in cac_bo().items():
        if ma and ten not in ma:
            continue
        thu_muc = RA / ten
        thu_muc.mkdir(parents=True, exist_ok=True)
        cu = thu_muc / "pack.json"
        ban = json.loads(cu.read_text(encoding="utf-8")) if cu.exists() else {}
        pack = dict(schema=1, id=ten, type="tiles", format=1, versionCode=ban.get("versionCode", 1), min_panel=ban.get("min_panel", 27010105), name=mot["ten"], desc=mot["mo_ta"],
                    author="Lumio", license="Lumio", files={})
        cu.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        t = mot["tiles"]
        dong = [f"  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in t.items() if k not in ("ornaments", "things")]
        for khoa, mo, dong_, muc in (("ornaments", "[", "]", [json.dumps(o) for o in t["ornaments"]]), ("things", "{", "}", [f"{json.dumps(k)}: {json.dumps(v)}" for k, v in t["things"].items()])):
            dong.append(f'  "{khoa}": {mo}' + ("\n    " + ",\n    ".join(muc) + "\n  " if muc else "") + dong_)
        (thu_muc / "tiles.json").write_text("{\n" + ",\n".join(dong) + "\n}\n", encoding="utf-8", newline="\n")
        (thu_muc / "NGUON.md").write_text(NGUON, encoding="utf-8", newline="\n")
        print(ten, (thu_muc / "tiles.json").stat().st_size)


if __name__ == "__main__":
    main(sys.argv[1:])
