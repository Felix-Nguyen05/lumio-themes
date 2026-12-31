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
        pack = dict(schema=1, id=ten, type="tiles", format=1, versionCode=ban.get("versionCode", 1), min_panel=ban.get("min_panel", 0), name=mot["ten"], desc=mot["mo_ta"],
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
