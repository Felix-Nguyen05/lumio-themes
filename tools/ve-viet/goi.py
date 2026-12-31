"""Goi nguon cua cac theme Viet Nam va Ro tu xa: mau, anh nen hai nua, pack.json, NGUON.md."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import canh, mau, ve
from PIL import Image
KHONG = ["#00000000", "#00000000"]
def bo(s, nhan): return dict(zip(("bg", "card", "cardTranslucent", "cardOn", "line", "text", "textDim", "textFaint"), s.split()), accent=nhan, glows=KHONG)
GOI = {
 "theme-gach-bong": ("gach_bong", "Gạch bông", "Patterned tiles", "Nền gạch bông nhà phố cũ, xanh ngọc và đất nung. Có nền sáng và nền tối.", "Patterned tiles from old town houses, jade and terracotta. Light and dark.",
   bo("#161412 #22201D #EB22201D #312D28 #463F37 #F7F1E8 #B3A799 #73695E", "#D9935F"), bo("#EFE8DB #FFFDF8 #F0FFFDF8 #F3EDE1 #D8CDBB #231C15 #62574A #938776", "#D9935F")),
 "theme-gom-xanh": ("gom_xanh", "Gốm xanh", "Blue ceramic", "Hoa sen vẽ màu lam như trên gốm. Men trắng khi sáng, men lam khi tối.", "Lotus in cobalt blue, as painted on ceramic. White glaze when light, blue when dark.",
   bo("#0B1736 #13234A #EA13234A #1D3160 #2C4478 #F0F5FF #A3B6DA #6379A6", "#6EBDFF"), bo("#EDF1F6 #FFFFFF #EEFFFFFF #E9EFF7 #CBD6E4 #101E3C #4A5B7C #8292AE", "#6EBDFF")),
 "theme-vuon-la": ("vuon_la", "Vườn lá", "Leaf garden", "Trầu bà, lá chuối, lá cọ quanh màn hình. Có nền sáng và nền tối.", "Monstera, banana and palm leaves around the screen. Light and dark.",
   bo("#0B130F #15211A #EA15211A #203027 #30463A #EFF7F0 #9DB5A4 #627A6A", "#6FCE78"), bo("#EAF0E3 #FCFEFA #F0FCFEFA #ECF3E7 #CAD8C1 #14231A #4C5F51 #849684", "#6FCE78")),
 "theme-den-long": ("den_long", "Đèn lồng", "Lanterns", "Đèn lồng phố cổ: thắp sáng khi tối, treo trên tường vàng khi sáng.", "Old town lanterns: glowing when dark, on a yellow wall when light.",
   bo("#140E12 #221820 #EA221820 #32232E #4A3541 #FBF1EA #BBA5A9 #7D686F", "#FF9A4D"), bo("#F5E8CB #FFFCF5 #F0FFFCF5 #F8EFDC #E0CFA9 #2A1D10 #6A563C #9C8866", "#FF9A4D")),
 "theme-hoa-dao": ("hoa_dao", "Hoa đào", "Peach blossom", "Cành đào ngày Tết trên nền sơn mài đỏ hoặc giấy hồng nhạt.", "Peach branches for Tet, on red lacquer or pale pink paper.",
   bo("#1D0B0E #2C1519 #EA2C1519 #3F2026 #5A3037 #FFF1EE #C7A2A4 #8B666A", "#FF6FA3"), bo("#FAEEE9 #FFFCFB #F0FFFCFB #FBEFEC #EBD0CB #2D1519 #6F5054 #A58488", "#FF6FA3")),
 "theme-doi-chieu": ("doi_chieu", "Đồi chiều", "Evening hills", "Mặt trời thấp trên năm lớp đồi. Mận chín khi tối, hồng đào khi sáng.", "A low sun over five rows of hills. Plum when dark, peach when light.",
   bo("#170F1A #271A28 #EA271A28 #38263A #49334A #FBF1EC #BCA3AC #7D6673", "#FF7A66"), bo("#FAEAE2 #FFFCFA #F0FFFCFA #FBF0EB #E6CFC8 #2A1722 #6C515D #A08691", "#FF7A66")),
 "theme-vinh-dem": ("vinh_dem", "Vịnh đêm", "Night bay", "Trăng non trên mặt nước lặng. Xanh biển sâu khi tối, xanh sương khi sáng.", "A new moon over still water. Deep sea when dark, misty blue when light.",
   bo("#06131D #0E2430 #EA0E2430 #163543 #23495A #ECF6F7 #93B4BE #55798A", "#4CC9E8"), bo("#E4F0F2 #FCFEFE #F0FCFEFE #EAF4F6 #C5DAE0 #0B2430 #48626D #7F98A2", "#4CC9E8")),
 "theme-dong-muc": ("dong_muc", "Đồng mức", "Contours", "Đường đồng mức như trên bản đồ, bạc và than. Có nền sáng và nền tối.", "Contour lines like on a map, silver and charcoal. Light and dark.",
   bo("#0F1011 #1B1C1E #EB1B1C1E #2A2C2F #3C3F43 #F4F4F2 #A3A5A8 #66696D", "#D6DAE0"), bo("#EEEFEE #FFFFFF #F0FFFFFF #F1F2F2 #CFD2D5 #17181A #55585D #8B8F95", "#D6DAE0")),
 "theme-ro-xa": (None, "Rõ từ xa", "Clear from afar", "Nền trơn, chữ và viền tương phản cao, dễ đọc từ cuối phòng.", "Plain background, high contrast text and outlines, easy to read across the room.",
   bo("#000000 #15171A #FF15171A #2B2F35 #565D67 #FFFFFF #C9CFD8 #7E8792", "#FFB547"), bo("#E2E6EA #FFFFFF #FFFFFFFF #E8ECF0 #7C8590 #000000 #333B45 #68727E", "#FFB547")),
}
def ro(m, muc=9):
    """Chu phu dam dan ve phia chu chinh toi khi dat muc:1 tren nen, vi trang thiet bi dat chu thang len tranh."""
    t, p, n = ([int(m[k][i:i + 2], 16) for i in (1, 3, 5)] for k in ("text", "textDim", "bg"))
    for b in range(0, 101, 2):
        x = "#%02X%02X%02X" % tuple(round(q + (o - q) * b / 100) for o, q in zip(t, p))
        a, c = sorted((ve._sang(x), ve._sang(m["bg"])))
        if (c + .05) / (a + .05) >= muc: return dict(m, textDim=x)
def tep(f): return ve if hasattr(ve, f) else canh
def ghi(p, d): p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", "utf-8", newline="\n")
def lam(a):
    ra, i = a; f, vi, en, mvi, men, dem, ngay = GOI[i]; dem, ngay = (dem, ngay) if not f else (ro(dem, 10.5), ro(ngay)); d = Path(ra) / i; d.mkdir(parents=True, exist_ok=True)
    nguon = [("colors.json", "Màu nền tối, Lumio chọn"), ("day.json", "Màu nền sáng, Lumio chọn")]
    ghi(d / "colors.json", dem); ghi(d / "day.json", ngay)
    if f:
        for ten, nua in (("background.jpg", "dem"), ("day.jpg", "ngay")):
            tho = getattr(tep(f), f)(mau.MAU[f][nua]); tho = Image.blend(tho, Image.new("RGB", tho.size, dict(dem=dem, ngay=ngay)[nua]["bg"]), mau.MAU[f][nua].get("phai", 0)); tranh = ve.diu(tho, dict(dem=dem, ngay=ngay)[nua], phu=4.5)
            if (o := mau.MAU[f][nua].get("chua")): tranh.paste(tho.crop(o), o)      # cho khong bao gio co chu
            tranh.save(d / ten, quality=92, subsampling=0, optimize=True)
            nguon.append((ten, f"Lumio vẽ bằng mã, hàm `{f}` trong `tools/ve-viet/{tep(f).__name__}.py`, màu `{nua}`. Không dùng ảnh ngoài"))
    ghi(d / "pack.json", dict(schema=1, id=i, type="theme", format=2, versionCode=1, min_panel=26123113, name=dict(vi=vi, en=en), desc=dict(vi=mvi, en=men), author="Lumio", license="Lumio", files={}))
    (d / "NGUON.md").write_text(f"# {vi}\n\n| Tệp | Nguồn |\n|---|---|\n" + "".join(f"| `{a}` | {b} |\n" for a, b in nguon) + "\n`thumb.jpg`, `preview-1.jpg`, `preview-2.jpg`: hình app Lumio Panel vẽ trên máy tính, chưa chụp từ máy thật.\n", "utf-8", newline="\n")
    return i, [(x.name, x.stat().st_size // 1024) for x in sorted(d.glob("*.jpg"))]
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(4) as p: print(*p.map(lam, [(sys.argv[1], i) for i in (sys.argv[2:] or GOI)]), sep="\n")
