# Mã dựng bộ tiếng

- `ma/bo.py`: chín bộ, gồm Gỗ ấm nằm sẵn trong app. `ma/dsp.py`: âm học và bộ lọc giả loa nhỏ (ước lượng, chưa đo loa V1s thật).
- `ma/xuat.py`: cân độ to, xuất OGG. `ma/sfx_pack.py`: kiểm gói. `ma/dong_goi.py`, `ma/anh.js`: làm thư mục gói và hình. `ma/trang.py`: trang nghe thử.
- `nguon/`: tệp gốc, tất cả CC0 1.0. Tệp nào lấy từ đâu: `NGUON.md` trong từng gói.

Dựng lại, chạy trong `tools/sfx/`, cần Python có numpy, scipy, matplotlib, cùng ffmpeg; hình cần Node và Playwright:

```
python ma/xuat.py ra
python ma/dong_goi.py
node ma/anh.js
```

Kết quả ở `goi/`, chép sang `sfx/` của kho. Riêng bộ `hien-tai` (tiếng của app 1.1.0, để so) đọc từ kho lumio-panel, đặt biến `LUMIO_PANEL` trỏ tới kho đó.
