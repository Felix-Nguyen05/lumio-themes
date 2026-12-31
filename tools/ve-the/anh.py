"""Cắt ảnh chụp app thành thumb.jpg và hai ảnh xem trước của từng bộ thẻ.

    python tools/ve-the/anh.py <thư mục ảnh chụp> [mã gói ...]

Ảnh chụp 1280x720, theme Ngày và Đêm: <mã gói>-toi.png, <mã gói>-sang.png là trang Phòng khách; <mã gói>-luoi.png là lưới thẻ nhỏ.
"""
from io import BytesIO
from pathlib import Path
import sys

from PIL import Image

RA = Path(__file__).resolve().parents[2] / "tiles"


def luu(anh, co, tran, tep):
    anh = anh.convert("RGB").resize(co, Image.LANCZOS)
    for q in range(92, 50, -3):
        ra = BytesIO()
        anh.save(ra, "JPEG", quality=q, optimize=True, subsampling=0 if q > 80 else 2)
        if ra.tell() <= tran:
            tep.write_bytes(ra.getvalue())
            return
    raise ValueError(f"{tep}: quá {tran} byte")


def main(chup, ma):
    for thu_muc in sorted(RA.iterdir()):
        if ma and thu_muc.name not in ma:
            continue
        mo = lambda ten: Image.open(Path(chup) / f"{thu_muc.name}-{ten}.png")
        luu(mo("luoi").crop((88, 8, 918, 475)), (320, 180), 25 * 1024, thu_muc / "thumb.jpg")
        luu(mo("toi"), (960, 540), 100 * 1024, thu_muc / "preview-1.jpg")
        luu(mo("sang"), (960, 540), 100 * 1024, thu_muc / "preview-2.jpg")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
