# Mã dựng cảnh màn chờ, đoạn giới thiệu và theme dịp lễ

Mọi cảnh dựng bằng mã Blender Cycles, không dùng ảnh, mô hình hay tranh của bên khác. Cần Python có `bpy`, `numpy`, `shapely`, `pillow`; `ffmpeg` khi làm phim; JDK và kho `lumio-panel` (đặt `LUMIO_PANEL=<thư mục kho>`) khi vẽ thử bằng chính phần vẽ của app.

| Tệp | Việc |
|---|---|
| `giay.py`, `do_vat.py` | Đồ nghề giấy cắt lớp: tờ giấy, đèn, viền kim loại, mây, hoa. `NGAY=.55,.72` dựng bản màu nhạt cho nền sáng, `RA_` đổi thư mục ra, `NHAN` là số nhân CPU |
| `tet.py`, `dip_le.py`, `them.py`, `dip_them.py`, `de.py` | Các cảnh giấy và hình rời |
| `vat_lieu.py` | Năm cảnh vật liệu: mỗi cảnh hai thế sáng `a`, `b`, và viên bi `bi` |
| `may/goi_canh.py` | Từ hình đã dựng ra thư mục nguồn `scene-*`, `intro-*` |
| `may/goi_theme.py` | Ra `theme-*` (hai nền) và `set-*` của mười ba dịp; `--bo` chỉ viết lại `set-*`. Theme đã phát thì đừng dựng lại |
| `may/Ve.java`, `may/ve.sh` | Vẽ một gói ra PNG hoặc luồng khung, dùng lớp `Scene` của app |
| `may/phim.sh`, `may/phim_cho.sh`, `may/bang.py` | Phim và bảng hình xem thử |
| `may/xem_truoc.py`, `may/xem_bo.py` | `thumb.jpg`, `preview-*.jpg` |

Dựng lại một cảnh (phần thứ hai là tỉ lệ, thứ ba là số mẫu):

```
python tet.py nen 1 72; python dip_le.py tt_nen,tt_sao,gs_nen,nm_nen 1 72; python them.py h_nen,mai,dao 1 56; python dip_them.py tn_nen,tim1 1 56
python vat_lieu.py ngoc_dong a 1 110; python vat_lieu.py ngoc_dong b 1 110; python vat_lieu.py ngoc_dong bi 1 160
python may/goi_canh.py nguon tet vong-ngoc
```

Dịch `Ve.java` một lần: `javac -cp $LUMIO_PANEL/app/LumioPanel/build/mot -d may/cls may/Ve.java`, trong đó `build/mot` là lớp đã dịch của app.

Luật khi vẽ cảnh mới:

- Vật ở một bên, giờ ở bên kia trên nền trơn. Hơn nửa màn là vùng tối.
- Vật thể và bố cục phải là của Lumio. Không dựng lại hình nhận diện của hãng khác, ví dụ ba đĩa kính, vàng, đá chồng nhau của Aqara.
- Không chữ trong hình: máy tự viết giờ, ngày, ngày âm, thời tiết.
- Luật dạng gói và giới hạn: C-036 trong `lumio-panel`, kiểm bằng `tools/release/look_pack.py build`.
