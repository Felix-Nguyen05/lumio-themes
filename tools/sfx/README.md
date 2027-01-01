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

## Dịp lễ và đoạn giới thiệu theme

- `ma/nhac_cu.py`: khánh, celesta, trống ếch, trống đồng, ly chạm, pháo hoa xa, chuông bát, chong chóng, huýt sáo, lật giấy, bút chì dựng bằng mã; sáo, kèn cor, hạc, cello, dàn dây, guitar, xylophone, clarinet từ mẫu thu CC0 trong `nguon/`.
- `ma/le.py`: mười ba bộ 28 tiếng theo dịp. `ma/gioi_thieu.py`: 23 đoạn giới thiệu, mỗi đoạn 4,6 giây, nốt Sol rơi đúng 1,6 giây; tự báo HỎNG khi sai độ dài, đỉnh, độ to, dung lượng hay chưa tắt hẳn.

```
python ma/gioi_thieu.py ra/intro
python ma/xuat.py ra sfx-tet sfx-trung-thu sfx-giang-sinh sfx-nam-moi
python ma/dong_goi_le.py ra/intro ra le tieng-dip-le tet sfx-tet
```

Mới đo trên máy tính, chưa phát trên loa V1s.
